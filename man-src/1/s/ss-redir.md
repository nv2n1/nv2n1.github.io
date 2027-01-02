---
title: "ss-redir(1)"
name: "ss-redir"
section: "1"
letter: "s"
url: "/docs/linux/man/1-ss-redir/"
description: "ss-redir – shadowsocks client as transparent proxy, libev port"
---

<p>ss-redir – shadowsocks client as transparent proxy, libev port</p> <h2>SYNOPSIS</h2>
<pre><code>ss-redir [-uUv6] [-h|--help] [-s &lt;server_host&gt;] [-p &lt;server_port&gt;] [-l &lt;local_port&gt;] [-k &lt;password&gt;] [-m &lt;encrypt_method&gt;] [-f &lt;pid_file&gt;] [-t &lt;timeout&gt;] [-c &lt;config_file&gt;] [-b &lt;local_address&gt;] [-a &lt;user_name&gt;] [-n &lt;nofile&gt;] [--mtu &lt;MTU&gt;] [--no-delay] [--plugin &lt;plugin_name&gt;] [--plugin-opts &lt;plugin_options&gt;] [--password &lt;password&gt;] [--key &lt;key_in_base64&gt;]</code></pre><h2>DESCRIPTION</h2>
<p><b>Shadowsocks-libev</b> is a lightweight and secure socks5 proxy. It is a port of the original shadowsocks created by clowwindy. <b>Shadowsocks-libev</b> is written in pure C and takes advantage of libev to achieve both high performance and low resource consumption.</p>
<p><b>Shadowsocks-libev</b> consists of five components. <b>ss-redir</b>(1) works as a transparent proxy on local machines to proxy TCP traffic and requires netfilter’s NAT module. For more information, check out <b>shadowsocks-libev</b>(8) and the following <i>EXAMPLE</i> section.</p> <h2>OPTIONS</h2>
<p>-s <i>&lt;server_host&gt;</i></p>
<p>Set the server’s hostname or IP.</p>
<p>-p <i>&lt;server_port&gt;</i></p>
<p>Set the server’s port number.</p>
<p>-l <i>&lt;local_port&gt;</i></p>
<p>Set the local port number.</p>
<p>-k <i>&lt;password&gt;</i>, --password <i>&lt;password&gt;</i></p>
<p>Set the password. The server and the client should use the same password.</p>
<p>--key <i>&lt;key_in_base64&gt;</i></p>
<p>Set the key directly. The key should be encoded with URL-safe Base64.</p>
<p>-m <i>&lt;encrypt_method&gt;</i></p>
<p>Set the cipher.</p><p><b>Shadowsocks-libev</b> accepts 19 different ciphers:</p>
<p>aes-128-gcm, aes-192-gcm, aes-256-gcm, rc4-md5, aes-128-cfb, aes-192-cfb, aes-256-cfb, aes-128-ctr, aes-192-ctr, aes-256-ctr, bf-cfb, camellia-128-cfb, camellia-192-cfb, camellia-256-cfb, chacha20-ietf-poly1305, xchacha20-ietf-poly1305, salsa20, chacha20 and chacha20-ietf.</p>
<p>The default cipher is <i>chacha20-ietf-poly1305</i>.</p>
<p>If built with PolarSSL or custom OpenSSL libraries, some of these ciphers may not work.</p> <p>-a <i>&lt;user_name&gt;</i></p>
<p>Run as a specific user.</p>
<p>-f <i>&lt;pid_file&gt;</i></p>
<p>Start shadowsocks as a daemon with specific pid file.</p>
<p>-t <i>&lt;timeout&gt;</i></p>
<p>Set the socket timeout in seconds. The default value is 60.</p>
<p>-c <i>&lt;config_file&gt;</i></p>
<p>Use a configuration file.</p><p>Refer to <b>shadowsocks-libev</b>(8) <i>CONFIG FILE</i> section for more details.</p> <p>-n <i>&lt;number&gt;</i></p>
<p>Specify max number of open files.</p><p>Only available on Linux.</p> <p>-b <i>&lt;local_address&gt;</i></p>
<p>Specify the local address to use while this client is making outbound connections to the server.</p>
<p>-u</p>
<p>Enable UDP relay.</p><p>TPROXY is required in redir mode. You may need root permission.</p> <p>-U</p>
<p>Enable UDP relay and disable TCP relay.</p>
<p>-T</p>
<p>Use tproxy instead of redirect. (for tcp)</p>
<p>-6</p>
<p>Resolve hostname to IPv6 address first.</p>
<p>--mtu <i>&lt;MTU&gt;</i></p>
<p>Specify the MTU of your network interface.</p>
<p>--mptcp</p>
<p>Enable Multipath TCP.</p><p>Only available with MPTCP enabled Linux kernel.</p> <p>--reuse-port</p>
<p>Enable port reuse.</p><p>Only available with Linux kernel &gt; 3.9.0.</p> <p>--no-delay</p>
<p>Enable TCP_NODELAY.</p>
<p>--tcp-incoming-sndbuf <i>&lt;size&gt;</i></p>
<p>Set TCP send buffer size for incoming connections.</p>
<p>--tcp-incoming-rcvbuf <i>&lt;size&gt;</i></p>
<p>Set TCP receive buffer size for incoming connections.</p>
<p>--tcp-outgoing-sndbuf <i>&lt;size&gt;</i></p>
<p>Set TCP send buffer size for outgoing connections.</p>
<p>--tcp-outgoing-rcvbuf <i>&lt;size&gt;</i></p>
<p>Set TCP receive buffer size for outgoing connections.</p>
<p>--plugin <i>&lt;plugin_name&gt;</i></p>
<p>Enable SIP003 plugin. (Experimental)</p>
<p>--plugin-opts <i>&lt;plugin_options&gt;</i></p>
<p>Set SIP003 plugin options. (Experimental)</p>
<p>-v</p>
<p>Enable verbose mode.</p>
<p>-h|--help</p>
<p>Print help message.</p> <h2>EXAMPLE</h2>
<p>ss-redir requires netfilter’s NAT function. Here is an example:</p>
 <pre># Create new chain
iptables -t nat -N SHADOWSOCKS
iptables -t mangle -N SHADOWSOCKS
# Ignore your shadowsocks server's addresses
# It's very IMPORTANT, just be careful.
iptables -t nat -A SHADOWSOCKS -d 123.123.123.123 -j RETURN
# Ignore LANs and any other addresses you'd like to bypass the proxy
# See Wikipedia and RFC5735 for full list of reserved networks.
# See ashi009/bestroutetb for a highly optimized CHN route list.
iptables -t nat -A SHADOWSOCKS -d 0.0.0.0/8 -j RETURN
iptables -t nat -A SHADOWSOCKS -d 10.0.0.0/8 -j RETURN
iptables -t nat -A SHADOWSOCKS -d 127.0.0.0/8 -j RETURN
iptables -t nat -A SHADOWSOCKS -d 169.254.0.0/16 -j RETURN
iptables -t nat -A SHADOWSOCKS -d 172.16.0.0/12 -j RETURN
iptables -t nat -A SHADOWSOCKS -d 192.168.0.0/16 -j RETURN
iptables -t nat -A SHADOWSOCKS -d 224.0.0.0/4 -j RETURN
iptables -t nat -A SHADOWSOCKS -d 240.0.0.0/4 -j RETURN
# Anything else should be redirected to shadowsocks's local port
iptables -t nat -A SHADOWSOCKS -p tcp -j REDIRECT --to-ports 12345
# Add any UDP rules
ip route add local default dev lo table 100
ip rule add fwmark 1 lookup 100
iptables -t mangle -A SHADOWSOCKS -p udp --dport 53 -j TPROXY --on-port 12345 --tproxy-mark 0x01/0x01
# Apply the rules
iptables -t nat -A PREROUTING -p tcp -j SHADOWSOCKS
iptables -t mangle -A PREROUTING -j SHADOWSOCKS
# Start the shadowsocks-redir
ss-redir -u -c /etc/config/shadowsocks.json -f /var/run/shadowsocks.pid</pre> <h2>SEE ALSO</h2>
<p><b>ss-local</b>(1), <b>ss-server</b>(1), <b>ss-tunnel</b>(1), <b>ss-manager</b>(1), <b>shadowsocks-libev</b>(8), <b><a href="/docs/linux/man/8-iptables/">iptables</a></b>(8), /etc/shadowsocks-libev/config.json</p>
