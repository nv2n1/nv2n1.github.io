---
title: "shadowsocks-libev(8)"
name: "shadowsocks-libev"
section: "8"
letter: "s"
url: "/docs/linux/man/8-shadowsocks-libev/"
description: "shadowsocks-libev – a lightweight and secure socks5 proxy"
---

<p>shadowsocks-libev – a lightweight and secure socks5 proxy</p> <h2>SYNOPSIS</h2>
<pre><code>ss-local|ss-redir|ss-server|ss-tunnel|ss-manager [-s &lt;server_host&gt;] [-p &lt;server_port&gt;] [-l &lt;local_port&gt;] [-k &lt;password&gt;] [-m &lt;encrypt_method&gt;] [-f &lt;pid_file&gt;] [-t &lt;timeout&gt;] [-c &lt;config_file&gt;]</code></pre><h2>DESCRIPTION</h2>
<p><b>Shadowsocks-libev</b> is a lightweight and secure socks5 proxy. It is a port of the original shadowsocks created by clowwindy. <b>Shadowsocks-libev</b> is written in pure C and takes advantage of <b>libev</b> to achieve both high performance and low resource consumption.</p>
<p><b>Shadowsocks-libev</b> consists of five components. One is <b>ss-server</b>(1) that runs on a remote server to provide secured tunnel service. <b>ss-local</b>(1) and <b>ss-redir</b>(1) are clients on your local machines to proxy traffic(TCP/UDP or both). <b>ss-tunnel</b>(1) is a tool for local port forwarding.</p>
<p>While <b>ss-local</b>(1) works as a standard socks5 proxy, <b>ss-redir</b>(1) works as a transparent proxy and requires netfilter’s NAT module. For more information, check out the <i>EXAMPLE</i> section.</p>
<p><b>ss-manager</b>(1) is a controller for multi-user management and traffic statistics, using UNIX domain socket to talk with <b>ss-server</b>(1). Also, it provides a UNIX domain socket or IP based API for other software. About the details of this API, please refer to the <i>PROTOCOL</i> section.</p> <h2>OPTIONS</h2>
<p>-s <i>&lt;server_host&gt;</i></p>
<p>Set the server’s hostname or IP.</p>
<p>-l <i>&lt;local_port&gt;</i></p>
<p>Set the local port number.</p><p>Not available in server nor manager mode.</p> <p>-k <i>&lt;password&gt;</i>, --password <i>&lt;password&gt;</i></p>
<p>Set the password. The server and the client should use the same password.</p>
<p>--key <i>&lt;key_in_base64&gt;</i></p>
<p>Set the key directly. The key should be encoded with URL-safe Base64.</p><p>Not available in manager mode.</p> <p>-m <i>&lt;encrypt_method&gt;</i></p>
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
<p>Use a configuration file.</p>
<p>-n <i>&lt;number&gt;</i></p>
<p>Specify max number of open files.</p><p>Not available in manager mode.</p>
<p>Only available on Linux.</p> <p>-i <i>&lt;interface&gt;</i></p>
<p>Send traffic through specific network interface.</p><p>For example, there are three interfaces in your device, which is lo (127.0.0.1), eth0 (192.168.0.1) and eth1 (192.168.0.2). Meanwhile, you configure <b>shadowsocks-libev</b> to listen on 0.0.0.0:8388 and bind to eth1. That results the traffic go out through eth1, but not lo nor eth0. This option is useful to control traffic in multi-interface environment.</p>
<p>Not available in redir mode.</p> <p>-b <i>&lt;local_address&gt;</i></p>
<p>Specify the local address to bind.</p><p>For servers: Specify the local address to use while this server is making outbound connections to remote servers on behalf of the clients.</p>
<p>For clients: Specify the local address to use while this client is making outbound connections to the server.</p>
<p>Not available in manager mode.</p> <p>-u</p>
<p>Enable UDP relay.</p><p>TPROXY is required in redir mode. You may need root permission.</p> <p>-U</p>
<p>Enable UDP relay and disable TCP relay.</p><p>Not available in local mode.</p> <p>-T</p>
<p>Use tproxy instead of redirect (for tcp).</p><p>Only available in redir mode.</p> <p>-L <i>&lt;addr:port&gt;</i></p>
<p>Specify destination server address and port for local port forwarding.</p><p>Only available in tunnel mode.</p> <p>-d <i>&lt;addr&gt;</i></p>
<p>Setup name servers for internal DNS resolver (libc-ares). The default server is fetched from /etc/resolv.conf.</p><p>Only available in server and manager mode.</p> <p>--fast-open</p>
<p>Enable TCP fast open.</p><p>Not available in redir nor tunnel mode, with Linux kernel &gt; 3.7.0.</p> <p>--reuse-port</p>
<p>Enable port reuse.</p><p>Only available with Linux kernel &gt; 3.9.0.</p> <p>--no-delay</p>
<p>Enable TCP_NODELAY.</p>
<p>--tcp-incoming-sndbuf <i>&lt;size&gt;</i></p>
<p>Set TCP send buffer size for incoming connections.</p><p>Not available in manager mode.</p> <p>--tcp-incoming-rcvbuf <i>&lt;size&gt;</i></p>
<p>Set TCP receive buffer size for incoming connections.</p><p>Not available in manager mode.</p> <p>--tcp-outgoing-sndbuf <i>&lt;size&gt;</i></p>
<p>Set TCP send buffer size for outgoing connections.</p><p>Not available in manager mode.</p> <p>--tcp-outgoing-rcvbuf <i>&lt;size&gt;</i></p>
<p>Set TCP receive buffer size for outgoing connections.</p><p>Not available in manager mode.</p> <p>--acl <i>&lt;acl_config&gt;</i></p>
<p>Enable ACL (Access Control List) and specify config file.</p><p>Not available in redir nor tunnel mode.</p> <p>--manager-address <i>&lt;path_to_unix_domain&gt;</i></p>
<p>Specify UNIX domain socket address.</p><p>Only available in server and manager mode.</p> <p>--executable <i>&lt;path_to_server_executable&gt;</i></p>
<p>Specify the executable path of <b>ss-server</b>.</p><p>Only available in manager mode.</p> <p>-D <i>&lt;path&gt;</i>, --workdir <i>&lt;path&gt;</i></p>
<p>Specify the working directory of ss-manager.</p><p>Only available in manager mode.</p> <p>--nftables-sets <i>&lt;family:table:set&gt;</i></p>
<p>Specify nftables sets for reporting malicious IPs.</p><p>Only available in server mode, when built with nftables support.</p> <p>-v</p>
<p>Enable verbose mode.</p>
<p>-h|--help</p>
<p>Print help message.</p> <h2>CONFIG FILE</h2>
<p>The config file is written in JSON and easy to edit.</p>
<p>The config file equivalent of command line options is listed as example below.</p>
<table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;"><b>Command line</b></td> <td style="vertical-align: top;"><b>JSON</b></td> </tr> <tr> <td style="vertical-align: top;">-s some.server.net</td> <td style="vertical-align: top;">&quot;server&quot;: &quot;some.server.net&quot;</td> </tr> <tr> <td style="vertical-align: top;">-s some.server.net -p 1234 (client)</td> <td style="vertical-align: top;">&quot;server&quot;: &quot;some.server.net:1234&quot;</td> </tr> <tr> <td style="vertical-align: top;">-p 1234</td> <td style="vertical-align: top;">&quot;server_port&quot;: &quot;1234&quot;</td> </tr> <tr> <td style="vertical-align: top;">-b 0.0.0.0</td> <td style="vertical-align: top;">&quot;local_address&quot;: &quot;0.0.0.0&quot;</td> </tr> <tr> <td style="vertical-align: top;">-b 10.0.0.2</td> <td style="vertical-align: top;">&quot;local_ipv4_address&quot;: &quot;10.0.0.2&quot;</td> </tr> <tr> <td style="vertical-align: top;">-b 2620:129:35::33</td> <td style="vertical-align: top;">&quot;local_ipv6_address&quot;: &quot;2620:129:35::33&quot;</td> </tr> <tr> <td style="vertical-align: top;">-l 4321</td> <td style="vertical-align: top;">&quot;local_port&quot;: &quot;4321&quot;</td> </tr> <tr> <td style="vertical-align: top;">-k &quot;PasSworD&quot;</td> <td style="vertical-align: top;">&quot;password&quot;: &quot;PasSworD&quot;</td> </tr> <tr> <td style="vertical-align: top;">-m &quot;aes-256-cfb&quot;</td> <td style="vertical-align: top;">&quot;method&quot;: &quot;aes-256-cfb&quot;</td> </tr> <tr> <td style="vertical-align: top;">-t 60</td> <td style="vertical-align: top;">&quot;timeout&quot;: 60</td> </tr> <tr> <td style="vertical-align: top;">-a nobody</td> <td style="vertical-align: top;">&quot;user&quot;: &quot;nobody&quot;</td> </tr> <tr> <td style="vertical-align: top;">--acl &quot;/path/to/acl&quot;</td> <td style="vertical-align: top;">&quot;acl&quot;: &quot;/path/to/acl&quot;</td> </tr> <tr> <td style="vertical-align: top;">--fast-open</td> <td style="vertical-align: top;">&quot;fast_open&quot;: true</td> </tr> <tr> <td style="vertical-align: top;">--reuse-port</td> <td style="vertical-align: top;">&quot;reuse_port&quot;: true</td> </tr> <tr> <td style="vertical-align: top;">--no-delay</td> <td style="vertical-align: top;">&quot;no_delay&quot;: true</td> </tr> <tr> <td style="vertical-align: top;">--plugin &quot;obfs-server&quot;</td> <td style="vertical-align: top;">&quot;plugin&quot;: &quot;obfs-server&quot;</td> </tr> <tr> <td style="vertical-align: top;">--plugin-opts &quot;obfs=http&quot;</td> <td style="vertical-align: top;">&quot;plugin_opts&quot;: &quot;obfs=http&quot;</td> </tr> <tr> <td style="vertical-align: top;">-6</td> <td style="vertical-align: top;">&quot;ipv6_first&quot;: true</td> </tr> <tr> <td style="vertical-align: top;">-n &quot;/etc/nofile&quot;</td> <td style="vertical-align: top;">&quot;nofile&quot;: &quot;/etc/nofile&quot;</td> </tr> <tr> <td style="vertical-align: top;">-d &quot;8.8.8.8&quot;</td> <td style="vertical-align: top;">&quot;nameserver&quot;: &quot;8.8.8.8&quot;</td> </tr> <tr> <td style="vertical-align: top;">-L &quot;somedns.net:53&quot;</td> <td style="vertical-align: top;">&quot;tunnel_address&quot;: &quot;somedns.net:53&quot;</td> </tr> <tr> <td style="vertical-align: top;">-u</td> <td style="vertical-align: top;">&quot;mode&quot;: &quot;tcp_and_udp&quot;</td> </tr> <tr> <td style="vertical-align: top;">-U</td> <td style="vertical-align: top;">&quot;mode&quot;: &quot;udp_only&quot;</td> </tr> <tr> <td style="vertical-align: top;">no &quot;-u&quot; nor &quot;-U&quot; options (default)</td> <td style="vertical-align: top;">&quot;mode&quot;: &quot;tcp_only&quot;</td> </tr> <tr> <td style="vertical-align: top;">-T</td> <td style="vertical-align: top;">&quot;tcp_tproxy&quot;: true</td> </tr> <tr> <td style="vertical-align: top;">(only in ss-manager’s config)</td> <td style="vertical-align: top;">&quot;port_password&quot;: {&quot;1234&quot;:&quot;PasSworD&quot;}</td> </tr>
</table>
 <h2>EXAMPLE</h2>
<p><b>ss-redir</b> requires netfilter’s NAT function. Here is an example:</p>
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
ip rule add fwmark 0x01/0x01 table 100
ip route add local 0.0.0.0/0 dev lo table 100
iptables -t mangle -A SHADOWSOCKS -p udp --dport 53 -j TPROXY --on-port 12345 --tproxy-mark 0x01/0x01
# Apply the rules
iptables -t nat -A PREROUTING -p tcp -j SHADOWSOCKS
iptables -t mangle -A PREROUTING -j SHADOWSOCKS
# Start the shadowsocks-redir
ss-redir -u -c /etc/config/shadowsocks.json -f /var/run/shadowsocks.pid</pre> <h2>PROTOCOL</h2>
<p><b>ss-manager</b>(1) provides several APIs through UDP protocol</p> <p>Send UDP commands in the following format to the manager-address provided to ss-manager(1):</p>
<p>command: [JSON data]</p>
<p>To add a port:</p>
<p>add: {&quot;server_port&quot;: 8001, &quot;password&quot;:&quot;7cd308cc059&quot;}</p>
<p>To remove a port:</p>
<p>remove: {&quot;server_port&quot;: 8001}</p>
<p>To receive a pong:</p>
<p>ping</p>
<p>Then <b>ss-manager</b>(1) will send back the traffic statistics:</p>
<p>stat: {&quot;8001&quot;:11370}</p> <h2>SEE ALSO</h2>
<p><b>ss-local</b>(1), <b>ss-server</b>(1), <b>ss-tunnel</b>(1), <b>ss-redir</b>(1), <b>ss-manager</b>(1), <b><a href="/docs/linux/man/8-iptables/">iptables</a></b>(8), /etc/shadowsocks-libev/config.json</p>
