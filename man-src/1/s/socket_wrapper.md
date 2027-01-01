---

title: "socket_wrapper(1)"
name: "socket_wrapper"
section: "1"
letter: "s"
url: "/docs/linux/man/1-socket_wrapper/"
description: "socket_wrapper – A library passing all socket communications through unix sockets."
---

<p>socket_wrapper – A library passing all socket communications through unix sockets.</p> <h2>SYNOPSIS</h2>
<pre><code>LD_PRELOAD=libsocket_wrapper.so SOCKET_WRAPPER_DIR=/tmp/tmp.bQRELqDrhM SOCKET_WRAPPER_DEFAULT_IFACE=10 ./myapplication</code></pre><h2>DESCRIPTION</h2>
<p>socket_wrapper aims to help client/server software development teams willing to gain full functional test coverage. It makes possible to run several instances of the full software stack on the same machine and perform locally functional testing of complex network configurations.</p>

<p>•Redirects all network communication to happen over Unix sockets.</p>

<p>•Support for IPv4 and IPv6 socket and addressing emulation.</p>

<p>•Ability to capture network traffic in pcap format.</p>

<p>•Passing IP sockets (up to 16) via SCM_RIGHTS is supported, but pcap support only works reliably if the socket is used by a single process at a time.</p> <h2>ENVIRONMENT VARIABLES</h2>
<p><b>SOCKET_WRAPPER_DIR</b></p>
<p>The user defines a directory where to put all the unix sockets using the environment variable &quot;SOCKET_WRAPPER_DIR=/path/to/socket_dir&quot;. When a server opens a port or a client wants to connect, socket_wrapper will translate IP addresses to a special socket_wrapper name and look for the relevant Unix socket in the SOCKET_WRAPPER_DIR.</p>
<p><b>SOCKET_WRAPPER_IPV4_NETWORK</b></p>
<p>By default the loopback IPv4 network &quot;127.0.0.0/8&quot; and &quot;127.0.0.x&quot; addresses can be used. In order to make more realistic testing possible it is possible to use the &quot;10.0.0.0/8&quot; IPv4 network instead. Note that within &quot;10.0.0.0/8&quot; only &quot;10.53.57.&lt;ID&gt;&quot; can be used, and the broadcast address is &quot;10.255.255.255&quot;. The following two values are allowed: SOCKET_WRAPPER_IPV4_NETWORK=&quot;127.0.0.0&quot; (the default) and SOCKET_WRAPPER_IPV4_NETWORK=&quot;10.53.57.0&quot;.</p>
<p><b>SOCKET_WRAPPER_DEFAULT_IFACE</b></p>
<p>Additionally, the default interface to be used by an application is defined with &quot;SOCKET_WRAPPER_DEFAULT_IFACE=&lt;ID&gt;&quot; where the valid range for &lt;ID&gt; starts with 1 (the default) and ends with 64. This is analogous to use the IPv4 addresses &quot;127.0.0.&lt;ID&gt;&quot;/&quot;10.53.57.&lt;ID&gt;&quot; or IPv6 addresses &quot;fd00::5357:5f&lt;IDx&gt;&quot; (where &lt;IDx&gt; is a hexadecimal presentation of &lt;ID&gt;). You should always set the default interface. If you listen on INADDR_ANY then it will use the default interface to listen on.</p>
<p><b>SOCKET_WRAPPER_PCAP_FILE</b></p>
<p>When debugging, it is often interesting to investigate the network traffic between the client and server within your application. If you define SOCKET_WRAPPER_PCAP_FILE=/path/to/file.pcap, socket_wrapper will dump all your network traffic to the specified file. After the test has been finished you’re able to open the file for example with Wireshark.</p>
<p><b>SOCKET_WRAPPER_MTU</b></p>
<p>With this variable you can change the MTU size. However we do not recommend doing that as the default size of 1500 bytes is best for formatting PCAP files.</p>
<p>The minimum value you can set is 512 and the maximum 32768.</p>
<p><b>SOCKET_WRAPPER_MAX_SOCKETS</b></p>
<p>This variable can be used to set the maximum number of sockets to be used by an application.</p>
<p>The default value is set to 65535 and the maximum 256000.</p>
<p><b>SOCKET_WRAPPER_DEBUGLEVEL</b></p>
<p>If you need to see what is going on in socket_wrapper itself or try to find a bug, you can enable logging support in socket_wrapper.</p>
<p>The debug level can be set using either numeric values or string values (case-insensitive):</p>

<p>•0 or &quot;error&quot; = ERROR (default)</p>

<p>•1 or &quot;warn&quot;/&quot;warning&quot; = WARNING</p>

<p>•2 or &quot;debug&quot; = DEBUG</p>

<p>•3 or &quot;trace&quot; = TRACE</p><p><b>SOCKET_WRAPPER_DISABLE_DEEPBIND</b></p>
<p>This allows you to disable deep binding in socket_wrapper. This is useful for running valgrind tools or sanitizers like (address, undefined, thread).</p>
<p><b>SOCKET_WRAPPER_DIR_ALLOW_ORIG</b></p>
<p>SOCKET_WRAPPER_DIR is resolved by socket_wrapper using <a href="/docs/linux/man/3-realpath/">realpath</a>(3). Given that Unix sockets are constructed relative to this directory, the resulting path can sometimes be too long to allow valid socket paths to be constructed due to length restrictions. Setting this variable (to any value) allows socket_wrapper to fall back to the original value of SOCKET_WRAPPER_DIR if <a href="/docs/linux/man/3-realpath/">realpath</a>(3) makes it too long to be usable.</p> <h2>EXAMPLE</h2> <pre># Open a console and create a directory for the unix sockets.
$ mktemp -d
/tmp/tmp.bQRELqDrhM</pre>  <pre># Then start nc to listen for network traffic using the temporary directory.
$ LD_PRELOAD=libsocket_wrapper.so \
  SOCKET_WRAPPER_DIR=/tmp/tmp.bQRELqDrhM \
  SOCKET_WRAPPER_DEFAULT_IFACE=10 nc -v -l 127.0.0.10 7</pre>  <pre># (If nc, listens on 0.0.0.0 then listener will be open on 127.0.0.10 because
#  it is the default interface)</pre>  <pre># Now open another console and start 'nc' as a client to connect to the server:
$ LD_PRELOAD=libsocket_wrapper.so \
  SOCKET_WRAPPER_DIR=/tmp/tmp.bQRELqDrhM \
  SOCKET_WRAPPER_DEFAULT_IFACE=100 nc -v 127.0.0.10 7</pre>  <pre># (The client will use the address 127.0.0.100 when connecting to the server)
# Now you can type 'Hello!' which will be sent to the server and should appear
# in the console output of the server.</pre> <h2>PUBLIC FUNCTIONS</h2>
<p>Socket wrapper advanced helpers.</p>
<p>Applications with the need to alter their behaviour when socket wrapper is active can use these functions.</p>
<p>By default it’s not required for applications to use any of these functions as libsocket_wrapper.so is injected at runtime via LD_PRELOAD.</p>
<p>Applications using these functions should link against libsocket_wrapper_noop.so by using -lsocket_wrapper_noop, or implement their own noop stubs.</p>
<p>#include &lt;socket_wrapper.h&gt;</p>
<p>bool socket_wrapper_enabled(void);</p>

<p>•This returns true when socket wrapper is actively in use.</p>
<p>void socket_wrapper_indicate_no_inet_fd(int fd);</p>

<p>•This allows socket_wrapper aware applications to indicate that the given fd does not belong to an inet socket.</p>

<p>•socket_wrapper may not be able to intercept the __close_nocancel() syscall made from within libc.so. As a result it’s possible that the in-memory metadata of socket_wrapper references stale file descriptors, which are already reused for unrelated kernel objects, e.g. files, directories, ...</p>

<p>•Socket wrapper already intercepts a lot of unrelated functions like eventfd(), timerfd_create(), ... in order to remove stale metadata for the returned fd, but it will never be able to handle all possible syscalls.</p>

<p>•socket_wrapper_indicate_no_inet_fd() gives applications a way to do the same, explicitly without waiting for new syscalls to be added to libsocket_wrapper.so.</p>

<p>•This is a no-op if socket_wrapper is not in use or if there is no in-memory metadata for the given fd.</p> <h2>RESOURCES</h2>
<p><b>Project web site:</b> <i></i> &lt;https://cwrap.org&gt;</p> <h2>AUTHOR</h2>
<p>Samba Team</p>
