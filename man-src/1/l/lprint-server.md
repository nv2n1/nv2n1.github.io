---
title: "lprint-server(1)"
name: "lprint-server"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lprint-server/"
description: "lprint-server – start a label print server."
---

<p>lprint-server – start a label print server.</p> <h2>SYNOPSIS</h2>
<pre><code>lprint server [ -o OPTION=VALUE ]</code></pre><h2>DESCRIPTION</h2>
<p>This command starts a label print server. Normally a server is started automatically as needed, however you can run the server manually to listen on a public network address and/or enable different logging options.</p> <h2>OPTIONS</h2>
<p>The following options are recognized by <b>lprint server:</b></p>
<dl> 
<dt><b>-o admin-group=</b><i>GROUP</i></dt> 
<dd>Specifies that remote configuration is authenticated against the named group. If not specified or the value &quot;none&quot; is given then any authenticated user may remotely configure lprint.</dd> 
<dt><b>-o auth-service=</b><i>SERVICE</i></dt> 
<dd>Specifies the PAM service to use to authenticate for remote configuration requests. If not specified or the value &quot;none&quot; is given then printers can only be added, modified, or deleted locally.</dd> 
<dt><b>-o listen-hostname=</b><i>HOSTNAME</i></dt> 
<dd>Listens for IPP connections on the specified hostname/address(es). If not specified, uses the wildcard addresses to allow connections from any address.</dd> 
<dt><b>-o log-file=-</b></dt> 
<dd>Specifies that all messages are written to the standard error.</dd> 
<dt><b>-o log-file=syslog</b></dt> 
<dd>Specifies that all messages are sent to the syslog service.</dd> 
<dt><b>-o log-file=</b>FILENAME</dt> 
<dd>Specifies that all messages are written to the named file. If the file already exists, messages are appended to it. The default log file is &quot;$TMPDIR/lprintUID.log&quot;.</dd> 
<dt><b>-o log-level=error</b></dt> 
<dd>Specifies that only error messages should be logged. This is the default.</dd> 
<dt><b>-o log-level=info</b></dt> 
<dd>Specifies that error and informational messages should be logged.</dd> 
<dt><b>-o log-level=debug</b></dt> 
<dd>Specifies that all messages should be logged.</dd> 
<dt><b>-o server-hostname=</b><i>HOSTNAME</i></dt> 
<dd>Specifies the hostname to advertise for the server. The default is the system hostname.</dd> 
<dt><b>-o server-options=</b><i>OPTIONS</i><i></i></dt> 
<dd>Specifies a comma-delimited list of server options. See &quot;SERVER OPTIONS&quot; below.</dd> 
<dt><b>-o server-port=</b><i>PORT</i></dt> 
<dd>Listens for IPP connections on the specified port. If not specified, a random port between 9000 and 9999 is chosen.</dd> 
<dt><b>-o spool-directory=</b><i>DIRECTORY</i></dt> 
<dd>Specifies a directory that holds pending print files. If not specified, a subdirectory in the system temporary directory is used.</dd>
</dl> <h2>SERVER OPTIONS</h2>
<p>By default, <b>lprint server</b> uses the &quot;multi-queue&quot; and &quot;web-interface&quot; options. The <b>-o server-options=</b><i>OPTIONS</i> option can be used to override the default options, where &quot;OPTIONS&quot; is a comma-delimited list of any of the following:</p>
<dl> 
<dt><b>dnssd-host</b></dt> 
<dd>When resolving conflicts, add the DNS-SD hostname instead of a serial number or UUID.</dd> 
<dt><b>no-multi-queue</b></dt> 
<dd>Do no support multiple print queues.</dd> 
<dt><b>raw-socket</b></dt> 
<dd>Provide a raw (&quot;JetDirect&quot;) socket for each printer on port 91xx.</dd> 
<dt><b>usb-printer</b></dt> 
<dd>Enable a USB printer gadget for the default printer (Linux only for Raspberry Pi and similar embedded SBCs).</dd> 
<dt><b>no-web-interface</b></dt> 
<dd>Disables the web interface.</dd> 
<dt><b>web-log</b></dt> 
<dd>Enables the log file web page.</dd> 
<dt><b>web-network</b></dt> 
<dd>Enables the network settings web page.</dd> 
<dt><b>web-remote</b></dt> 
<dd>Enables remote queue management.</dd> 
<dt><b>web-security</b></dt> 
<dd>Enables the user/password settings web page.</dd> 
<dt><b>web-tls</b></dt> 
<dd>Enables the TLS settings web page.</dd> 
<dt><b>no-tls</b></dt> 
<dd>Disables TLS support.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>lprint</b>(1), <b>lprint-shutdown</b>(1).</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2019-2021 by Michael R Sweet.</p>
