---
title: "proxsmtpd.conf(5)"
name: "proxsmtpd-conf"
section: "5"
letter: "p"
url: "/docs/linux/man/5-proxsmtpd-conf/"
description: "proxsmtpd.conf – the configuration file for proxsmtpd(8)"
---

<p><code>proxsmtpd.conf</code> – the configuration file for proxsmtpd(8)</p> <h2>DESCRIPTION</h2>
<p>proxsmtpd(8) reads a configuration file when starting up. The location of the file is dependent on how you compiled proxsmtp but it should usually be in either the /usr/local/etc/ or /etc/ directories. If proxsmtpd(8) does not find its configuration file it'll print a warning when it starts up along with the location it's expecting to find it in. You can also specify a different location for a config file by passing the <code>-f</code> argument to proxsmtpd(8)</p>
<p>The settings are specified one per line. The setting names come first, followed by a colon and then the value. Comments start with the '#' character on a line of their own. Whitespace is ignored at the beginning of line, end of line and around the colons.</p>
<p>A sample configuration file can be found in the doc/ directory of the proxsmtp distribution.</p> <h2>SETTINGS</h2>
<p>The various settings are as follows:</p>
<dl> 
<dt><var>FilterCommand</var></dt> 
<dd>This is the command used to filter email through. If not specified then no filtering will be done. Specify all the arguments the command needs as you would on a command-line. <p>[ Default: no filtering ]</p> </dd> 
<dt><var>FilterTimeout</var></dt> 
<dd>The amount of time in seconds to wait for the <var>FilterCommand</var> to process email data. <p>[ Default: 30 seconds ]</p> </dd> 
<dt><var>FilterReject</var></dt> 
<dd>The rejection message used when <var>FilterType</var> is set to 'reject'. <p>[ Default: 530 Email Rejected ]</p> </dd> 
<dt><var>FilterType</var></dt> 
<dd>When set to 'pipe' the email data is piped through the <var>FilterCommand</var> using standard in and standard out. When set to 'file' the email data is saved to a file and the file name is passed to the <var>FilterCommand</var> using the <var>EMAIL</var> environment variable. <p>When set to 'reject' then email is immediately rejected using message defined by the <var>FilterReject</var> option.</p> <p>[ Default: pipe ]</p> </dd> 
<dt><var>Header</var></dt> 
<dd>A header to add to scanned messages. Put an empty value to suppress adding a header. You can include the following special formatting characters in the string to include special values: <dl> 
<dt><var>%i</var></dt> 
<dd>Client IP Address</dd> 
<dt><var>%l</var></dt> 
<dd>Local IP Address</dd> 
<dt><var>%d</var></dt> 
<dd>Current Date</dd> </dl> <p>You can also include the standard \r or \n escapes.</p> <p>[ Optional ]</p> </dd> 
<dt><var>KeepAlives</var></dt> 
<dd>On slow connections the server will sometimes timeout before proxsmtpd(8) is finished filtering the file. This option sends NOOP's to the server to keep the connection alive. Specify the number of seconds, or 0 to disable. <p>[ Default: 0 ]</p> </dd> 
<dt><var>Listen</var></dt> 
<dd>The address and port to listen for SMTP connections on. See syntax of addresses below. <p>[ Default: port 10025 on all local IP addresses ]</p> </dd> 
<dt><var>MaxConnections</var></dt> 
<dd>Specifies the maximum number of connections to accept at once. <p>[ Default: 64 ]</p> </dd> 
<dt><var>OutAddress</var></dt> 
<dd>The address of the SMTP server to send email to once it's been scanned. See syntax of addreses below. <p>[ Required ]</p> </dd> 
<dt><var>Skip</var></dt> 
<dd>Whether to skip certain kinds of connections or email from running through the filter. Specify 'authenticated' to skip SMTP authenticated connections. <p>[ Optional ]</p> </dd> 
<dt><var>TempDirectory</var></dt> 
<dd>The directory to write temp files to. <p>[ Default: /tmp ]</p> </dd> 
<dt><var>TimeOut</var></dt> 
<dd>The number of seconds to wait while reading data from network connections. <p>[ Default: 180 seconds ]</p> </dd> 
<dt><var>TransparentProxy</var></dt> 
<dd>Setting this option to 'client' enables transparent proxy support, which allows you to route all SMTP traffic that's going through a gateway through proxsmtp which will then send it on to its final destination. This setup usually involves firewall rules which redirect traffic to proxsmtp, and the setup varies from OS to OS. <p>Specify 'full' to enable a true transparent proxy where neither the client or server are aware of the proxy by way of the packet headers. This setup usually involves routers to redirect traffic to proxsmtp, and the setup varies from OS to OS.</p> <p>[ Default: off ]</p> </dd> 
<dt><var>User</var></dt> 
<dd>The user to run as. If this option is specified then proxsmtpd(8) must be started as root. It will then drop root privileges and run as the specified user. The user can either be a name or a numerical user id. <p>[ Optional ]</p> </dd> 
<dt><var>XClient</var></dt> 
<dd>Send an XCLIENT command to the receiving server. This is useful for forwarding client addresses and connection info to servers that support this feature. <p>[ Default: off ]</p> </dd>
</dl> <h2>ADDRESSES</h2>
<p>Addresses can be specified in multiple formats:</p>
<ul> <li>Unix local addresses can be specified by specifying their full path. (ie: '/var/run/socket').</li> <li>IP addresses can be specified using dotted notation with a colon before the port number (ie: '127.0.0.1:3310').</li> <li>IPv6 addresses are implemented but disabled. The code needs testing.</li>
</ul> <h2>SEE ALSO</h2>
<p>proxsmtpd(8)</p> <h2>AUTHOR</h2>
<p>Stef Walter ⟨stef@memberwebs.com⟩</p>
