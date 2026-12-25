---

title: "mutt_dotlock(1)"
name: "mutt_dotlock"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mutt_dotlock/"
description: "mutt_dotlock – Lock mail spool files."
---

<p>mutt_dotlock – Lock mail spool files.</p> <h2>SYNOPSIS</h2>
<pre><code>mutt_dotlock [-t|-f|-u|-d] [-p] [-r retries]
    file</code></pre><h2>DESCRIPTION</h2>
<p><b>mutt_dotlock</b> implements the traditional mail spool file locking method: To lock <i>file</i>, a file named <i>file</i>.lock is created. The program operates with group mail privileges if necessary.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-t</dt> 
<dd>Just try. <b>mutt_dotlock</b> won't actually lock a file, but inform the invoking process if it's at all possible to lock <i>file</i>.</dd> 
<dt>-f</dt> 
<dd>Force the lock. If another process holds a lock on <i>file</i> longer than a certain amount of time, <b>mutt_dotlock</b> will break that lock by removing the lockfile.</dd> 
<dt>-u</dt> 
<dd>Unlock. <b>mutt_dotlock</b> will remove <i>file</i>.lock.</dd> 
<dt>-d</dt> 
<dd>Delete. <b>mutt_dotlock</b> will lock <i>file</i>, remove it if it has length 0, and afterwards remove <i>file</i>.lock.</dd> 
<dt>-p</dt> 
<dd>Use privileges. If given this option, <b>mutt_dotlock</b> will operate with group mail privileges when creating and deleting lock files.</dd> 
<dt>-r <i>retries</i></dt> 
<dd>This command line option tells <b>mutt_dotlock</b> to try locking <i>retries</i> times before giving up or (if invoked with the <b>-f</b> command line option) break a lock. The default value is 5. <b>mutt_dotlock</b> waits one second between successive locking attempts.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>file</i>.lock</dt> 
<dd>The lock file <b>mutt_dotlock</b> generates.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-fcntl/">fcntl</a></b>(2), <b><a href="/docs/linux/man/2-flock/">flock</a></b>(2), <b><a href="/docs/linux/man/1-lockfile/">lockfile</a></b>(1), <b><a href="/docs/linux/man/1-mutt/">mutt</a></b>(1)</p> <h2>DIAGNOSTICS</h2>
<p><b>mutt_dotlock</b> gives all diagnostics in its return values:</p>
<dl> 
<dt><b>0 - DL_EX_OK</b></dt> 
<dd>The program was successful.</dd> 
<dt><b>1 - DL_EX_ERROR</b></dt> 
<dd>An unspecified error such as bad command line parameters, lack of system memory and the like has occurred.</dd> 
<dt><b>3 - DL_EX_EXIST</b></dt> 
<dd>The user wants to lock a file which has been locked by another process already. If <b>mutt_dotlock</b> is invoked with the <b>-f</b> command line option, <b>mutt_dotlock</b> won't generate this error, but break other processes' locks.</dd> 
<dt><b>4 - DL_EX_NEED_RPIVS</b></dt> 
<dd>This return value only occurs if <b>mutt_dotlock</b> has been invoked with the <b>-t</b> command line option. It means that <b>mutt_dotlock</b> will have to use its group mail privileges to lock <i>file</i>.</dd> 
<dt><b>5 - DL_EX_IMPOSSIBLE</b></dt> 
<dd>This return value only occurs if <b>mutt_dotlock</b> has been invoked with the <b>-t</b> command line option. It means that <b>mutt_dotlock</b> is unable to lock <i>file</i> even with group mail privileges.</dd>
</dl> <h2>NOTES</h2>
<p><b>mutt_dotlock</b> tries to implement an NFS-safe dotlocking method which was borrowed from <b>lockfile</b> (1).</p>
<p>If the user can't open <i>file</i> for reading with his normal privileges, <b>mutt_dotlock</b> will return the <b>DL_EX_ERROR</b> exit value to avoid certain attacks against other users' spool files. The code carefully avoids race conditions when checking permissions; for details of all this see the comments in dotlock.c.</p> <h2>HISTORY</h2>
<p><b>mutt_dotlock</b> is part of the Mutt mail user agent package. It has been created to avoid running mutt with group mail privileges.</p> <h2>AUTHOR</h2>
<p>Thomas Roessler &lt;roessler@does-not-exist.org&gt;</p>
