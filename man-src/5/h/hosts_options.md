---
title: "hosts_options(5)"
name: "hosts_options"
section: "5"
letter: "h"
url: "/docs/linux/man/5-hosts_options/"
description: "hosts_options – host access control language extensions"
---

<p>hosts_options – host access control language extensions</p> <h2>DESCRIPTION</h2>
<p>This document describes extensions to the language described in the <b><a href="/docs/linux/man/5-hosts_access/">hosts_access</a></b>(5) document.</p>
<p>The extensible language uses the following format:</p>
<p>daemon_list : client_list : option : option ...</p>
<p>The first two fields are described in the <b><a href="/docs/linux/man/5-hosts_access/">hosts_access</a></b>(5) manual page. The remainder of the rules is a list of zero or more options. Any &quot;:&quot; characters within options should be protected with a backslash.</p>
<p>An option is of the form &quot;keyword&quot; or &quot;keyword value&quot;. Options are processed in the specified order. Some options are subjected to %&lt;letter&gt; substitutions. For the sake of backwards compatibility with earlier versions, an &quot;=&quot; is permitted between keyword and value.</p> <h2>LOGGING</h2>
<dl> 
<dt>severity mail.info</dt> 
 
<dt>severity notice</dt> 
<dd>Change the severity level at which the event will be logged. Facility names (such as mail) are optional, and are not supported on systems with older syslog implementations. The severity option can be used to emphasize or to ignore specific events.</dd>
</dl> <h2>ACCESS CONTROL</h2>
<dl> 
<dt>allow</dt> 
 
<dt>deny</dt> 
<dd>Grant (deny) service. These options must appear at the end of a rule.</dd>
</dl>
<p>The <i>allow</i> and <i>deny</i> keywords make it possible to keep all access control rules within a single file, for example in the <i>hosts.allow</i> file.</p>
<p>To permit access from specific hosts only:</p>
<p>ALL: .friendly.domain: ALLOW ALL: ALL: DENY</p>
<p>To permit access from all hosts except a few trouble makers:</p>
<p>ALL: .bad.domain: DENY ALL: ALL: ALLOW</p>
<p>Notice the leading dot on the domain name patterns.</p> <h2>RUNNING OTHER COMMANDS</h2>
<dl> 
<dt>aclexec shell_command</dt> 
<dd>Execute, in a child process, the specified shell command, after performing the %&lt;letter&gt; expansions described in the <b><a href="/docs/linux/man/5-hosts_access/">hosts_access</a></b>(5) manual page. The command is executed with stdin, stdout and stderr connected to the null device, so that it won't mess up the conversation with the client host. Example:  <pre>smtp : ALL : aclexec checkdnsbl %a</pre> <p>executes, in a background child process, the shell command &quot;checkdnsbl %a&quot; after replacing %a by the address of the remote host.</p> <p>The connection will be allowed or refused depending on whether the command returns a true or false exit status.</p> </dd> 
<dt>spawn shell_command</dt> 
<dd>Execute, in a child process, the specified shell command, after performing the %&lt;letter&gt; expansions described in the <b><a href="/docs/linux/man/5-hosts_access/">hosts_access</a></b>(5) manual page. The command is executed with stdin, stdout and stderr connected to the null device, so that it won't mess up the conversation with the client host. Example:  <pre>spawn (/usr/sbin/safe_finger -l @%h | /usr/bin/mail root) &amp;</pre> <p>executes, in a background child process, the shell command &quot;safe_finger -l @%h | mail root&quot; after replacing %h by the name or address of the remote host.</p> <p>The example uses the &quot;safe_finger&quot; command instead of the regular &quot;finger&quot; command, to limit possible damage from data sent by the finger server. The &quot;safe_finger&quot; command is part of the daemon wrapper package; it is a wrapper around the regular finger command that filters the data sent by the remote host.</p> </dd> 
<dt>twist shell_command</dt> 
<dd>Replace the current process by an instance of the specified shell command, after performing the %&lt;letter&gt; expansions described in the <b><a href="/docs/linux/man/5-hosts_access/">hosts_access</a></b>(5) manual page. Stdin, stdout and stderr are connected to the client process. This option must appear at the end of a rule. <p>To send a customized bounce message to the client instead of running the real ftp daemon:</p>  <pre>in.ftpd : ... : twist /bin/echo 421 Some bounce message</pre> <p>For an alternative way to talk to client processes, see the <i>banners</i> option below.</p> <p>To run /some/other/in.telnetd without polluting its command-line array or its process environment:</p>  <pre>in.telnetd : ... : twist PATH=/some/other; exec in.telnetd</pre> <p>Warning: in case of UDP services, do not twist to commands that use the standard I/O or the <b><a href="/docs/linux/man/2-read/">read</a></b>(2)/<b><a href="/docs/linux/man/2-write/">write</a></b>(2) routines to communicate with the client process; UDP requires other I/O primitives.</p> </dd>
</dl> <h2>NETWORK OPTIONS</h2>
<dl> 
<dt>keepalive</dt> 
<dd>Causes the server to periodically send a message to the client. The connection is considered broken when the client does not respond. The keepalive option can be useful when users turn off their machine while it is still connected to a server. The keepalive option is not useful for datagram (UDP) services.</dd> 
<dt>linger number_of_seconds</dt> 
<dd>Specifies how long the kernel will try to deliver not-yet delivered data after the server process closes a connection.</dd>
</dl> <h2>USERNAME LOOKUP</h2>
<dl> 
<dt>rfc931 [ timeout_in_seconds ]</dt> 
<dd>Look up the client user name with the RFC 931 (TAP, IDENT, RFC 1413) protocol. This option is silently ignored in case of services based on transports other than TCP. It requires that the client system runs an RFC 931 (IDENT, etc.) -compliant daemon, and may cause noticeable delays with connections from non-UNIX clients. The timeout period is optional. If no timeout is specified a compile-time defined default value is taken.</dd>
</dl> <h2>MISCELLANEOUS</h2>
<dl> 
<dt>banners /some/directory</dt> 
<dd>Look for a file in `/some/directory´ with the same name as the daemon process (for example in.telnetd for the telnet service), and copy its contents to the client. Newline characters are replaced by carriage-return newline, and %&lt;letter&gt; sequences are expanded (see the <b><a href="/docs/linux/man/5-hosts_access/">hosts_access</a></b>(5) manual page). <p>The tcp wrappers source code distribution provides a sample makefile (Banners.Makefile) for convenient banner maintenance.</p> <p>Warning: banners are supported for connection-oriented (TCP) network services only.</p> </dd> 
<dt>nice [ number ]</dt> 
<dd>Change the nice value of the process (default 10). Specify a positive value to spend more CPU resources on other processes.</dd> 
<dt>setenv name value</dt> 
<dd>Place a (name, value) pair into the process environment. The value is subjected to %&lt;letter&gt; expansions and may contain whitespace (but leading and trailing blanks are stripped off). <p>Warning: many network daemons reset their environment before spawning a login or shell process.</p> </dd> 
<dt>umask 022</dt> 
<dd>Like the umask command that is built into the shell. An umask of 022 prevents the creation of files with group and world write permission. The umask argument should be an octal number.</dd> 
<dt>user nobody</dt> 
 
<dt>user nobody.kmem</dt> 
<dd>Assume the privileges of the &quot;nobody&quot; userid (or user &quot;nobody&quot;, group &quot;kmem&quot;). The first form is useful with inetd implementations that run all services with root privilege. The second form is useful for services that need special group privileges only.</dd>
</dl> <h2>DIAGNOSTICS</h2>
<p>When a syntax error is found in an access control rule, the error is reported to the syslog daemon; further options will be ignored, and service is denied.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-hosts_access/">hosts_access</a></b>(5), the default access control language</p> <h2>AUTHOR</h2>
<pre>Wietse Venema (wietse@wzv.win.tue.nl)
Department of Mathematics and Computing Science
Eindhoven University of Technology
Den Dolech 2, P.O. Box 513, 
5600 MB Eindhoven, The Netherlands</pre>
