---
title: "send_nsca(8)"
name: "send_nsca"
section: "8"
letter: "s"
url: "/docs/linux/man/8-send_nsca/"
description: "send_nsca – send monitoring commands to NSCA-ng server"
---

<p><b>send_nsca</b> - send monitoring commands to NSCA-ng server</p> <h2>SYNOPSIS</h2>
<p>send_nsca [-CSstv] [-c file] [-D delay] [-d delimiter] [-e separator] [-H server] [-o timeout] [-p port]</p><p>send_nsca -h | -V</p><h2>DESCRIPTION</h2>
<p>The <b>send_nsca</b> utility transmits one or more check results or monitoring commands to an <b>nsca-ng</b>(8) server. The communication with the server is <small>TLS</small> encrypted and authenticated using pre-shared keys (as per <small>RFC</small> 4279). By default, <b>send_nsca</b> reads host or service check results from the standard input. Multiple check results must be separated with an <small>ASCII ETB</small> character (octal value: 27). Service check results are expected to be in the following format:</p>
<p><i>	host</i>[tab]<i>service</i>[tab]<i>status</i>[tab]<i>message</i>[newline]</p>
<p>where <i>host</i> and <i>service</i> are the host name and service description as configured in Nagios, <i>status</i> is the numeric return code, and <i>message</i> is the output string. Host check results are expected to be in the same format, just without the <i>service</i> description:</p>
<p><i>	host</i>[tab]<i>status</i>[tab]<i>message</i>[newline]</p>
<p>Note that multiline <i>message</i>s are supported.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-C</b></dt> 
<dd>Instead of accepting host or service check results in the format described above, read “raw” monitoring commands for submission to the Nagios command file from the standard input, one command per line. The commands are expected to be in the format described in the Nagios documentation; except that the leading bracketed timestamp may be omitted, in which case the current timestamp is prepended to the provided command by <b>send_nsca</b>.</dd> 
<dt><b>-c </b><i>file</i></dt> 
<dd>Read the configuration from the specified <i>file</i> instead of using the default configuration file <i>/etc/send_nsca.cfg</i>.</dd> 
<dt><b>-D </b><i>delay</i></dt> 
<dd>Wait for a random number of seconds between 0 and the specified <i>delay</i> before contacting the server. This might be useful to reduce the server load if many <b>send_nsca</b> clients are invoked simultaneously. The default setting is 0, which tells <b>send_nsca</b> to connect to the server immediately. If this option is specified, the <b>delay</b> setting in the <b>send_nsca.cfg</b>(5) file is ignored.</dd> 
<dt><b>-d </b><i>delimiter</i></dt> 
<dd>Use the specified <i>delimiter</i> instead of a horizontal tab to separate the fields when parsing host or service check results. The <i>delimiter</i> must be a single character, a C-style backslash escape sequence, the octal value of a character with a leading zero, or the hexadecimal value of a character prefixed with “0x”. Any <small>ASCII</small> character other than a backslash, newline, <small>ETB,</small> or <small>NUL</small> is allowed. This option is ignored if the <b>-C</b> option is specified.</dd> 
<dt><b>-e </b><i>separator</i></dt> 
<dd>Use the specified <i>separator</i> instead of an <small>ASCII ETB</small> character to separate multiple host or service check results. The <i>separator</i> must be a single character, a C-style backslash escape sequence, the octal value of a character with a leading zero, or the hexadecimal value of a character prefixed with “0x”. Any <small>ASCII</small> character is allowed, but note that multiline check result messages cannot be submitted if a newline character is used. This option is ignored if the <b>-C</b> option is specified.</dd> 
<dt><b>-H </b><i>server</i></dt> 
<dd>Connect and talk to the specified <i>server</i> address or host name. By default, <b>send_nsca</b> attempts to communicate with “localhost”. This option takes precedence over the <b>server</b> setting in the <b>send_nsca.cfg</b>(5) file.</dd> 
<dt><b>-h</b></dt> 
<dd>Print usage information to the standard output and exit.</dd> 
<dt><b>-o </b><i>timeout</i></dt> 
<dd>Close the connection if the server didn't respond for the specified number of seconds. If the <i>timeout</i> is set to 0, <b>send_nsca</b> won't enforce connection timeouts. The default <i>timeout</i> is 15 seconds. This option is provided for compatibility with <small>NSCA</small> 2.x. If it's specified, the <b>timeout</b> setting in the <b>send_nsca.cfg</b>(5) file is ignored.</dd> 
<dt><b>-p </b><i>port</i></dt> 
<dd>Connect to the specified service name or <i>port</i> number instead of using the default <i>port</i> (5668). This option takes precedence over the <b>port</b> setting in the <b>send_nsca.cfg</b>(5) file.</dd> 
<dt><b>-S</b></dt> 
<dd>Write all messages to the standard error output. This is the default behaviour.</dd> 
<dt><b>-s</b></dt> 
<dd>Send all messages (except for usage errors) to the system logger. This option may be combined with the <b>-S</b> option.</dd> 
<dt><b>-t</b></dt> 
<dd>This option is ignored. It is accepted for compatibility with <small>NSCA</small> 2.x.</dd> 
<dt><b>-V</b></dt> 
<dd>Print version information to the standard output and exit.</dd> 
<dt><b>-v</b></dt> 
<dd>Generate a message for each check result or monitoring command sent to the <b>nsca-ng</b>(8) server. This option can be specified up to three times in order to increase the verbosity.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>The <b>send_nsca</b> utility exits 0 on success, and &gt;0 if an error occurs.</p> <h2>FILES</h2>
<dl> 
<dt><i>/etc/send_nsca.cfg</i></dt> 
<dd>The <b>send_nsca.cfg</b>(5) configuration file.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>send_nsca.cfg</b>(5), <b>nsca-ng</b>(8), <b>nsca-ng.cfg</b>(5)</p>
<p><i>http://www.nagios.org/developerinfo/externalcommands/</i></p> <h2>AUTHOR</h2>
<p>Holger Weiss &lt;holger@weiss.in-berlin.de&gt;</p>
