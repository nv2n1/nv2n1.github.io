---

title: "imapfilter(1)"
name: "imapfilter"
section: "1"
letter: "i"
url: "/docs/linux/man/1-imapfilter/"
description: "imapfilter – mail filter"
---

<p><code>imapfilter</code> – mail filter</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>imapfilter</code></td> <td>[<code>-inVv</code>] [<code>-c</code> <var>configfile</var>] [<code>-d</code> <var>debugfile</var>] [<code>-e</code> <var>'command'</var>] [<code>-l</code> <var>logfile</var>] [<code>-p</code> <var>pidfile</var>] [<code>-t</code> <var>truststore</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>imapfilter</code> is a mail filtering utility. It connects to remote mail servers using the Internet Message Access Protocol (IMAP), sends searching queries to the server and processes mailboxes based on the results. It can be used to delete, copy, move, flag, etc. messages residing in mailboxes at the same or different mail servers. The 4rev1 and 4 versions of the IMAP protocol are supported.</p>
<p>The command line options of <a href="/docs/linux/man/1-imapfilter/">imapfilter</a>(1) are as follows:</p>
<dl> 
<dt><code>-c</code> <var>configfile</var></dt> 
<dd>Path to the configuration file to read, or the ‘-’ character to read the configuration from the standard input stream. The default is $HOME/.imapfilter/config.lua.</dd> 
<dt><code>-d</code> <var>debugfile</var></dt> 
<dd>File that contains debugging information about the full communication with the server, along with other inner workings' details.</dd> 
<dt><code>-e</code> <var>'command'</var></dt> 
<dd>May be used to enter “one line” of configuration, while it is also possible to pipe a full configuration as a string. When this option is used, a configuration file will not be loaded.</dd> 
<dt><code>-i</code></dt> 
<dd>Enters interactive mode after executing the configuration file.</dd> 
<dt><code>-l</code> <var>logfile</var></dt> 
<dd>File that contains logs of error messages produced.</dd> 
<dt><code>-n</code></dt> 
<dd>This option enables the so called dry-run mode, and any actions that would result in changes to the server do not actually take place. So the requests that would modify any data are not sent to the server, even though informational messages about these actions are still printed. <p>Any other methods, that only receive data from the server, are performed as normal, such as for example the searching methods. Note, that the number of messages an action is reported to be applied upon, might differ between dry-run mode and the normal execution, and this is expected as in the latter case the data on the server are continuously altered by subsequent actions.</p> </dd> 
<dt><code>-t</code> <var>truststore</var></dt> 
<dd>The path to the system's SSL CA TrustStore directory or file. SSL connections will be validated using the CA certificates found in this directory or file, and when this is not possible, the local $HOME/.imapfilter/certificates file will be used. The default CA directory is /etc/ssl/certs/, and the default CA file is /etc/ssl/cert.pem.</dd> 
<dt><code>-p</code> <var>pidfile</var></dt> 
<dd>Write the process ID (PID) to this file on startup, and delete it on exit.</dd> 
<dt><code>-V</code></dt> 
<dd>Displays version and copyright information.</dd> 
<dt><code>-v</code></dt> 
<dd>Enables printing of some brief details of the communication with the server.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><code>HOME</code></dt> 
<dd>User's home directory.</dd> 
<dt><code>IMAPFILTER_HOME</code></dt> 
<dd>Program's configuration directory, which overrides the default $HOME/.imapfilter/.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>$HOME/.imapfilter/config.lua</dt> 
<dd>Default configuration file. Because this file may contain sensitive data such as user passwords, the recommended permissions are read/write for the user, and not accessible by others.</dd> 
<dt>$HOME/.imapfilter/certificates</dt> 
<dd>File where the SSL certificates are stored.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/5-imapfilter_config/">imapfilter_config</a>(5)</p> <h2>CONFORMING TO</h2>
<dl> 
<dt>IMAP4rev1:</dt> 
<dd>RFC 3501, RFC 3348, RFC 2683, RFC 2595, RFC 2342, RFC 2195, RFC 2177, RFC 5161, RFC 6855</dd> 
<dt>IMAP4:</dt> 
<dd>RFC 1730</dd>
</dl>
