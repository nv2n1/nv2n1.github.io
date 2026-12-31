---
title: "innbind(8)"
name: "innbind"
section: "8"
letter: "i"
url: "/docs/linux/man/8-innbind/"
description: "innbind – Helper program to bind sockets to privileged ports"
---

<p>innbind – Helper program to bind sockets to privileged ports</p> <h2>SYNOPSIS</h2>
<pre><code>innbind [-p] fd,family,address,port [...]</code></pre><h2>DESCRIPTION</h2>
<p><b>innbind</b> is a helper program that's not meant to be run directly. Instead, <b>innd</b> and <b>nnrpd</b> use it internally to bind to ports that require root privileges to bind to.</p>
<p>This program must be installed setuid root in order for <b>innd</b> or <b>nnrpd</b> to bind to ports under 1024. The only functions that it's willing to perform are to bind an open file descriptor to a given address and port or to create a new socket, bind it, and return the bound socket to its caller. It can only be run as the news user (as specified at configure time), and will only bind to ports 119, 433, 563, an additional port specified with the <b>--with-innd-port</b> argument to configure, or ports numbered 1024 or higher.</p>
<p>Each argument to <b>innbind</b> must be a comma-separated list of four elements. The first is the file descriptor number that should be bound, the second is the numeric family of the socket (AF_INET or AF_INET6), the third is the local address to bind to (in dotted-quad format for IPv4 and in colon-separated address format for IPv6), and the fourth is the port number. To bind to all addresses with IPv4, use &quot;0.0.0.0&quot; as the address. To bind to all addresses with IPv6, use &quot;::&quot; as the address.</p>
<p>Multiple arguments can be specified to tell <b>innbind</b> to bind multiple sockets at the same time. Any errors (other than permission denied -- see below) encountered will cause <b>innbind</b> to abort, and error messages will be sent both to syslog and to standard error.</p>
<p>By default, <b>innbind</b> attempts to just bind the already open file descriptor that it inherits from its caller. For each successfully bound file descriptor (in the order given on the command line), <b>innbind</b> prints &quot;ok&quot; and a newline to its standard output.</p>
<p>On some systems (apparently just STREAMS-based systems), however, even a setuid root program cannot bind a socket to a privileged port that was created by a process that didn't have permissions. If <b>innbind</b> gets permission denied when trying to bind a socket, it will print &quot;no&quot; and a newline to its standard output. It will then create a new socket, bind it as specified, and then attempt to pass that socket back to its caller using the I_SENDFD STREAMS ioctl. The caller should receive that file descriptor with I_RECVFD and use it instead of the one that it created.</p>
<p>Note that file descriptor passing is only supported on STREAMS-based systems since it is done with ioctls over a pipe. However, it is believed that those systems are exactly the systems that can't simply bind the inherited file descriptor. If this assumption proves to be incorrect, traditional BSD file descriptor passing over a Unix domain socket will have to be added.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-p</b></dt> 
<dd>If given as the first command-line argument, no attempt will be made to bind the inherited file descriptor and <b>innbind</b> will only try creation of a new file descriptor and passing it back via standard output. This option is primarily useful for testing.</dd>
</dl> <h2>SECURITY</h2>
<p>As <b>innbind</b> is normally installed setuid root, security is even more of an issue for it than for other parts of INN. It is a fairly short program, and if you understand C, you are encouraged to audit it yourself to be certain that it does only what it is supposed to do. The only INN library functions it uses are the vector functions, the message functions for error reporting, and xstrdup.</p>
<p>The ports that will be bound are restricted to prevent potential attacks made possible by the ability to bind low-numbered ports, such as exploits of the <a href="/docs/linux/man/1-rsh/">rsh</a>(1) family of commands on some systems. If <b>innbind</b> is installed setuid root, it can only be executed by the news user to prevent other users on the system from being able to bind to even those few privileged ports that it allows.</p>
<p><b>innbind</b> uses no external configuration files; the only files it might open are through the system <a href="/docs/linux/man/3-getpwnam/">getpwnam</a>(3) service to get the UID of the news user. The only user input that it accepts are its command-line arguments.</p> <h2>DIAGNOSTICS</h2>
<p><b>innbind</b> may log the following messages to syslog and print them to standard error.</p>
<dl> 
<dt>cannot create socket for %s: %s</dt> 
<dd>(Fatal) <b>innbind</b> fell back on attempting to create a new socket to bind for the given argument, and the socket creation failed.</dd> 
<dt>cannot bind socket for %s: %s</dt> 
<dd>(Fatal) Calling bind for the socket corresponding to the given argument failed with a system error. If the error indicates permission denied, make sure that <b>innbind</b> is setuid root. This can also be caused by trying to use IPv6 on a system whose kernel does not support it.</dd> 
<dt>cannot bind to restricted port %hu in %s</dt> 
<dd>(Fatal) The port number portion of the given command-line argument is for a port below 1024 which is not 119, 433, 563, or a port given to <b>--with-innd-port</b> at configure time. Other ports are not allowed for security reasons.</dd> 
<dt>cannot get socket options for file descriptor %d: %s</dt> 
<dd>(Fatal) <b>innbind</b> was unable to get the socket options for that file descriptor. The most likely cause of this error is passing the wrong file descriptor number to <b>innbind</b> (a file descriptor that isn't open, or that corresponds to a regular file rather than a network socket).</dd> 
<dt>cannot get UID for %s</dt> 
<dd>(Fatal) <b>innbind</b> was unable to get the UID for the news user specified during configure (and defaulting to &quot;news&quot;). This normally means that user isn't in the system <i>passwd</i> file.</dd> 
<dt>cannot mark socket reusable for %s: %s</dt> 
<dd>(Fatal) <b>innbind</b> created a new socket for the given argument but was unable to mark its bind address reusable (the SO_REUSEADDR socket option).</dd> 
<dt>cannot pass file descriptor: %s</dt> 
<dd>(Fatal) <b>innbind</b> created and bound a new file descriptor but was unable to pass it back to its caller via its standard output, using the I_SENDFD STREAMS ioctl.</dd> 
<dt>invalid file descriptor %d: not SOCK_STREAM</dt> 
<dd>(Fatal) The given file descriptor is not a SOCK_STREAM socket. <b>innbind</b> can only bind SOCK_STREAM sockets.</dd> 
<dt>invalid IPv4 address %s in %s</dt> 
<dd>(Fatal) The IPv4 address specified in the given command-line option could not be parsed by <a href="/docs/linux/man/3-inet_aton/">inet_aton</a>(3). IPv4 addresses should be specified in the standard dotted-quad format (10.2.3.4).</dd> 
<dt>invalid IPv6 address %s in %s</dt> 
<dd>(Fatal) The IPv6 address specified in the given command-line option could not be parsed by <a href="/docs/linux/man/3-inet_pton/">inet_pton</a>(3). IPv6 addresses should be specified in RFC 4291 format (1080:0:0:0:8:800:200C:417A or 1080::8:800:200C:417A).</dd> 
<dt>invalid command-line argument %s</dt> 
<dd>(Fatal) The specified command-line argument could not be parsed or was not in the correct format.</dd> 
<dt>invalid file descriptor %s in %s</dt> 
<dd>(Fatal) The file descriptor portion of the given command-line argument is not a non-negative integer.</dd> 
<dt>invalid port number %s in %s</dt> 
<dd>(Fatal) The port number portion of the given command-line argument is not a non-negative integer.</dd> 
<dt>invalid protocol family %s in %s</dt> 
<dd>(Fatal) The protocol family portion of the given command-line argument is not a non-negative integer. It should be equal to either AF_INET or AF_INET6 on the system where <b>innbind</b> is run.</dd> 
<dt>must be run by user %s (%lu), not %lu</dt> 
<dd>(Fatal) When setuid root, <b>innbind</b> may only be run by the news user as specified at configure time (&quot;news&quot; by default), for security reasons.</dd> 
<dt>no addresses specified</dt> 
<dd>(Fatal) No arguments were given on the command line (except maybe <b>-p</b>).</dd> 
<dt>port may not be zero in %s</dt> 
<dd>(Fatal) The port number portion of the given command-line argument was zero.</dd> 
<dt>unknown protocol family %s in %s</dt> 
<dd>(Fatal) The protocol number portion of the given command-line argument is neither AF_INET nor AF_INET6.</dd>
</dl> <h2>EXAMPLES</h2>
<p>As mentioned above, <b>innbind</b> is never run directly, only by <b>innd</b> and other programs that need to bind to and listen to network ports. Sample invocations by <b>innd</b> would be:</p>

<pre>    innbind 3,10,::,119
</pre>
<p>to bind the IPv6 socket on file descriptor 3 to port 119, all addresses, or:</p>

<pre>    innbind 6,2,10.0.0.3,433
</pre>
<p>to bind the IPv4 socket on file descriptor 6 to port 433 in the address 10.0.0.3.</p> <h2>HISTORY</h2>
<p>Written by Russ Allbery &lt;eagle@eyrie.org&gt; for InterNetNews.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-inet_aton/">inet_aton</a>(3), <a href="/docs/linux/man/3-inet_pton/">inet_pton</a>(3), <a href="/docs/linux/man/8-innd/">innd</a>(8), <a href="/docs/linux/man/8-nnrpd/">nnrpd</a>(8).</p>
