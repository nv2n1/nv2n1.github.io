---
title: "ipsvd(7)"
name: "ipsvd"
section: "7"
letter: "i"
url: "/docs/linux/man/7-ipsvd/"
description: "ipsvd – Internet protocol service daemon"
---

<p>ipsvd – Internet protocol service daemon</p> <h2>SYNOPSIS</h2>
<pre><code>ipsvd [-hp] [-l name] [-u user] [-i dir|-x cdb] [-t sec] host port prog</code></pre><h2>DESCRIPTION</h2>
<p>An implementation of an internet protocol service daemon provides the command line interface as shown in SYNOPSIS above (additional options are possible), and supports pre-defined instructions for handling connections through files in a instructions directory, and through a constant database, as described in <b>ipsvd-instruct</b>(5).</p>
<p>Currently there are two implementations of an internet protocol service daemon: a TCP/IP service daemon, <b>tcpsvd</b>(8), and an UDP/IP service daemon, <b>udpsvd</b>(8). More internet protocol service daemons may appear in the future.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-i <i>dir</i></b></dt> 
<dd>read instructions for handling new connections from the instructions directory <i>dir</i>. See <b>ipsvd-instruct</b>(5) for details.</dd> 
<dt><b>-x <i>cdb</i></b></dt> 
<dd>read instructions for handling new connections from the constant database <i>cdb</i>. The constant database normally is created from an instructions directory by running <b>ipsvd-cdb</b>(8).</dd> 
<dt><b>-t <i>sec</i></b></dt> 
<dd>timeout. This option only takes effect if the -i option is given. While checking the instructions directory, check the time of last access of the file that matches the clients address or hostname if any, discard and remove the file if it wasn't accessed within the last <i>sec</i> seconds; <b>ipsvd</b> does not discard or remove a file if the user's write permission is not set, for those files the timeout is disabled. Default is 0, which means that the timeout is disabled.</dd> 
<dt><b>-l <i>name</i></b></dt> 
<dd>local hostname. Do not look up the local hostname in DNS, but use <i>name</i> as hostname.</dd> 
<dt><b>-u <i>[:]user[:group]</i></b></dt> 
<dd>drop permissions. Set uid and gid to the <i>user</i>'s uid and gid, as found in <i>/etc/passwd</i>, before running <i>prog</i>. If <i>user</i> is followed by a colon and a <i>group</i>, set the gid to <i>group</i>'s gid, as found in <i>/etc/group</i>, instead of <i>user</i>'s gid. If <i>group</i> consists of a colon-separated list of group names, set the group ids of all listed groups. If <i>user</i> is prefixed with a colon, the <i>user</i> and all <i>group</i> arguments are interpreted as uid and gids respectively, and not looked up in the password or group file. All supplementary groups are removed.</dd> 
<dt><b>-h</b></dt> 
<dd>Look up the client's hostname in DNS.</dd> 
<dt><b>-p</b></dt> 
<dd>paranoid. After looking up the client's hostname in DNS, look up the IP addresses in DNS for that hostname, and forget about the hostname if none of the addresses match the client's IP address. You should set this option if you use hostname based instructions. The -p option implies the -h option.</dd>
</dl> <h2>SIGNALS</h2>
<p>If an <b>ipsvd</b> receives a TERM signal, it exists with 0.</p> <h2>SEE ALSO</h2>
<p>tcpsvd(8), sslsvd(8), udpsvd(8), ipsvd-instruct(5), ipsvd-cdb(8)</p>
<p>http://smarden.org/ipsvd/</p> <h2>AUTHOR</h2>
<p>Gerrit Pape &lt;pape@smarden.org&gt;</p>
