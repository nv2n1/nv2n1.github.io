---
title: "send_nsca.cfg(5)"
name: "send_nsca-cfg"
section: "5"
letter: "s"
url: "/docs/linux/man/5-send_nsca-cfg/"
description: "send_nsca.cfg – NSCA-ng client configuration file"
---

<p><b>send_nsca.cfg</b> - NSCA-ng client configuration file</p> <h2>SYNOPSIS</h2>
<pre><code>/etc/send_nsca.cfg</code></pre><h2>DESCRIPTION</h2>
<p>The <b>send_nsca</b>(8) process reads configuration data from the file specified with <b>-c</b> on the command line or from <i>/etc/send_nsca.cfg</i>.</p> <h3>File Format</h3>
<p>Configuration settings are defined by specifying a variable name followed by an equals sign (“=”) and a value, one setting per line. Values can be strings or integers. Strings have to be enclosed in single or double quotes if they contain whitespace characters, hash mark characters, or literal quotation marks. Otherwise, quoting is optional. To specify a literal single or double quote in a string, either escape it by preceding it with a backslash (“\”) or quote the string using the other quote character. A literal backslash must be preceded with a second backslash.</p>
<p>Any whitespace surrounding tokens is ignored. Empty lines and comments are also ignored. Comments are introduced with a hash mark character (“#”) and span to the end of the line. If the last character of a line is a backslash (“\”), the subsequent line is treated as a continuation of the current line (and the backslash is otherwise ignored).</p> <h3>Settings</h3>
<p>The <b>send_nsca</b>(8) client recognizes the following variables. They may appear in arbitrary order. The type of each value is denoted after an equals sign in angle brackets.</p>
<dl> 
<dt><b>delay</b> = &lt;<i>integer</i>&gt;</dt> 
<dd>Wait for a random number of seconds between 0 and the specified delay before contacting the server. This might be useful to reduce the server load if many <b>send_nsca</b>(8) clients are invoked simultaneously. The default setting is 0, which tells <b>send_nsca</b>(8) to connect to the server immediately. The specified value will be ignored if <b>send_nsca</b>(8) is called with the <b>-D</b> option.</dd> 
<dt><b>encryption_method</b> = &lt;<i>string</i>&gt;</dt> 
<dd>This setting is ignored. It is accepted for compatibility with <small>NSCA</small> 2.x.</dd> 
<dt><b>identity</b> = &lt;<i>string</i>&gt;</dt> 
<dd>Send the specified client identity to the server. The client identity is used for authentication and authorization. The same identity may be provided by multiple clients. By default, the local host name will be used.</dd> 
<dt><b>password</b> = &lt;<i>string</i>&gt;</dt> 
<dd>Use the specified passphrase for authentication and encryption. The default password is “change-me”. Change it!</dd> 
<dt><b>port</b> = &lt;<i>string</i>&gt;</dt> 
<dd>Connect to the specified service name or port number on the server instead of using the default port (5668). The specified value will be ignored if <b>send_nsca</b>(8) is called with the <b>-p</b> option.</dd> 
<dt><b>server</b> = &lt;<i>string</i>&gt;</dt> 
<dd>Connect and talk to the specified server address or host name. The default server is “localhost”. The specified value will be ignored if <b>send_nsca</b>(8) is called with the <b>-H</b> option.</dd> 
<dt><b>timeout</b> = &lt;<i>integer</i>&gt;</dt> 
<dd>Close the connection if the server didn't respond for the specified number of seconds. If the timeout is set to 0, <b>send_nsca</b>(8) won't enforce connection timeouts. The default timeout is 15 seconds. The specified value will be ignored if <b>send_nsca</b>(8) is called with the <b>-o</b> option.</dd> 
<dt><b>tls_ciphers</b> = &lt;<i>string</i>&gt;</dt> 
<dd>Limit the cipher suites offered during the <small>TLS</small> negotiation to the specified list of ciphers. The format of the string is described in the <b>ciphers</b>(1) manual. By default, the ciphers in the list <small>PSK-AES256-CBC-SHA:PSK-AES128-CBC-SHA:PSK-3DES-EDE-CBC-SHA:PSK-RC4-SHA</small> will be offered.</dd>
</dl> <h2>EXAMPLES</h2>
<p>The <b>/etc/send_nsca.cfg</b> file might look similar to the following example.</p>
 <pre>identity = &quot;web-checker&quot;
password = &quot;djMKCIcurJJLSQGT5qIhCfqCHQLTcvp9&quot;
server = &quot;monitoring.example.com&quot;
tls_ciphers = &quot;PSK-AES256-CBC-SHA&quot;
delay = 2
port = 5668
timeout = 10
</pre> <h2>CAVEATS</h2>
<p>Please set the permissions appropriately to make sure that only authorized users can access the <b>/etc/send_nsca.cfg</b> file.</p> <h2>SEE ALSO</h2>
<p><b>send_nsca</b>(8), <b>nsca-ng</b>(8), <b>nsca-ng.cfg</b>(5),</p>
<p><i>http://www.nagios.org/developerinfo/externalcommands/</i></p> <h2>AUTHOR</h2>
<p>Holger Weiss &lt;holger@weiss.in-berlin.de&gt;</p>
