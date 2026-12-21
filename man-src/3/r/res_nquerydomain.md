---
title: "res_nquerydomain(3)"
name: "res_nquerydomain"
section: "3"
letter: "r"
url: "/docs/linux/man/3-res_nquerydomain/"
description: "res_ninit, res_nquery, res_nsearch, res_nquerydomain, res_nmkquery, res_nsend, res_nclose, res_init, res_query, res_search, res_querydomain, res_mkquery, res_send, dn_comp, dn_expand – resolver routines"
---

<p>res_ninit, res_nquery, res_nsearch, res_nquerydomain, res_nmkquery, res_nsend, res_nclose, res_init, res_query, res_search, res_querydomain, res_mkquery, res_send, dn_comp, dn_expand – resolver routines</p> <h2>LIBRARY</h2>
<p>Resolver library (<i>libresolv</i>, <i>-lresolv</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;netinet/in.h&gt;
#include &lt;arpa/nameser.h&gt;
#include &lt;resolv.h&gt;
struct __res_state;
typedef struct __res_state *res_state;
int res_ninit(res_state statep);
void res_nclose(res_state statep);
int res_nquery(int anslen;
           res_state statep,
           const char *dname,
           int class, int type,
           unsigned char answer[anslen], int anslen);
int res_nsearch(int anslen;
           res_state statep,
           const char *dname,
           int class, int type,
           unsigned char answer[anslen], int anslen);
int res_nquerydomain(int anslen;
           res_state statep,
           const char *name, const char *domain,
           int class, int type,
           unsigned char answer[anslen], int anslen);
int res_nmkquery(int datalen, int buflen;
           res_state statep, int op,
           const char *dname,
           int class, int type,
           const unsigned char data[datalen], int datalen,
           const unsigned char *newrr,
           unsigned char buf[buflen], int buflen);
int res_nsend(int msglen, int anslen;
           res_state statep,
           const unsigned char msg[msglen], int msglen,
           unsigned char answer[anslen], int anslen);
int dn_comp(int length;
           const char *exp_dn,
           unsigned char comp_dn[length], int length,
           unsigned char **dnptrs,
           unsigned char **lastdnptr);
int dn_expand(int length;
           const unsigned char *msg,
           const unsigned char *eomorig,
           const unsigned char *comp_dn,
           char exp_dn[length], int length);
[[deprecated]] extern struct __res_state _res;
[[deprecated]] int res_init(void);
[[deprecated]]
int res_query(int anslen;
           const char *dname,
           int class, int type,
           unsigned char answer[anslen], int anslen);
[[deprecated]]
int res_search(int anslen;
           const char *dname,
           int class, int type,
           unsigned char answer[anslen], int anslen);
[[deprecated]]
int res_querydomain(int anslen;
           const char *name, const char *domain,
           int class, int type,
           unsigned char answer[anslen], int anslen);
[[deprecated]]
int res_mkquery(int datalen, int buflen;
           int op,
           const char *dname,
           int class, int type,
           const unsigned char data[datalen], int datalen,
           const unsigned char *newrr,
           unsigned char buf[buflen], int buflen);
[[deprecated]]
int res_send(int msglen, int anslen;
           const unsigned char msg[msglen], int msglen,
           unsigned char answer[anslen], int anslen);</code></pre><h2>DESCRIPTION</h2>
<p><b>Note:</b> This page is incomplete (various resolver functions provided by glibc are not described) and likely out of date.</p>
<p>The functions described below make queries to and interpret the responses from Internet domain name servers.</p>
<p>The API consists of a set of more modern, reentrant functions and an older set of nonreentrant functions that have been superseded. The traditional resolver interfaces such as <b>res_init</b>() and <b>res_query</b>() use some static (global) state stored in the <i>_res</i> structure, rendering these functions non-thread-safe. BIND 8.2 introduced a set of new interfaces <b>res_ninit</b>(), <b>res_nquery</b>(), and so on, which take a <i>res_state</i> as their first argument, so you can use a per-thread resolver state.</p>
<p>The <b>res_ninit</b>() and <b>res_init</b>() functions read the configuration files (see <b>resolv.conf</b>(5)) to get the default domain name and name server address(es). If no server is given, the local host is tried. If no domain is given, that associated with the local host is used. It can be overridden with the environment variable <b>LOCALDOMAIN</b>. <b>res_ninit</b>() or <b>res_init</b>() is normally executed by the first call to one of the other functions. Every call to <b>res_ninit</b>() requires a corresponding call to <b>res_nclose</b>() to free memory allocated by <b>res_ninit</b>() and subsequent calls to <b>res_nquery</b>().</p>
<p>The <b>res_nquery</b>() and <b>res_query</b>() functions query the name server for the fully qualified domain name <i>name</i> of specified <i>type</i> and <i>class</i>. The reply is left in the buffer <i>answer</i> of length <i>anslen</i> supplied by the caller.</p>
<p>The <b>res_nsearch</b>() and <b>res_search</b>() functions make a query and waits for the response like <b>res_nquery</b>() and <b>res_query</b>(), but in addition they implement the default and search rules controlled by <b>RES_DEFNAMES</b> and <b>RES_DNSRCH</b> (see description of <i>_res</i> options below).</p>
<p>The <b>res_nquerydomain</b>() and <b>res_querydomain</b>() functions make a query using <b>res_nquery</b>()/<b>res_query</b>() on the concatenation of <i>name</i> and <i>domain</i>.</p>
<p>The following functions are lower-level routines used by <b>res_nquery</b>()/<b>res_query</b>().</p>
<p>The <b>res_nmkquery</b>() and <b>res_mkquery</b>() functions construct a query message in <i>buf</i> of length <i>buflen</i> for the domain name <i>dname</i>. The query type <i>op</i> is one of the following (typically <b>QUERY</b>):</p>
<dl> 
<dt><b>QUERY</b></dt> 
<dd>Standard query.</dd> 
<dt><b>IQUERY</b></dt> 
<dd>Inverse query. This option was removed in glibc 2.26, since it has not been supported by DNS servers for a very long time.</dd> 
<dt><b>NS_NOTIFY_OP</b></dt> 
<dd>Notify secondary of SOA (Start of Authority) change.</dd>
</dl>
<p><i>newrr</i> is currently unused.</p>
<p>The <b>res_nsend</b>() and <b>res_send</b>() function send a preformatted query given in <i>msg</i> of length <i>msglen</i> and returns the answer in <i>answer</i> which is of length <i>anslen</i>. They will call <b>res_ninit</b>()/<b>res_init</b>() if it has not already been called.</p>
<p>The <b>dn_comp</b>() function compresses the domain name <i>exp_dn</i> and stores it in the buffer <i>comp_dn</i> of length <i>length</i>. The compression uses an array of pointers <i>dnptrs</i> to previously compressed names in the current message. The first pointer points to the beginning of the message and the list ends with NULL. The limit of the array is specified by <i>lastdnptr</i>. If <i>dnptr</i> is NULL, domain names are not compressed. If <i>lastdnptr</i> is NULL, the list of labels is not updated.</p>
<p>The <b>dn_expand</b>() function expands the compressed domain name <i>comp_dn</i> to a full domain name, which is placed in the buffer <i>exp_dn</i> of size <i>length</i>. The compressed name is contained in a query or reply message, and <i>msg</i> points to the beginning of the message.</p>
<p>The resolver routines use configuration and state information contained in a <i>__res_state</i> structure (either passed as the <i>statep</i> argument, or in the global variable <i>_res</i>, in the case of the older nonreentrant functions). The only field of this structure that is normally manipulated by the user is the <i>options</i> field. This field can contain the bitwise &quot;OR&quot; of the following options:</p>
<dl> 
<dt><b>RES_INIT</b></dt> 
<dd>True if <b>res_ninit</b>() or <b>res_init</b>() has been called.</dd> 
<dt><b>RES_DEBUG</b></dt> 
<dd>Print debugging messages. This option is available only if glibc was built with debugging enabled, which is not the default.</dd> 
<dt><b>RES_AAONLY</b> (unimplemented; deprecated in glibc 2.25)</dt> 
<dd>Accept authoritative answers only. <b>res_send</b>() continues until it finds an authoritative answer or returns an error. This option was present but unimplemented until glibc 2.24; since glibc 2.25, it is deprecated, and its usage produces a warning.</dd> 
<dt><b>RES_USEVC</b></dt> 
<dd>Use TCP connections for queries rather than UDP datagrams.</dd> 
<dt><b>RES_PRIMARY</b> (unimplemented; deprecated in glibc 2.25)</dt> 
<dd>Query primary domain name server only. This option was present but unimplemented until glibc 2.24; since glibc 2.25, it is deprecated, and its usage produces a warning.</dd> 
<dt><b>RES_IGNTC</b></dt> 
<dd>Ignore truncation errors. Don't retry with TCP.</dd> 
<dt><b>RES_RECURSE</b></dt> 
<dd>Set the recursion desired bit in queries. Recursion is carried out by the domain name server, not by <b>res_send</b>(). [Enabled by default].</dd> 
<dt><b>RES_DEFNAMES</b></dt> 
<dd>If set, <b>res_search</b>() will append the default domain name to single component names—that is, those that do not contain a dot. [Enabled by default].</dd> 
<dt><b>RES_STAYOPEN</b></dt> 
<dd>Used with <b>RES_USEVC</b> to keep the TCP connection open between queries.</dd> 
<dt><b>RES_DNSRCH</b></dt> 
<dd>If set, <b>res_search</b>() will search for hostnames in the current domain and in parent domains. This option is used by <b><a href="/docs/linux/man/3-gethostbyname/">gethostbyname</a></b>(3). [Enabled by default].</dd> 
<dt><b>RES_INSECURE1</b></dt> 
<dd>Accept a response from a wrong server. This can be used to detect potential security hazards, but you need to compile glibc with debugging enabled and use <b>RES_DEBUG</b> option (for debug purpose only).</dd> 
<dt><b>RES_INSECURE2</b></dt> 
<dd>Accept a response which contains a wrong query. This can be used to detect potential security hazards, but you need to compile glibc with debugging enabled and use <b>RES_DEBUG</b> option (for debug purpose only).</dd> 
<dt><b>RES_NOALIASES</b></dt> 
<dd>Disable usage of <b>HOSTALIASES</b> environment variable.</dd> 
<dt><b>RES_USE_INET6</b></dt> 
<dd>Try an AAAA query before an A query inside the <b><a href="/docs/linux/man/3-gethostbyname/">gethostbyname</a></b>(3) function, and map IPv4 responses in IPv6 &quot;tunneled form&quot; if no AAAA records are found but an A record set exists. Since glibc 2.25, this option is deprecated, and its usage produces a warning; applications should use <b><a href="/docs/linux/man/3-getaddrinfo/">getaddrinfo</a></b>(3), rather than <b><a href="/docs/linux/man/3-gethostbyname/">gethostbyname</a></b>(3).</dd> 
<dt><b>RES_ROTATE</b></dt> 
<dd>Causes round-robin selection of name servers from among those listed. This has the effect of spreading the query load among all listed servers, rather than having all clients try the first listed server first every time.</dd> 
<dt><b>RES_NOCHECKNAME</b> (unimplemented; deprecated in glibc 2.25)</dt> 
<dd>Disable the modern BIND checking of incoming hostnames and mail names for invalid characters such as underscore (_), non-ASCII, or control characters. This option was present until glibc 2.24; since glibc 2.25, it is deprecated, and its usage produces a warning.</dd> 
<dt><b>RES_KEEPTSIG</b> (unimplemented; deprecated in glibc 2.25)</dt> 
<dd>Do not strip TSIG records. This option was present but unimplemented until glibc 2.24; since glibc 2.25, it is deprecated, and its usage produces a warning.</dd> 
<dt><b>RES_BLAST</b> (unimplemented; deprecated in glibc 2.25)</dt> 
<dd>Send each query simultaneously and recursively to all servers. This option was present but unimplemented until glibc 2.24; since glibc 2.25, it is deprecated, and its usage produces a warning.</dd> 
<dt><b>RES_USEBSTRING</b> (glibc 2.3.4 to glibc 2.24)</dt> 
<dd>Make reverse IPv6 lookups using the bit-label format described in RFC 2673; if this option is not set (which is the default), then nibble format is used. This option was removed in glibc 2.25, since it relied on a backward-incompatible DNS extension that was never deployed on the Internet.</dd> 
<dt><b>RES_NOIP6DOTINT</b> (glibc 2.24 and earlier)</dt> 
<dd>Use <i>ip6.arpa</i> zone in IPv6 reverse lookup instead of <i>ip6.int</i>, which is deprecated since glibc 2.3.4. This option is present up to and including glibc 2.24, where it is enabled by default. In glibc 2.25, this option was removed.</dd> 
<dt><b>RES_USE_EDNS0</b> (since glibc 2.6)</dt> 
<dd>Enables support for the DNS extensions (EDNS0) described in RFC 2671.</dd> 
<dt><b>RES_SNGLKUP</b> (since glibc 2.10)</dt> 
<dd>By default, glibc performs IPv4 and IPv6 lookups in parallel since glibc 2.9. Some appliance DNS servers cannot handle these queries properly and make the requests time out. This option disables the behavior and makes glibc perform the IPv6 and IPv4 requests sequentially (at the cost of some slowdown of the resolving process).</dd> 
<dt><b>RES_SNGLKUPREOP</b></dt> 
<dd>When <b>RES_SNGLKUP</b> option is enabled, opens a new socket for the each request.</dd> 
<dt><b>RES_USE_DNSSEC</b></dt> 
<dd>Use DNSSEC with OK bit in OPT record. This option implies <b>RES_USE_EDNS0</b>.</dd> 
<dt><b>RES_NOTLDQUERY</b></dt> 
<dd>Do not look up unqualified name as a top-level domain (TLD).</dd> 
<dt><b>RES_DEFAULT</b></dt> 
<dd>Default option which implies: <b>RES_RECURSE</b>, <b>RES_DEFNAMES</b>, <b>RES_DNSRCH</b>, and <b>RES_NOIP6DOTINT</b>.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>The <b>res_ninit</b>() and <b>res_init</b>() functions return 0 on success, or -1 if an error occurs.</p>
<p>The <b>res_nquery</b>(), <b>res_query</b>(), <b>res_nsearch</b>(), <b>res_search</b>(), <b>res_nquerydomain</b>(), <b>res_querydomain</b>(), <b>res_nmkquery</b>(), <b>res_mkquery</b>(), <b>res_nsend</b>(), and <b>res_send</b>() functions return the length of the response, or -1 if an error occurs.</p>
<p>The <b>dn_comp</b>() and <b>dn_expand</b>() functions return the length of the compressed name, or -1 if an error occurs.</p>
<p>In the case of an error return from <b>res_nquery</b>(), <b>res_query</b>(), <b>res_nsearch</b>(), <b>res_search</b>(), <b>res_nquerydomain</b>(), or <b>res_querydomain</b>(), the global variable <i>h_errno</i> (see <b><a href="/docs/linux/man/3-gethostbyname/">gethostbyname</a></b>(3)) can be consulted to determine the error.</p> <h2>FILES</h2>
<dl> 
<dt><i>/etc/resolv.conf</i></dt> 
<dd>resolver configuration file</dd> 
<dt><i>/etc/host.conf</i></dt> 
<dd>resolver configuration file</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>res_ninit (), res_nclose (), res_nquery (), res_nsearch (), res_nquerydomain (), res_nsend ()</td> <td>Thread safety</td> <td>MT-Safe locale</td> </tr> <tr> <td>res_nmkquery (), dn_comp (), dn_expand ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>None.</p> <h2>HISTORY</h2>
<p>4.3BSD.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-gethostbyname/">gethostbyname</a></b>(3), <b>resolv.conf</b>(5), <b><a href="/docs/linux/man/5-resolver/">resolver</a></b>(5), <b><a href="/docs/linux/man/7-hostname/">hostname</a></b>(7), <b><a href="/docs/linux/man/8-named/">named</a></b>(8)</p>
<p>The GNU C library source file <i>resolv/README</i>.</p>
