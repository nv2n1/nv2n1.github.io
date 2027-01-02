---
title: "ualpn(1)"
name: "ualpn"
section: "1"
letter: "u"
url: "/docs/linux/man/1-ualpn/"
description: "ualpn – lightweight proxying ACMEv2 tls-alpn-01 responder"
---

<p>ualpn – lightweight proxying ACMEv2 tls-alpn-01 responder</p> <h2>SYNOPSIS</h2>
<pre><code>ualpn [-4|--ipv4] [-6|--ipv6] [-b|--bind address[@port]] [-c|--connect address[@port]] [-d|--daemon] [-l|--logfile file] [-m|--max-auths N] [-n|--num-workers N] [-p|--pidfile file] [-P|--proxy N] [-r|--chroot dir] [-s|--sock path] [-S|--sock-mode mode] [-t|--terminate] [-u|--user user[:group]] [-v|--verbose ...] [-V|--version] [-?|--help]</code></pre><h2>DESCRIPTION</h2>
<p><b>ualpn</b> is a lightweight proxying ACMEv2 tls-alpn-01 challenge responder compliant with RFC8737 (https://tools.ietf.org/html/RFC8737) and RFC8738 (https://tools.ietf.org/html/RFC8738).</p>
<p>Depending on how it is invoked, <b>ualpn</b> runs in either client or server mode. In client mode <b>ualpn</b> connects to a running server mode instance of itself through a unix domain socket, in order to add or remove ACMEv2 authorizations. See CLIENT MODE below.</p>
<p>In server mode <b>ualpn</b> listens for incoming connections (by default on port 443, which is mandatory for tls-alpn-01 challenges). It then handles any such connection in one of two different ways:</p>

<p>•if the connection begins with a &quot;ClientHello&quot; TLS handshake packet including a &quot;acme-tls/1&quot; RFC7301 Application Level Protocol Negotiation extension <b>and</b> a RFC6066 Server Name Indication extension matching an identifier for which it has an authorization, <b>ualpn</b> performs the tls-alpn-01 handshake and closes the connection;</p>

<p>•otherwise <b>ualpn</b> transparently proxies the connection to one of the backend servers it is configured with. By default <b>ualpn</b> adds PROXY v1 headers (http://www.haproxy.org/download/1.8/doc/proxy-protocol.txt) in order to safely transport connection information such as the client’s address to the backend. The PROXY protocol is currently supported by apache, nginx and several other server programs.</p>
<p>The event-driven implementation is based on libev (http://libev.schmorp.de) and considerably reduces the cost of context switches and memory usage. In addition on systems such as Linux supporting the splice() system call, <b>ualpn</b> is able to move network data without copying it to/from kernel/user address space.</p> <h2>OPTIONS</h2>
<p><b>-4, --ipv4</b></p>
<p>Only listen to IPv4 connections</p>
<p><b>-6, --ipv6</b></p>
<p>Only listen to IPv6 connections</p>
<p><b>-b, --bind</b> <i>address</i>[@<i>port</i>]</p>
<p>Enable server mode and listen to <i>address</i>. The address must be specified in numeric format using the standard IPv4 or IPv6 notation. Optionally, a port number can be given (default is 443). This flag can be specified multiple times to listen to multiple IP addresses. If this flag is not specified and server mode was enabled by some other option, <b>ualpn</b> listens to the wildcard interface; otherwise it runs in client mode (see CLIENT MODE below).</p>
<p><b>-c, --connect</b> <i>address</i>[@<i>port</i>]</p>
<p>Enable server mode and add a new backend. The backend address must be specified in numeric format using the standard IPv4 or IPv6 notation. Optionally, a port number can be given (default is 443). This flag can be specified multiple times to add multiple backends. This flag must be specified at least once in server mode.</p>
<p><b>-d, --daemon</b></p>
<p>Enable server mode and fork in the background</p>
<p><b>-l, --logfile</b> <i>file</i></p>
<p>Log to <i>file</i>. By default <b>ualpn</b> logs to syslog if <b>-d, --daemon</b> was specified or stderr otherwise. See also <b>-v, --verbose</b></p>
<p><b>-m, --max-auths</b> <i>N</i></p>
<p>Enable server mode and allow managing ACMEv2 tls-alpn-01 challenges for up to <i>N</i> different identifiers (default 100)</p>
<p><b>-n, --num-workers</b> <i>N</i></p>
<p>Enable server mode and spawn <i>N</i> worker processes (default 2) to handle connections. Note that worker processes are single threaded but thanks to the event based implementation each can handle several (potentially thousands) connections concurrently.</p>
<p><b>-p, --pidfile</b> <i>file</i></p>
<p>Specify pidfile location (default /run/ualpn.pid)</p>
<p><b>-P, --proxy</b> <i>N</i></p>
<p>Enable server mode and disable (0) or specify (1, 2) the PROXY header version (default 1). The backend server needs to be configured accordingly:</p>
<p>•nginx: https://docs.nginx.com/nginx/admin-guide/load-balancer/using-proxy-protocol</p>

<p>•apache: https://httpd.apache.org/docs/2.4/mod/mod_remoteip.html#remoteipproxyprotocol</p> <p><b>-r, --chroot</b> <i>dir</i></p>
<p>Enable server mode and specify a directory to chroot to. If logging to syslog it is necessary to ensure that a syslogd(8) socket is available at /dev/log in the chroot directory, otherwise <b>ualpn</b> will not produce any log output.</p>
<p><b>-s, --sock</b> <i>path</i></p>
<p>Specify unix socket path (default /run/ualpn.sock)</p>
<p><b>-S, --sock-mode</b> <i>mode</i></p>
<p>Enable server mode and specify socket access permissions (default 644)</p>
<p><b>-t, --terminate</b></p>
<p>Try to terminate a running <b>ualpn</b> server. This is achieved by looking up the process id stored by the server in the pidfile (see <b>-p, --pidfile</b>) and signalling it to terminate.</p>
<p><b>-u, --user</b> <i>user</i>[:<i>group</i>]</p>
<p>Enable server mode and drop user (and optionally group) privileges to those of <i>user</i> after binding the sockets. Also affects the ownership of the unix socket, pidfile and logfile (if any).</p>
<p><b>-v, --verbose</b></p>
<p>By default <b>ualpn</b> only produces logs upon errors or warnings. When this option is specified <b>ualpn</b> also logs notice messages. This option can be specified more than once to increase verbosity and include information (twice) or debug (three times) messages.</p>
<p><b>-V, --version</b></p>
<p>Print program version on stderr and exit.</p>
<p><b>-?, --help</b></p>
<p>Print a brief usage text on stderr and exit.</p> <h2>CLIENT MODE</h2>
<p>In client mode <b>ualpn</b> pipes stdin/stdout to/from the unix socket of the running server instance of itself. The protocol is ASCII text based, case sensitive, line oriented, with two commands:</p>
<p><b>auth</b> <i>identifier</i> <i>authorization</i></p>
<p>The <b>auth</b> command instructs the running <b>ualpn</b> server to handle ACMEv2 tls-alpn-01 challenges for <i>identifier</i>, which can be a string representing either a domain (type dns according to RFC8555 section 9.7.8) or an IP address (type ip according to RFC8738 section 6). <i>authorization</i> must contain the base64url encoding of the SHA-256 digest of the key authorization computed according to RFC8737 section 3 (note the <b>uacme</b> software executes hook scripts with the correct <i>authorization</i> passed as the 5th argument). Upon successful invocation of the <b>auth</b> command <b>ualpn</b> generates a self signed certificate as required by the tls-alpn-01 challenge, and then uses it to perform tls-alpn-01 handshakes for the given <i>identifier</i>.</p>
<p><b>unauth</b> <i>identifier</i></p>
<p>The <b>unauth</b> command instructs the running <b>ualpn</b> server to no longer handle ACMEv2 tls-alpn-01 challenges for <i>identifier</i>.</p>
<p><b>ualpn</b> responds to both commands with a line beginning with either &quot;OK&quot; or &quot;ERR&quot;, followed by a space and additional error information.</p> <h2>EXAMPLES</h2>
<p>ualpn -vv -d -u nobody:nogroup -c 127.0.0.1@4443 -S 666</p>
<p>start <b>ualpn</b> as a daemon, binding to the default port 443 on the wildcard interface. Proxy connections to port 4443 on 127.0.0.1 After opening the sockets, drop the user privileges and run as nobody:nogroup. Allow anyone on the local host to access the unix socket. Also increase the verbosity to include notice and information messages.</p>
<p>echo &quot;auth www.example.com DEi0apzMOdMT2DAro57oIvn-wEzPiYcAYDh2Cvjra3I&quot; | ualpn</p>
<p>Instruct the running <b>ualpn</b> server to handle ACMEv2 tls-alpn-01 challenges for www.example.com with the given key authorization.</p>
<p>echo &quot;unauth www.example.com&quot; | ualpn</p>
<p>Instruct the running <b>ualpn</b> server to no longer handle ACMEv2 tls-alpn-01 challenges for www.example.com</p> <h2>EXIT STATUS</h2>
<p><b>0</b></p>
<p>Success</p>
<p><b>1</b></p>
<p>Failure (syntax or usage error; configuration error; processing failure; unexpected error).</p> <h2>EXAMPLE UACME HOOK SCRIPT</h2>
<p>The <i>ualpn.sh</i> hook script included in the distribution can be used to automate the certificate issuance with <b>uacme</b>, provided <b>ualpn</b> is listening on port 443 of the webserver for the domain being validated</p>
 <pre>#!/bin/sh
ARGS=5
E_BADARGS=85</pre>  <pre>if test $# -ne &quot;$ARGS&quot;
then
    echo &quot;Usage: $(basename &quot;$0&quot;) method type ident token auth&quot; 1&gt;&amp;2
    exit $E_BADARGS
fi</pre>  <pre>METHOD=$1
TYPE=$2
IDENT=$3
TOKEN=$4
AUTH=$5</pre>  <pre>if [ &quot;$TYPE&quot; != &quot;tls-alpn-01&quot; ]; then
    exit 1
fi</pre>  <pre>case &quot;$METHOD&quot; in
    &quot;begin&quot;)
        UALPN_OUT=$(echo &quot;auth $IDENT $AUTH&quot; | ualpn)
        if [ &quot;x$UALPN_OUT&quot; = &quot;xOK&quot; ]; then
            exit 0
        else
            exit 1
        fi
        ;;
    &quot;done&quot;|&quot;failed&quot;)
        UALPN_OUT=$(echo &quot;unauth $IDENT&quot; | ualpn)
        if [ &quot;x$UALPN_OUT&quot; = &quot;xOK&quot; ]; then
            exit 0
        else
            exit 1
        fi
        ;;
    *)
        echo &quot;$0: invalid method&quot; 1&gt;&amp;2
        exit 1
esac</pre> <h2>BUGS</h2>
<p>If you believe you have found a bug, please create a new issue at https://github.com/ndilieto/uacme/issues with any applicable information.</p> <h2>SEE ALSO</h2>
<p><b>uacme</b>(1)</p> <h2>AUTHOR</h2>
<p><b>ualpn</b> was written by Nicola Di Lieto</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2019-2026 Nicola Di Lieto &lt;nicola.dilieto@gmail.com&gt;</p>
<p>This file is part of <b>uacme</b>.</p>
<p><b>uacme</b> is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p>
<p><b>uacme</b> is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program. If not, see http://www.gnu.org/licenses/.</p>
