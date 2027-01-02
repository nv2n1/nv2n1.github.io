---
title: "proxsmtpd(8)"
name: "proxsmtpd"
section: "8"
letter: "p"
url: "/docs/linux/man/8-proxsmtpd/"
description: "proxsmtpd – an SMTP server for performing filtering"
---

<p><code>proxsmtpd</code> – an SMTP server for performing filtering</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>proxsmtpd</code></td> <td>[<code>-d</code> <var>level</var>] [<code>-f</code> <var>configfile</var>] [<code>-p</code> <var>pidfile</var>]</td> </tr>
</table><table> <tr> <td><code>proxsmtpd</code></td> <td><code>-v</code></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>proxsmtpd</code> is an SMTP filter that allows you to perform arbitrary filtering on email. It accepts SMTP connections and forwards the SMTP commands and responses to another SMTP server.</p>
<p>The DATA email body is intercepted and scanned before forwarding. Email can be altered, bounced, or silently dropped.</p>
<p><code>proxsmtpd</code> aims to be lightweight and simple rather than have a myriad of options. The options it does have are configured by editing the proxsmtpd.conf(5) file. See the man page for proxsmtpd.conf(5) for more info on the default location of the configuration file.</p> <h2>OPTIONS</h2>
<p>The options are as follows.</p>
<dl> 
<dt><code>-d</code></dt> 
<dd>Don't detach from the console and run as a daemon. In addition the <var>level</var> argument specifies what level of error messages to display. 0 being the least, 4 the most.</dd> 
<dt><code>-f</code></dt> 
<dd><var>configfile</var> specifies an alternate location for the <code>proxsmtpd</code> configuration file. See proxsmtpd.conf(5) for more details on where the configuration file is located by default.</dd> 
<dt><code>-p</code></dt> 
<dd><var>pidfile</var> specifies a location for the a process id file to be written to. This file contains the process id of <code>proxsmtpd</code> and can be used to stop the daemon.</dd> 
<dt><code>-v</code></dt> 
<dd>Prints the proxsmtp version number and exits.</dd>
</dl> <h2>FILTER SCRIPTS</h2>
<p>The filter script is specified using the <var>FilterCommand</var> option. By default the email is piped through the script on standard input. Standard output is read for the filtered email. Standard error is also read for error messages.</p>
<p>If the <var>FilterType</var> option is set to 'file', your filter will operate on a file rather than processing standard in and standard out. The file name will be passed to your filter command using the <var>EMAIL</var> environment variable. Your script can change the file as needed. Standard error is still processed as outlined below.</p>
<p>If the filter command returns a successful exit code (ie: 0), then the filtered email is sent to the destination mail server as usual. When a error exit code (ie: anything but 0) a failure message is sent back to the sending server. In this case the email is not sent.</p>
<p>You can customize the error message sent back. The last line of output printed to standard error will be used in this case. If you specify a full SMTP error code then it will be used (ie: '550 Bad Email'). If it's just a text message then a 550 SMTP error code will be used.</p>
<p>You can silently drop messages by using an error message with a 250 SMTP code. This gives the illusion to the sending server that the email was accepted.</p>
<p>Various environment variables will be present when your script is run. You may need to escape them properly before use in your favorite scripting language. Failure to do this could lead to a REMOTE COMPROMISE of your machine.</p>
<dl> 
<dt><var>CLIENT</var></dt> 
<dd>The network address of the SMTP client connected.</dd> 
<dt><var>EMAIL</var></dt> 
<dd>When the <var>FilterType</var> option is set to 'file', this specifies the file that the email was saved to.</dd> 
<dt><var>RECIPIENTS</var></dt> 
<dd>The email addresses of the email recipients. These are specified one per line, in standard address format.</dd> 
<dt><var>REMOTE</var></dt> 
<dd>If <code>proxsmtpd</code> is being used to filter email between SMTP servers, then this is the IP address of the original client. In order for this information to be present (a) the SMTP client (sending server) must an send an XFORWARD command and (b) the SMTP server (receiving server) must accept that XFORWARD command without error.</dd> 
<dt><var>REMOTE_HELO</var></dt> 
<dd>If <code>proxsmtpd</code> is being used to filter email between SMTP servers, then this is the HELO/EHLO banner of the original client. In order for this information to be present (a) the SMTP client (sending server) must an send an XFORWARD command and (b) the SMTP server (receiving server) must accept that XFORWARD command without error.</dd> 
<dt><var>SENDER</var></dt> 
<dd>The email address for the sender of the email.</dd> 
<dt><var>SERVER</var></dt> 
<dd>The network address of the SMTP server we're connected to.</dd> 
<dt><var>TMPDIR</var></dt> 
<dd>The path to the temp directory in use. This is the same as the <var>TempDirectory</var> option.</dd>
</dl> <h2>LOGGING</h2>
<p><code>proxsmtpd</code> logs to syslogd by default under the 'mail' facility. You can also output logs to the console using the <code>-d</code> option.</p> <h2>LOOPBACK FEATURE</h2>
<p>In some cases it's advantageous to consolidate the filtering for several mail servers on one machine. <code>proxsmtpd</code> allows this by providing a loopback feature to connect back to the IP that an SMTP connection comes in from.</p>
<p>To use this feature specify only a port number (no IP address) for the <var>OutAddress</var> setting in the configuration file. This will cause <code>proxsmtpd</code> to pass the email back to the said port on the incoming IP address.</p>
<p>Make sure the <var>MaxConnections</var> setting is set high enough to handle the mail from all the servers without refusing connections.</p> <h2>TRANSPARENT PROXY FEATURE</h2>
<p>A transparent proxy is a configuration on a gateway that routes certain types of traffic through a proxy server without any changes on the client computers. <code>proxsmtpd</code> has support for transparent proxying of SMTP traffic by enabling the <var>TransparentProxy</var> setting. This type of setup usually involves firewall rules which redirect traffic to <code>proxsmtpd</code> and the setup varies from OS to OS. The SMTP traffic will be forwarded to it's original destination after being scanned.</p>
<p>Note that some features (such as SSL/TLS) will not be available when going through the transparent proxy.</p>
<p>Make sure that the <var>MaxConnections</var> setting is set high enough for your transparent proxying. Because <code>proxsmtpd</code> is not being used as a filter inside a queue, which usually throttles the amount of email going through, this setting may need to be higher than usual.</p> <h2>SECURITY</h2>
<p>There's no reason to run this daemon as root. It is meant as a filter and should listen on a high TCP port.</p>
<p>Care should be taken with the directory that <code>proxsmtpd</code> writes its temporary files to. In order to be secure, it should not be a world writeable location. Specify the directory using the <var>TempDirectory</var> setting.</p>
<p>Make sure you understand the issues involved with escaping external data. The environment variables such as <var>SENDER</var> or <var>RECIPIENTS</var> need to be treated with care.</p>
<p>If running <code>proxsmtpd</code> on a publicly accessible IP address or without a firewall please be sure to understand all the possible security issues. This is especially true if the loopback feature is used (see above).</p> <h2>SEE ALSO</h2>
<p>proxsmtpd.conf(5)</p> <h2>AUTHOR</h2>
<p>Stef Walter ⟨stef@memberwebs.com⟩</p>
