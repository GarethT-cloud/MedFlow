import sys
import uuid
from pathlib import Path
from datetime import datetime

class SessionTracker:
    def __init__(self, log_dir: str = "logs"):
        self.active_session = {}
        self.current_session = None
        self.log_dir = Path(log_dir)
        self.log_dir.mkdir(parents=True, exist_ok=True)

    def StartSession(self):
        session_id = str(uuid.uuid4())
        start_time = datetime.now()
        filename = f"session_{start_time.strftime('%Y%m%d_%H%M%S')}.log"

        self.active_session[session_id] = {
            "start_time": start_time,
            "end_time": None,
            "filename": filename,
            "session_duration": None,
        }

        self.current_session = session_id
        path = self.log_dir / filename

        try:
            with open(path, "w", encoding="utf-8") as file:
                file.write(self.UpdateSession("INFO", "Session Started", session_id))
        except PermissionError as e:
            self.UpdateSession("ERROR", f"Unable to create session file - {e}", session_id)

        return session_id

    def UpdateSession(self, status: str, message: str, session_id: str = None):
        if session_id is None:
            session_id = self.current_session

        if session_id not in self.active_session:
            raise KeyError(f"Unknown session id: {session_id}")

        session = self.active_session[session_id]
        if session["end_time"] is not None:
            return ""

        current_time = datetime.now()
        timestamp = current_time.strftime("%Y-%m-%d %H:%M:%S,%f")[:-3]
        source_file = self.SourceFilename()

        state = status.upper()
        allowed = {"INFO", "ERROR", "WARNING"}
        if state not in allowed:
            state = "INFO"

        log_data = f"{timestamp} | {state} | {source_file} >>> {message}\n"

        path = self.log_dir / session["filename"]
        try:
            with open(path, "a", encoding="utf-8") as file:
                file.write(log_data)
        except Exception:
            pass

        return log_data

    def EndSession(self, session_id: str = None):
        if session_id is None:
            session_id = self.current_session

        if session_id not in self.active_session:
            raise KeyError(f"Unknown session id: {session_id}")

        session = self.active_session[session_id]
        if session["end_time"] is None:
            end_time = datetime.now()
            session_duration = end_time - session["start_time"]

            self.UpdateSession("INFO", "Session Ended", session_id)
            self.UpdateSession("INFO", f"Session lasted {session_duration}", session_id)

            session["end_time"] = end_time
            session["session_duration"] = session_duration

        if self.current_session == session_id:
            self.current_session = None

        return session.get("session_duration")
    
    def SourceFilename(self):
        current_file = Path(__file__).name

        frame = sys._getframe()
        # Walk back through frames until we find a caller from a different file
        while frame is not None:
            caller_filename = Path(frame.f_code.co_filename).name
            if caller_filename != current_file:
                return caller_filename
            frame = frame.f_back

        # Fallback to this module's filename
        return current_file


tracker = SessionTracker()