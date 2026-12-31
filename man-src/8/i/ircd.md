---
title: "ircd(8)"
name: "ircd"
section: "8"
letter: "i"
url: "/docs/linux/man/8-ircd/"
description: "ircd – The Internet Relay Chat Program Server"
---

<p>ircd – The Internet Relay Chat Program Server</p> <h2>SYNOPSIS</h2>
<dl> 
<dt><b>ircd</b></dt> 
<dd>[ <b>-abciqst</b> ] [ <b>-f</b><i> configfile</i> ] [ <b>-x</b><i> debuglevel</i> ] [ <b>-h</b><i> hostname</i> ] [ <b>-T</b> [ tunefile ] ] [ <b>-p</b><i> mode</i> ]</dd> 
<dt><b>ircd</b></dt> 
<dd><b>-v</b></dd>
</dl><h2>DESCRIPTION</h2>
<p><i>ircd</i> is the server (daemon) program for the Internet Relay Chat Program. The <i>ircd</i> is a server in that its function is to &quot;serve&quot; the client program <i>irc(1)</i> with messages and commands. All commands and user messages are passed directly to the <i>ircd</i> for processing and relaying to other ircd sites. The <i>irc(1)</i> program depends upon there being an <i>ircd</i> server running somewhere (either on your local UNIX site or a remote ircd site) so that it will have somewhere to connect to and thus allow the user to begin talking to other users.</p>
<p><i>ircd</i> will reread its configuration file whenever it received a hangup signal, SIGHUP.</p>
<p>Sending an interrupt signal to <i>ircd</i> process will cause it to restart.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b></dt> 
<dd>Instructs the server to automatically die off if it loses all it's clients.</dd> 
<dt><b>-b</b></dt> 
<dd>If the ircd.tune file is corrupted, by default the server will not start. This option will make the server start anyways, with the default values (ignoring the corrupted file).</dd> 
<dt><b>-c</b></dt> 
<dd>This flag must be given if you are running ircd from <i>/dev/console</i> or any other situation where fd 0 isnt a tty and you want the server to fork off and run in the background. This needs to be given if you are starting <i>ircd</i> from an <i>rc</i> (such as <i>/etc/rc.local</i>) file.</dd> 
<dt><b>-i</b></dt> 
<dd>The server was started by inetd and it should start accepting connections from standard input. The following inetd.conf-line could be used to start up ircd automatically when needed:</dd> 
<dt><b>ircd stream tcp wait irc /etc/ircd ircd -i</b></dt> 
<dd> <p>allows inetd to start up ircd on request.</p> </dd> 
<dt><b>-q</b></dt> 
<dd>Using this option stops the server from doing DNS lookups on all the servers in your <i>ircd.conf</i> file when it boots. This can take a lengthy amount of time if you have a large number of servers and they are not all close by.</dd> 
<dt><b>-s</b></dt> 
<dd>When this option is specified, <i>iauth</i> will not be started. This means that the IRC daemon will perform &quot;ident lookups&quot; (RFC 1413) internally to attempt to authenticate incoming connections. No other authentication mechanism will be used.</dd> 
<dt><b>-t</b></dt> 
<dd>Instructs the server to direct debugging output to standard output and to not fork nor detach from terminal.</dd> 
<dt><b>-f</b><i> filename</i></dt> 
<dd>Specifies the ircd.conf file to be used for this ircdaemon. The option is used to override the default ircd.conf given at compile time.</dd> 
<dt><b>-x</b><i> #</i></dt> 
<dd>Defines the debuglevel for ircd. The higher the debuglevel, the more stuff gets directed to debugging file (or standard output if -t option was used as well).</dd> 
<dt><b>-h</b><i> hostname</i></dt> 
<dd>Allows the user to manually set the server name at startup. The default name is hostname.domainname.</dd> 
<dt><b>-p</b><i> mode</i></dt> 
<dd>Specify whether the server should enable built-in protections against various type of user abuse that is commonly found on big public networks. Possible modes are <b>strict</b> (default), <b>on</b> and <b>off</b> and <b>standalone</b>. The <b>strict</b> option enables the protections, and refuses to establish a link to a server not running with this option. This is useful to force all servers on an IRC network to enable them. The <b>standalone</b> option removes split checks and disallows any server to connect.</dd> 
<dt><b>-T</b><i> tunefile</i></dt> 
<dd>Specifies the ircd.tune file to be used for this ircdaemon. The option is used to override the default ircd.tune given at compile time. If no tune file is given, reading and writing of tune file is disabled.</dd> 
<dt><b>-v</b></dt> 
<dd>This option prevents the server from starting, and dumps some information about the version instead.</dd>
</dl> <h2>If you plan to connect your <i>ircd</i> server to an existing Irc-Network,</h2>
<p>you will need to alter your local IRC CONFIGURATION FILE (typically named &quot;ircd.conf&quot;) so that it will accept and make connections to other <i>ircd</i> servers. This file contains the hostnames, Network Addresses, and sometimes passwords for connections to other ircds around the world. Because description of the actual file format of the &quot;ircd.conf&quot; file is beyond the scope of this document, please refer to the file INSTALL in the IRC source files documentation directory.</p>
<p>BOOTING THE SERVER: The <i>ircd</i> server can be started as part of the UNIX boot procedure or just by placing the server into Unix Background. Keep in mind that if it is *not* part of your UNIXES Boot-up procedure then you will have to manually start the <i>ircd</i> server each time your UNIX is rebooted. This means if your UNIX is prone to crashing or going for for repairs a lot it would make sense to start the <i>ircd</i> server as part of your UNIX bootup procedure. In some cases the <i>irc(1)</i> will automatically attempt to boot the <i>ircd</i> server if the user is on the SAME UNIX that the <i>ircd</i> is supposed to be running on. If the <i>irc(1)</i> cannot connect to the <i>ircd</i> server it will try to start the server on it's own and will then try to reconnect to the newly booted <i>ircd</i> server.</p> <h2>EXAMPLE</h2> <pre>tolsun% <b>ircd</b></pre> <p>Places <i>ircd</i> into UNIX Background and starts up the server for use. Note: You do not have to add the &quot;&amp;&quot; to this command, the program will automatically detach itself from tty.</p>
 <pre>tolsun% <b>ircd -v</b>
ircd 2.9.3 AaCDEfFHiIkMsu_V1
        zlib not used
        Tue Apr 1 1997 at 20:17:50 EDT #1</pre> <p>This indicates that this binary is the version 2.9.3 of the software. AaCDEfFHiIkMsu_V1 are the compile time options which were used. This binary does not support compression of server-server links (does not use zlib) and was compiled on April the 1st.</p> <h2>COPYRIGHT</h2>
<p>(c) 1988,1989 University of Oulu, Computing Center, Finland,</p>
<p>(c) 1988,1989 Department of Information Processing Science, University of Oulu, Finland</p>
<p>(c) 1988,1989,1990,1991 Jarkko Oikarinen</p>
<p>For full COPYRIGHT see LICENSE file with IRC package.</p> <h2>FILES</h2><p> &quot;ircd.conf&quot;</p> <h2>SEE ALSO</h2>
<p>iauth(8) irc(1) ircdwatch(8)</p> <h2>BUGS</h2>
<p>None... ;-) if somebody finds one, please send mail to ircd-bugs@irc.org</p> <h2>AUTHOR</h2>
<p>Jarkko Oikarinen, currently jto@tolsun.oulu.fi, manual page written by Jeff Trim, jtrim@orion.cair.du.edu, later modified by jto@tolsun.oulu.fi.</p>
