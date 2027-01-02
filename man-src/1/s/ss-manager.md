---
title: "ss-manager(1)"
name: "ss-manager"
section: "1"
letter: "s"
url: "/docs/linux/man/1-ss-manager/"
description: "ss-manager – ss-server controller for multi-user management and traffic statistics"
---

<p>ss-manager – ss-server controller for multi-user management and traffic statistics</p> <h2>SYNOPSIS</h2>
<pre><code>ss-manager [-AuUv] [-h|--help] [-s &lt;server_host&gt;] [-p &lt;server_port&gt;] [-l &lt;local_port&gt;] [-k &lt;password&gt;] [-m &lt;encrypt_method&gt;] [-f &lt;pid_file&gt;] [-t &lt;timeout&gt;] [-c &lt;config_file&gt;] [-i &lt;interface&gt;] [-b &lt;local_addr&gt;] [-a &lt;user_name&gt;] [-D &lt;path&gt;] [--manager-address &lt;path_to_unix_domain&gt;] [--executable &lt;path_to_server_executable&gt;] [--fast-open] [--reuse-port] [--plugin &lt;plugin_name&gt;] [--plugin-opts &lt;plugin_options&gt;]</code></pre><h2>DESCRIPTION</h2>
<p><b>Shadowsocks-libev</b> is a lightweight and secure socks5 proxy. It is a port of the original shadowsocks created by clowwindy. <b>Shadowsocks-libev</b> is written in pure C and takes advantage of libev to achieve both high performance and low resource consumption.</p>
<p><b>Shadowsocks-libev</b> consists of five components. <b>ss-manager</b>(1) is a controller for multi-user management and traffic statistics, using UNIX domain socket to talk with <b>ss-server</b>(1). Also, it provides a UNIX domain socket or IP based API for other software. About the details of this API, please refer to the following <i>PROTOCOL</i> section.</p> <h2>OPTIONS</h2>
<p>-s <i>&lt;server_host&gt;</i></p>
<p>Set the server’s hostname or IP.</p>
<p>-k <i>&lt;password&gt;</i></p>
<p>Set the password. The server and the client should use the same password.</p>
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
<p>Use a configuration file.</p><p>You may use &quot;port_password&quot; field inside this configuration file to bring up multiple ss-server instances together.</p> <p>-i <i>&lt;interface&gt;</i></p>
<p>Send traffic through specific network interface.</p><p>For example, there are three interfaces in your device, which is lo (127.0.0.1), eth0 (192.168.0.1) and eth1 (192.168.0.2). Meanwhile, you configure <b>ss-local</b> to listen on 0.0.0.0:8388 and bind to eth1. That results the traffic go out through eth1, but not lo nor eth0. This option is useful to control traffic in multi-interface environment.</p> <p>-u</p>
<p>Enable UDP relay.</p>
<p>-U</p>
<p>Enable UDP relay and disable TCP relay.</p>
<p>-A</p>
<p>Enable onetime authentication.</p>
<p>-d <i>&lt;addr&gt;</i></p>
<p>Setup name servers for internal DNS resolver (libc-ares). The default server is fetched from <b>/etc/resolv.conf</b>.</p>
<p>--fast-open</p>
<p>Enable TCP fast open.</p><p>Only available with Linux kernel &gt; 3.7.0.</p> <p>--reuse-port</p>
<p>Enable port reuse.</p><p>Only available with Linux kernel &gt; 3.9.0.</p> <p>--acl <i>&lt;acl_config&gt;</i></p>
<p>Enable ACL (Access Control List) and specify config file.</p>
<p>--manager-address <i>&lt;path_to_unix_domain&gt;</i></p>
<p>Specify UNIX domain socket address for the communication between ss-manager(1) and ss-server(1).</p><p>Only available in server and manager mode.</p> <p>--executable <i>&lt;path_to_server_executable&gt;</i></p>
<p>Specify the executable path of ss-server.</p><p>Only available in manager mode.</p> <p>-D <i>&lt;path&gt;</i>, --workdir <i>&lt;path&gt;</i></p>
<p>Specify the working directory of ss-manager.</p><p>Only available in manager mode.</p> <p>--plugin <i>&lt;plugin_name&gt;</i></p>
<p>Enable SIP003 plugin. (Experimental)</p>
<p>--plugin-opts <i>&lt;plugin_options&gt;</i></p>
<p>Set SIP003 plugin options. (Experimental)</p>
<p>-v</p>
<p>Enable verbose mode.</p>
<p>-h|--help</p>
<p>Print help message.</p> <h2>PROTOCOL</h2>
<p><b>ss-manager</b>(1) provides several APIs through UDP protocol:</p>
<p>Send UDP commands in the following format to the manager-address provided to ss-manager(1):</p>
<p>command: [JSON data]</p>
<p>To add a port:</p>
<p>add: {&quot;server_port&quot;: 8001, &quot;password&quot;:&quot;7cd308cc059&quot;}</p>
<p>To remove a port:</p>
<p>remove: {&quot;server_port&quot;: 8001}</p>
<p>To receive the traffic statistics:</p>
<p>ping</p>
<p>The format of the traffic statistics:</p>
<p>stat: {&quot;8001&quot;:11370}</p>
<p>There is no way to reset the traffic statistics, unless you remove the port and add it again</p> <h2>EXAMPLE</h2>
<p>To use <b>ss-manager</b>(1), First start it and specify necessary information.</p>
<p>Then communicate with <b>ss-manager</b>(1) through UNIX Domain Socket using UDP protocol:</p>
 <pre># Start the manager. Arguments for ss-server will be passed to generated
# ss-server process(es) respectively.
ss-manager --manager-address /tmp/manager.sock --executable $(which ss-server) -s example.com -m aes-256-cfb -c /path/to/config.json
# Connect to the socket. Using netcat-openbsd as an example.
# You should use scripts or other programs for further management.
nc -Uu /tmp/manager.sock</pre> <p>After that, you may communicate with <b>ss-manager</b>(1) as described above in the <i>PROTOCOL</i> section.</p> <h2>SEE ALSO</h2>
<p><b>ss-local</b>(1), <b>ss-server</b>(1), <b>ss-tunnel</b>(1), <b>ss-redir</b>(1), <b>shadowsocks-libev</b>(8), <b><a href="/docs/linux/man/8-iptables/">iptables</a></b>(8), /etc/shadowsocks-libev/config.json</p>
