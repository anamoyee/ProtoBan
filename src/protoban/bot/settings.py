import datetime as dt
from datetime import timedelta as Δ

from nya_scope import Scope as _Scope  # alias to prevent missclicks Scope instead of S when tab completing


class S(_Scope):
	EMOJI_OK: str = "✅"
	EMOJI_ERR: str = "❌"
	EMOJI_WARN: str = "⚠️"

	TZ = dt.datetime.now().astimezone().tzinfo  # get the local timezone of the system running the bot

	@classmethod
	def tz_now(cls) -> dt.datetime:
		"""Return `dt.datetime.now(tz=S.TZ)`."""
		return dt.datetime.now(tz=cls.TZ)
 
	AUTO_BAN_GRACE_PERIOD: Δ = Δ(minutes=5)
	"""When a user is drafted for an auto-ban, instead of banning immediately give them chance to rejoin the server and avoid the ban. Ban them after this amount of time after they left the server and haven't rejoined within."""
