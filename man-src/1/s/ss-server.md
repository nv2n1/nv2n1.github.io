---
title: "ss-server(1)"
name: "ss-server"
section: "1"
letter: "s"
url: "/docs/linux/man/1-ss-server/"
description: "ss-server – shadowsocks server, libev port"
---

<p>ss-server – shadowsocks server, libev port</p> <h2>SYNOPSIS</h2>
<pre><code>ss-server [-uUv] [-h|--help] [-s &lt;server_host&gt;] [-p &lt;server_port&gt;] [-l &lt;local_port&gt;] [-k &lt;password&gt;] [-m &lt;encrypt_method&gt;] [-f &lt;pid_file&gt;] [-t &lt;timeout&gt;] [-c &lt;config_file&gt;] [-i &lt;interface&gt;] [-a &lt;user_name&gt;] [-d &lt;addr&gt;] [-n &lt;nofile&gt;] [-b &lt;local_address&gt;] [--fast-open] [--reuse-port] [--mptcp] [--acl &lt;acl_config&gt;] [--mtu &lt;MTU&gt;] [--no-delay] [--manager-address &lt;path_to_unix_domain&gt;] [--plugin &lt;plugin_name&gt;] [--plugin-opts &lt;plugin_options&gt;] [--password &lt;password&gt;] [--key &lt;key_in_base64&gt;]</code></pre><h2>DESCRIPTION</h2>
<p><b>Shadowsocks-libev</b> is a lightweight and secure socks5 proxy. It is a port of the original shadowsocks created by clowwindy. <b>Shadowsocks-libev</b> is written in pure C and takes advantage of libev to achieve both high performance and low resource consumption.</p>
<p><b>Shadowsocks-libev</b> consists of five components. <b>ss-server</b>(1) runs on a remote server to provide secured tunnel service. For more information, check out <b>shadowsocks-libev</b>(8).</p> <h2>OPTIONS</h2>
<p>-s <i>&lt;server_host&gt;</i></p>
<p>Set the server’s hostname or IP.</p>
<p>-p <i>&lt;server_port&gt;</i></p>
<p>Set the server’s port number.</p>
<p>-k <i>&lt;password&gt;</i>, --password <i>&lt;password&gt;</i></p>
<p>Set the password. The server and the client should use the same password.</p>
<p>--key <i>&lt;key_in_base64&gt;</i></p>
<p>Set the key directly. The key should be encoded with URL-safe Base64.</p>
<p>-m <i>&lt;encrypt_method&gt;</i></p>
<p>Set the cipher.</p><p><b>Shadowsocks-libev</b> accepts 19 different ciphers:</p>
<p>aes-128-gcm, aes-192-gcm, aes-256-gcm, rc4-md5, aes-128-cfb, aes-192-cfb, aes-256-cfb, aes-128-ctr, aes-192-ctr, aes-256-ctr, bf-cfb, camellia-128-cfb, camellia-192-cfb, camellia-256-cfb, chacha20-ietf-poly1305, xchacha20-ietf-poly1305, salsa20, chacha20 and chacha20-ietf.</p>
<p>If built with PolarSSL or custom OpenSSL libraries, some of these ciphers may not work.</p> <p>-a <i>&lt;user_name&gt;</i></p>
<p>Run as a specific user.</p>
<p>-f <i>&lt;pid_file&gt;</i></p>
<p>Start shadowsocks as a daemon with specific pid file.</p>
<p>-t <i>&lt;timeout&gt;</i></p>
<p>Set the socket timeout in seconds. The default value is 60.</p>
<p>-c <i>&lt;config_file&gt;</i></p>
<p>Use a configuration file.</p><p>Refer to <b>shadowsocks-libev</b>(8) <i>CONFIG FILE</i> section for more details.</p> <p>-n <i>&lt;number&gt;</i></p>
<p>Specify max number of open files.</p><p>Only available on Linux.</p> <p>-i <i>&lt;interface&gt;</i></p>
<p>Send traffic through specific network interface.</p><p>For example, there are three interfaces in your device, which is lo (127.0.0.1), eth0 (192.168.0.1) and eth1 (192.168.0.2). Meanwhile, you configure <b>ss-server</b> to listen on 0.0.0.0:8388 and bind to eth1. That results the traffic go out through eth1, but not lo nor eth0. This option is useful to control traffic in multi-interface environment.</p> <p>-b <i>&lt;local_address&gt;</i></p>
<p>Specify the local address to use while this server is making outbound connections to remote servers on behalf of the clients.</p>
<p>-u</p>
<p>Enable UDP relay.</p>
<p>-U</p>
<p>Enable UDP relay and disable TCP relay.</p>
<p>-6</p>
<p>Resolve hostname to IPv6 address first.</p>
<p>-d <i>&lt;addr&gt;</i></p>
<p>Setup name servers for internal DNS resolver (libc-ares). The default server is fetched from <i>/etc/resolv.conf</i>.</p>
<p>--fast-open</p>
<p>Enable TCP fast open.</p><p>Only available with Linux kernel &gt; 3.7.0.</p> <p>--reuse-port</p>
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
<p>--acl <i>&lt;acl_config&gt;</i></p>
<p>Enable ACL (Access Control List) and specify config file.</p>
<p>--manager-address <i>&lt;path_to_unix_domain&gt;</i></p>
<p>Specify UNIX domain socket address for the communication between ss-manager(1) and ss-server(1).</p><p>Only available in server and manager mode.</p> <p>--mtu <i>&lt;MTU&gt;</i></p>
<p>Specify the MTU of your network interface.</p>
<p>--mptcp</p>
<p>Enable Multipath TCP.</p><p>Only available with MPTCP enabled Linux kernel.</p> <p>--plugin <i>&lt;plugin_name&gt;</i></p>
<p>Enable SIP003 plugin. (Experimental)</p>
<p>--plugin-opts <i>&lt;plugin_options&gt;</i></p>
<p>Set SIP003 plugin options. (Experimental)</p>
<p>-v</p>
<p>Enable verbose mode.</p>
<p>-h|--help</p>
<p>Print help message.</p> <h2>EXAMPLE</h2>
<p>It is recommended to use a config file when starting <b>ss-server</b>(1).</p>
<p>The config file is written in JSON and is easy to edit. Check out the <i>SEE ALSO</i> section for the default path of config file.</p>
 <pre># Start the ss-server
ss-server -c /etc/shadowsocks-libev/config.json</pre> <h2>INCOMPATIBILITY</h2>
<p>The config file of <b>shadowsocks-libev</b>(8) is slightly different from original shadowsocks.</p>
<p>In order to listen to both IPv4/IPv6 address, use the following grammar in your config json file:</p>
 <pre>{
&quot;server&quot;:[&quot;::0&quot;,&quot;0.0.0.0&quot;],
...
}</pre> <p><b>ss-server</b>(1) also does not understand &quot;port_password&quot; field in config file. If you want to start up multiple server instances with a single config file, please try ss-manager tool. See <b>ss-manager</b>(8) for details.</p> <h2>SEE ALSO</h2>
<p><b>ss-local</b>(1), <b>ss-tunnel</b>(1), <b>ss-redir</b>(1), <b>ss-manager</b>(1), <b>shadowsocks-libev</b>(8), <b><a href="/docs/linux/man/8-iptables/">iptables</a></b>(8), /etc/shadowsocks-libev/config.json</p>
