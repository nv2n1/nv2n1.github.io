---

title: "krenew(1)"
name: "krenew"
section: "1"
letter: "k"
url: "/docs/linux/man/1-krenew/"
description: "krenew – Renew a Kerberos ticket"
---

<p>krenew – Renew a Kerberos ticket</p> <h2>SYNOPSIS</h2>
<pre><code>krenew [-abhiLstvx] [-c child pid file] [-H minutes]
[-K minutes] [-k ticket cache] [-p pid file]
[command ...]</code></pre><h2>DESCRIPTION</h2>
<p><b>krenew</b> renews an existing renewable ticket. When run without any arguments, it just attempts to renew the existing ticket-granting ticket in the current ticket cache, equivalent to &quot;kinit -R&quot;, but it can optionally run a program like <b>aklog</b> to refresh AFS tokens, can run as a daemon and wake up periodically to renew the ticket cache, or can run a specified command and keep renewing the ticket cache until the command finishes (or renewal is no longer possible). If a command is specified, <b>krenew</b> by default wakes up every 60 minutes (1 hour) to check the ticket cache.</p>
<p>If a command is given, <b>krenew</b> makes a copy of the ticket cache and creates a private ticket cache just for that command, thus isolating it from later destruction of the original ticket cache. This allows krenew to maintain authentication for a command even if, for example, the user running the command logs out and OpenSSH destroys their original ticket cache.</p>
<p>If a command is given, it will not be run using the shell, so if you want to use shell metacharacters in the command with their special meaning, give &quot;sh -c <i>command</i>&quot; as the command to run and quote <i>command</i>. If the command contains command-line options (like &quot;-c&quot;), put &quot;--&quot; on the command line before the beginning of the command to tell <b>krenew</b> to not parse those options as its own.</p>
<p>If <b>krenew</b> is built with <b>setpag()</b> support and AFS tokens are requested with the <b>-t</b> option, it will put the command in a separate PAG before obtaining AFS tokens so that they don't interfere with other processes on the system.</p>
<p>When running a command, <b>krenew</b> propagates HUP, TERM, INT, and QUIT signals to the child process and does not exit when those signals are received. (If the propagated signal causes the child process to exit, <b>krenew</b> will then exit.) This allows <b>krenew</b> to react properly when run under a command supervision system such as <b>runit</b>(8) or <b>svscan</b>(8) that uses signals to control supervised commands, and to run interactive commands that should receive Ctrl-C.</p>
<p>If a running <b>krenew</b> receives an ALRM signal, it immediately refreshes the ticket cache regardless of whether it is in danger of expiring.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b></dt> 
<dd>When run with either the <b>-K</b> flag or a command, always renew tickets each time <b>krenew</b> wakes up. Without this option, <b>krenew</b> will only try to renew a ticket as often as necessary to prevent the ticket from expiring. With this option, <b>krenew</b> will renew tickets according to the interval specified with the <b>-K</b> flag. <p>This behavior probably should have been the default behavior of <b>-K</b>. The default was not changed to avoid changes for existing users, but for new applications, consider always using <b>-a</b> with <b>-K</b>.</p> <p>This option is important if another program is manipulating the ticket cache that <b>krenew</b> is using. For example, if another program is automatically renewing a ticket more frequently than <b>krenew</b>, then <b>krenew</b> will never see a ticket that is close to expiring and will therefore, by default, never try to renew the ticket. This means that <b>krenew</b> will also never renew AFS tokens, even if the <b>-t</b> option was given, since <b>krenew</b> only renews AFS tokens after it successfully renews a ticket. If this option is specified in such a situation, <b>krenew</b> will renew its ticket every time it checks the ticket, so AFS tokens will be renewed.</p> <p>This argument is only valid in combination with either <b>-K</b> or a command to run.</p> </dd> 
<dt><b>-b</b></dt> 
<dd>After starting, detach from the controlling terminal and run in the background. This option only makes sense in combination with <b>-K</b> or a command that <b>krenew</b> will be running. <b>krenew</b> will not background itself until after it does the initial ticket renewal, so that any initial errors will be reported, but it will then redirect output to <i>/dev/null</i> and no subsequent errors will be reported. <p>If this flag is given, <b>krenew</b> will also change directories to &quot;/&quot;. All paths (such as to a command to run or a PID file) should therefore be given as absolute, not relative, paths.</p> <p>If used in conjunction with a command to run, that command will also run in the background and will also have its input and output redirected to <i>/dev/null</i>. It will have to report any errors via some other mechanism for the errors to be seen.</p> <p>Use of this flag on Mac OS X without specifying a file-based ticket cache by either using <b>-k</b> or setting KRB5CCNAME will probably not do what you want. Ticket caches on Mac OS X are, by default, per-session and with <b>-b</b> <b>krenew</b> will detach itself from your existing ticket cache. Instead, to renew the default ticket cache on Mac OS X, try something like:</p>  <pre>    (krenew -K 60 &amp;)
    </pre> <p>to run <b>krenew</b> in the background but within the current session.</p> <p>When using this option, consider also using <b>-L</b> to report <b>krenew</b> errors to syslog.</p> </dd> 
<dt><b>-c</b> <i>child pid file</i></dt> 
<dd>Save the process ID (PID) of the child process into <i>child pid file</i>. <i>child pid file</i> is created if it doesn't exist and overwritten if it does exist. This option is only allowed when a command was given on the command line and is most useful in conjunction with <b>-b</b> to allow management of the running child process. <p>Note that, when used with <b>-b</b>, the PID file is written out after <b>krenew</b> is backgrounded and changes its working directory to <i>/</i>, so relative paths for the PID file will be relative to <i>/</i> (probably not what you want).</p> </dd> 
<dt><b>-H</b> <i>minutes</i></dt> 
<dd>Only renew the ticket if it has a remaining lifetime of less than <i>minutes</i> minutes. If either the ticket already has a sufficiently long remaining lifetime or renewal was successful, run the command (if one was specified) or exit immediately with status 0 (if none was). Otherwise, try to renew the ticket so that it will have a remaining lifetime of at least <i>minutes</i>, exit with an error if unsuccessful, and then run the command, if any. <p>If <b>-H</b> is used with <b>-K</b>, <b>krenew</b> will not exit immediately. Instead, the specified remaining lifetime will replace the default value of two minutes, meaning that <b>krenew</b> will ensure, each time it wakes up, that the ticket has a remaining lifetime of the <i>minutes</i> argument. This is an alternative to <b>-a</b> to ensure that tickets always have a certain minimal amount of lifetime remaining.</p> </dd> 
<dt><b>-h</b></dt> 
<dd>Display a usage message and exit.</dd> 
<dt><b>-i</b></dt> 
<dd>Ignore errors in renewing the ticket and keep running. Normally, <b>krenew</b> exits as soon as the ticket cache either disappears or the tickets run out of renewable lifetime. If this flag is given, it will complain about the failure to standard error (unless <b>-b</b> was given) but continue running, waking up to try again after the next check interval (see <b>-K</b>). This is useful if some other process may recreate an expired ticket cache and <b>krenew</b> should stay around and act on that recreated ticket cache once it's present. <p>If the initial ticket cache renew fails, <b>krenew</b> will retry the renewal immediately and then with exponential backoff to once per minute, and keep trying until authentication succeeds or it is killed. The command, if any, will not be started until cache renewal succeeds.</p> <p>This flag is only useful in daemon mode or when a command was given.</p> </dd> 
<dt><b>-K</b> <i>minutes</i></dt> 
<dd>Run in daemon mode to keep a ticket alive indefinitely. The program reawakens after <i>minutes</i> minutes, checks if the ticket will expire before or less than two minutes before the next scheduled check, and renews the ticket if needed. (In other words, it ensures that the ticket will always have a remaining lifetime of at least two minutes.) If the <b>-H</b> flag is also given, the lifetime specified by it replaces the two minute default. <p>If this option is not given but a command was given on the command line, the default interval is 60 minutes (1 hour).</p> <p>If an error occurs in refreshing the ticket cache that doesn't cause <b>krenew</b> to exit, the wake-up interval will be shortened to one minute and the operation retried at that interval for as long as the error persists.</p> </dd> 
<dt><b>-k</b> <i>ticket cache</i></dt> 
<dd>Use <i>ticket cache</i> as the ticket cache rather than the contents of the environment variable KRB5CCNAME or the library default. <i>ticket cache</i> may be any ticket cache identifier recognized by the underlying Kerberos libraries. This generally supports a path to a file, with or without a leading &quot;FILE:&quot; string, but may also support other ticket cache types.</dd> 
<dt><b>-L</b></dt> 
<dd>Report messages to syslog as well as to standard output or standard error. All messages will be logged with facility LOG_DAEMON. Regular messages that are displayed on standard output are logged with level LOG_NOTICE. Errors that don't cause <b>krenew</b> to terminate when run with <b>-i</b> are logged with level LOG_WARNING. Fatal errors are logged with level LOG_ERR. <p>This is useful when debugging problems in combination with <b>-b</b>.</p> </dd> 
<dt><b>-p</b> <i>pid file</i></dt> 
<dd>Save the process ID (PID) of the running <b>krenew</b> process into <i>pid</i> <i>file</i>. <i>pid file</i> is created if it doesn't exist and overwritten if it does exist. This option is most useful in conjunction with <b>-b</b> to allow management of the running <b>krenew</b> daemon. <p>Note that, when used with <b>-b</b> the PID file is written out after <b>krenew</b> is backgrounded and changes its working directory to <i>/</i>, so relative paths for the PID file will be relative to <i>/</i> (probably not what you want).</p> </dd> 
<dt><b>-s</b></dt> 
<dd>Normally, when <b>krenew</b> exits abnormally while running a command (if, for example, the ticket's renewable lifetime has expired), it leaves the command running. If <b>-s</b> is given, it will send a SIGHUP signal to the command before exiting. This can be useful if it's pointless for the command to keep running without Kerberos tickets.</dd> 
<dt><b>-t</b></dt> 
<dd>Run an external program after getting a ticket. The intended use of this is to run <b>aklog</b> to get a token. If the environment variable AKLOG (or KINIT_PROG for backward compatibility) is set, it overrides the compiled-in default. <p>If a command was given on the command line, <b>krenew</b> will attempt to isolate the AFS credentials for that command from the invoking process. There are two possible ways in which this is done.</p> <p>First, if <b>krenew</b> has been built with AFS <b>setpag()</b> support and AFS is available, <b>krenew</b> will create a new PAG before running the external program.</p> <p>Otherwise, if either <b>krenew</b> was not built with AFS <b>setpag()</b> support or AFS is not available, but the Linux kafs module is available and <b>krenew</b> was built with libkeyutils support, it will create a new session keyring and link it to the current user keyring before running the external program.</p> <p>If neither of these conditions are true, <b>krenew</b> will run the external program without doing any credential isolation, which may also affect the credentials of the invoking process.</p> </dd> 
<dt><b>-v</b></dt> 
<dd>Be verbose. This will print out a bit of additional information about what is being attempted and what the results are.</dd> 
<dt><b>-x</b></dt> 
<dd>Exit immediately on any error. Normally, when running a command or when run with the <b>-K</b> option, <b>krenew</b> keeps running even if it fails to renew the ticket cache as long as the ticket cache still exists and appears to be renewable. It tries again at the next check interval. With this option, <b>krenew</b> will instead exit.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>The program normally exits with status 0 if it successfully renews a ticket. If <b>krenew</b> runs aklog or some other program <b>krenew</b> returns the exit status of that program if it exits normally. If the program exits abnormally due to a signal, <b>krenew</b> will exit with a status of 128 plus the signal number. (This matches the behavior of <b>bash</b>.).</p> <h2>EXAMPLES</h2>
<p>Renew the current ticket-granting ticket.</p>

<pre>    krenew
</pre>
<p>Wake up every ten minutes and check to see if the ticket cache needs renewing. If it does, re-run <b>aklog</b> as well.</p>

<pre>    krenew -K 10 -t
</pre>
<p>Run the program <i>/usr/local/bin/compute-job</i> in the background, checking every hour to see if the ticket needs to be renewed (the default). Put the PID of the <b>krenew</b> job in <i>/var/run/compute.pid</i>. Obtain a new AFS token each time the ticket has to be renewed.</p>

<pre>    krenew -b -t -p /var/run/compute.pid /usr/local/bin/compute-job
</pre>
<p>If you wanted to pass options to <i>/usr/local/bin/compute-job</i>, putting a &quot;--&quot; argument before it would be necessary to keep <b>krenew</b> from interpreting those options as its own.</p>
<p>If you want to redirect output to a file that requires authentication to write to, you will need to do that redirection in a sub-shell. In other words, the following command:</p>

<pre>    krenew -t compute-job &gt; /afs/local/data/output
</pre>
<p>won't work if /afs/local/data/output requires an AFS token to write to. The job, while running, will have an AFS token, but the output redirection is done in the parent shell and doesn't benefit from <b>krenew</b>. The above should instead be written as:</p>

<pre>    krenew -t -- sh -c 'compute-job &gt; /afs/local/data/output'
</pre>
<p>With this command, the shell doing the redirection will also be run under <b>krenew</b> and have the benefit of the AFS token it obtains.</p> <h2>ENVIRONMENT</h2>
<p>If the environment variable AKLOG is set, its value will be used as the program to run with <b>-t</b> rather than the default complied into <b>krenew</b>. If AKLOG is not set and KINIT_PROG is set, its value will be used instead. KINIT_PROG is honored for backward compatibility but its use is not recommended due to its confusing name.</p>
<p>If no ticket file (with <b>-k</b>) or command is specified on the command line, <b>krenew</b> will use the environment variable KRB5CCNAME to determine the location of the the ticket granting ticket. If the <b>-k</b> option is used, KRB5CCNAME will be set to point to the ticket file before running the <b>aklog</b> program or any command given on the command line.</p> <h2>FILES</h2>
<p>The default ticket cache is determined by the underlying Kerberos libraries. The default path for aklog is determined at build time, and will normally be whichever of <b>aklog</b> or <b>afslog</b> is found in the user's path.</p> <h2>AUTHORS</h2>
<p><b>krenew</b> was written by Russ Allbery &lt;eagle@eyrie.org&gt;. It was based heavily on <b>k5start</b> by Booker C. Bense, which in turn was based on the k4start code written by Robert Morgan.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2015, 2021 Russ Allbery &lt;eagle@eyrie.org&gt;</p>
<p>Copyright 2006, 2008-2012, 2014 The Board of Trustees of the Leland Stanford Junior University</p>
<p>Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved. This file is offered as-is, without any warranty.</p>
<p>SPDX-License-Identifier: FSFAP</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-k5start/">k5start</a></b>(1), <b><a href="/docs/linux/man/1-kinit/">kinit</a></b>(1)</p>
<p>This program is part of kstart. The current version is available from its web site at &lt;https://www.eyrie.org/~eagle/software/kstart/&gt;.</p>
