---
title: "saned(8)"
name: "saned"
section: "8"
letter: "s"
url: "/docs/linux/man/8-saned/"
description: "saned – SANE network daemon"
---

<p>saned – SANE network daemon</p> <h2>SYNOPSIS</h2>
<pre><code>saned [ -a [ username ] ] [ -u
    username ] [ -b address ] [ -p
    port ] [ -l ] [ -D ] [ -o ] [ -d
    n ] [ -e ] [ -h ] [ -B buffer-size
    ]</code></pre><h2>DESCRIPTION</h2>
<p><b>saned</b> is the SANE (Scanner Access Now Easy) daemon that allows remote clients to access image acquisition devices available on the local host.</p>
 <h2>OPTIONS</h2>
<p><b>saned</b> recognises the following options:</p>

<dl> 
<dt><b>-a</b><i> [username]</i>, <b>--alone</b>[=<i>username]</i></dt> 
<dd>is equivalent to the combination of <b>-l -D -u</b> <i>username</i> options. However, <i>username</i> is optional and running user will only be set when specified.  </dd> 
<dt><b>-u</b><i> username</i>, <b>--user</b>=<i>username</i></dt> 
<dd>requests that <b>saned</b> drop root privileges and run as the user (and group) associated with <i>username</i> after binding.  </dd> 
<dt><b>-b</b><i> address</i>, <b>--bind</b>=<i>address</i></dt> 
<dd>tells <b>saned</b> to bind to the <i>address</i> given.  </dd> 
<dt><b>-p</b><i> port</i>, <b>--port=<i>port</i></b></dt> 
<dd>tells <b>saned</b> to listen on the <i>port</i> given. A value of 0 tells <b>saned</b> to pick an unused port. The default is the <b>sane-port (6566).</b>  </dd> 
<dt><b>-l</b>, <b>--listen</b></dt> 
<dd>requests that <b>saned</b> run in standalone daemon mode. In this mode, <b>saned</b> will listen for incoming client connections; <b>inetd</b>(8) is not required for <b>saned</b> operations in this mode.  </dd> 
<dt><b>-D</b>, <b>--daemonize</b></dt> 
<dd>will request <b>saned</b> to detach from the console and run in the background.  </dd> 
<dt><b>-n</b>, <b>--allow-network</b></dt> 
<dd>allows <b>saned</b> to use network scanners. By default this is forbidden to prevent <b>saned</b> from contacting itself. When enabled, the configuration of the <b><a href="/docs/linux/man/5-sane-net/">sane-net</a></b>(5) backend should not mention the address on which <b>saned</b> is listening.  </dd> 
<dt><b>-o</b>, <b>--once</b></dt> 
<dd>requests that <b>saned</b> exits after the first client disconnects. This is useful for debugging.  </dd> 
<dt><b>-d</b><i> n</i>, <b>--debug</b>=<i>n</i></dt> 
<dd>sets the level of <b>saned</b> debug output to <i>n</i>. When compiled with debugging enabled, this flag may be followed by a number to request more or less debug info. The larger the number, the more verbose the debug output. E.g., <b>-d128</b> will request output of all debug info. A level of 0 produces no output at all. The default value is 2.  </dd> 
<dt><b>-e</b>, <b>--stderr</b></dt> 
<dd>will divert <b>saned</b> debug output to stderr instead of the syslog default.  </dd> 
<dt><b>-B</b>, <b>--buffer-size=<i>buffer-size</i></b></dt> 
<dd>specifies the size of the read buffer used for communication with the backend in KB. Default value is 1MB.  </dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>displays a short help message.  </dd>
</dl> <h2>CONFIGURATION</h2>
<p>The <i>saned.conf</i> configuration file contains both options for the daemon and the access list.</p>
<dl> 
<dt><b>data_portrange</b> = <i>min_port</i> - <i>max_port</i></dt> 
<dd>Specify the port range to use for the data connection. Pick a port range between 1024 and 65535; don't pick a too large port range, as it may have performance issues. Use this option if your <b>saned</b> server is sitting behind a firewall. If that firewall is a Linux machine, we strongly recommend using the Netfilter <i>nf_conntrack_sane</i> module instead.</dd> 
<dt><b>data_connect_timeout</b> = <i>timeout</i></dt> 
<dd>Specify the time in milliseconds that <b>saned</b> will wait for a data connection. Without this option, if the data connection is not done before the scanner reaches the end of scan, the scanner will continue to scan past the end and may damage it depending on the backend. Specify zero to have the old behavior. The default is 4000ms.</dd>
</dl>
<p>The access list is a list of host names, IP addresses or IP subnets (CIDR notation) that are permitted to use local SANE devices. IPv6 addresses must be enclosed in brackets, and should always be specified in their compressed form. Connections from localhost are always permitted. Empty lines and lines starting with a hash mark (#) are ignored. A line containing the single character ``+'' is interpreted to match any hostname. This allows any remote machine to use your scanner and may present a security risk, so this shouldn't be used unless you know what you're doing.</p>
<p>A sample configuration file is shown below:</p>

<p># Daemon options
<br/>
data_portrange = 10000 - 10100
<br/>
# Access list
<br/>
scan-client.somedomain.firm
<br/>
# this is a comment
<br/>
192.168.0.1
<br/>
192.168.2.12/29
<br/>
[::1]
<br/>
[2001:db8:185e::42:12]/64</p>
<p>The case of the host names does not matter, so AHost.COM is considered identical to ahost.com.</p> <h2>FILES</h2>
<dl> 
<dt><i>/etc/hosts.equiv</i></dt> 
<dd>The hosts listed in this file are permitted to access all local SANE devices. Caveat: this file imposes serious security risks and its use is not recommended.</dd> 
<dt><i>/etc/sane.d/saned.conf</i></dt> 
<dd>Contains a list of hosts permitted to access local SANE devices (see also description of <b>SANE_CONFIG_DIR</b> below).</dd> 
<dt><i>/etc/sane.d/saned.users</i></dt> 
<dd>If this file contains lines of the form <p>user:password:backend</p> <p>access to the listed backends is restricted. A backend may be listed multiple times for different user/password combinations. The server uses MD5 hashing if supported by the client.</p> </dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>SANE_CONFIG_DIR</b></dt> 
<dd>This environment variable specifies the list of directories that may contain the configuration file. On *NIX systems, the directories are separated by a colon (`:'), under OS/2, they are separated by a semi-colon (`;'). If this variable is not set, the configuration file is searched in two default directories: first, the current working directory (&quot;.&quot;) and then in <i>/etc/sane.d</i>. If the value of the environment variable ends with the directory separator character, then the default directories are searched after the explicitly specified directories. For example, setting <b>SANE_CONFIG_DIR</b> to &quot;/tmp/config:&quot; would result in directories <i>tmp/config</i>, <i>.</i>, and <i>/etc/sane.d</i> being searched (in this order).  </dd>
</dl> <h2>NOTES</h2>
<p><b>saned</b> does <i>not</i> provide confidentiality when communicating with clients. If <b>saned</b> is exposed directly on the network, other users may be able to intercept scanned images, or learn passwords for connecting to <b>saned</b>, with little effort. Client systems should connect to <b>saned</b> through a secure tunnel to the server instead.</p>
<p><b>saned</b> is not a trusted program and should not run with root privileges.</p>
<p>Refer to <i>/usr/share/doc/libsane/saned/saned.install.md</i> for details on configuring <b>saned</b> as a service.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-sane/">sane</a></b>(7), <b><a href="/docs/linux/man/1-scanimage/">scanimage</a></b>(1), <b>xscanimage</b>(1), <b><a href="/docs/linux/man/1-xcam/">xcam</a></b>(1), <b><a href="/docs/linux/man/5-sane-dll/">sane-dll</a></b>(5), <b><a href="/docs/linux/man/5-sane-net/">sane-net</a></b>(5), <b>sane-&quot;backendname&quot;</b>(5), <b>inetd</b>(8), <b><a href="/docs/linux/man/8-xinetd/">xinetd</a></b>(8), <b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1) <br/> <i>http://www.penguin-breeder.org/?page=sane-net</i></p> <h2>AUTHOR</h2>
<p>David Mosberger</p>
