---

title: "gai_strerror(3)"
name: "gai_strerror"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gai_strerror/"
description: "getaddrinfo, freeaddrinfo, gai_strerror – network address and service translation"
---

<p>getaddrinfo, freeaddrinfo, gai_strerror – network address and service translation</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/types.h&gt;
#include &lt;sys/socket.h&gt;
#include &lt;netdb.h&gt;
int getaddrinfo(const char *restrict node,
                const char *restrict service,
                const struct addrinfo *restrict hints,
                struct addrinfo **restrict res);
void freeaddrinfo(struct addrinfo *res);
const char *gai_strerror(int errcode);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>getaddrinfo(), freeaddrinfo(), gai_strerror():</p><pre><code>    Since glibc 2.22:
        _POSIX_C_SOURCE &gt;= 200112L
    glibc 2.21 and earlier:
        _POSIX_C_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p>Given <i>node</i> and <i>service</i>, which identify an Internet host and a service, <b>getaddrinfo</b>() returns one or more <i>addrinfo</i> structures, each of which contains an Internet address that can be specified in a call to <b><a href="/docs/linux/man/2-bind/">bind</a></b>(2) or <b><a href="/docs/linux/man/2-connect/">connect</a></b>(2). The <b>getaddrinfo</b>() function combines the functionality provided by the <b><a href="/docs/linux/man/3-gethostbyname/">gethostbyname</a></b>(3) and <b><a href="/docs/linux/man/3-getservbyname/">getservbyname</a></b>(3) functions into a single interface, but unlike the latter functions, <b>getaddrinfo</b>() is reentrant and allows programs to eliminate IPv4-versus-IPv6 dependencies.</p>
<p>The <i>addrinfo</i> structure used by <b>getaddrinfo</b>() contains the following fields:</p>

<pre>struct addrinfo {
    int              ai_flags;
    int              ai_family;
    int              ai_socktype;
    int              ai_protocol;
    socklen_t        ai_addrlen;
    struct sockaddr *ai_addr;
    char            *ai_canonname;
    struct addrinfo *ai_next;
};
</pre><p>The <i>hints</i> argument points to an <i>addrinfo</i> structure that specifies criteria for selecting the socket address structures returned in the list pointed to by <i>res</i>. If <i>hints</i> is not NULL it points to an <i>addrinfo</i> structure whose <i>ai_family</i>, <i>ai_socktype</i>, and <i>ai_protocol</i> specify criteria that limit the set of socket addresses returned by <b>getaddrinfo</b>(), as follows:</p>
<dl> 
<dt><i>ai_family</i></dt> 
<dd>This field specifies the desired address family for the returned addresses. Valid values for this field include <b>AF_INET</b> and <b>AF_INET6</b>. The value <b>AF_UNSPEC</b> indicates that <b>getaddrinfo</b>() should return socket addresses for any address family (either IPv4 or IPv6, for example) that can be used with <i>node</i> and <i>service</i>.</dd> 
<dt><i>ai_socktype</i></dt> 
<dd>This field specifies the preferred socket type, for example <b>SOCK_STREAM</b> or <b>SOCK_DGRAM</b>. Specifying 0 in this field indicates that socket addresses of any type can be returned by <b>getaddrinfo</b>().</dd> 
<dt><i>ai_protocol</i></dt> 
<dd>This field specifies the protocol for the returned socket addresses. Specifying 0 in this field indicates that socket addresses with any protocol can be returned by <b>getaddrinfo</b>().</dd> 
<dt><i>ai_flags</i></dt> 
<dd>This field specifies additional options, described below. Multiple flags are specified by bitwise OR-ing them together.</dd>
</dl>
<p>All the other fields in the structure pointed to by <i>hints</i> must contain either 0 or a null pointer, as appropriate.</p>
<p>Specifying <i>hints</i> as NULL is equivalent to setting <i>ai_socktype</i> and <i>ai_protocol</i> to 0; <i>ai_family</i> to <b>AF_UNSPEC</b>; and <i>ai_flags</i> to <b>(AI_V4MAPPED | AI_ADDRCONFIG)</b>. (POSIX specifies different defaults for <i>ai_flags</i>; see NOTES.) <i>node</i> specifies either a numerical network address (for IPv4, numbers-and-dots notation as supported by <b><a href="/docs/linux/man/3-inet_aton/">inet_aton</a></b>(3); for IPv6, hexadecimal string format as supported by <b><a href="/docs/linux/man/3-inet_pton/">inet_pton</a></b>(3)), or a network hostname, whose network addresses are looked up and resolved. If <i>hints.ai_flags</i> contains the <b>AI_NUMERICHOST</b> flag, then <i>node</i> must be a numerical network address. The <b>AI_NUMERICHOST</b> flag suppresses any potentially lengthy network host address lookups.</p>
<p>If the <b>AI_PASSIVE</b> flag is specified in <i>hints.ai_flags</i>, and <i>node</i> is NULL, then the returned socket addresses will be suitable for <b><a href="/docs/linux/man/2-bind/">bind</a></b>(2)ing a socket that will <b><a href="/docs/linux/man/2-accept/">accept</a></b>(2) connections. The returned socket address will contain the &quot;wildcard address&quot; (<b>INADDR_ANY</b> for IPv4 addresses, <b>IN6ADDR_ANY_INIT</b> for IPv6 address). The wildcard address is used by applications (typically servers) that intend to accept connections on any of the host's network addresses. If <i>node</i> is not NULL, then the <b>AI_PASSIVE</b> flag is ignored.</p>
<p>If the <b>AI_PASSIVE</b> flag is not set in <i>hints.ai_flags</i>, then the returned socket addresses will be suitable for use with <b><a href="/docs/linux/man/2-connect/">connect</a></b>(2), <b><a href="/docs/linux/man/2-sendto/">sendto</a></b>(2), or <b><a href="/docs/linux/man/2-sendmsg/">sendmsg</a></b>(2). If <i>node</i> is NULL, then the network address will be set to the loopback interface address (<b>INADDR_LOOPBACK</b> for IPv4 addresses, <b>IN6ADDR_LOOPBACK_INIT</b> for IPv6 address); this is used by applications that intend to communicate with peers running on the same host.</p>
<p><i>service</i> sets the port in each returned address structure. If this argument is a service name (see <b><a href="/docs/linux/man/5-services/">services</a></b>(5)), it is translated to the corresponding port number. This argument can also be specified as a decimal number, which is simply converted to binary. If <i>service</i> is NULL, then the port number of the returned socket addresses will be left uninitialized. If <b>AI_NUMERICSERV</b> is specified in <i>hints.ai_flags</i> and <i>service</i> is not NULL, then <i>service</i> must point to a string containing a numeric port number. This flag is used to inhibit the invocation of a name resolution service in cases where it is known not to be required.</p>
<p>Either <i>node</i> or <i>service</i>, but not both, may be NULL.</p>
<p>The <b>getaddrinfo</b>() function allocates and initializes a linked list of <i>addrinfo</i> structures, one for each network address that matches <i>node</i> and <i>service</i>, subject to any restrictions imposed by <i>hints</i>, and returns a pointer to the start of the list in <i>res</i>. The items in the linked list are linked by the <i>ai_next</i> field.</p>
<p>There are several reasons why the linked list may have more than one <i>addrinfo</i> structure, including: the network host is multihomed, accessible over multiple protocols (e.g., both <b>AF_INET</b> and <b>AF_INET6</b>); or the same service is available from multiple socket types (one <b>SOCK_STREAM</b> address and another <b>SOCK_DGRAM</b> address, for example). Normally, the application should try using the addresses in the order in which they are returned. The sorting function used within <b>getaddrinfo</b>() is defined in RFC 3484; the order can be tweaked for a particular system by editing <i>/etc/gai.conf</i> (available since glibc 2.5).</p>
<p>If <i>hints.ai_flags</i> includes the <b>AI_CANONNAME</b> flag, then the <i>ai_canonname</i> field of the first of the <i>addrinfo</i> structures in the returned list is set to point to the official name of the host.</p>
<p>The remaining fields of each returned <i>addrinfo</i> structure are initialized as follows:</p>
<dl> 
<dt>•</dt> 
<dd>The <i>ai_family</i>, <i>ai_socktype</i>, and <i>ai_protocol</i> fields return the socket creation parameters (i.e., these fields have the same meaning as the corresponding arguments of <b><a href="/docs/linux/man/2-socket/">socket</a></b>(2)). For example, <i>ai_family</i> might return <b>AF_INET</b> or <b>AF_INET6</b>; <i>ai_socktype</i> might return <b>SOCK_DGRAM</b> or <b>SOCK_STREAM</b>; and <i>ai_protocol</i> returns the protocol for the socket.</dd> 
<dt>•</dt> 
<dd>A pointer to the socket address is placed in the <i>ai_addr</i> field, and the size of the socket address, in bytes, is placed in the <i>ai_addrlen</i> field.</dd>
</dl>
<p>If <i>hints.ai_flags</i> includes the <b>AI_ADDRCONFIG</b> flag, then IPv4 addresses are returned in the list pointed to by <i>res</i> only if the local system has at least one IPv4 address configured, and IPv6 addresses are returned only if the local system has at least one IPv6 address configured. The loopback address is not considered for this case as valid as a configured address. This flag is useful on, for example, IPv4-only systems, to ensure that <b>getaddrinfo</b>() does not return IPv6 socket addresses that would always fail in <b><a href="/docs/linux/man/2-connect/">connect</a></b>(2) or <b><a href="/docs/linux/man/2-bind/">bind</a></b>(2).</p>
<p>If <i>hints.ai_flags</i> specifies the <b>AI_V4MAPPED</b> flag, and <i>hints.ai_family</i> was specified as <b>AF_INET6</b>, and no matching IPv6 addresses could be found, then return IPv4-mapped IPv6 addresses in the list pointed to by <i>res</i>. If both <b>AI_V4MAPPED</b> and <b>AI_ALL</b> are specified in <i>hints.ai_flags</i>, then return both IPv6 and IPv4-mapped IPv6 addresses in the list pointed to by <i>res</i>. <b>AI_ALL</b> is ignored if <b>AI_V4MAPPED</b> is not also specified.</p>
<p>The <b>freeaddrinfo</b>() function frees the memory that was allocated for the dynamically allocated linked list <i>res</i>.</p> <h3>Extensions to getaddrinfo() for Internationalized Domain Names</h3>
<p>Starting with glibc 2.3.4, <b>getaddrinfo</b>() has been extended to selectively allow the incoming and outgoing hostnames to be transparently converted to and from the Internationalized Domain Name (IDN) format (see RFC 3490, <i>Internationalizing Domain Names in Applications (IDNA)</i>). Four new flags are defined:</p>
<dl> 
<dt><b>AI_IDN</b></dt> 
<dd>If this flag is specified, then the node name given in <i>node</i> is converted to IDN format if necessary. The source encoding is that of the current locale.</dd>
<dd>If the input name contains non-ASCII characters, then the IDN encoding is used. Those parts of the node name (delimited by dots) that contain non-ASCII characters are encoded using ASCII Compatible Encoding (ACE) before being passed to the name resolution functions.</dd></dl>
<dl> 
<dt><b>AI_CANONIDN</b></dt> 
<dd>After a successful name lookup, and if the <b>AI_CANONNAME</b> flag was specified, <b>getaddrinfo</b>() will return the canonical name of the node corresponding to the <i>addrinfo</i> structure value passed back. The return value is an exact copy of the value returned by the name resolution function.</dd>
<dd>If the name is encoded using ACE, then it will contain the <i>xn--</i> prefix for one or more components of the name. To convert these components into a readable form the <b>AI_CANONIDN</b> flag can be passed in addition to <b>AI_CANONNAME</b>. The resulting string is encoded using the current locale's encoding.</dd></dl>
<dl> 
<dt><b>AI_IDN_ALLOW_UNASSIGNED</b></dt> 
 
<dt><b>AI_IDN_USE_STD3_ASCII_RULES</b></dt> 
<dd>Setting these flags will enable the IDNA_ALLOW_UNASSIGNED (allow unassigned Unicode code points) and IDNA_USE_STD3_ASCII_RULES (check output to make sure it is a STD3 conforming hostname) flags respectively to be used in the IDNA handling.</dd>
</dl> <h2>RETURN VALUE</h2>
<p><b>getaddrinfo</b>() returns 0 if it succeeds, or one of the following nonzero error codes:</p>
<dl> 
<dt><b>EAI_ADDRFAMILY</b></dt> 
<dd>The specified network host does not have any network addresses in the requested address family.</dd> 
<dt><b>EAI_AGAIN</b></dt> 
<dd>The name server returned a temporary failure indication. Try again later.</dd> 
<dt><b>EAI_BADFLAGS</b></dt> 
<dd><i>hints.ai_flags</i> contains invalid flags; or, <i>hints.ai_flags</i> included <b>AI_CANONNAME</b> and <i>node</i> was NULL.</dd> 
<dt><b>EAI_FAIL</b></dt> 
<dd>The name server returned a permanent failure indication.</dd> 
<dt><b>EAI_FAMILY</b></dt> 
<dd>The requested address family is not supported.</dd> 
<dt><b>EAI_MEMORY</b></dt> 
<dd>Out of memory.</dd> 
<dt><b>EAI_NODATA</b></dt> 
<dd>The specified network host exists, but does not have any network addresses defined.</dd> 
<dt><b>EAI_NONAME</b></dt> 
<dd>The <i>node</i> or <i>service</i> is not known; or both <i>node</i> and <i>service</i> are NULL; or <b>AI_NUMERICSERV</b> was specified in <i>hints.ai_flags</i> and <i>service</i> was not a numeric port-number string.</dd> 
<dt><b>EAI_SERVICE</b></dt> 
<dd>The requested service is not available for the requested socket type. It may be available through another socket type. For example, this error could occur if <i>service</i> was &quot;shell&quot; (a service available only on stream sockets), and either <i>hints.ai_protocol</i> was <b>IPPROTO_UDP</b>, or <i>hints.ai_socktype</i> was <b>SOCK_DGRAM</b>; or the error could occur if <i>service</i> was not NULL, and <i>hints.ai_socktype</i> was <b>SOCK_RAW</b> (a socket type that does not support the concept of services).</dd> 
<dt><b>EAI_SOCKTYPE</b></dt> 
<dd>The requested socket type is not supported. This could occur, for example, if <i>hints.ai_socktype</i> and <i>hints.ai_protocol</i> are inconsistent (e.g., <b>SOCK_DGRAM</b> and <b>IPPROTO_TCP</b>, respectively).</dd> 
<dt><b>EAI_SYSTEM</b></dt> 
<dd>Other system error; <i>errno</i> is set to indicate the error.</dd>
</dl>
<p>The <b>gai_strerror</b>() function translates these error codes to a human readable string, suitable for error reporting.</p> <h2>FILES</h2>
<p><i>/etc/gai.conf</i></p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>getaddrinfo ()</td> <td>Thread safety</td> <td>MT-Safe env locale</td> </tr> <tr> <td>freeaddrinfo (), gai_strerror ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>VERSIONS</h2>
<p>According to POSIX.1, specifying <i>hints</i> as NULL should cause <i>ai_flags</i> to be assumed as 0. The GNU C library instead assumes a value of <b>(AI_V4MAPPED | AI_ADDRCONFIG)</b> for this case, since this value is considered an improvement on the specification.</p> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p>
<dl> 
<dt><b>getaddrinfo</b>()</dt> 
<dd>RFC 2553.</dd>
</dl> <h2>HISTORY</h2>
<p>POSIX.1-2001.</p>
<dl> 
<dt><b>AI_ADDRCONFIG</b></dt> 
 
<dt><b>AI_ALL</b></dt> 
 
<dt><b>AI_V4MAPPED</b></dt> 
<dd>glibc 2.3.3.</dd> 
<dt><b>AI_NUMERICSERV</b></dt> 
<dd>glibc 2.3.4.</dd>
</dl> <h2>NOTES</h2>
<p><b>getaddrinfo</b>() supports the <i>address</i><b>%</b><i>scope-id</i> notation for specifying the IPv6 scope-ID.</p> <h2>EXAMPLES</h2>
<p>The following programs demonstrate the use of <b>getaddrinfo</b>(), <b>gai_strerror</b>(), <b>freeaddrinfo</b>(), and <b><a href="/docs/linux/man/3-getnameinfo/">getnameinfo</a></b>(3). The programs are an echo server and client for UDP datagrams.</p> <h3>Server program</h3>

<pre>#include &lt;netdb.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;string.h&gt;
#include &lt;sys/socket.h&gt;
#include &lt;sys/types.h&gt;
#include &lt;unistd.h&gt;
#define BUF_SIZE 500
int
main(int argc, char *argv[])
{
    int                      sfd, s;
    char                     buf[BUF_SIZE];
    ssize_t                  nread;
    socklen_t                peer_addrlen;
    struct addrinfo          hints;
    struct addrinfo          *result, *rp;
    struct sockaddr_storage  peer_addr;
    if (argc != 2) {
        fprintf(stderr, &quot;Usage: %s port\n&quot;, argv[0]);
        exit(EXIT_FAILURE);
    }
    memset(&amp;hints, 0, sizeof(hints));
    hints.ai_family = AF_UNSPEC;    /* Allow IPv4 or IPv6 */
    hints.ai_socktype = SOCK_DGRAM; /* Datagram socket */
    hints.ai_flags = AI_PASSIVE;    /* For wildcard IP address */
    hints.ai_protocol = 0;          /* Any protocol */
    hints.ai_canonname = NULL;
    hints.ai_addr = NULL;
    hints.ai_next = NULL;
    s = getaddrinfo(NULL, argv[1], &amp;hints, &amp;result);
    if (s != 0) {
        fprintf(stderr, &quot;getaddrinfo: %s\n&quot;, gai_strerror(s));
        exit(EXIT_FAILURE);
    }
    /* getaddrinfo() returns a list of address structures.
       Try each address until we successfully bind(2).
       If socket(2) (or bind(2)) fails, we (close the socket
       and) try the next address.  */
    for (rp = result; rp != NULL; rp = rp-&gt;ai_next) {
        sfd = socket(rp-&gt;ai_family, rp-&gt;ai_socktype,
                     rp-&gt;ai_protocol);
        if (sfd == -1)
            continue;
        if (bind(sfd, rp-&gt;ai_addr, rp-&gt;ai_addrlen) == 0)
            break;                  /* Success */
        close(sfd);
    }
    freeaddrinfo(result);           /* No longer needed */
    if (rp == NULL) {               /* No address succeeded */
        fprintf(stderr, &quot;Could not bind\n&quot;);
        exit(EXIT_FAILURE);
    }
    /* Read datagrams and echo them back to sender.  */
    for (;;) {
        char host[NI_MAXHOST], service[NI_MAXSERV];
        peer_addrlen = sizeof(peer_addr);
        nread = recvfrom(sfd, buf, BUF_SIZE, 0,
                         (struct sockaddr *) &amp;peer_addr, &amp;peer_addrlen);
        if (nread == -1)
            continue;               /* Ignore failed request */
        s = getnameinfo((struct sockaddr *) &amp;peer_addr,
                        peer_addrlen, host, NI_MAXHOST,
                        service, NI_MAXSERV, NI_NUMERICSERV);
        if (s == 0)
            printf(&quot;Received %zd bytes from %s:%s\n&quot;,
                   nread, host, service);
        else
            fprintf(stderr, &quot;getnameinfo: %s\n&quot;, gai_strerror(s));
        if (sendto(sfd, buf, nread, 0, (struct sockaddr *) &amp;peer_addr,
                   peer_addrlen) != nread)
        {
            fprintf(stderr, &quot;Error sending response\n&quot;);
        }
    }
}
</pre> <h3>Client program</h3>

<pre>#include &lt;netdb.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;string.h&gt;
#include &lt;sys/socket.h&gt;
#include &lt;sys/types.h&gt;
#include &lt;unistd.h&gt;
#define BUF_SIZE 500
int
main(int argc, char *argv[])
{
    int              sfd, s;
    char             buf[BUF_SIZE];
    size_t           size;
    ssize_t          nread;
    struct addrinfo  hints;
    struct addrinfo  *result, *rp;
    if (argc &lt; 3) {
        fprintf(stderr, &quot;Usage: %s host port msg...\n&quot;, argv[0]);
        exit(EXIT_FAILURE);
    }
    /* Obtain address(es) matching host/port.  */
    memset(&amp;hints, 0, sizeof(hints));
    hints.ai_family = AF_UNSPEC;    /* Allow IPv4 or IPv6 */
    hints.ai_socktype = SOCK_DGRAM; /* Datagram socket */
    hints.ai_flags = 0;
    hints.ai_protocol = 0;          /* Any protocol */
    s = getaddrinfo(argv[1], argv[2], &amp;hints, &amp;result);
    if (s != 0) {
        fprintf(stderr, &quot;getaddrinfo: %s\n&quot;, gai_strerror(s));
        exit(EXIT_FAILURE);
    }
    /* getaddrinfo() returns a list of address structures.
       Try each address until we successfully connect(2).
       If socket(2) (or connect(2)) fails, we (close the socket
       and) try the next address.  */
    for (rp = result; rp != NULL; rp = rp-&gt;ai_next) {
        sfd = socket(rp-&gt;ai_family, rp-&gt;ai_socktype,
                     rp-&gt;ai_protocol);
        if (sfd == -1)
            continue;
        if (connect(sfd, rp-&gt;ai_addr, rp-&gt;ai_addrlen) != -1)
            break;                  /* Success */
        close(sfd);
    }
    freeaddrinfo(result);           /* No longer needed */
    if (rp == NULL) {               /* No address succeeded */
        fprintf(stderr, &quot;Could not connect\n&quot;);
        exit(EXIT_FAILURE);
    }
    /* Send remaining command-line arguments as separate
       datagrams, and read responses from server.  */
    for (size_t j = 3; j &lt; argc; j++) {
        size = strlen(argv[j]) + 1;
                /* +1 for terminating null byte */
        if (size &gt; BUF_SIZE) {
            fprintf(stderr,
                    &quot;Ignoring long message in argument %zu\n&quot;, j);
            continue;
        }
        if (write(sfd, argv[j], size) != size) {
            fprintf(stderr, &quot;partial/failed write\n&quot;);
            exit(EXIT_FAILURE);
        }
        nread = read(sfd, buf, BUF_SIZE);
        if (nread == -1) {
            perror(&quot;read&quot;);
            exit(EXIT_FAILURE);
        }
        printf(&quot;Received %zd bytes: %s\n&quot;, nread, buf);
    }
    exit(EXIT_SUCCESS);
}
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-getaddrinfo_a/">getaddrinfo_a</a></b>(3), <b><a href="/docs/linux/man/3-gethostbyname/">gethostbyname</a></b>(3), <b><a href="/docs/linux/man/3-getnameinfo/">getnameinfo</a></b>(3), <b><a href="/docs/linux/man/3-inet/">inet</a></b>(3), <b>gai.conf</b>(5), <b><a href="/docs/linux/man/7-hostname/">hostname</a></b>(7), <b><a href="/docs/linux/man/7-ip/">ip</a></b>(7)</p>
