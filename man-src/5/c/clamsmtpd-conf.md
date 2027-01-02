---
title: "clamsmtpd.conf(5)"
name: "clamsmtpd-conf"
section: "5"
letter: "c"
url: "/docs/linux/man/5-clamsmtpd-conf/"
description: "clamsmtpd.conf – the configuration file for clamsmtpd(8)"
---

<p><code>clamsmtpd.conf</code> – the configuration file for clamsmtpd(8)</p> <h2>DESCRIPTION</h2>
<p>clamsmtpd(8) reads a configuration file when starting up. The location of the file is dependent on how you compiled clamsmtp but it should usually be in either the /usr/local/etc/ or /etc/ directories. If clamsmtpd(8) does not find its configuration file it'll print a warning when it starts up along with the location it's expecting to find it in. You can also specify a different location for a config file by passing the <code>-f</code> argument to clamsmtpd(8)</p>
<p>The settings are specified one per line. The setting names come first, followed by a colon and then the value. Comments start with the '#' character on a line of their own. Whitespace is ignored at the beginning of line, end of line and around the colons.</p>
<p>A sample configuration file can be found in the doc/ directory of the clamsmtp distribution.</p> <h2>SETTINGS</h2>
<p>The various settings are as follows:</p>
<dl> 
<dt><var>Action</var></dt> 
<dd>This option controls what clamsmtpd(8) does when it finds a virus. The options are: <dl> 
<dt><var>bounce</var></dt> 
<dd>Bounce the email. In most cases this is not a good idea since many viruses spoof sender addresses.</dd> 
<dt><var>drop</var></dt> 
<dd>Silently drop the email. Recommended.</dd> 
<dt><var>pass</var></dt> 
<dd>Pass on the email. Inserts an 'X-Virus-Infected' header.</dd> </dl> <p>[ Default: drop ]</p> </dd> 
<dt><var>ClamAddress</var></dt> 
<dd>Specifies the address to connect to <a href="/docs/linux/man/8-clamd/">clamd</a>(8) on. See syntax of addresses below. <p>[ Default: /var/run/clamav/clamd ]</p> </dd> 
<dt><var>Header</var></dt> 
<dd>A header to add to scanned messages. Put an empty value to suppress adding a header. You can include the following special formatting characters in the string to include special values: <dl> 
<dt><var>%i</var></dt> 
<dd>Client IP Address</dd> 
<dt><var>%l</var></dt> 
<dd>Local IP Address</dd> 
<dt><var>%d</var></dt> 
<dd>Current Date</dd> </dl> <p>You can also include the standard \r or \n escapes.</p> <p>[ Default: 'X-Virus-Scanned: ClamAV using ClamSMTP' ]</p> </dd> 
<dt><var>KeepAlives</var></dt> 
<dd>On slow connections the server will sometimes timeout before clamsmtpd(8) is finished scanning the file. This option sends NOOP's to the server to keep the connection alive. Specify the number of seconds, or 0 to disable. <p>[ Default: 0 ]</p> </dd> 
<dt><var>Listen</var></dt> 
<dd>The address and port to listen for SMTP connections on. See syntax of addresses below. <p>[ Default: port 10025 on all local IP addresses ]</p> </dd> 
<dt><var>PidFile</var></dt> 
<dd>Specifies a location for the a process id file to be written to. This file contains the process id of <code>clamsmtpd.conf</code> and can be used to stop the daemon. If the <code>-p</code> argument is passed on the command line, then this setting will be ignored. <p>[ Default: none ]</p> </dd> 
<dt><var>Quarantine</var></dt> 
<dd>Quarantine files that contain viruses by leaving them in the <var>TempDirectory</var> directory. The file names look like this (where X is a random character or number): virus.XXXXXX <p>[ Default: off ]</p> </dd> 
<dt><var>MaxConnections</var></dt> 
<dd>Specifies the maximum number of connections to accept at once. <a href="/docs/linux/man/8-clamd/">clamd</a>(8) also needs to be setup to accept at least this number of connections. <p>[ Default: 64 ]</p> </dd> 
<dt><var>OutAddress</var></dt> 
<dd>The address of the SMTP server to send email to once it's been scanned. See syntax of addreses below. <p>[ Required ]</p> </dd> 
<dt><var>TempDirectory</var></dt> 
<dd>The directory to write temp files to. This directory needs to be accessible to both <a href="/docs/linux/man/8-clamd/">clamd</a>(8) and clamsmtpd(8) <p>[ Default: /tmp ]</p> </dd> 
<dt><var>TimeOut</var></dt> 
<dd>The number of seconds to wait while reading data from network connections. <p>[ Default: 180 seconds ]</p> </dd> 
<dt><var>TransparentProxy</var></dt> 
<dd>This option enables transparent proxy support, which allows you to route all SMTP traffic that's going through a gateway through clamsmtp which will then send it on to its final destination. This setup usually involves firewall rules which redirect traffic to clamsmtp, and the setup varies from OS to OS. <p>[ Default: off ]</p> </dd> 
<dt><var>User</var></dt> 
<dd>The user to run as. If this option is specified then clamsmtpd(8) must be started as root. It will then drop root privileges and run as the specified user. The user can either be a name or a numerical user id. <p>[ Optional ]</p> </dd> 
<dt><var>VirusAction</var></dt> 
<dd>This is a command to run when a virus is found. See the VIRUS ACTION section in clamsmtpd(8) for a discussion of this option. <p>[ Default: off ]</p> </dd> 
<dt><var>XClient</var></dt> 
<dd>Send an XCLIENT command to the receiving server. This is useful for forwarding client addresses and connection info to servers that support this feature. <p>[ Default: off ]</p> </dd>
</dl> <h2>ADDRESSES</h2>
<p>Addresses can be specified in multiple formats:</p>
<ul> <li>Unix local addresses can be specified by specifying their full path. (ie: '/var/run/clamav/clamd').</li> <li>IP addresses can be specified using dotted notation with a colon before the port number (ie: '127.0.0.1:3310').</li> <li>IPv6 addresses are implemented but disabled. The code needs testing.</li>
</ul> <h2>SEE ALSO</h2>
<p>clamsmtpd(8)</p> <h2>AUTHOR</h2>
<p>Stef Walter ⟨stef@memberwebs.com⟩</p>
