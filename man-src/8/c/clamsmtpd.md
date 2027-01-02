---
title: "clamsmtpd(8)"
name: "clamsmtpd"
section: "8"
letter: "c"
url: "/docs/linux/man/8-clamsmtpd/"
description: "clamsmtpd – an SMTP server for scanning viruses via clamd"
---

<p><code>clamsmtpd</code> – an SMTP server for scanning viruses via clamd</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>clamsmtpd</code></td> <td>[<code>-d</code> <var>level</var>] [<code>-f</code> <var>configfile</var>] [<code>-p</code> <var>pidfile</var>]</td> </tr>
</table><table> <tr> <td><code>clamsmtpd</code></td> <td><code>-v</code></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>clamsmtpd</code> is an SMTP filter that allows you to check for viruses using the ClamAV anti-virus software. It accepts SMTP connections and forwards the SMTP commands and responses to another SMTP server.</p>
<p>The DATA email body is intercepted and scanned before forwarding. By default email with viruses are dropped silently and logged without any additional action taken.</p>
<p><code>clamsmtpd</code> aims to be lightweight and simple rather than have a myriad of options. The options it does have are configured by editing the clamsmtpd.conf(5) file. See the man page for clamsmtpd.conf(5) for more info on the default location of the configuration file.</p> <h2>OPTIONS</h2>
<p>Previous versions had more options. These still work for now but have equivalents in clamsmtpd.conf(5) and are not documented here. The options are as follows.</p>
<dl> 
<dt><code>-d</code></dt> 
<dd>Don't detach from the console and run as a daemon. In addition the <var>level</var> argument specifies what level of error messages to display. 0 being the least, 4 the most.</dd> 
<dt><code>-f</code></dt> 
<dd><var>configfile</var> specifies an alternate location for the <code>clamsmtpd</code> configuration file. See clamsmtpd.conf(5) for more details on where the configuration file is located by default.</dd> 
<dt><code>-p</code></dt> 
<dd><var>pidfile</var> specifies a location for the a process id file to be written to. This file contains the process id of <code>clamsmtpd</code> and can be used to stop the daemon.</dd> 
<dt><code>-v</code></dt> 
<dd>Prints the clamsmtp version number and exits.</dd>
</dl> <h2>LOGGING</h2>
<p><code>clamsmtpd</code> logs to syslogd by default under the 'mail' facility. You can also output logs to the console using the <code>-d</code> option.</p> <h2>LOOPBACK FEATURE</h2>
<p>In some cases it's advantageous to consolidate the virus scanning and filtering for several mail servers on one machine. <code>clamsmtpd</code> allows this by providing a loopback feature to connect back to the IP that an SMTP connection comes in from.</p>
<p>To use this feature specify only a port number (no IP address) for the <var>OutAddress</var> setting in the configuration file. This will cause <code>clamsmtpd</code> to pass the email back to the said port on the incoming IP address.</p>
<p>Make sure the <var>MaxConnections</var> setting is set high enough to handle the mail from all the servers without refusing connections.</p> <h2>TRANSPARENT PROXY FEATURE</h2>
<p>A transparent proxy is a configuration on a gateway that routes certain types of traffic through a proxy server without any changes on the client computers. <code>clamsmtpd</code> has support for transparent proxying of SMTP traffic by enabling the <var>TransparentProxy</var> setting. This type of setup usually involves firewall rules which redirect traffic to <code>clamsmtpd</code> and the setup varies from OS to OS. The SMTP traffic will be forwarded to it's original destination after being scanned.</p>
<p>When doing transparent proxying for outgoing email it's probably a good idea to turn on bounce notifications using the <var>Action: bounce</var> setting. Also note that some features (such as SSL/TLS) will not be available when going through the transparent proxy.</p>
<p>Make sure that the <var>MaxConnections</var> setting is set high enough for your transparent proxying. Because <code>clamsmtpd</code> is not being used as a filter inside a queue, which usually throttles the amount of email going through, this setting may need to be higher than usual.</p> <h2>VIRUS ACTIONS</h2>
<p>Using the <var>VirusAction</var> option you can run a script or program whenever a virus is found. This may be handy in certain circumstances but it has several drawbacks. For one, the performance of the virus filtering will take a hit, perhaps DOS'ing your machine under heavy load. Secondly as with running any program there are security implications to be considered.</p>
<p>Please consider the above carefully before implementing a virus action.</p>
<p>The script is run without its output being logged, or return value being checked. Because of this you should test it thoroughly. Make sure it runs without problems under the user that clamsmtpd(8) is being run as.</p>
<p>Various environment variables will be present when your script is run. You may need to escape them properly before use in your favorite scripting language. Failure to do this could lead to a REMOTE COMPROMISE of your machine.</p>
<dl> 
<dt><var>CLIENT</var></dt> 
<dd>The network address of the SMTP client connected.</dd> 
<dt><var>EMAIL</var></dt> 
<dd>When the <var>Quarantine</var> option is enabled, this specifies the file that the virus was saved to.</dd> 
<dt><var>RECIPIENTS</var></dt> 
<dd>The email addresses of the email recipients. These are specified one per line, in standard address format.</dd> 
<dt><var>REMOTE</var></dt> 
<dd>If <code>clamsmtpd</code> is being used to filter email between SMTP servers, then this is the IP address of the original client. In order for this information to be present (a) the SMTP client (sending server) must an send an XFORWARD command and (b) the SMTP server (receiving server) must accept that XFORWARD command without error.</dd> 
<dt><var>REMOTE_HELO</var></dt> 
<dd>If <code>clamsmtpd</code> is being used to filter email between SMTP servers, then this is the HELO/EHLO banner of the original client. In order for this information to be present (a) the SMTP client (sending server) must an send an XFORWARD command and (b) the SMTP server (receiving server) must accept that XFORWARD command without error.</dd> 
<dt><var>SENDER</var></dt> 
<dd>The email address for the sender of the email.</dd> 
<dt><var>SERVER</var></dt> 
<dd>The network address of the SMTP server we're connected to.</dd> 
<dt><var>TMPDIR</var></dt> 
<dd>The path to the temp directory in use. This is the same as the <var>TempDirectory</var> option.</dd> 
<dt><var>VIRUS</var></dt> 
<dd>The name of the virus found.</dd>
</dl> <h2>SECURITY</h2>
<p>There's no reason to run this daemon as root. It is meant as a filter and should listen on a high TCP port. It's probably a good idea to run it using the same user as the <a href="/docs/linux/man/8-clamd/">clamd</a>(8) daemon. This way the temporary files it writes are accessible to <a href="/docs/linux/man/8-clamd/">clamd</a>(8)</p>
<p>Care should be taken with the directory that <code>clamsmtpd</code> writes its temporary files to. In order to be secure, it should not be a world writeable location. Specify the directory using the <var>TempDirectory</var> setting.</p>
<p>When using the <var>VirusAction</var> option make sure you understand the security issues involved. Unescaped environment variables can lead to execution of arbitrary shell commands on your machine.</p>
<p>If running <code>clamsmtpd</code> on a publicly accessible IP address or without a firewall please be sure to understand all the possible security issues. This is especially true if the loopback feature is used (see above).</p> <h2>SEE ALSO</h2>
<p>clamsmtpd.conf(5) <a href="/docs/linux/man/8-clamd/">clamd</a>(8), <a href="/docs/linux/man/1-clamdscan/">clamdscan</a>(1)</p> <h2>AUTHOR</h2>
<p>Stef Walter ⟨stef@memberwebs.com⟩</p>
