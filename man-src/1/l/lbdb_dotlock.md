---
title: "lbdb_dotlock(1)"
name: "lbdb_dotlock"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lbdb_dotlock/"
description: "lbdb_dotlock – Lock mail spool files."
---

<p>lbdb_dotlock – Lock mail spool files.</p> <h2>SYNOPSIS</h2>
<pre><code>lbdb_dotlock [-t|-f|-u|-d] [-r retries] file</code></pre><h2>DESCRIPTION</h2>
<p><b>dotlock</b> implements the traditional mail spool file locking method: To lock <i>file</i>, a file named <i>file</i>.lock is created.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-t</dt> 
<dd>Just try. <b>dotlock</b> won't actually lock a file, but inform the invoking process if it's at all possible to lock <i>file</i>.</dd> 
<dt>-f</dt> 
<dd>Force the lock. If another process holds a lock on <i>file</i> longer than a certain amount of time, <b>dotlock</b> will break that lock by removing the lockfile.</dd> 
<dt>-u</dt> 
<dd>Unlock. <b>dotlock</b> will remove <i>file</i>.lock.</dd> 
<dt>-d</dt> 
<dd>Delete. <b>dotlock</b> will lock <i>file</i>, remove it if it has length 0, and afterwards remove <i>file</i>.lock.</dd> 
<dt>-r <i>retries</i></dt> 
<dd>This command line option tells <b>dotlock</b> to try locking <i>retries</i> times before giving up or (if invoked with the <b>-f</b> command line option) break a lock. The default value is 5. <b>dotlock</b> waits one second between successive locking attempts.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>file</i>.lock</dt> 
<dd>The lock file <b>dotlock</b> generates.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-fcntl/">fcntl</a></b>(2), <b><a href="/docs/linux/man/2-flock/">flock</a></b>(2), <b><a href="/docs/linux/man/1-lockfile/">lockfile</a></b>(1), <b>lbdb-fetchaddr</b>(1)</p> <h2>DIAGNOSTICS</h2>
<p><b>dotlock</b> gives all diagnostics in its return values:</p>
<dl> 
<dt><b>0 - DL_EX_OK</b></dt> 
<dd>The program was successful.</dd> 
<dt><b>1 - DL_EX_ERROR</b></dt> 
<dd>An unspecified error such as bad command line parameters, lack of system memory and the like has occurred.</dd> 
<dt><b>3 - DL_EX_EXIST</b></dt> 
<dd>The user wants to lock a file which has been locked by another process already. If <b>dotlock</b> is invoked with the <b>-f</b> command line option, <b>dotlock</b> won't generate this error, but break other processes' locks.</dd> 
<dt><b>4 - DL_EX_NEED_RPIVS</b></dt> 
<dd>This return value only occurs if <b>dotlock</b> has been invoked with the <b>-t</b> command line option. It means that <b>dotlock</b> will have to use its group mail privileges to lock <i>file</i>.</dd> 
<dt><b>5 - DL_EX_IMPOSSIBLE</b></dt> 
<dd>This return value only occurs if <b>dotlock</b> has been invoked with the <b>-t</b> command line option. It means that <b>dotlock</b> is unable to lock <i>file</i>.</dd>
</dl> <h2>NOTES</h2>
<p><b>dotlock</b> tries to implement an NFS-safe dotlocking method which was borrowed from <b><a href="/docs/linux/man/1-lockfile/">lockfile</a></b>(1).</p>
<p>If the user can't open <i>file</i> for reading with his normal privileges, dotlock will return the <b>DL_EX_ERROR</b> exit value to avoid certain attacks against other users' spool files. The code carefully avoids race conditions when checking permissions; for details of all this see the comments in dotlock.c.</p> <h2>HISTORY</h2>
<p><b>dotlock</b> is part of the Mutt mail user agent package. It has been created to avoid running mutt with group mail privileges.</p> <h2>AUTHOR</h2>
<p>Thomas Roessler &lt;roessler@guug.de&gt;</p>
