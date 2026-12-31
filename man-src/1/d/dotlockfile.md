---

title: "dotlockfile(1)"
name: "dotlockfile"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dotlockfile/"
description: "dotlockfile – Utility to manage lockfiles"
---

<p>dotlockfile – Utility to manage lockfiles</p> <h2>SYNOPSIS</h2>
<pre><code>dotlockfile -l [-r retries] [-i interval] [-p] [-q] &lt;-m | lockfile&gt;
dotlockfile -l [-r retries] [-i interval] [-p] [-q] &lt;-m | lockfile&gt; [-P] cmd args ...
dotlockfile -u | -t</code></pre><h2>DESCRIPTION</h2>
<p><b>dotlockfile</b> is a command line utility to reliably create, test and remove lockfiles. It creates lockfiles <i>reliably</i> on local and NFS filesystems, because the crucial steps of testing for a preexisting lockfile and creating it are performed <i>atomically</i> by a <i>single</i> call to <i><a href="/docs/linux/man/2-link/">link</a></i>(2). Manpage <i>lockfile_create</i>(3) describes the used algorithm.</p>
<p><b>dotlockfile</b> is installed with attribute <b>SETGID</b><i> mail</i> and thus can also be used to lock and unlock mailboxes <i>even</i> if the mailspool directory is only writable by group mail.</p>
<p>The name <b>dotlockfile</b> comes from the way mailboxes are locked for updates on a lot of UNIX systems. A lockfile is created with the same filename as the mailbox but with the string &quot;<i>.lock</i>&quot; appended.</p>
<p>The names <b>dotlock</b> and <b>lockfile</b> were already taken – hence the name <b>dotlockfile</b> <i>:)</i>.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-l</b></dt> 
<dd>Create a lockfile if no preexisting valid lockfile is found, else wait and retry according to option <b>-r</b>. Retry interval can be explicitly set with option <b>-i</b>. This option (<b>-l</b>) is the default, so it can be left off. <p>A lockfile is treated as valid, <br/> •  if it holds the <i>process-id</i> of a running process, <br/> •  or if it does not hold any <i>process-id</i> and has been touched less than 5 minutes ago (timestamp is younger than 5 minutes).</p> </dd> 
<dt><b>-r retries</b></dt> 
<dd>The number of times <b>dotlockfile</b> retries to acquire the lock if it failed the first time before giving up. The initial sleep after failing to acquire the lock is 5 seconds. After each retry the sleep interval is increased incrementally by 5 seconds up to a maximum sleep of 60 seconds between tries unless overridden by <b>-i</b>. The default number of retries is 5. To try only once, use &quot;<b>-r 0</b>&quot;. To try indefinitely, use &quot;<b>-r -1</b>&quot;.</dd> 
<dt><b>-i interval</b></dt> 
<dd>Sets a consistent retry interval.</dd> 
<dt><b>-u</b></dt> 
<dd>Remove a lockfile.</dd> 
<dt><b>-t</b></dt> 
<dd>Touch an existing lockfile (update the timestamp). Useful for lockfiles on NFS filesystems. For lockfiles on local filesystems the <b>-p</b> option is preferable.</dd> 
<dt><b>-p</b></dt> 
<dd>Write the <i>process-id</i> of the calling process (or dotlockfile itself if a command is executed) into the lockfile. Also when testing for an existing lockfile, check the contents for the <i>process-id</i> of a running process to verify if the lockfile is still valid. Obviously useful only for lockfiles on local filesystems.</dd> 
<dt><b>-m</b></dt> 
<dd>Lock or unlock the current users mailbox. The path to the mailbox is the default system mailspool directory (usually <i>/var/mail</i>) with the username as gotten from <i>getpwuid</i>() appended. If the environment variable <i>$MAIL</i> is set, that is used instead. Then the string &quot;<i>.lock</i>&quot; is appended to get the name of the actual lockfile.</dd> 
<dt><b>-q</b></dt> 
<dd>Don't print warnings or errors to the standard error output. Used internally by liblockfile when it spawns <b>dotlockfile</b> as a helper program.</dd> 
<dt><b>-P</b></dt> 
<dd>On successful &quot;lock and spawn command&quot;, don't exit with status zero, but pass through the exit value of the spawned command.</dd> 
<dt>lockfile</dt> 
<dd>The lockfile to be created or removed. Must not be specified if the <b>-m</b> option is given.</dd> 
<dt><i>command</i> argument ...</dt> 
<dd>Create lockfile, run the <i>command</i> , wait for it to exit, and remove lockfile.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Zero on success, and non-zero on failure. When locking (the default, or with the <b>-l</b> option) <b>dotlockfile</b> returns the same values as the library function <i>lockfile_create</i>(3). Unlocking a non-existent lockfile is not an error.</p>
<p>Unless the <b>-P</b> option was supplied, when a command is executed, the return value does not correspond with that of the command that was run. If locking and unlocking was successful, the exit status is zero.</p> <h2>NOTES</h2>
<p>The lockfile is created exactly as named on the command line. The extension &quot;<i>.lock</i>&quot; is <i>not</i> automatically appended.</p>
<p>This utility is a lot like the <i><a href="/docs/linux/man/1-lockfile/">lockfile</a></i>(1) utility included with <i>procmail</i>, and the <i><a href="/docs/linux/man/1-mutt_dotlock/">mutt_dotlock</a></i>(1) utility included with <i>mutt</i>. However the command-line arguments differ, and so does the return status. It is believed, that <i>dotlockfile</i> is the most flexible implementation, since it automatically detects when it needs to use privileges to lock a mailbox, and does it safely.</p>
<p>The above mentioned <i>lockfile_create</i>(3) manpage is present in the <i>liblockfile-dev</i> package.</p> <h2>BUGS</h2>
<p>None known.</p> <h2>SEE ALSO</h2>
<p><i>lockfile_create</i>(3), <i>maillock</i>(3)</p> <h2>AUTHOR</h2>
<p>Miquel van Smoorenburg</p>
