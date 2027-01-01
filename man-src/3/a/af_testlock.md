---
title: "af_testlock(3)"
name: "af_testlock"
section: "3"
letter: "a"
url: "/docs/linux/man/3-af_testlock/"
description: "af_lock, af_unlock, af_testlock – mechanism for reserving update rights in AtFS"
---

<p>af_lock, af_unlock, af_testlock – mechanism for reserving update rights in AtFS</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;atfs.h&gt;
Af_user *af_lock (Af_key *aso, Af_user *locker)
Af_user *af_unlock (Af_key *aso)
Af_user *af_testlock (Af_key *aso)</code></pre><h2>DESCRIPTION</h2>
<p>This manual page describes the interface to the AtFS locking mechanism. Locks are used to avoid conflicting updates to one object history. After a user has reserved the update rights, no other user may add new versions to the reserved history. Reserving the update rights happens by locking the <i>most recent</i> <i>version</i> of the history. As AtFS allows adding new versions to each generation in a history, each generation may be locked separately. Reserving update rights for old generations (with generation numbers smaller than the newest generation) are performed by locking the most recent version of the corresponding generation. Removing an ASO (af_rm - manual page af_files(3)) and changing an ASO's version number (af_svnum - manual page af_version(3)) also requires a lock on the corresponding ASO.</p>
<p><i>af_lock</i> reserves the update permission for the user identified by <i>locker</i>. On successful completion, a buffer identical to locker is returned, a NULL pointer otherwise.</p>
<p><i>af_unlock</i> cancels a formerly established reservation of update rights. Only the owner or the locker of an ASO (identified by the Af_user structure that was given to the corresponding call of af_lock) are allowed to do this. On successful completion, af_unlock returns a buffer containing the identification of the former locker. This may be empty, if the ASO was not locked. Upon error, a NULL pointer is returned.</p>
<p><i>af_testlock</i> returns a buffer containing an identification of the current locker of the specified ASO. It returns an empty buffer, if no lock is set.</p> <h2>SEE ALSO</h2>
<p>af_version(3), af_files(3)</p> <h2>DIAGNOSTICS</h2>
<p>af_lock and af_unlock return -1 on error and <i>af_errno</i> is set to indicate the error number.</p>
