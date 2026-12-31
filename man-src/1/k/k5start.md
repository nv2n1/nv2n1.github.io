---

title: "k5start(1)"
name: "k5start"
section: "1"
letter: "k"
url: "/docs/linux/man/1-k5start/"
description: "k5start – Obtain and optionally keep active a Kerberos ticket"
---

<p>k5start – Obtain and optionally keep active a Kerberos ticket</p> <h2>SYNOPSIS</h2>
<p>k5start [-abFhLnPqstvx] [-c child pid file] [-f keytab] [-g group] [-H minutes] [-I service instance] [-i client instance] [-K minutes] [-k ticket cache] [-l time string] [-m mode] [-o owner] [-p pid file] [-r service realm] [-S service name] [-u client principal] [principal [command ...]]</p><p>k5start -U -f keytab [-abFhLnPqstvx] [-c child pid file] [-g group] [-H minutes] [-I service instance] [-K minutes] [-k ticket cache] [-l time string] [-m mode] [-o owner] [-p pid file] [-r service realm] [-S service name] [command ...]</p><h2>DESCRIPTION</h2>
<p><b>k5start</b> obtains and caches an initial Kerberos ticket-granting ticket for a principal. <b>k5start</b> can be used as an alternative to <b>kinit</b>, but it is primarily intended to be used by programs that want to use a keytab to obtain Kerberos credentials, such as a web server that needs to authenticate to another service such as an LDAP server.</p>
<p>Normally, the principal for which to give tickets should be specified as the first argument. <i>principal</i> may be either just a principal name (including the optional instance) or a full principal and realm string. The <b>-u</b> and <b>-i</b> options can be used as an alternative mechanism for specifying the principal, but generally aren't as convenient. If no principal is given as either the first argument or the argument to the <b>-u</b> option, the client principal defaults to the Unix username of the user running <b>k5start</b> in the default local realm.</p>
<p>Optionally, a command may be given on the command line of <b>k5start</b>. If so, that command is run after Kerberos authentication (and running <b>aklog</b> if desired), with the appropriate environment variables set to point it to the right ticket cache. <b>k5start</b> will then continue running, waking up periodically to refresh credentials slightly before they would expire, until the command completes. (The frequency with which it wakes up to refresh credentials can still be controlled with the <b>-K</b> option.) To run in this mode, the principal must either be specified as a regular command-line argument or via the <b>-U</b> option; the <b>-u</b> and <b>-i</b> options may not be used. Also, a keytab must be specified with <b>-f</b> to run a specific command.</p>
<p>The command will not be run using the shell, so if you want to use shell metacharacters in the command with their special meaning, give &quot;sh -c <i>command</i>&quot; as the command to run and quote <i>command</i>.</p>
<p>If the command contains command-line options (like &quot;-c&quot;), put -- on the command line before the beginning of the command to tell <b>k5start</b> to not parse those options as its own.</p>
<p>When running a command, <b>k5start</b> propagates HUP, TERM, INT, and QUIT signals to the child process and does not exit when those signals are received. (If the propagated signal causes the child process to exit, <b>k5start</b> will then exit.) This allows <b>k5start</b> to react properly when run under a command supervision system such as <b>runit</b>(8) or <b>svscan</b>(8) that uses signals to control supervised commands, and to run interactive commands that should receive Ctrl-C.</p>
<p>If a running <b>k5start</b> receives an ALRM signal, it immediately refreshes the ticket cache regardless of whether it is in danger of expiring.</p>
<p>If <b>k5start</b> is run with a command or the <b>-K</b> flag and the <b>-x</b> flag is not given, it will keep trying even if the initial authentication fails. It will retry the initial authentication immediately and then with exponential backoff to once per minute, and keep trying until authentication succeeds or it is killed. The command, if any, will not be started until authentication succeeds.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b></dt> 
<dd>When run with either the <b>-K</b> flag or a command, always renew tickets each time <b>k5start</b> wakes up. Without this option, <b>k5start</b> will only try to renew a ticket as often as necessary to prevent the ticket from expiring. With this option, <b>k5start</b> will renew tickets according to the interval specified with the <b>-K</b> flag. <p>This behavior probably should have been the default behavior of <b>-K</b>. The default was not changed to avoid changes for existing users, but for new applications, consider always using <b>-a</b> with <b>-K</b>.</p> <p>This option is important if another program is manipulating the ticket cache that <b>k5start</b> is using. For example, if another program is automatically renewing a ticket more frequently than <b>k5start</b>, then <b>k5start</b> will never see a ticket that is close to expiring and will therefore, by default, never try to renew the ticket. This means that <b>k5start</b> will also never renew AFS tokens, even if the <b>-t</b> option was given, since <b>k5start</b> only renews AFS tokens after it successfully renews a ticket. If this option is specified in such a situation, <b>k5start</b> will renew its ticket every time it checks the ticket, so AFS tokens will be renewed.</p> <p>This argument is only valid in combination with either <b>-K</b> or a command to run.</p> </dd> 
<dt><b>-b</b></dt> 
<dd>After starting, detach from the controlling terminal and run in the background. This option only makes sense in combination with <b>-K</b> or a command that <b>k5start</b> will be running and can only be used if a keytab is specified with <i>-f</i>. <b>k5start</b> will not background itself until after it has tried authenticating once, so that any initial errors will be reported, but it will then redirect output to <i>/dev/null</i> and no subsequent errors will be reported. <p>If this flag is given, <b>k5start</b> will also change directories to &quot;/&quot;. All paths (such as to a command to run or a PID file) should therefore be given as absolute, not relative, paths.</p> <p>If used in conjunction with a command to run, that command will also run in the background and will also have its input and output redirected to <i>/dev/null</i>. It will have to report any errors via some other mechanism for the errors to be seen.</p> <p>Note that on Mac OS X, the default ticket cache type is per-session and using the <b>-b</b> flag will disassociate <b>k5start</b> from the existing ticket cache. When using <b>-b</b> in conjunction with <b>-K</b> on Mac OS X, you probably also want to use the <b>-k</b> flag to specify a ticket cache file and force the use of a file cache.</p> <p>When using this option, consider also using <b>-L</b> to report <b>k5start</b> errors to syslog.</p> </dd> 
<dt><b>-c</b> <i>child pid file</i></dt> 
<dd>Save the process ID (PID) of the child process into <i>child pid file</i>. <i>child pid file</i> is created if it doesn't exist and overwritten if it does exist. This option is only allowed when a command was given on the command line and is most useful in conjunction with <b>-b</b> to allow management of the running child process. <p>Note that, when used with <b>-b</b>, the PID file is written out after <b>k5start</b> is backgrounded and changes its working directory to <i>/</i>, so relative paths for the PID file will be relative to <i>/</i> (probably not what you want).</p> </dd> 
<dt><b>-F</b></dt> 
<dd>Do not get forwardable tickets even if the local configuration says to get forwardable tickets by default. Without this flag, <b>k5start</b> does whatever the library default is.</dd> 
<dt><b>-f</b> <i>keytab</i></dt> 
<dd>Authenticate using the keytab <i>keytab</i> rather than asking for a password. A key for the client principal must be present in <i>keytab</i>.</dd> 
<dt><b>-g</b> <i>group</i></dt> 
<dd>After creating the ticket cache, change its group ownership to <i>group</i>, which may be either the name of a group or a numeric group ID. Ticket caches are created with 0600 permissions by default, so this will have no useful effect unless used with <b>-m</b>.</dd> 
<dt><b>-H</b> <i>minutes</i></dt> 
<dd>Check for a happy ticket, defined as one that has a remaining lifetime of at least <i>minutes</i> minutes. If such a ticket is found, do not attempt authentication. Instead, just run the command (if one was specified) or exit immediately with status 0 (if none was). Otherwise, try to obtain a new ticket and then run the command, if any. <p>If <b>-H</b> is used with <b>-t</b>, the external program will always be run even if a ticket with a sufficient remaining lifetime was found.</p> <p>If <b>-H</b> is used with <b>-K</b>, <b>k5start</b> will not exit immediately. Instead, the specified remaining lifetime will replace the default value of two minutes, meaning that <b>k5start</b> will ensure, each time it wakes up, that the ticket has a remaining lifetime of the <i>minutes</i> argument. This is an alternative to <b>-a</b> to ensure that tickets always have a certain minimal amount of lifetime remaining.</p> </dd> 
<dt><b>-h</b></dt> 
<dd>Display a usage message and exit.</dd> 
<dt><b>-I</b> <i>service instance</i></dt> 
<dd>The instance portion of the service principal. The default is the default realm of the machine. Note that unlike the client principal, a non-default service principal must be specified with <b>-I</b> and <b>-S</b>; one cannot provide the instance portion as part of the argument to <b>-S</b>.</dd> 
<dt><b>-i</b> <i>client instance</i></dt> 
<dd>Specifies the instance portion of the principal. This option doesn't make sense except in combination with <b>-u</b>. Note that the instance can be specified as part of <i>username</i> through the normal convention of appending a slash and then the instance, so one never has to use this option.</dd> 
<dt><b>-K</b> <i>minutes</i></dt> 
<dd>Run in daemon mode to keep a ticket alive indefinitely. The program reawakens after <i>minutes</i> minutes, checks if the ticket will expire before or less than two minutes after the next scheduled check, and gets a new ticket if needed. (In other words, it ensures that the ticket will always have a remaining lifetime of at least two minutes.) If the <b>-H</b> flag is also given, the lifetime specified by it replaces the two minute default. <p>If this option is not given but a command was given on the command line, the default interval is 60 minutes (1 hour).</p> <p>If an error occurs in refreshing the ticket cache, the wake-up interval will be shortened to one minute and the operation retried at that interval for as long as the error persists.</p> </dd> 
<dt><b>-k</b> <i>ticket cache</i></dt> 
<dd>Use <i>ticket cache</i> as the ticket cache rather than the contents of the environment variable KRB5CCNAME or the library default. <i>ticket cache</i> may be any ticket cache identifier recognized by the underlying Kerberos libraries. This generally supports a path to a file, with or without a leading &quot;FILE:&quot; string, but may also support other ticket cache types. <p>If any of <b>-o</b>, <b>-g</b>, or <b>-m</b> are given, <i>ticket cache</i> must be either a simple path to a file or start with &quot;FILE:&quot; or &quot;WRFILE:&quot;.</p> </dd> 
<dt><b>-L</b></dt> 
<dd>Report messages to syslog as well as to standard output or standard error. All messages will be logged with facility LOG_DAEMON. Regular messages that are displayed on standard output are logged with level LOG_NOTICE. Errors that don't cause <b>k5start</b> to terminate are logged with level LOG_WARNING. Fatal errors are logged with level LOG_ERR. <p>This is useful when debugging problems in combination with <b>-b</b>.</p> </dd> 
<dt><b>-l</b> <i>time string</i></dt> 
<dd>Set the ticket lifetime. <i>time string</i> should be in a format recognized by the Kerberos libraries for specifying times, such as &quot;10h&quot; (ten hours) or &quot;10m&quot; (ten minutes). Known units are &quot;s&quot;, &quot;m&quot;, &quot;h&quot;, and &quot;d&quot;. For more information, see <b><a href="/docs/linux/man/1-kinit/">kinit</a></b>(1).</dd> 
<dt><b>-m</b> <i>mode</i></dt> 
<dd>After creating the ticket cache, change its file permissions to <i>mode</i>, which must be a file mode in octal (640 or 444, for example). <p>Setting a <i>mode</i> that does not allow <b>k5start</b> to read or write to the ticket cache will cause <b>k5start</b> to fail and exit when using the <b>-K</b> option or running a command.</p> </dd> 
<dt><b>-n</b></dt> 
<dd>Ignored, present for option compatibility with the now-obsolete <b>k4start</b>.</dd> 
<dt><b>-o</b> <i>owner</i></dt> 
<dd>After creating the ticket cache, change its ownership to <i>owner</i>, which may be either the name of a user or a numeric user ID. If <i>owner</i> is the name of a user and <b>-g</b> was not also given, also change the group ownership of the ticket cache to the default group for that user.</dd> 
<dt><b>-P</b></dt> 
<dd>Do not get proxiable tickets even if the local configuration says to get proxiable tickets by default. Without this flag, <b>k5start</b> does whatever the library default is.</dd> 
<dt><b>-p</b> <i>pid file</i></dt> 
<dd>Save the process ID (PID) of the running <b>k5start</b> process into <i>pid</i> <i>file</i>. <i>pid file</i> is created if it doesn't exist and overwritten if it does exist. This option is most useful in conjunction with <b>-b</b> to allow management of the running <b>k5start</b> daemon. <p>Note that, when used with <b>-b</b> the PID file is written out after <b>k5start</b> is backgrounded and changes its working directory to <i>/</i>, so relative paths for the PID file will be relative to <i>/</i> (probably not what you want).</p> </dd> 
<dt><b>-q</b></dt> 
<dd>Quiet. Suppresses the printing of the initial banner message saying what Kerberos principal tickets are being obtained for, and also suppresses the password prompt when the <b>-s</b> option is given.</dd> 
<dt><b>-r</b> <i>service realm</i></dt> 
<dd>The realm for the service principal. This defaults to the default local realm.</dd> 
<dt><b>-S</b> <i>service name</i></dt> 
<dd>Specifies the principal for which <b>k5start</b> is getting a service ticket. The default value is &quot;krbtgt&quot;, to obtain a ticket-granting ticket. This option (along with <b>-I</b>) may be used if one only needs access to a single service. Note that unlike the client principal, a non-default service principal must be specified with both <b>-S</b> and <b>-I</b>; one cannot provide the instance portion as part of the argument to <b>-S</b>.</dd> 
<dt><b>-s</b></dt> 
<dd>Read the password from standard input. This bypasses the normal password prompt, which means echo isn't suppressed and input isn't forced to be from the controlling terminal. Most uses of this option are a security risk. You normally want to use a keytab and the <b>-f</b> option instead.</dd> 
<dt><b>-t</b></dt> 
<dd>Run an external program after getting a ticket. The intended use of this is to run <b>aklog</b> to get a token. If the environment variable AKLOG (or KINIT_PROG for backward compatibility) is set, it overrides the compiled-in default. <p>If a command was given on the command line, <b>k5start</b> will attempt to isolate the AFS credentials for that command from the invoking process. There are two possible ways in which this is done.</p> <p>First, if <b>k5start</b> has been built with AFS <b>setpag()</b> support and AFS is available, <b>k5start</b> will create a new PAG before running the external program.</p> <p>Otherwise, if either <b>k5start</b> was not built with AFS <b>setpag()</b> support or AFS is not available, but the Linux kafs module is available and <b>k5start</b> was built with libkeyutils support, it will create a new session keyring and link it to the current user keyring before running the external program.</p> <p>If neither of these conditions are true, <b>k5start</b> will run the external program without doing any credential isolation, which may also affect the credentials of the invoking process.</p> </dd> 
<dt><b>-U</b></dt> 
<dd>Rather than requiring the authentication principal be given on the command line, read it from the keytab specified with <b>-f</b>. The principal will be taken from the first entry in the keytab. <b>-f</b> must be specified if this option is used. <p>When <b>-U</b> is given, <b>k5start</b> will not expect a principal name to be given on the command line, and any arguments after the options will be taken as a command to run.</p> </dd> 
<dt><b>-u</b> <i>client principal</i></dt> 
<dd>This specifies the principal to obtain credentials as. The entire principal may be specified here, or alternatively just the first portion may be specified with this flag and the instance specified with <b>-i</b>. <p>Note that there's normally no reason to use this flag rather than simply giving the principal on the command line as the first regular argument.</p> </dd> 
<dt><b>-v</b></dt> 
<dd>Be verbose. This will print out a bit of additional information about what is being attempted and what the results are.</dd> 
<dt><b>-x</b></dt> 
<dd>Exit immediately on any error. Normally, when running a command or when run with the <b>-K</b> option, <b>k5start</b> keeps running even if it fails to refresh the ticket cache and will try again at the next check interval. With this option, <b>k5start</b> will instead exit.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>The program exits with status 0 if it successfully gets a ticket or has a happy ticket (see <b>-H</b>). If <b>k5start</b> runs aklog or some other program <b>k5start</b> returns the exit status of that program if it exits normally. If the program exits abnormally due to a signal, <b>k5start</b> will exit with a status of 128 plus the signal number. (This matches the behavior of <b>bash</b>.)</p> <h2>EXAMPLE</h2>
<p>Use the <i>/etc/krb5.keytab</i> keytab to obtain a ticket granting ticket for the principal host/example.com, putting the ticket cache in <i>/tmp/service.tkt</i>. The lifetime is 10 hours and the program wakes up every 10 minutes to check if the ticket is about to expire.</p>

<pre>    k5start -k /tmp/service.tkt -f /etc/krb5.keytab -K 10 -l 10h \
        host/example.com
</pre>
<p>Do the same, but using the default ticket cache and run the command <i>/usr/local/bin/auth-backup</i>. <b>k5start</b> will continue running until the command finishes. If the initial authentication fails, keep trying, and don't start the command until it succeeds. This could be used during system startup for a command that must have valid tickets before starting, and tolerates having <b>k5start</b> start before the network is completely set up.</p>

<pre>    k5start -f /etc/krb5.keytab -K 10 -l 10h host/example.com \
        /usr/local/bin/auth-backup
</pre>
<p>Shows the permissions of the temporary cache file created by <b>k5start</b>:</p>

<pre>    k5start -f /etc/krb5.keytab host/example.com \
        -- sh -c 'ls -l $KRB5CCNAME'
</pre>
<p>Notice the &quot;--&quot; before the command to keep <b>k5start</b> from parsing the &quot;-c&quot; as its own option.</p>
<p>Do the same thing, but determine the principal from the keytab:</p>

<pre>    k5start -f /etc/krb5.keytab -U -- sh -c 'ls -l $KRB5CCNAME'
</pre>
<p>Note that no principal is given before the command.</p>
<p>Starts <b>k5start</b> as a daemon using the Debian <b>start-stop-daemon</b> management program. This is the sort of line that one could put into a Debian init script:</p>

<pre>    start-stop-daemon --start --pidfile /var/run/k5start.pid \
        --exec /usr/local/bin/k5start -- -b -p /var/run/k5start.pid \
        -f /etc/krb5.keytab host/example.com
</pre>
<p>This uses <i>/var/run/k5start.pid</i> as the PID file and obtains host/example.com tickets from the system keytab file. <b>k5start</b> would then be stopped with:</p>

<pre>    start-stop-daemon --stop --pidfile /var/run/k5start.pid
    rm -f /var/run/k5start.pid
</pre>
<p>This code could be added to an init script for Apache, for example, to start a <b>k5start</b> process alongside Apache to manage its Kerberos credentials.</p> <h2>ENVIRONMENT</h2>
<p>If the environment variable AKLOG is set, its value will be used as the program to run with <b>-t</b> rather than the default complied into <b>k5start</b>. If AKLOG is not set and KINIT_PROG is set, its value will be used instead. KINIT_PROG is honored for backward compatibility but its use is not recommended due to its confusing name.</p>
<p>If no ticket file (with <b>-k</b>) or command is specified on the command line, <b>k5start</b> will use the environment variable KRB5CCNAME to determine the location of the the ticket granting ticket. If either a command is specified or the <b>-k</b> option is used, KRB5CCNAME will be set to point to the ticket file before running the <b>aklog</b> program or any command given on the command line.</p> <h2>FILES</h2>
<p>The default ticket cache is determined by the underlying Kerberos libraries. The default path for aklog is determined at build time, and will normally be whichever of <b>aklog</b> or <b>afslog</b> is found in the user's path.</p>
<p>If a command is specified and <b>-k</b> was not given, <b>k5start</b> will create a temporary ticket cache file of the form &quot;/tmp/krb5cc_%d_%s&quot; where %d is the UID <b>k5start</b> is running as and %s is a random string.</p> <h2>AUTHORS</h2>
<p><b>k5start</b> was based on the k4start code written by Robert Morgan. It was ported to Kerberos v5 by Booker C. Bense. Additional cleanup and current maintenance are done by Russ Allbery &lt;eagle@eyrie.org&gt;.</p>
<p>Implementations of <b>-b</b> and <b>-p</b> and the example for a Debian init script are based on code contributed by Navid Golpayegani.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2015, 2021 Russ Allbery &lt;eagle@eyrie.org&gt;</p>
<p>Copyright 2002, 2004-2012, 2014 The Board of Trustees of the Leland Stanford Junior University</p>
<p>Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved. This file is offered as-is, without any warranty.</p>
<p>SPDX-License-Identifier: FSFAP</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-kinit/">kinit</a></b>(1), <b><a href="/docs/linux/man/1-krenew/">krenew</a></b>(1)</p>
<p>This program is part of kstart. The current version is available from its web site at &lt;https://www.eyrie.org/~eagle/software/kstart/&gt;.</p>
