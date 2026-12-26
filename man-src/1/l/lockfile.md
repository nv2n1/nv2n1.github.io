---

title: "lockfile(1)"
name: "lockfile"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lockfile/"
description: "lockfile – conditional semaphore-file creator"
---

<p>lockfile – conditional semaphore-file creator</p> <h2>SYNOPSIS</h2>
<pre><code>lockfile -sleeptime | -r
    retries | -l locktimeout | -s suspend |
    -! | -ml | -mu | filename ...</code></pre><h2>DESCRIPTION</h2>
<p><b>lockfile</b> can be used to create one or more <i>semaphore</i> <i>files</i>. If lockfile can't create all the specified files (in the specified order), it waits <i>sleeptime</i> (defaults to 8) seconds and retries the last file that didn't succeed. You can specify the number of <i>retries</i> to do until failure is returned. If the number of <i>retries</i> is -1 (default, i.e., <b>-r-1</b>) lockfile will retry forever.</p>
<p>If the number of <i>retries</i> expires before all files have been created, lockfile returns failure and removes all the files it created up till that point.</p>
<p>Using lockfile as the condition of a loop in a shell script can be done easily by using the <b>-!</b> flag to invert the exit status. To prevent infinite loops, failures for any reason other than the lockfile already existing are not inverted to success but rather are still returned as failures.</p>
<p>All flags can be specified anywhere on the command line, they will be processed when encountered. The command line is simply parsed from left to right.</p>
<p>All files created by lockfile will be read-only, and therefore will have to be removed with <b>rm</b> <b>-f</b>.</p>
<p>If you specify a <i>locktimeout</i> then a lockfile will be removed by force after locktimeout seconds have passed since the lockfile was last modified/created (most likely by some other program that unexpectedly died a long time ago, and hence could not clean up any leftover lockfiles). Lockfile is clock skew immune. After a lockfile has been removed by force, a suspension of <i>suspend</i> seconds (defaults to 16) is taken into account, in order to prevent the inadvertent immediate removal of any newly created lockfile by another program (compare <b>SUSPEND</b> in <b><a href="/docs/linux/man/1-procmail/">procmail</a></b>(1)). <br/>
</p> <h3>Mailbox locks</h3>
<p>If the permissions on the system mail spool directory allow it, or if lockfile is suitably setgid, it will be able to lock and unlock your system mailbox by using the options <b>-ml</b> and <b>-mu</b> respectively.</p> <h2>EXAMPLES</h2>
<p>Suppose you want to make sure that access to the file &quot;important&quot; is serialised, i.e., no more than one program or shell script should be allowed to access it. For simplicity's sake, let's suppose that it is a shell script. In this case you could solve it like this:</p> <pre>...
lockfile important.lock
...
access_&quot;important&quot;_to_your_hearts_content
...
rm -f important.lock
...</pre> 
<p>Now if all the scripts that access &quot;important&quot; follow this guideline, you will be assured that at most one script will be executing between the `lockfile' and the `rm' commands.</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>LOGNAME</b></dt> 
<dd>used as a hint to determine the invoker's loginname</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><b>/etc/passwd</b></dt> 
<dd>to verify and/or correct the invoker's loginname (and to find out his HOME directory, if needed)</dd> 
<dt><b>/var/mail/$LOGNAME.lock</b></dt> 
<dd>lockfile for the system mailbox, the environment variables present in here will not be taken from the environment, but will be determined by looking in /etc/passwd</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-rm/">rm</a></b>(1), <b><a href="/docs/linux/man/1-mail/">mail</a></b>(1), <b>sendmail</b>(8), <b><a href="/docs/linux/man/1-procmail/">procmail</a></b>(1)</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>Filename too long, ...</dt> 
<dd>Use shorter filenames.</dd> 
<dt>Forced unlock denied on &quot;x&quot;</dt> 
<dd>No write permission in the directory where lockfile &quot;x&quot; resides, or more than one lockfile trying to force a lock at exactly the same time.</dd> 
<dt>Forcing lock on &quot;x&quot;</dt> 
<dd>Lockfile &quot;x&quot; is going to be removed by force because of a timeout (compare <b>LOCKTIMEOUT</b> in <b><a href="/docs/linux/man/1-procmail/">procmail</a></b>(1)).</dd> 
<dt>Out of memory, ...</dt> 
<dd>The system is out of swap space.</dd> 
<dt>Signal received, ...</dt> 
<dd>Lockfile will remove anything it created till now and terminate.</dd> 
<dt>Sorry, ...</dt> 
<dd>The <i>retries</i> limit has been reached.</dd> 
<dt>Truncating &quot;x&quot; and retrying lock</dt> 
<dd>&quot;x&quot; does not seem to be a valid filename.</dd> 
<dt>Try praying, ...</dt> 
<dd>Missing subdirectories or insufficient privileges.</dd>
</dl> <h2>BUGS</h2>
<p>Definitely less than one.</p> <h2>WARNINGS</h2>
<p>The behavior of the <b>-!</b> flag, while useful, is not necessarily intuitive or consistent. When testing lockfile's return value, shell script writers should consider carefully whether they want to use the <b>-!</b> flag, simply reverse the test, or do a switch on the exact exitcode. In general, the <b>-!</b> flag should only be used when lockfile is the conditional of a loop.</p> <h2>MISCELLANEOUS</h2>
<p>Lockfile is NFS-resistant and eight-bit clean.</p> <h2>NOTES</h2>
<p>Calling up lockfile with the -h or -? options will cause it to display a command-line help page. Calling it up with the -v option will cause it to display its version information.</p>
<p>Multiple <b>-!</b> flags will toggle the return status.</p>
<p>Since flags can occur anywhere on the command line, any filename starting with a '-' has to be preceded by './'.</p>
<p>The number of <i>retries</i> will not be reset when any following file is being created (i.e., they are simply used up). It can, however, be reset by specifying -r<i>newretries</i> after every file on the command line.</p>
<p>Although files with any name can be used as lockfiles, it is common practice to use the extension `.lock' to lock mailfolders (it is appended to the mailfolder name). In case one does not want to have to worry about too long filenames and does not have to conform to any other lockfilename convention, then an excellent way to generate a lockfilename corresponding to some already existing file is by taking the prefix `lock.' and appending the i-node number of the file which is to be locked.</p> <h2>SOURCE</h2>
<p>This program is part of the <i>procmail mail-processing-package</i> (v3.24) available at http://www.procmail.org/ or ftp.procmail.org in <b>pub/procmail/</b>.</p> <h2>MAILINGLIST</h2>
<p>There exists a mailinglist for questions relating to any program in the procmail package:</p> <pre>&lt;procmail-users@procmail.org&gt;
</pre> <pre>for submitting questions/answers.</pre> <p>&lt;procmail-users-request@procmail.org&gt;</p>
<pre>for subscription requests.</pre>  <p> <br/> If you would like to stay informed about new versions and official patches send a subscription request to</p> <pre>procmail-announce-request@procmail.org</pre> <p>(this is a readonly list).</p><h2>AUTHORS</h2>
<p>Stephen R. van den Berg</p> <pre>&lt;srb@cuci.nl&gt;</pre>
