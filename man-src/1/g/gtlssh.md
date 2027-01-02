---
title: "gtlssh(1)"
name: "gtlssh"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gtlssh/"
description: "gtlssh – Shell connection over TLS"
---

<p>gtlssh – Shell connection over TLS</p>
 <h2>SYNOPSIS</h2>
<pre><code>gtlssh [options] &lt;host&gt; [&lt;program&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>gtlssh</b> program connects to a remote server, authenticates the remote server using SSL, then authenticates itself with the server.</p>
<p><b>gtlsshd</b> will attempt an SCTP connection first, and fall back to TCP if that doesn't work.</p> <h2>WINDOWS HACKS</h2>
<p>See &quot;WINDOWS HACKS&quot; in the gtlssh-keygen.1 man page for information about special windows configuration.</p> <h2>OPTIONS</h2>
<dl> 
<dt><i>-p|--port port</i></dt> 
<dd>Use the given port instead of the default port.</dd> 
<dt><i>-i|--keyfile file</i></dt> 
<dd>Use the given file for the key instead of the default. If you specify this, the certfile will be the same name ending in .crt, unless you specify it explicitly.</dd> 
<dt><i>--certfile file</i></dt> 
<dd>Set the certificate to use.</dd> 
<dt><i>--cadir directory</i></dt> 
<dd>Set the directory that holds the certificate authority used to authenticate the server.</dd> 
<dt><i>-e|--escchar char</i></dt> 
<dd>Specify a character to use for the escape character. Setting it to -1 disables the escape character. This can either be a decimal or hexadeximal number or ^x to set a control character. By default it is ^\ if io1 is the default and stdin is a tty, or disabled otherwise. See ESCAPES below for more details on the escape character. Only handled on io1.</dd> 
<dt><i>-r|--telnet</i></dt> 
<dd>Do telnet processing with RFC2217 handling.</dd> 
<dt><i>--nosctp</i></dt> 
<dd>Disable SCTP support. It is disabled by default.</dd> 
<dt><i>--sctp</i></dt> 
<dd>Enable SCTP support.</dd> 
<dt><i>--notcp</i></dt> 
<dd>Disable TCP support</dd> 
<dt><i>--transport &lt;connecter&gt;</i></dt> 
<dd>Instead of using SCTP or TCP, use the given gensio connecter for transport. In this case, the <b>host</b> is required but the hostname part is ignored. This is so the username can be set, if required.</dd> 
<dt><i>-m|--mdns</i></dt> 
<dd>Look up the name using mDNS. This will fetch then IP address, IPv4 or IPv6, the port number and whether telnet is required and make the connection</dd> 
<dt><i>--mdns-type</i></dt> 
<dd>Set the type used for the lookup. See the gmdns(1) man page under 'STRING VALUES FOR QUERIES' for detail on how to do regex, glob, etc.</dd> 
<dt><i>--nomux</i></dt> 
<dd>Don't use a mux gensio. This may cause issues with gtlsshd, but is useful in some cases for talking with ser2net with no mux support.</dd> 
<dt><i>--nointeractive</i></dt> 
<dd>Not an interactive login, for programs and such. Do not prompt for passwords or do any other interactive operations.</dd> 
<dt><i>--nointeractive-pw</i></dt> 
<dd>If nointeractive is set, allow for prompting for a password on the console. You will only get one time to enter the password correctly.</dd> 
<dt><i>--privileged</i></dt> 
 
<dt>When logging onto a Windows server, don't drop privileges on a</dt> 
<dd>privileged account. Normally you are logged in and run as a normal user (with a privileged linked token), this will allow you just run privileged. Requires --allow-root on the server. <i>-L &lt;accept addr&gt;:&lt;connect addr&gt;</i> Listen at the <i>&lt;accept addr&gt;</i> on the local machine, and if a connection comes in forward it to the &lt;connect addr&gt; from the remote machine on the gtlssh connection. A local address is in the form <i>[&lt;bind addr&gt;:][sctp|tcp,]port</i> or <i>&lt;unix socket path&gt;.</i> Remote addresses are in the form <i>&lt;hostname&gt;:[sctp|tcp,]port</i> or <i>&lt;unix socket path&gt;.</i> If a name begins with '/' it is a unix socket path. <i>&lt;hostname&gt;</i> and <i>&lt;bindaddr&gt;</i> are standard internet names or addresses.</dd> 
<dt><i>-R &lt;accept addr&gt;:&lt;connect addr&gt;</i></dt> 
<dd>Like -L, except the <i>&lt;accept addr&gt;</i> is on the remote machine and <i>&lt;connect addr&gt;</i> is done from the local machine.</dd> 
<dt><i>-4</i></dt> 
<dd>Do IPv4 only.</dd> 
<dt><i>-6</i></dt> 
<dd>Do IPv6 only.</dd> 
<dt><i>-d|--debug</i></dt> 
<dd>Generate debugging output. Specifying more than once increases the output.</dd> 
<dt><i>--version</i></dt> 
<dd>Print the version number and exit.</dd> 
<dt><i>-h|--help</i></dt> 
<dd>Help output  </dd>
</dl> <h2>HOST AUTHENTICATION</h2>
<p>After connecting, the host is first validated using standard SSL. The keys used for validation are in $HOME/.gtlssh/server_certs by default. If the given key is not recognized, the user is prompted with the certificate fingerprint asking if the user wants to accept the certificate.</p>
<p>If the user accepts the certificate, then it is added into the default directory. If not, the connection is terminated.</p>
<p>Certificates are stored in the form &quot;&lt;hostname&gt;,&lt;port&gt;.crt&quot; and &quot;&lt;ipaddress&gt;,&lt;port&gt;.crt&quot;. Both are created for a connection (unless connecting with an IP address). A connection is verified as matching both entries, if the certificate in the file does not match the certificate from the remote end, the connection is terminated and the user informed.</p>
 <h2>USER AUTHENTICATION</h2>
<p>If host authentication succeeds, <b>gtlssh</b> authenticates itself with a key and certificate. These files are fetch by default from $HOME/.gtlssh/keycerts in the form &lt;host&gt;[,&lt;port&gt;].key and &lt;host&gt;[,&lt;port&gt;].crt. If the form with the host and port exists, that is taken. Otherwise if the form with just the host exists, it is taken. Otherwise it defaults to $HOME/.gtlssh/default.key and $HOME/.gttlssh/default.crt.</p>
<p>The remote end looks in $HOME/.gtlssh/allowed_certs for the certificate. If the remote end does not have the certificate presented, then password authentication is tried.</p>
 <h2>ITERACTIVE MODE</h2>
<p>If the stdin for <b>gtlssh</b> is a tty and no program is given to run, then the login is an interactive login. Any sort of delay in I/O processing is disabled, and the local terminal is used for I/O and it is put into raw mode</p>
<p>In non-interactive mode, the local side uses stdio for local I/O and I/O processing delay on the network side is not disabled. This is useful for programs transferring data over the connection.</p>
 <h2>ESCAPES</h2>
<p>If the escape character is received from the user, the character is not transferred and the program waits for another character. If the other character is also the escape character, a single escape character is sent. If the other character is not recognized as a valid escape, it is ignore and not transferred. Upper and lower case are equivalent.</p>
<p>Escape characters are:</p>
<dl> 
<dt><b>q</b></dt> 
<dd>Quit the program.</dd> 
<dt><b>b</b></dt> 
<dd>Send a break to io2. Ignored if io2 does not support break.</dd> 
<dt><b>d</b></dt> 
<dd>Dump serial data for io2. Ignored if io2 is not a RFC2217 capable.</dd> 
<dt><b>s</b></dt> 
<dd>Set the serial port (baud) rate for io2. Ignored if io2 is not RFC2177 capable. After this, the serial port speed must be typed, terminated by a new line. Invalid speeds are ignore, use escchar-d to know if you set it right.</dd> 
<dt><b>n, o, e</b></dt> 
<dd>Set the parity on io2 to none, odd, or even. Ignored if io2 is not RFC2217 capable.</dd> 
<dt><b>7, 8</b></dt> 
<dd>Set the data size on io2 to 7 or 8 bits. Ignored if io2 is not RFC2217 capable.</dd> 
<dt><b>1, 2</b></dt> 
<dd>Set the number of stop bits to 1 or 2 on io2 bits. Ignored if io2 is not RFC2217 capable.  </dd>
</dl> <h2>SEE ALSO</h2>
<p>gensio(5), gtlsshd(1), gtlssh-keygen(1), gmdns(1)</p>
 <h2>KNOWN PROBLEMS</h2>
<p>None.</p>
 <h2>AUTHOR</h2>
<p>Corey Minyard &lt;minyard@acm.org&gt;</p>
