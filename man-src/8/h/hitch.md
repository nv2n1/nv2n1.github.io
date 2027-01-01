---
title: "hitch(8)"
name: "hitch"
section: "8"
letter: "h"
url: "/docs/linux/man/8-hitch/"
description: "Hitch – high performance TLS proxy"
---

<p>Hitch - high performance TLS proxy</p> <h2>Synopsis</h2>
<pre><code>hitch [OPTIONS] [PEM]</code></pre><h2>Description</h2>
<p>Hitch is a network proxy that terminates TLS/SSL connections and forwards the unencrypted traffic to some backend. It's designed to handle 10s of thousands of connections efficiently on multicore machines.</p>
<p>Hitch has very few features -- it's designed to be paired with an intelligent backend like Varnish Cache. It maintains a strict 1:1 connection pattern with this backend handler so that the backend can dictate throttling behavior, maximum connection behavior, availability of service, etc.</p>
<p>The only required argument is a path to a PEM file that contains the certificate (or a chain of certificates) and private key. It should also contain DH parameter if you wish to use Diffie-Hellman cipher suites.</p> <h2>Command line arguments</h2> <h3><b>--config=FILE</b></h3>
<p>Load configuration from specified file. See <i><a href="/docs/linux/man/5-hitch-conf/">hitch.conf</a>(5)</i> for details.</p> <h3><b>--tls-protos=LIST</b></h3>
<p>Specifies which SSL/TLS protocols to use. Available tokens are <b>SSLv3</b>, <b>TLSv1.0</b>, <b>TLSv1.1</b>, <b>TLSv1.2</b> and <b>TLSv1.3</b>. (Default &quot;TLSv1.2 TLSv1.3&quot;)</p> <h3><b>-c</b> <b>--ciphers=SUITE</b></h3>
<p>Sets allowed ciphers (Default: &quot;EECDH+AESGCM:EDH+AESGCM:AES256+EECDH:AES256+EDH&quot;)</p> <h3><b>-e</b> <b>--ssl-engine=NAME</b></h3>
<p>Sets OpenSSL engine (Default: &quot;&quot;)</p> <h3><b>-O</b> <b>--prefer-server-ciphers[=on|off]</b></h3>
<p>Prefer server list order (Default: &quot;off&quot;)</p> <h3><b>--client</b></h3>
<p>Enable client proxy mode</p> <h3><b>-b</b> <b>--backend=[HOST]:PORT</b></h3>
<p>Backend endpoint (default is &quot;[127.0.0.1]:8000&quot;) The -b argument can also take a UNIX domain socket path E.g. --backend=&quot;/path/to/sock&quot;</p>
<p>If <b>--chroot</b> is also specified, the UNIX domain socket path will be at runtime resolved from within the chroot, and must be specified with the path it is accessible from within the chroot. I.e. for a <b>/run/hitch</b> chroot and a <b>/run/hitch/sock</b> UNIX domain socket, configure the backend argument as <b>/sock</b>.</p> <h3><b>-f</b> <b>--frontend=[HOST]:PORT[+CERT]</b></h3>
<p>Frontend listen endpoint (default is &quot;[*]:8443&quot;) (Note: brackets are mandatory in endpoint specifiers.)</p> <h3><b>-n</b> <b>--workers=NUM|auto</b></h3>
<p>Number of worker processes (Default: 1) Using auto value creates 1 worker per CPU core.</p> <h3><b>-B</b> <b>--backlog=NUM</b></h3>
<p>Set listen backlog size (Default: 100)</p> <h3><b>-k</b> <b>--keepalive=SECS</b></h3>
<p>TCP keepalive on client socket (Default: 3600)</p> <h3><b>-R</b> <b>--backend-refresh=SECS</b></h3>
<p>Periodic backend IP lookup, 0 to disable (Default: 0)</p> <h3><b>--enable-tcp-fastopen[=on|off]</b></h3>
<p>Enable client-side TCP Fast Open. (Default: off)</p> <h3><b>-r</b> <b>--chroot=DIR</b></h3>
<p>Sets chroot directory (Default: &quot;&quot;)</p> <h3><b>-u</b> <b>--user=USER</b></h3>
<p>Set uid/gid after binding the socket (Default: &quot;&quot;)</p> <h3><b>-g</b> <b>--group=GROUP</b></h3>
<p>Set gid after binding the socket (Default: &quot;&quot;)</p> <h3><b>-q</b> <b>--quiet[=on|off]</b></h3>
<p>Be quiet; emit only error messages (deprecated, use 'log-level')</p> <h3><b>-L</b> <b>--log-level=NUM</b></h3>
<p>Log level. 0=silence, 1=err, 2=info/debug (Default: 1)</p> <h3><b>-l</b> <b>--log-filename=FILE</b></h3>
<p>Send log message to a logfile instead of stderr/stdout</p> <h3><b>-s</b> <b>--syslog[=on|off]</b></h3>
<p>Send log message to syslog in addition to stderr/stdout</p> <h3><b>--syslog-facility=FACILITY</b></h3>
<p>Syslog facility to use (Default: &quot;daemon&quot;)</p> <h3><b>--daemon[=on|off]</b></h3>
<p>Fork into background and become a daemon (Default: off)</p> <h3><b>--write-ip[=on|off]</b></h3>
<p>Write 1 octet with the IP family followed by the IP address in 4 (IPv4) or 16 (IPv6) octets little-endian to backend before the actual data (Default: off)</p> <h3><b>--write-proxy-v1[=on|off]</b></h3>
<p>Write HAProxy's PROXY v1 (IPv4 or IPv6) protocol line before actual data (Default: off)</p> <h3><b>--write-proxy-v2[=on|off]</b></h3>
<p>Write HAProxy's PROXY v2 binary (IPv4 or IPv6) protocol line before actual data (Default: off)</p> <h3><b>--write-proxy[=on|off]</b></h3>
<p>Equivalent to --write-proxy-v2. For PROXY version 1 use --write-proxy-v1 explicitly</p> <h3><b>--proxy-proxy[=on|off]</b></h3>
<p>Proxy HAProxy's PROXY (IPv4 or IPv6) protocol before actual data (PROXYv1 and PROXYv2) (Default: off)</p> <h3><b>--sni-nomatch-abort[=on|off]</b></h3>
<p>Abort handshake when client submits an unrecognized SNI server name (Default: off)</p> <h3><b>--alpn-protos=LIST</b></h3>
<p>Sets the protocols for ALPN/NPN negotiation, provided as a list of comma-separated tokens.</p> <h3><b>--ocsp-dir=DIR</b></h3>
<p>Set OCSP staple cache directory This enables automated retrieval and stapling of OCSP responses (Default: &quot;/var/lib/hitch/&quot;)</p> <h3><b>--backend-connect-timeout=SECS</b></h3>
<p>Backend connect timeout.</p> <h3><b>--ssl-handshake-timeout=SECS</b></h3>
<p>TLS handshake timeout.</p> <h3><b>-t</b> <b>--test</b></h3>
<p>Test configuration and exit</p> <h3><b>-p</b> <b>--pidfile=FILE</b></h3>
<p>PID file</p> <h3><b>-V</b> <b>--version</b></h3>
<p>Print program version and exit</p> <h3><b>-h</b> <b>--help</b></h3>
<p>This help message</p> <h2>History</h2>
<p>Hitch was originally called stud and was written by Jamie Turner at Bump.com.</p>
