---
title: "remctld(8)"
name: "remctld"
section: "8"
letter: "r"
url: "/docs/linux/man/8-remctld/"
description: "remctld – Server for remctl, a remote command execution utility"
---

<p>remctld – Server for remctl, a remote command execution utility</p> <h2>SYNOPSIS</h2>
<pre><code>remctld [-dFhmSvZ] [-b bind-address [-b bind-address ...]]
[-f config] [-k keytab] [-P file] [-p port]
[-s service]</code></pre><h2>DESCRIPTION</h2>
<p><b>remctld</b> is the server for remctl. It accepts a connection from remctl, receives the command to execute and the arguments, verifies authorization of the user and executes the command, returning the result back to the client. All connections are authenticated using Kerberos GSS-API Kerberos, and all transmissions are also encrypted using the GSS-API privacy layer.</p>
<p><b>remctld</b> is normally started using <b>tcpserver</b> or from <b>inetd</b>, but it may be run in stand-alone mode as a daemon using <b>-m</b>. Either <b>-s</b> must be given to use an alternate identity (which will require the same flag be used for <b>remctl</b> client invocations), or it must be run as root to read the host keytab file. <b>remctld</b> logs its activity using syslog (the daemon facility).</p>
<p>The location of the configuration file may be specified with the <b>-f</b> option. The default location is <i>/etc/remctl/remctl.conf</i>. For information on the format of the configuration file, see &quot;CONFIGURATION FILE&quot; below.</p>
<p>When the command is run, several environment variables will be set providing information about the remote connection. See ENVIRONMENT below for more information.</p>
<p>Command-line and configuration options and ACL methods are annotated below with the version at which they were added. For version information for more general features, see COMPATIBILITY below.</p> <h2>OPTIONS</h2>
<p>The start of each option description is annotated with the version of <b>remctld</b> in which that option was added with its current meaning.</p>
<dl> 
<dt><b>-b</b> <i>bind-address</i></dt> 
<dd>[2.17] When running as a standalone server, bind to the specified local address rather than listening on all interfaces. This option may be given multiple times to bind to multiple addresses. <i>bind-address</i> must be an IP address (either IPv4 or IPv6), not a hostname. Only makes sense in combination with <b>-m</b>. <p>This option is ignored if <b>remctld</b> is passed already open sockets via the systemd socket activation protocol. In that case, the bind addresses of the sockets should be controlled via the systemd configuration.</p> </dd> 
<dt><b>-d</b></dt> 
<dd>[1.10] Enable verbose debug logging to syslog (or to standard output if <b>-S</b> is also given).</dd> 
<dt><b>-F</b></dt> 
<dd>[2.8] Normally when running in stand-alone mode (<b>-m</b>), <b>remctld</b> backgrounds itself to run as a daemon, changes directory to <i>/</i>, and drops any controlling terminal. This flag suppresses this behavior, usually for debugging or so that <b>remctld</b> can be monitored by other processes.</dd> 
<dt><b>-f</b> <i>config</i></dt> 
<dd>[1.0] The configuration file for <b>remctld</b>, overriding the default path.</dd> 
<dt><b>-h</b></dt> 
<dd>[1.10] Show a brief usage message and then exit. This usage method will include a list of supported ACL types and can be used to determine if optional ACL methods were compiled into a given <b>remctld</b> build.</dd> 
<dt><b>-k</b> <i>keytab</i></dt> 
<dd>[2.8] Use <i>keytab</i> as the keytab for server credentials rather than the system default or the value of the KRB5_KTNAME environment variable. Using <b>-k</b> just sets the KRB5_KTNAME environment variable internally in the process.</dd> 
<dt><b>-m</b></dt> 
<dd>[2.8] Enable stand-alone mode. <b>remctld</b> will listen to its configured port and fork a new child for each incoming connection. By default, when this option is used, <b>remctld</b> also changes directory to <i>/</i>, backgrounds itself, and closes standard input, output, and error. To not background, pass <b>-F</b> as well. To not close standard output and error and continue using them for logging, pass <b>-S</b> as well. <p>To determine the port, <b>remctld</b> attempts to look up the &quot;remctl&quot; service in the local <i>/etc/services</i> file and uses the port defined there. If the &quot;remctl&quot; service could not be found, it uses 4373, the registered remctl port.</p> <p>When running in stand-alone mode, send the SIGHUP signal to <b>remctld</b> to ask it to re-read its configuration file and SIGTERM to ask it to exit.</p> </dd> 
<dt><b>-P</b> <i>file</i></dt> 
<dd>[2.0] When running in stand-alone mode (<b>-m</b>), write the PID of <b>remctld</b> to <i>file</i>. This option is ignored unless <b>-m</b> is also given.</dd> 
<dt><b>-p</b> <i>port</i></dt> 
<dd>[1.0] When running in stand-alone mode, listen on port <i>port</i> rather than the default. This option does nothing unless used with <b>-m</b>. <p>This option is ignored if <b>remctld</b> is passed already open sockets via the systemd socket activation protocol. In that case, the listening port should be controlled via the systemd configuration.</p> </dd> 
<dt><b>-S</b></dt> 
<dd>[2.3] Rather than logging to syslog, log debug and routine connection messages to standard output and error messages to standard error. This option is mostly useful for testing and debugging.</dd> 
<dt><b>-s</b> <i>service</i></dt> 
<dd>[1.0] Specifies which principal is used as the server identity for client authentication. The client must also use the same identity as the server identity for authentication to succeed. By default, <b>remctld</b> accepts any principal with a key in the default keytab file (which can be changed with the <b>-k</b> option). This is normally the most desirable behavior.</dd> 
<dt><b>-v</b></dt> 
<dd>[1.10] Print the version of <b>remctld</b> and exit.</dd> 
<dt><b>-Z</b></dt> 
<dd>[3.7] When <b>remctld</b> is running in stand-alone mode, after it has set up its network socket and is ready to answer requests, raise SIGSTOP. This signals to upstart, when using &quot;expect stop&quot;, that the daemon is ready to accept connections, and upstart will raise SIGCONT to allow <b>remctld</b> to continue. This option is probably only useful when using upstart as the init system. Only makes sense in combination with <b>-m</b>.</dd>
</dl> <h2>CONFIGURATION FILE</h2>
<p>The configuration file defines the allowed commands and specifies access control information. The configuration file format is lines of space- or tab-separated strings, where each line is:</p>

<pre>    command subcommand executable [option=value ...] acl [acl ...]
</pre>
<p>Each command consists of a command, a subcommand, and zero or more arguments. Each configuration line defines an acceptable command and subcommand (or, if &quot;ALL&quot; is used as mentioned below under <i>command</i> and <i>subcommand</i>, a set of commands). The first configuration line matching the received command is used, so list more specific entries before more general entries.</p>
<p>Blank lines and lines beginning with &quot;#&quot; are ignored. Lines can be continued on the next line by ending them with a backslash (&quot;\&quot;). Be aware that comments can be continued with a backslash as well.</p>
<p>As a special case, a line like:</p>

<pre>    include file
</pre>
<p>will include <i>file</i> as if its contents were pasted verbatim into the configuration file at that point. <i>file</i> may be a directory, in which case all files whose names do not contain a period found in that directory will be included (in no particular order). <i>file</i> should be a fully qualified path.</p>
<p>The configuration file is loaded when <b>remctld</b> starts and is normally not re-read. To trigger a re-read of the configuration file when <b>remctld</b> is running in stand-alone mode, send the SIGHUP signal to the <b>remctld</b> process.</p>
<p>The meaning of the fields on each configuration line are:</p>
<dl> 
<dt><i>command</i></dt> 
<dd>The command being issued or the special keyword &quot;ALL&quot;. Normally, related commands (such as all commands for managing a particular service) are grouped together as subcommands under one command. <p>If the keyword &quot;ALL&quot; is used instead of a specific subcommand, this line matches all commands with the given subcommand (so &quot;ALL ALL&quot; matches any command) and can be used to dispatch all commands to the same executable with the same ACLs. Since the first matching entry is used, list entries for specific commands first (if any) and then the &quot;ALL&quot; catch-all.</p> <p>Note that while the subcommand is passed to the executable as a command-line option, the command is not. The command is available to the executable in the environment variable REMCTL_COMMAND (see ENVIRONMENT below).</p> <p>The command &quot;help&quot; is handled specially if no such command is defined in the configuration file. See below under the &quot;help&quot; and &quot;summary&quot; options.</p> </dd> 
<dt><i>subcommand</i></dt> 
<dd>The subcommand within the command being requested, such as &quot;release&quot; for the release function of the AFS volume backend, or one of the special keywords &quot;ALL&quot; or &quot;EMPTY&quot;. <p>If the keyword &quot;ALL&quot; is used instead of a specific subcommand, this line matches all subcommands with the given command and can be used to dispatch all subcommands under that command to the same executable with the same ACLs. Since the first matching entry is used, list entries for specific services first (if any) and then the &quot;ALL&quot; catch-all.</p> <p>If the keyword &quot;EMPTY&quot; is used instead of a specific subcommand, this line matches only commands where no subcommand was given.</p> <p>The subcommand is always passed as the first argument to the executable program that is listed for that service unless no subcommand was given.</p> </dd> 
<dt><i>executable</i></dt> 
<dd>The full path to the command executable to run for this command and subcommand combination. (See examples below.)</dd> 
<dt><i>option</i>=<i>value</i></dt> 
<dd>An option setting that applies to this command. Supported option settings, annotated with the version at which that option was added in its current form, are:</dd>
</dl> <dl> 
<dt>help=<i>arg</i></dt> 
<dd>[3.2] Specifies the argument for this command that will print help for a particular subcommand to standard output. <p>If remctld receives the command &quot;help&quot; with one or two arguments, and no &quot;help&quot; command is defined in the configuration file, the server will take the command arguments as a command and subcommand. It will then look through the configuration for a configuration line matching that command and subcommand with a &quot;help&quot; option set. If one is found and the user is authorized to run that command, the server will run the specified <i>executable</i> with the argument <i>arg</i> and second and optional third arguments taken from the arguments to the &quot;help&quot; command, sending the output back to the user.</p> <p>This permits a standard interface to get additional help for a particular remctl command. Also see the &quot;summary&quot; option.</p> </dd> 
<dt>logmask=<i>n</i>[,...]</dt> 
<dd>[1.4] Limit logging of command arguments. Any argument listed in the logmask list will have its value logged as &quot;**MASKED**&quot;. This is to avoid logging the arguments of commands that take private information such as passwords. The logmask list should contain argument numbers separated by commas, with the <i>subcommand</i> considered argument 1. The <i>command</i> argument cannot be masked. <p>For example, if the command is &quot;admin passwd <i>username</i> <i>password</i>&quot;, then you'd want to set logmask to 3, so the password argument gets logged as &quot;**MASKED**&quot;. If the command is &quot;user passwd <i>username</i> <i>old-password</i> <i>new-password</i>&quot;, you'd want to set logmask to &quot;3,4&quot;.</p> </dd> 
<dt>stdin=(<i>n</i> | &quot;last&quot;)</dt> 
<dd>[2.14] Specifies that the <i>n</i>th or last argument to the command be passed on standard input instead of on the command line. The value of this option must either be the number of argument to pass on standard input (with the <i>subcommand</i> considered argument 1) or the special value &quot;last&quot;, which indicates that the final argument (no matter how many there are) be passed on standard input. <p>The <i>command</i> cannot be passed on standard input, so <i>n</i> must be at least 1. If this option is set to &quot;last&quot; and no arguments are given except the <i>command</i> and possibly the <i>subcommand</i>, nothing will be passed on standard input.</p> <p>This option is used primarily for passing large amounts of data that may not fit on the command line or data that contains NUL characters. It can also be used for arguments like passwords that shouldn't be exposed on the command line. Only at most one argument may be passed on standard input to the command. Be aware that even if the <i>subcommand</i> is the designated argument to pass on standard input (&quot;stdin=1&quot;), the <i>subcommand</i> may not contain NUL characters.</p> </dd> 
<dt>sudo=(<i>username</i> | #<i>uid</i>)</dt> 
<dd>[3.12] Run this command as the specified user using <b>sudo</b>. This is exactly equivalent to prepending &quot;sudo -u <i>username</i> --&quot; to the command before running it. The path to <b>sudo</b> is determined when <b>remctld</b> is built. <p>The <i>user</i> option is simpler and easier if <b>remctld</b> is running as root. However, it may be desirable in some configurations to run <b>remctld</b> as a non-root user, and <b>remctl-shell</b> (which shares the same configuration files) usually runs as a non-root user. In those cases, this option can be used to use <b>sudo</b> to switch users before running the command.</p> <p>Since the argument is passed verbatim to <b>sudo</b>'s <b>-u</b> option, you can specify a numeric UID by prepending it with &quot;#&quot;.</p> </dd> 
<dt>summary=<i>arg</i></dt> 
<dd>[3.13] Specifies the argument for this command that will print a usage summary to standard output. <p>If remctld receives the command &quot;help&quot; with no arguments, and no &quot;help&quot; command is defined in the configuration file, the server will look through the configuration for any command with a &quot;summary&quot; option set. If this option is set, and the user is authorized to run the command, the server will run the specified <i>executable</i> with the argument <i>arg</i>, sending the output back to the user. It will do this for every command in the configuration that meets the above criteria.</p> <p>This allows display of a summary of available commands to the user based on which commands that user is authorized to run. It's a lightweight form of service discovery. Also see the &quot;help&quot; option.</p> </dd> 
<dt>user=(<i>username</i> | <i>uid</i>)</dt> 
<dd>[3.1] Run this command as the specified user, which can be given as either a username or as a UID. Even if given as a UID, the user must be found in the user database (searched via <b><a href="/docs/linux/man/3-getpwuid/">getpwuid</a></b>(3)). <b>remctld</b> will run the command as the specified user, including that user's primary and supplemental groups.</dd>
</dl> 
<dl> 
<dt><i>acl</i></dt> 
<dd>One or more entries of the form [<i>method</i>:]<i>data</i>, where <i>method</i> specifies an access control method to be used, and <i>data</i> contains parameters whose meaning depends on the method. If the method is omitted, the data is processed as described for the &quot;file&quot; method. <p>If <i>method</i> is omitted, <i>acl</i> must either begin with &quot;/&quot; or must not contain &quot;=&quot;. Otherwise, it will be parsed as an option instead. If there is any ambiguity, prepend the <i>method</i>.</p> <p>As a special exception for backward compatibility, the ACL &quot;ANYUSER&quot; (case-sensitive) is treated as equivalent to &quot;anyuser:auth&quot;.</p> <p>Each entry is checked in order, and access is granted as soon as an entry matches. If no entry matches, access is denied. The following methods may supported; however, be aware that the availability of several ACL types depends on whether <b>remctld</b> was built with that support. Each ACL type is annotated with the version in which it was added.</p> </dd>
</dl> <dl> 
<dt>anyuser</dt> 
<dd>[3.10] Permit access to any user. This comes in two forms:</dd>
</dl> <dl> 
<dt>anyuser:auth</dt> 
<dd>Permit any authenticated user. This means not only the local Kerberos realm but also any realm with which there is a cross-realm trust relationship.</dd> 
<dt>anyuser:anonymous</dt> 
<dd>Permit entirely anonymous users. This means no authentication whatsoever is required to run the command. Any client with network access to the server can run the command (using anonymous PKINIT), assuming that anonymous service tickets are enabled for the local Kerberos realm.</dd>
</dl> <p>For backwards compatibility, the ACL &quot;ANYUSER&quot; is treated as identical to &quot;anyuser:auth&quot;. This was the only supported any-user ACL syntax prior to remctl 3.10.</p> <dl> 
<dt>file</dt> 
<dd>[2.13] The data is the full path of an ACL file or to a directory containing ACL files. Directories are handled as described for the include directive in configuration files. An ACL file contains one entry per line, in the [<i>method</i>:]<i>data</i> form described above. Entries are handled exactly as if they had appeared in the configuration file except that the default method is &quot;princ&quot; instead of &quot;file&quot;. Blank lines and lines beginning with &quot;#&quot; are ignored in the ACL files. <p>For backward compatibility, a line like:</p>  <pre>    include [&lt;method&gt;:]&lt;data&gt;
    </pre> <p>in an ACL file behaves exactly as if the &quot;include&quot; directive had been omitted, except that the default method is &quot;file&quot;. Thus, writing:</p>  <pre>    include &lt;path&gt;
    </pre> <p>in an ACL file is the same as writing:</p>  <pre>    file:&lt;path&gt;
    </pre> <p>and is handled identically to the include directive in configuration files.</p> </dd> 
<dt>princ</dt> 
<dd>[2.13] The data is the name of a Kerberos v5 principal which is to be granted access, such as &quot;username@EXAMPLE.ORG&quot;.</dd> 
<dt>deny</dt> 
<dd>[2.13] This method is used to selectively deny access. The data is parsed as a [<i>method</i>:]<i>data</i> and evaluated as described above, with the default scheme being &quot;princ&quot;. If it matches, access is denied immediately without examining any further entries. Otherwise, processing continues. <p>Remember that access is granted as soon as an entry matches. For &quot;deny&quot; rules to be effective, they therefore must come before any ACLs they are intended to override. Be careful when using &quot;deny&quot; when including a directory of ACL files, since the files in that directory are read in an undefined order (not in alphabetical order by filename). It's best to explicitly include the file containing &quot;deny&quot; ACL rules first.</p> <p>Note that &quot;deny&quot; only denies access; it never grants it. Thus, deny alone does not grant access to anyone, and using deny on itself as in &quot;deny:deny:foo&quot; neither denies nor grants access to anyone.</p> </dd> 
<dt>gput</dt> 
<dd>[2.13] This method is used to grant access based on the CMU GPUT (Global Privileged User Table -- see <b>gput</b>(5)). The data is either a GPUT role name or a string of the form <i>group</i>[<i>xform</i>], where <i>group</i> is a GPUT role name and <i>xform</i> is a GPUT transform string. Access is granted if the user is a member of the specified GPUT group, after applying either the optional <i>xform</i> or the default transform. <p>This method is supported only if <b>remctld</b> was compiled with GPUT support by using the &quot;--with-gput&quot; configure option.</p> </dd> 
<dt>localgroup</dt> 
<dd>[3.9] This method is used to grant or deny access based on membership in local UNIX groups. The data is taken to be a name of a local system group. The user principal is converted to a local user name with <b><a href="/docs/linux/man/3-krb5_aname_to_localname/">krb5_aname_to_localname</a></b>(3) and then compared to the members of the given group. <p>For example, to allow access to the members of group &quot;goodguys&quot;, use an ACL of &quot;localgroup:goodguys&quot; syntax. To deny access to the members of group &quot;badguys&quot;, use &quot;deny:localgroup:badguys&quot;.</p> <p><b>krb5_aname_to_localname()</b> follows local configuration rules to determine how to convert Kerberos principal to local users. If the realm of the principal is not in a local realm and is not otherwise covered by one of those rules, the principal will be unchanged, which will almost certainly mean that it will not be a member of any local group and access will be denied.</p> <p>This method is supported only if <b>remctld</b> was built with Kerberos support and the <b><a href="/docs/linux/man/3-getgrnam_r/">getgrnam_r</a></b>(3) library function was supported by the C library when it was built.</p> </dd> 
<dt>pcre</dt> 
<dd>[2.16] This method is used to grant or deny access based on Perl-compatible regular expressions. The data is taken to be a Perl-compatible regular expression and matched against the user identity. To deny access, use the &quot;deny:pcre:<i>regex</i>&quot; syntax. <p>The regular expression is not automatically anchored, so be careful to anchor it at the start and end (with &quot;\A&quot; and &quot;\z&quot;) to ensure that the entire principal name is matched, unless you intend to allow partial matches.</p> <p>This method is supported only if <b>remctld</b> was compiled with PCRE support (either PCRE2 or PCRE1).</p> </dd> 
<dt>regex</dt> 
<dd>[2.16] This method is used to grant or deny access based on POSIX extended regular expressions. The data is taken to be a POSIX extended regular expression (like those used by <b>egrep</b>) and matched against the user identity. To deny access, use the &quot;deny:regex:<i>regex</i>&quot; syntax. <p>The regular expression is not automatically anchored, so be careful to anchor it at the start and end (with &quot;^&quot; and &quot;$&quot;) to ensure that the entire principal name is matched, unless you intend to allow partial matches.</p> <p>This method is supported only if a library for POSIX-compatible regular expressions was found when <b>remctld</b> was built.</p> </dd>
</dl> <p>To see the list of ACL types supported by a particular build of <b>remctld</b>, run &quot;remctld -h&quot;.</p>
<p>The keyword ANYUSER may be used instead of the ACLs to allow access to all users. The user still needs to authenticate to <b>remctld</b>; this only affects authorization. This can be used for backend programs that want to check ACLs themselves and will retrieve the authenticated principal from the REMOTE_USER environment variable. Note that ANYUSER accepts <b>any</b> authenticated user, including cross-realm users from foreign Kerberos realms.</p> <h2>ENVIRONMENT</h2>
<p><b>remctld</b> itself uses the following environment variables when run in stand-alone mode (<b>-m</b>):</p>
<dl> 
<dt>LISTEN_FDS</dt> 
 
<dt>LISTEN_PID</dt> 
<dd>If these environment variables are set, <b>remctld</b> will expect to be provided its listening sockets via the systemd socket activation protocol and will not attempt to bind its own sockets. For more details on the protocol, see <b><a href="/docs/linux/man/7-daemon/">daemon</a></b>(7) and <b><a href="/docs/linux/man/3-sd_listen_fds/">sd_listen_fds</a></b>(3).</dd> 
<dt>NOTIFY_SOCKET</dt> 
<dd>If this environment variable is set, <b>remctld</b> will notify the socket named in this variable when it is ready to accept incoming packets using the systemd status notification protocol. For more details, see <b><a href="/docs/linux/man/7-daemon/">daemon</a></b>(7) and <b><a href="/docs/linux/man/3-sd_notify/">sd_notify</a></b>(3). <p>Note that using socket activation is recommended when running under systemd in stand-alone mode, and status notification is not necessary or useful when using socket activation.</p> </dd>
</dl>
<p>When running in stand-alone mode, these environment variables will be cleared by <b>remctld</b> before running any commands.</p>
<p>The following environment variables will be set for any commands run via <b>remctld</b> (annotated with the version at which they were added):</p>
<dl> 
<dt>REMCTL_COMMAND</dt> 
<dd>[2.16] The command string that caused this command to be run. This variable will contain only the command, not the subcommand or any additional arguments (which are passed as command arguments).</dd> 
<dt>REMOTE_ADDR</dt> 
<dd>[2.1] The IP address of the remote host. This may be IPv4 or IPv6.</dd> 
<dt>REMOTE_EXPIRES</dt> 
<dd>[3.10] The time (in seconds since UNIX epoch) when the authenticated remote session will expire. This will normally be the expiration time of the Kerberos ticket used to authenticate to the server.</dd> 
<dt>REMOTE_HOST</dt> 
<dd>[2.1] The hostname of the remote host, if it was available. If reverse name resolution failed, this environment variable will not be set. <p>This is determined via a simple reverse DNS lookup and should be considered under the control of the client. remctl commands should treat it with skepticism and not use it for anything other than logging purposes.</p> </dd> 
<dt>REMOTE_USER</dt> 
 
<dt>REMUSER</dt> 
<dd>[1.0 for REMUSER, 2.1 for REMOTE_USER] Set to the Kerberos principal of the authenticated client.</dd>
</dl>
<p>If the <b>-k</b> flag is used, <b>remctld</b> will also set KRB5_KTNAME to the provided keytab path. This is primarily for communication with the GSS-API library, but this setting will also be inherited by any commands run by <b>remctld</b>.</p> <h2>EXAMPLES</h2>
<p><b>remctld</b> is normally started in one of two ways: either as a stand-alone daemon, or via some network management service (for example, systemd or inetd) that handles listening for incoming connections and forking <b>remctld</b> as needed.</p>
<p>To start <b>remctld</b> in stand-alone mode instead, run:</p>

<pre>    remctld -m
</pre>
<p>To start <b>remctld</b> in stand-alone mode in the foreground, use:</p>

<pre>    remctld -F -m
</pre>
<p>This is a typical invocation with systemd using socket activation. For upstart (with &quot;expect stop&quot;), use:</p>

<pre>    remctld -F -m -Z
</pre>
<p>To start <b>remctld</b> via inetd, add this line to <i>/etc/inetd.conf</i>:</p>

<pre>    4373 stream tcp nowait root /usr/sbin/tcpd /usr/sbin/remctld
</pre>
<p>or:</p>

<pre>    remctl stream tcp nowait root /usr/sbin/tcpd /usr/sbin/remctld
</pre>
<p>if the &quot;remctl&quot; service is listed in your <i>/etc/services</i> file.</p>
<p>Example configuration file:</p>

<pre> # Comments can be used like this.
 accounts create /usr/local/bin/doaccount  /etc/acl/group1 \
     /etc/acl/group2
 accounts delete /usr/local/bin/doaccount  /etc/acl/group3
 accounts view   /usr/local/bin/doaccount  ANYUSER
 accounts passwd /usr/local/bin/dopasswd   logmask=3 /etc/acl/group1
 printing ALL    /usr/local/bin/printthing /etc/acl/group2
</pre>
<p>The commands &quot;accounts create&quot;, &quot;accounts delete&quot;, and so forth will all be passed to /usr/local/bin/doaccount with the first argument being the specific subcommand, with the exception of &quot;accounts passwd&quot;. That command will be passed to /usr/local/bin/dopasswd instead, but it will still get &quot;passwd&quot; as its first argument. The third argument to &quot;accounts passwd&quot; (presumably the password) will not be logged to syslog. All commands starting with &quot;printing&quot; will be passed to /usr/local/bin/printthing.</p>
<p>Example ACL file:</p>

<pre>    # This is a comment.
    deny:baduser@EXAMPLE.ORG
    file:/etc/remctl/acl/admins
    principal:service/admin@EXAMPLE.ORG
    service/other@EXAMPLE.ORG
</pre>
<p>This ACL file will reject &quot;baduser@EXAMPLE.ORG&quot; even if that user would have been allowed by one of the other ACL rules. It will then grant access according to the ACL entries in <i>/etc/remctl/acl/admins</i> and the specific principals &quot;service/admin@EXAMPLE.ORG&quot; and &quot;service/other@EXAMPLE.ORG&quot;. The last line takes advantage of the default ACL method of &quot;principal&quot; when processing an ACL file.</p> <h2>COMPATIBILITY</h2>
<p>The version at which various command-line and configuration options and ACL methods were added to <b>remctld</b> are noted in their descriptions. Below is the version information for more general features, in reverse order of when the feature was added.</p>
<p>Support for the systemd readiness protocol and socket activation, including honoring the environment variables LISTEN_FDS, LISTEN_PID, and NOTIFY_SOCKET, was added in version 3.7.</p>
<p>Special handling of the &quot;help&quot; and &quot;summary&quot; commands was added in version 3.2.</p>
<p>Support for the &quot;ALL&quot; keyword in the command field of the configuration file was added in version 2.15. (It has always been supported in the subcommand field.)</p>
<p>Support for the &quot;EMPTY&quot; keyword in the subcommand field of the configuration file was added in version 2.15.</p>
<p>Support for ACL schemes and the <i>method</i>:<i>data</i> syntax was added in remctl 2.13. Prior versions of <b>remctld</b> expected only files in the main <b>remctld</b> configuration file, and only principals or lines starting with &quot;include&quot; in those files, without any <i>method</i>: prefixes.</p>
<p>The default listening port with the <b>-m</b> option was changed to the IANA-registered port of 4373 in version 2.11.</p>
<p>Support for IPv6 addresses in the REMOTE_ADDR environment variable was added in version 2.4.</p>
<p><b>remctld</b> used to set the environment variable SCPRINCIPAL when running commands, for (partial) backward compatibility with <b>sysctld</b>, but stopped doing so in version 2.1.</p>
<p>&quot;include&quot; directives in ACL files were added in version 1.11. &quot;include&quot; directives in configuration files were added in version 1.8.</p> <h2>CAVEATS</h2>
<p>When using Heimdal with triple-DES keys and talking to old clients that only speak version one of the remctl protocol, <b>remctld</b> may have problems with MIC verification. This doesn't affect new clients and servers since the version two protocol doesn't use MICs. If you are using Heimdal and run into MIC verification problems, see the COMPATIBILITY section of <b><a href="/docs/linux/man/3-gssapi/">gssapi</a></b>(3).</p>
<p><b>remctld</b> does not itself impose any limits on the number of child processes or other system resources. You may want to set resource limits in systemd, your inetd server, or the equivalent, or with <b>ulimit</b> when running it as a standalone daemon or under <b>tcpserver</b>.</p>
<p>Command arguments may not contain NUL characters and must be shorter than the operating system limit on the length of a command line since they're passed to the command as command-line arguments. The exception is an argument passed via standard input using the &quot;stdin=&quot; option in the configuration file. At most one argument may be passed that way.</p> <h2>NOTES</h2>
<p>The remctl port number, 4373, was derived by tracing the diagonals of a QWERTY keyboard up from the letters &quot;remc&quot; to the number row.</p> <h2>AUTHOR</h2>
<p><b>remctld</b> was originally written by Anton Ushakov. Updates and current maintenance are done by Russ Allbery &lt;eagle@eyrie.org&gt;.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2015-2016, 2018, 2022 Russ Allbery &lt;eagle@eyrie.org&gt;</p>
<p>Copyright 2002-2012, 2014 The Board of Trustees of the Leland Stanford Junior University</p>
<p>Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved. This file is offered as-is, without any warranty.</p>
<p>SPDX-License-Identifier: FSFAP</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-remctl/">remctl</a></b>(1), <b><a href="/docs/linux/man/3-syslog/">syslog</a></b>(3), <b>tcpserver</b>(1)</p>
<p>The current version of this program is available from its web page at &lt;https://www.eyrie.org/~eagle/software/remctl/&gt;.</p>
