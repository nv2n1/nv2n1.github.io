---
title: "udpsvd(8)"
name: "udpsvd"
section: "8"
letter: "u"
url: "/docs/linux/man/8-udpsvd/"
description: "udpsvd – UDP/IP service daemon"
---

<p>udpsvd – UDP/IP service daemon</p> <h2>SYNOPSIS</h2>
<pre><code>udpsvd [-hpvv] [-u user] [-l name] [-i dir|-x cdb] [-t sec] host port prog</code></pre><h2>DESCRIPTION</h2>
<p><b>udpsvd</b> creates an UDP/IP socket, binds it to the address <i>host</i>:<i>port</i>, and listens on the socket for incoming datagrams.</p>
<p>If a datagram is available on the socket, <b>udpsvd</b> conditionally starts a program, with standard input reading from the socket, and standard output redirected to standard error, to handle this, and possibly more datagrams. <b>udpsvd</b> does not start the program if another program that it has started before still is running. If the program exits, <b>udpsvd</b> again listens to the socket until a new datagram is available. If there are still datagrams available on the socket, the program is restarted immediately.</p>
<p><b>udpsvd</b> optionally checks for special intructions depending on the IP address or hostname of the client sending the datagram which not yet was handled by a running program, see <b>ipsvd-instruct</b>(5) for details.</p> <h3>ATTENTION:</h3>
<p>UDP is a connectionless protocol. Most programs that handle user datagrams, such as <b>talkd</b>(8), keep running after receiving a datagram, and process subsequent datagrams sent to the socket until a timeout is reached. <b>udpsvd</b> only checks special instructions for a datagram that causes a startup of the program; not if a program handling datagrams already is running. It doesn't make much sense to restrict access through special instructions when using such a program.</p>
<p>On the other hand, it makes perfectly sense with programs like <b>tftpd</b>(8), that fork to establish a separate connection to the client when receiving the datagram. In general it's adequate to set up special instructions for programs that support being run by tcpwrapper.</p> <h2>OPTIONS</h2>
<dl> 
<dt><i>host</i></dt> 
<dd><i>host</i> either is a hostname, or a dotted-decimal IP address, or 0. If <i>host</i> is 0, <b>udpsvd</b> accepts datagrams to any local IP address.</dd> 
<dt><i>port</i></dt> 
<dd><b>udpsvd</b> accepts datagrams to <i>host</i>:<i>port</i>. <i>port</i> may be a name from /etc/services or a number.</dd> 
<dt><i>prog</i></dt> 
<dd><i>prog</i> consists of one or more arguments. <b>udpsvd</b> normally runs <i>prog</i> to handle a datagram, and possibly more, that is sent to the socket, if there is no program that was started before by <b>udpsvd</b> still running and handling datagrams.</dd> 
<dt><b>-i <i>dir</i></b></dt> 
<dd>read instructions for handling new connections from the instructions directory <i>dir</i>. See <b>ipsvd-instruct</b>(5) for details.</dd> 
<dt><b>-x <i>cdb</i></b></dt> 
<dd>read instructions for handling new connections from the constant database <i>cdb</i>. The constant database normally is created from an instructions directory by running <b>ipsvd-cdb</b>(8).</dd> 
<dt><b>-t <i>sec</i></b></dt> 
<dd>timeout. This option only takes effect if the -i option is given. While checking the instructions directory, check the time of last access of the file that matches the clients address or hostname if any, discard and remove the file if it wasn't accessed within the last <i>sec</i> seconds; <b>udpsvd</b> does not discard or remove a file if the user's write permission is not set, for those files the timeout is disabled. Default is 0, which means that the timeout is disabled.</dd> 
<dt><b>-l <i>name</i></b></dt> 
<dd>local hostname. Do not look up the local hostname in DNS, but use <i>name</i> as hostname. By default <b>udpsvd</b> looks up the local hostname once at startup.</dd> 
<dt><b>-u <i>[:]user[:group]</i></b></dt> 
<dd>drop permissions. Set uid and gid to the <i>user</i>'s uid and gid, as found in <i>/etc/passwd</i>, before running <i>prog</i>. If <i>user</i> is followed by a colon and a <i>group</i>, set the gid to <i>group</i>'s gid, as found in <i>/etc/group</i>, instead of <i>user</i>'s gid. If <i>group</i> consists of a colon-separated list of group names, set the group ids of all listed groups. If <i>user</i> is prefixed with a colon, the <i>user</i> and all <i>group</i> arguments are interpreted as uid and gids respectively, and not looked up in the password or group file. All supplementary groups are removed.</dd> 
<dt><b>-h</b></dt> 
<dd>Look up the client's hostname in DNS.</dd> 
<dt><b>-p</b></dt> 
<dd>paranoid. After looking up the client's hostname in DNS, look up the IP addresses in DNS for that hostname, and forget the hostname if none of the addresses match the client's IP address. You should set this option if you use hostname based instructions. The -p option implies the -h option.</dd> 
<dt><b>-v</b></dt> 
<dd>verbose. Print verbose messages to standard output.</dd> 
<dt><b>-vv</b></dt> 
<dd>more verbose. Print more verbose messages to standard output.</dd>
</dl> <h2>SEE ALSO</h2>
<p>ipsvd(7), tcpsvd(8), sslsvd(8), ipsvd-instruct(5), ipsvd-cdb(8)</p>
<p>http://smarden.org/ipsvd/</p> <h2>AUTHOR</h2>
<p>Gerrit Pape &lt;pape@smarden.org&gt;</p>
