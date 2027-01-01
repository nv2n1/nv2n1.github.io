---
title: "lockfile-create(1)"
name: "lockfile-create"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lockfile-create/"
description: "lockfile-progs – command-line programs to safely lock and unlock files and mailboxes (via liblockfile)."
---

<p>lockfile-progs – command-line programs to safely lock and unlock files and mailboxes (via liblockfile).</p> <h2>SYNOPSIS</h2>
<pre><code>mail-lock [--use-pid] [--retry retry-count]
mail-unlock
mail-touchlock [--oneshot]
lockfile-create [--use-pid] [--retry retry-count] [--lock-name] filename
lockfile-remove [--lock-name] filename
lockfile-touch [--oneshot] [--lock-name] filename
lockfile-check [--use-pid] [--lock-name] filename</code></pre><h2>DESCRIPTION</h2>
<p>Lockfile-progs provides a set a programs that can be used to lock and unlock mailboxes and files safely (via liblockfile):</p>
 <pre><b>mail-lock</b> - lock the current user's mailbox
<b>mail-unlock</b> - unlock the current user's mailbox
<b>mail-touchlock</b> - touch the lock on the current user's mailbox
<b>lockfile-create</b> - lock a given file
<b>lockfile-remove</b> - remove the lock on a given file
<b>lockfile-touch</b> - touch the lock on a given file
<b>lockfile-check</b> - check the lock on a given file</pre> 
<p>By default, the <i>filename</i> argument refers to the name of the file to be locked, and the name of the lockfile will be <i>filename</i> .lock. However, if the --lock-name argument is specified, then <i>filename</i> will be taken as the name of the lockfile itself.</p>
<p>Each of the mail locking commands attempts to lock /var/spool/mail/&lt;user&gt;, where &lt;user&gt; is the name associated with the effective user ID, as determined by via <a href="/docs/linux/man/2-geteuid/">geteuid</a>(2).</p>
<p>Once a file is locked, the lock must be touched at least once every five minutes or the lock will be considered stale, and subsequent lock attempts will succeed. Also see the <b>--use-pid</b> option and the <b>lockfile_create</b>(3) manpage.</p>
<p>The <b>lockfile-check</b> command tests whether or not a valid lock already exists.</p>
 <h2>OPTIONS</h2>
<p><b>--version</b></p>
<p>Report the version to standard output and exit.</p>
<p><b>-q</b>, <b>--quiet</b></p>
<p>Suppress any output. Success or failure will only be indicated by the exit status.</p>
<p><b>-v</b>, <b>--verbose</b></p>
<p>Enable diagnostic output.</p>
<p><b>-l</b>, <b>--lock-name</b></p>
<p>Do not append .lock to the <i>filename</i>. This option applies to <b>lockfile-create</b>, <b>lockfile-remove</b>, <b>lockfile-touch</b>, or <b>lockfile-check</b>.</p>
<p><b>-p</b>, <b>--use-pid</b></p>
<p>Write the parent process id (PPID) to the lockfile whenever a lockfile is created, and use that pid when checking a lock's validity. See the <b>lockfile_create</b>(3) manpage for more information. This option applies to <b>lockfile-create</b> and <b>lockfile-check</b>. NOTE: this option will not work correctly between machines sharing a filesystem.</p>
<p><b>-o</b>, <b>--oneshot</b></p>
<p>Touch the lock and exit immediately. This option applies to <b>lockfile-touch</b> and <b>mail-touchlock</b>. When not provided, these commands will run forever, touching the lock once every minute until killed.</p>
<p><b>-r</b> <i>retry-count</i>, <b>--retry</b> <i>retry-count</i></p>
<p>Try to lock <i>filename</i> <i>retry-count</i> times before giving up. Each attempt will be delayed a bit longer than the last (in 5 second increments) until reaching a maximum delay of one minute between retries. If <i>retry-count</i> is unspecified, the default is 9 which will give up after 225 seconds if all 9 lock attempts fail.</p> <h2>EXAMPLES</h2>
<p><b>Locking a file during a lengthy process:</b></p>
<p> <br/> lockfile-create /some/file <br/> lockfile-touch /some/file &amp; <br/> # Save the PID of the lockfile-touch process <br/> BADGER=&quot;$!&quot; <br/> do-something-important-with /some/file <br/> kill &quot;${BADGER}&quot; <br/> lockfile-remove /some/file</p>
 <h2>EXIT STATUS</h2>
<p><b>0</b></p>
<p>For <b>lockfile-check</b> this indicates that a valid lock exists, otherwise it just indicates successful program execution.</p>
<p><b>Not 0</b></p>
<p>For <b>lockfile-check</b> a non-zero exit status indicates that the specified lock does not exist or is not valid. For other programs it indicates that some problem was encountered.</p> <h2>SEE ALSO</h2>
<pre><b>maillock</b>(3)
<b>touchlock</b>(3)
<b>mailunlock</b>(3)
<b>lockfile_create</b>(3)
<b>lockfile_remove</b>(3)
<b>lockfile_touch</b>(3)
<b>lockfile_check</b>(3)</pre>
 <h2>AUTHOR</h2>
<p>Written by Rob Browning &lt;rlb@defaultvalue.org&gt;</p>
