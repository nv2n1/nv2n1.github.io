---

title: "hydra(1)"
name: "hydra"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hydra/"
description: "hydra – a very fast network logon cracker which support many different services"
---

<p> hydra &#8211; a very fast network logon cracker which support many different services</p>
<h2>SYNOPSIS</h2>
<p> <code>hydra</code><br/>
&nbsp;[[[-l LOGIN|-L FILE]&nbsp;[-p PASS|-P FILE|-x OPT]]&nbsp;|&nbsp;[-C FILE]]&nbsp;[-e nsr]<br/>
&nbsp;[-u]&nbsp;[-f]&nbsp;[-F]&nbsp;[-M FILE]&nbsp;[-o FILE]&nbsp;[-t TASKS]&nbsp;[-w TIME]&nbsp;[-W TIME]<br/>
&nbsp;[-s PORT]&nbsp;[-S]&nbsp;[-4/6]&nbsp;[-vV]&nbsp;[-d]<br/>
&nbsp;server service&nbsp;[OPTIONAL_SERVICE_PARAMETER] </p>
<h2>DESCRIPTION</h2>
<p> Hydra is a parallized login cracker which supports numerous protocols to attack. New modules are easy to add, beside that, it is flexible and very fast. </p>
<p> This tool gives researchers and security consultants the possiblity to show how easy it would be to gain unauthorized access from remote to a system. </p>
<p> Currently this tool supports:<br/>
&nbsp;AFP, Cisco AAA, Cisco auth, Cisco enable, CVS, Firebird, FTP, FTPS,&nbsp;<br/>
&nbsp;HTTP-FORM-GET, HTTP-FORM-POST, HTTP-GET, HTTP-HEAD, HTTP-PROXY,<br/>
&nbsp;HTTP-PROXY-URLENUM, ICQ, IMAP, IRC, LDAP2, LDAP3, MS-SQL, MYSQL, NCP, NNTP,<br/>
&nbsp;Oracle, Oracle-Listener, Oracle-SID, PC-Anywhere, PCNFS, POP3, POSTGRES,<br/>
&nbsp;RDP, REXEC, RLOGIN, RSH, SAP/R3, SIP, SMB, SMTP, SMTP-Enum, SNMP,<br/>
&nbsp;SOCKS5, SSH(v1 and v2), SSHKEY, Subversion, Teamspeak&nbsp;(TS2), Telnet,<br/>
&nbsp;VMware-Auth, VNC and XMPP.<br/>
&nbsp;For most protocols, SSL mode is available&nbsp;(e.g. https-get, ftp-ssl, etc.)<br/>
&nbsp;If not all necessary libraries are found during compile time, your<br/>
&nbsp;available services will be less. Type&nbsp;&quot;hydra&quot;&nbsp;to see what is available.</p>
<h2>Options</h2>
<dl>
<dt><code>target</code></dt>
<dd> a target to attack, can be an IPv4 address, IPv6 address or DNS name.</dd>
<dt><code>service</code></dt>
<dd> a service to attack, see the list of protocols available</dd>
<dt><code>OPTIONAL SERVICE PARAMETER</code></dt>
<dd> Some modules have optional or mandatory options. type &quot;hydra -U &lt;servicename&gt;&quot;<br/>
&nbsp;to get help on on the options of a service.</dd>
<dt><code>-R </code></dt>
<dd> restore a previously aborted session. Requires a hydra.restore file was written. No other options are allowed when using -R</dd>
<dt><code>-S</code></dt>
<dd> connect via SSL</dd>
<dt><code>-s PORT</code></dt>
<dd> if the service is on a different default port, define it here</dd>
<dt><code>-l LOGIN</code></dt>
<dd> or -L FILE login with LOGIN name, or load several logins from FILE</dd>
<dt><code>-p PASS</code></dt>
<dd> or -P FILE try password PASS, or load several passwords from FILE</dd>
<dt><code>-x min:max:charset</code></dt>
<dd> generate passwords from min to max length. charset can contain 1<br/>
&nbsp;for numbers, a for lowcase and A for upcase characters.<br/>
&nbsp;Any other character is added is put to the list.&nbsp;<br/>
Example: 1:2:a1%.<br/>
The generated passwords will be of length 1 to 2 and contain<br/>
lowcase letters, numbers and/or percent signs and dots.</dd>
<dt><code>-e nsr</code></dt>
<dd> additional checks, &quot;n&quot; for null password, &quot;s&quot; try login as pass, &quot;r&quot; try the reverse login as pass</dd>
<dt><code>-C FILE</code></dt>
<dd> colon separated &quot;login:pass&quot; format, instead of -L/-P options</dd>
<dt><code>-u</code></dt>
<dd> by default Hydra checks all passwords for one login and then tries the next login. This option loops around the passwords, so the first password is tried on all logins, then the next password.</dd>
<dt><code>-f</code></dt>
<dd> exit after the first found login/password pair (per host if -M)</dd>
<dt><code>-F</code></dt>
<dd> exit after the first found login/password pair for any host (for usage with -M)</dd>
<dt><code>-M FILE</code></dt>
<dd> server list for parallel attacks, one entry per line</dd>
<dt><code>-o FILE</code></dt>
<dd> write found login/password pairs to FILE instead of stdout</dd>
<dt><code>-t TASKS</code></dt>
<dd> run TASKS number of connects in parallel (default: 16)</dd>
<dt><code>-w TIME</code></dt>
<dd> defines the max wait time in seconds for responses (default: 32)</dd>
<dt><code>-W TIME</code></dt>
<dd> defines a wait time between each connection a task performs. This usually only makes sense if a low task number is used, .e.g -t 1</dd>
<dt><code>-4 / -6 </code></dt>
<dd> prefer IPv4 (default) or IPv6 addresses</dd>
<dt><code>-v / -V </code></dt>
<dd> verbose mode / show login+pass combination for each attempt <code>-d</code> debug mode</dd>
<dt><code>-h, --help</code></dt>
<dd> Show summary of options.</dd></dl>
<h2>SEE ALSO</h2>
<p> <code><a href="/docs/linux/man/1-xhydra/">xhydra</a></code>(1), <code><a href="/docs/linux/man/1-pw-inspector/">pw-inspector</a></code>(1).<br/>
 The programs are documented fully by van Hauser &lt;vh [at] thc.org&gt;</p>
<h2>AUTHOR</h2>
<p> hydra was written by van Hauser / THC &lt;vh [at] thc.org&gt; </p>
<p> This manual page was written by Daniel Echeverry &lt;epsilon77 [at] gmail.com&gt;, for the Debian project (and may be used by others). </p>
