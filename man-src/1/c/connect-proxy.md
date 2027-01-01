---

title: "connect-proxy(1)"
name: "connect-proxy"
section: "1"
letter: "c"
url: "/docs/linux/man/1-connect-proxy/"
description: "connect-proxy – connect over SOCKS4/5 proxy"
---

<p>connect-proxy – connect over SOCKS4/5 proxy</p> <h2>SYNOPSIS</h2>
<pre><code>connect-proxy [-dnhst45] [-R resolve ] [-p local-port ] [-w secs ] [-H [user@]proxy-server[:port]] ] [-S [user@]socks-server[:port]] ] [-T proxy-server[:port] ] [-c telnet-proxy-command ] [host] [port]</code></pre><h2>DESCRIPTION</h2>
<p><b>connect-proxy</b> open connection over SOCKS4/5 proxies</p>
<p>Please, note that any HTTP-Proxy tunnel won't work with content-inspection firewall (unless using SSL).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-H</b></dt> 
<dd>specifies a hostname and port number of the http proxy server to relay. If port is omitted, 80 is used. You can specify this value in the environment variable HTTP_PROXY and pass the -h option to use it.</dd> 
<dt><b>-S</b></dt> 
<dd>specifies the hostname and port number of the SOCKS server to relay. Like -H, port number can be omitted and the default is 1080. You can also specify this value pair in the environment variable SOCKS5_SERVER and give the -s option to use it.</dd> 
<dt><b>-4</b></dt> 
<dd>specifies SOCKS relaying and indicates protocol version to use. It is valid only when used with '-s' or '-S'. Default is '-5' (protocol version 5)</dd> 
<dt><b>-R</b></dt> 
<dd>method to resolve the hostname. Three keywords (&quot;local&quot;, &quot;remote&quot;, &quot;both&quot;) or dot-notation IP address are acceptable. The keyword &quot;both&quot; means, &quot;Try local first, then remote&quot;. If a dot-notation IP address is specified, use this host as nameserver. The default is &quot;remote&quot; for SOCKS5 or &quot;local&quot; for others. On SOCKS4 protocol, remote resolving method (&quot;remote&quot; and &quot;both&quot;) requires protocol 4a supported server.</dd> 
<dt><b>-p</b></dt> 
<dd>will forward a local TCP port instead of using the standard input and output.</dd> 
<dt><b>-P</b></dt> 
<dd>same to '-p' except keep remote session. The program repeats waiting the port with holding remote session without disconnecting. To connect the remote session, send EOF to stdin or kill the program.</dd> 
<dt><b>-w</b></dt> 
<dd>timeout in seconds for making connection with TARGET host.</dd> 
<dt><b>-d</b></dt> 
<dd>used for debug. If you fail to connect, use this and check request to and response from server.</dd>
</dl> <h2>USAGE</h2>
<p>To use proxy, this example is for SOCKS5 connection to connect to &quot;host&quot; at port 25 via SOCKS5 server on &quot;firewall&quot; host.</p>
<p><b>connect-proxy -S firewall host 25</b></p>
<p><b>SOCKS5_SERVER=firewall; export SOCKS5_SERVER;</b> <b>connect-proxy -s host 25</b></p>
<p>For a HTTP-PROXY connection:</p>
<p><b>connect-proxy -H proxy-server:8080 host 25</b></p>
<p><b>HTTP_PROXY=proxy-server:8080; export HTTP_PROXY;</b> <b>connect-proxy -h host 25</b></p>
<p>To forward a local port, for example to use ssh:</p>
<p><b>connect-proxy -p 5550 -H proxy-server:8080 host 22 ssh -l user</b></p>
<p>To use it along ssh transparently:</p>

<pre># file://~/.ssh/config 
# not using proxy on lan 
Host 192.* 
ProxyCommand connect-proxy %h %p 
# mandatory to access the internet 
Host * 
ProxyCommand connect-proxy -H proxyserver:8080  %h %p </pre>
<p>Or for all users ( /etc/ssh/ssh_config )</p> <h2>ENVIRONMENT</h2>
<p>SOCKS5_USER, SOCKS5_PASSWORD, HTTP_PROXY_USER, HTTP_PROXY_PASSWORD, CONNECT_PASSWORD, LOGNAME, USER</p> <h2>SEE ALSO</h2>
<p>ssh (1).</p> <h2>WWW</h2>
<p>http://www.meadowy.org/~gotoh/projects/connect</p> <h2>AUTHOR</h2>
<p>This manual page was written by Philippe Coval rzr@gna.org for the <b>Debian</b> system (but may be used by others). Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 2 any later version published by the Free Software Foundation.</p>

<p>On Debian systems, the complete text of the GNU General Public License can be found in /usr/share/common-licenses/GPL.</p>
