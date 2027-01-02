---
title: "nsca-ng.cfg(5)"
name: "nsca-ng-cfg"
section: "5"
letter: "n"
url: "/docs/linux/man/5-nsca-ng-cfg/"
description: "nsca-ng.cfg – NSCA-ng server configuration file"
---

<p><b>nsca-ng.cfg</b> - NSCA-ng server configuration file</p> <h2>SYNOPSIS</h2>
<pre><code>/etc/nsca-ng.cfg</code></pre><h2>DESCRIPTION</h2>
<p>The <b>nsca-ng</b>(8) process reads configuration data from the file specified with <b>-c</b> on the command line or from <i>/etc/nsca-ng.cfg</i>.</p> <h3>File Format</h3>
<p>Zero or more global settings and one or more authorizations must be defined in the configuration file (see the <b>Global Settings</b> subsection and the <b>Authorizations</b> subsection, respectively). They may appear in arbitrary order. An authorization is specified using the <b>authorize</b> keyword followed by a (possibly quoted) client identity string and a brace-enclosed block of corresponding authorization settings. However, an authorization setting may also be specified as a global setting outside of these <b>authorize</b> sections. In this case, it serves as a global fallback for authorization sections that don't define the setting in question.</p>
<p>Global settings and authorization settings are defined by specifying a variable name followed by an equals sign (“=”) and a value (or possibly a list of values). Values can be strings, integers, or floating-point numbers. Strings have to be enclosed in single or double quotes if they contain whitespace characters, hash mark characters, or literal quotation marks. Otherwise, quoting is optional. To specify a literal single or double quote in a string, either escape it by preceding it with a backslash (“\”) or quote the string using the other quote character. A literal backslash must be preceded with a second backslash if the string is enclosed in double quotes.</p>
<p>A variable can be set to the value of an environment variable by specifying <b>${</b><i>FOO</i><b>},</b> where <i>FOO</i> is the name of the environment variable. The same can be done by specifying <b>${</b><i>FOO</i><b>:-</b><i>bar</i><b>},</b> except that in this case, the value <i>bar</i> will be assigned when the environment variable <i>FOO</i> is not set.</p>
<p>Any whitespace surrounding tokens is ignored. Empty lines and comments are also ignored. Comments are introduced with a hash mark character (“#”) and span to the end of the line. If the last character of a line is a backslash (“\”), the subsequent line is treated as a continuation of the current line (and the backslash is otherwise ignored).</p>
<p>The special directive <b>include(&quot;</b><i>file</i><b>&quot;)</b> tells <b>nsca-ng</b>(8) to treat the contents of the specified <i>file</i> as if those contents had appeared at the point where this directive appears. If a directory is specified instead of a <i>file</i>, all files with a <i>.cfg</i> or <i>.conf</i> extension in this directory and all subdirectories will be included. Symbolic links are followed.</p>
<p>In the following subsections, the type of each value is denoted after an equals sign in angle brackets.</p> <h3>Global Settings</h3>
<p>The <b>nsca-ng</b>(8) server recognizes the following global variables.</p>
<dl> 
<dt><b>chroot</b> = &lt;<i>string</i>&gt;</dt> 
<dd>On startup, perform a <b><a href="/docs/linux/man/2-chroot/">chroot</a></b>(2) operation to the specified directory. By default, <b>nsca-ng</b>(8) does not call <b><a href="/docs/linux/man/2-chroot/">chroot</a></b>(2). If this directive is used, the <b>command_file</b>, <b>pid_file</b>, and <b>temp_directory</b> must be specified relative to this directory.</dd> 
<dt><b>command_file</b> = &lt;<i>string</i>&gt;</dt> 
<dd>Submit monitoring commands to the specified path name. This should be the named pipe <small>(FIFO)</small> that Nagios (or a compatible monitoring solution) checks for external commands to process. The default is <i>/var/nagios/rw/nagios.cmd</i>. The specified value will be overridden if <b>nsca-ng</b>(8) is called with the <b>-C</b> option.</dd> 
<dt><b>listen</b> = &lt;<i>string</i>&gt;</dt> 
<dd>Bind to the specified <small>IP</small> address or host name. The default setting is “*”, which tells <b>nsca-ng</b>(8) to listen on all available interfaces. A colon (“:”) followed by a service name or port number may be appended to override the default port (5668) used by the <b>nsca-ng</b>(8) server. The specified value will be ignored if <b>nsca-ng</b>(8) is called with the <b>-b</b> option, of if it is socket activated by <b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1).</dd> 
<dt><b>log_level</b> = &lt;<i>integer</i>&gt;</dt> 
<dd>Use the specified log level, which must be an integer value between 0 and 5 inclusive. A value of 0 tells <b>nsca-ng</b>(8) to generate only fatal error messages, 1 adds non-fatal error messages, 2 adds warnings, 3 additionally spits out every submitted command (plus startup and shutdown notices), 4 also logs each message sent or received at the protocol level, and 5 generates additional debug output. The default log level is 3. The specified value will be overridden if <b>nsca-ng</b>(8) is called with the <b>-l</b> option.</dd> 
<dt><b>max_command_size</b> = &lt;<i>integer</i>&gt;</dt> 
<dd>Refuse monitoring commands (including check result submissions) which are longer than the specified number of bytes. Setting this variable to 0 tells <b>nsca-ng</b>(8) to accept commands of arbitrary length. The default value is 16384.</dd> 
<dt><b>max_queue_size</b> = &lt;<i>integer</i>&gt;</dt> 
<dd>Don't queue more than the specified number of megabytes worth of monitoring commands while Nagios isn't running (or not reading the command file). When the amount of available data exceeds this threshold, the queued data is thrown away. If this variable is set to 0, <b>nsca-ng</b>(8) queues an unlimited amount of data (until it exits due to running out of memory). The default value is 1024 (i.e., 1 gigabyte).</dd> 
<dt><b>pid_file</b> = &lt;<i>string</i>&gt;</dt> 
<dd>During startup, try to create and lock the specified file and write the process <small>ID</small> of the <b>nsca-ng</b>(8) daemon into it. Bail out if another process holds a lock on that file. By default, no such <small>PID</small> file is written. The specified value will be overridden if <b>nsca-ng</b>(8) is called with the <b>-p</b> option.</dd> 
<dt><b>temp_directory</b> = &lt;<i>string</i>&gt;</dt> 
<dd>Write temporary files to the specified directory. Temporary files are only written if clients submit very large commands (which cannot be written to the named pipe atomically). It is recommended to specify a directory which resides on a memory file system. By default, <i>/tmp</i> is used.</dd> 
<dt><b>timeout</b> = &lt;<i>floating-point</i>&gt;</dt> 
<dd>Close the connection if a client didn't show any activity for the specified number of seconds. If this value is set to 0.0, <b>nsca-ng</b>(8) won't enforce connection timeouts. The default setting is 60.0 seconds.</dd> 
<dt><b>tls_ciphers</b> = &lt;<i>string</i>&gt;</dt> 
<dd>Limit the acceptable <small>TLS-PSK</small> cipher suites to the specified list of ciphers. The format of the string is described in the <b>ciphers</b>(1) manual. By default, the ciphers in the list <small>PSK-AES256-CBC-SHA:PSK-AES128-CBC-SHA:PSK-3DES-EDE-CBC-SHA:PSK-RC4-SHA</small> will be accepted.</dd> 
<dt><b>user</b> = &lt;<i>string</i>&gt;</dt> 
<dd>Switch to the specified user, and to the groups the user belongs to. This is done early on startup: after the configuration file has been read, but before the listening socket and (possibly) the <small>PID</small> file are created. By default, <b>nsca-ng</b>(8) runs with the privileges of the invoking user.</dd>
</dl> <h3>Authorizations</h3>
<p>As mentioned above, an authorization section is introduced with the <b>authorize</b> keyword and a client identity field followed by a brace-delimited block of one or more authorization settings. A client provides its identity during the connection handshake. The server uses the provided identity string for looking up the <b>authorize</b> section applicable to the client. The corresponding section, if any, defines the authentication and authorization settings for the client in question. If no section explicitly defined for this client identity is found, but a section for the special client identity &quot;*&quot; (including the quotes) is defined, this section is used as a fallback. Note that no other wildcard characters are available, and that the “*” character has no special meaning in the client identity field except when specified exactly as described.</p>
<p>Within the brace-delimited block of an authorization section, values may be assigned to the variables listed below. The pattern strings assigned to the <b>commands</b>, <b>hosts</b>, and <b>services</b> variables are <small>POSIX</small> “extended” regular expressions, but with an implicit “^” at the beginning and “$” at the end of the patterns. Multiple patterns can be specified as a brace-enclosed, comma-separated list; check results and commands will then be accepted if they match any of the specified patterns. Commands and check results will be rejected unless these settings authorize the client to submit them.</p>
<dl> 
<dt><b>commands</b> = &lt;<i>(list of) string(s)</i>&gt;</dt> 
<dd>Match the specified regular expression(s) against submitted monitoring commands and accept commands that match any of these expressions. The patterns are matched against the full command string supplied by the client, <i>except</i> for the leading bracketed timestamp and any whitespace following that timestamp.</dd> 
<dt><b>hosts</b> = &lt;<i>(list of) string(s)</i>&gt;</dt> 
<dd>Match the specified regular expression(s) against the “host name” field of client-supplied <small>PROCESS_HOST_CHECK_RESULT</small> commands and accept such commands if they match any of these expressions.</dd> 
<dt><b>password</b> = &lt;<i>string</i>&gt;</dt> 
<dd>Reject connections from clients that don't use the specified password. This setting is mandatory.</dd> 
<dt><b>services</b> = &lt;<i>(list of) string(s)</i>&gt;</dt> 
<dd>Match the specified regular expression(s) against the “service description” field of client-supplied <small>PROCESS_SERVICE_CHECK_RESULT</small> commands and accept such commands if they match any of these expressions. If a specified string includes one or more at signs (“@”), only the part preceding the last of these at signs is matched against the “service description” field. The part following this at sign is used as a separate pattern which is matched against the “host name” field of the same command. A service check result is then accepted only if both matches succeed for a given command.</dd>
</dl> <h2>EXAMPLES</h2>
<p>The <b>/etc/nsca-ng.cfg</b> file might look similar to the following example.</p>
 <pre>user = &quot;nagios&quot;
chroot = &quot;/var/nagios&quot; # Other paths are relative to this one!
command_file = &quot;/rw/nagios.cmd&quot;
pid_file = &quot;/run/nsca-ng.pid&quot;
temp_directory = &quot;/dev/shm&quot;
listen = &quot;monitoring.example.com:5668&quot;
tls_ciphers = &quot;PSK-AES256-CBC-SHA&quot;
log_level = 3
max_command_size = 65536
max_queue_size = 128
timeout = 15.0
#
# Authenticated &quot;root&quot; clients may submit arbitrary check
# results and any other monitoring commands (see:
# &lt;http://nagios.org/developerinfo/externalcommands/&gt;).
#
authorize &quot;root&quot; {
    password = &quot;g3m25sMCUAO4NecZGld1H4xcJ9uDWvhH&quot;
    commands = &quot;.*&quot;
}
#
# Authenticated &quot;checker&quot; clients may submit arbitrary check
# results, but no other commands.
#
authorize &quot;checker&quot; {
    password = &quot;ilzNanlE9XjMLdjrMkXnk09XBCTFQrj5&quot;
    hosts = &quot;.*&quot;
    services = &quot;.*&quot;
}
#
# Authenticated &quot;web-checker&quot; clients may submit check results
# for arbitrary services on hosts whose names begin with &quot;www&quot;.
#
authorize &quot;web-checker&quot; {
    password = &quot;m2uaIWwiq3AIqN55m3QdjwptkU1Q4Oov&quot;
    services = &quot;.+@www.*&quot;
}
#
# Authenticated &quot;nsca-checker&quot; clients may talk to the NSCA-ng
# server, but may not submit anything to Nagios.
#
authorize &quot;nsca-checker&quot; {
    password = &quot;ceOKwxpz14lKXroC4yUjJZbov6VAyKuT&quot;
}
#
# Other authenticated clients may submit check results for the
# &quot;disk&quot;, &quot;swap&quot;, and &quot;load&quot; services on arbitrary hosts.
#
authorize &quot;*&quot; {
    password = &quot;awHW5vxr3DcA9EvcUC9T3a90QfEexsWd&quot;
    services = {
        &quot;disk&quot;,
        &quot;swap&quot;,
        &quot;load&quot;
    }
}
</pre> <h2>CAVEATS</h2>
<p>Please set the permissions appropriately to make sure that only authorized users can access the <b>/etc/nsca-ng.cfg</b> file.</p> <h2>SEE ALSO</h2>
<p><b>nsca-ng</b>(8), <b>send_nsca</b>(8), <b>send_nsca.cfg</b>(5), <b><a href="/docs/linux/man/7-regex/">regex</a></b>(7)</p>
<p><i>http://www.nagios.org/developerinfo/externalcommands/</i></p> <h2>AUTHOR</h2>
<p>Holger Weiss &lt;holger@weiss.in-berlin.de&gt;</p>
