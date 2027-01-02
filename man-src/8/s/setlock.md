---
title: "setlock(8)"
name: "setlock"
section: "8"
letter: "s"
url: "/docs/linux/man/8-setlock/"
description: "setlock – runs another program with a file locked."
---

<p>setlock – runs another program with a file locked.</p> <h2>SYNOPSIS</h2>
<pre><code>setlock [ -nNxX ] fn child</code></pre><h2>DESCRIPTION</h2>
<p><i>fn</i> is a single argument. <i>child</i> consists of one or more arguments.</p>
<p><b>setlock</b> opens <i>fn</i> for writing (creating it if it does not exist), obtains an exclusive lock on it, and runs <i>child</i>.</p>
<p>Normally the lock disappears when <i>child</i> exits.</p>
<p>Here's the complete story: <i>child</i> is given a descriptor for a locked ofile pointing to the disk file named <i>fn</i>. The lock disappears when this ofile is</p>
<dl> 
<dt>o</dt> 
<dd>closed by all the processes that have descriptors for it or</dd> 
<dt>o</dt> 
<dd>explicitly unlocked.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-n</b></dt> 
<dd>No delay. If <i>fn</i> is locked by another process, <b>setlock</b> gives up.</dd> 
<dt><b>-N</b></dt> 
<dd>(Default.) Delay. If <i>fn</i> is locked by another process, <b>setlock</b> waits until it can obtain a new lock.</dd> 
<dt><b>-x</b></dt> 
<dd>If <i>fn</i> cannot be opened (or created) or locked, <b>setlock</b> exits zero.</dd> 
<dt><b>-X</b></dt> 
<dd>(Default.) If <i>fn</i> cannot be opened (or created) or locked, <b>setlock</b> prints an error message and exits nonzero.</dd>
</dl> <h2>SEE ALSO</h2>
<p>supervise(8), svc(8), svok(8), svstat(8), svscanboot(8), svscan(8), readproctitle(8), fghack(8), pgrphack(8), multilog(8), tai64n(8), tai64nlocal(8), setuidgid(8), envuidgid(8), envdir(8), softlimit(8)</p>
<p>http://cr.yp.to/daemontools.html</p>
