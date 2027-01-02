---
title: "ss-nat(1)"
name: "ss-nat"
section: "1"
letter: "s"
url: "/docs/linux/man/1-ss-nat/"
description: "ss-nat – helper script to setup NAT rules for transparent proxy"
---

<p>ss-nat – helper script to setup NAT rules for transparent proxy</p> <h2>SYNOPSIS</h2>
<pre><code>ss-nat [-ouUfh] [-s &lt;server_ip&gt;] [-S &lt;server_ip&gt;] [-l &lt;local_port&gt;] [-L &lt;local_port&gt;] [-i &lt;ip_list_file&gt;] [-a &lt;lan_ips&gt;] [-b &lt;wan_ips&gt;] [-w &lt;wan_ips&gt;] [-e &lt;extra_options&gt;]</code></pre><h2>DESCRIPTION</h2>
<p><b>Shadowsocks-libev</b> is a lightweight and secure socks5 proxy. It is a port of the original shadowsocks created by clowwindy. <b>Shadowsocks-libev</b> is written in pure C and takes advantage of libev to achieve both high performance and low resource consumption.</p>
<p><b>ss-nat</b>(1) sets up NAT rules for <b>ss-redir</b>(1) to provide traffic redirection. It requires netfilter’s NAT module and <b><a href="/docs/linux/man/8-iptables/">iptables</a></b>(8). For more information, check out <b>shadowsocks-libev</b>(8) and the following <i>EXAMPLE</i> section.</p> <h2>OPTIONS</h2>
<p>-s <i>&lt;server_ip&gt;</i></p>
<p>IP address of shadowsocks remote server</p>
<p>-l <i>&lt;local_port&gt;</i></p>
<p>Port number of shadowsocks local server</p>
<p>-S <i>&lt;server_ip&gt;</i></p>
<p>IP address of shadowsocks remote UDP server</p>
<p>-L <i>&lt;local_port&gt;</i></p>
<p>Port number of shadowsocks local UDP server</p>
<p>-i <i>&lt;ip_list_file&gt;</i></p>
<p>a file whose content is bypassed ip list</p>
<p>-a <i>&lt;lan_ips&gt;</i></p>
<p>LAN IP of access control, need a prefix to define access control mode</p>
<p>-b <i>&lt;wan_ips&gt;</i></p>
<p>WAN IP of will be bypassed</p>
<p>-w <i>&lt;wan_ips&gt;</i></p>
<p>WAN IP of will be forwarded</p>
<p>-e <i>&lt;extra_options&gt;</i></p>
<p>Extra options for iptables</p>
<p>-o</p>
<p>Apply the rules to the OUTPUT chain</p>
<p>-u</p>
<p>Enable udprelay mode, TPROXY is required</p>
<p>-U</p>
<p>Enable udprelay mode, using different IP and ports for TCP and UDP</p>
<p>-f</p>
<p>Flush the rules</p>
<p>-h</p>
<p>Show this help message and exit</p> <h2>EXAMPLE</h2>
<p><b>ss-nat</b> requires <b><a href="/docs/linux/man/8-iptables/">iptables</a></b>(8). Here is an example:</p>
 <pre># Enable NAT rules for shadowsocks,
# with both TCP and UDP redirection enabled,
# and applied for both PREROUTING and OUTPUT chains
root@Wrt:~# ss-nat -s 192.168.1.100 -l 1080 -u -o
# Disable and flush all NAT rules for shadowsocks
root@Wrt:~# ss-nat -f</pre> <h2>SEE ALSO</h2>
<p><b>ss-local</b>(1), <b>ss-server</b>(1), <b>ss-tunnel</b>(1), <b>ss-manager</b>(1), <b>shadowsocks-libev</b>(8), <b><a href="/docs/linux/man/8-iptables/">iptables</a></b>(8), /etc/shadowsocks-libev/config.json</p>
