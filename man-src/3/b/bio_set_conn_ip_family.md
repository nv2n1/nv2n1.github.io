---
title: "BIO_set_conn_ip_family(3)"
name: "bio_set_conn_ip_family"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio_set_conn_ip_family/"
description: "BIO_s_connect, BIO_new_connect, BIO_set_conn_hostname, BIO_set_conn_port, BIO_set_conn_address, BIO_set_conn_ip_family, BIO_get_conn_hostname, BIO_get_conn_port, BIO_get_conn_address, BIO_get_conn_ip_family, BIO_set_nbio, BIO_set_sock_type, BIO_get_sock_type, BIO_get0_dgram_bio, BIO_do_connect – connect BIO"
---

<p>BIO_s_connect, BIO_new_connect, BIO_set_conn_hostname, BIO_set_conn_port, BIO_set_conn_address, BIO_set_conn_ip_family, BIO_get_conn_hostname, BIO_get_conn_port, BIO_get_conn_address, BIO_get_conn_ip_family, BIO_set_nbio, BIO_set_sock_type, BIO_get_sock_type, BIO_get0_dgram_bio, BIO_do_connect - connect BIO</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/bio.h&gt;
 const BIO_METHOD *BIO_s_connect(void);
 BIO *BIO_new_connect(const char *name);
 long BIO_set_conn_hostname(BIO *b, char *name);
 long BIO_set_conn_port(BIO *b, char *port);
 long BIO_set_conn_address(BIO *b, BIO_ADDR *addr);
 long BIO_set_conn_ip_family(BIO *b, long family);
 const char *BIO_get_conn_hostname(BIO *b);
 const char *BIO_get_conn_port(BIO *b);
 const BIO_ADDR *BIO_get_conn_address(BIO *b);
 const long BIO_get_conn_ip_family(BIO *b);
 long BIO_set_nbio(BIO *b, long n);
 int BIO_set_sock_type(BIO *b, int sock_type);
 int BIO_get_sock_type(BIO *b);
 int BIO_get0_dgram_bio(BIO *B, BIO **dgram_bio);
 long BIO_do_connect(BIO *b);</code></pre><h2>DESCRIPTION</h2>
<p><b>BIO_s_connect()</b> returns the connect BIO method. This is a wrapper round the platform's TCP/IP socket connection routines.</p>
<p>Using connect BIOs, TCP/IP connections can be made and data transferred using only BIO routines. In this way any platform specific operations are hidden by the BIO abstraction.</p>
<p>Read and write operations on a connect BIO will perform I/O on the underlying connection. If no connection is established and the port and hostname (see below) is set up properly then a connection is established first.</p>
<p>Connect BIOs support <b>BIO_puts()</b> and <b>BIO_gets()</b>.</p>
<p>If the close flag is set on a connect BIO then any active connection is shutdown and the socket closed when the BIO is freed.</p>
<p>Calling <b>BIO_reset()</b> on a connect BIO will close any active connection and reset the BIO into a state where it can connect to the same host again.</p>
<p><b>BIO_new_connect()</b> combines <b>BIO_new()</b> and <b>BIO_set_conn_hostname()</b> into a single call: that is it creates a new connect BIO with hostname <b>name</b>.</p>
<p><b>BIO_set_conn_hostname()</b> uses the string <b>name</b> to set the hostname. The hostname can be an IP address; if the address is an IPv6 one, it must be enclosed in brackets &quot;[&quot; and &quot;]&quot;. The hostname can also include the port in the form hostname:port; see <b>BIO_parse_hostserv</b>(3) and <b>BIO_set_conn_port()</b> for details.</p>
<p><b>BIO_set_conn_port()</b> sets the port to <b>port</b>. <b>port</b> can be the numerical form or a service string such as &quot;http&quot;, which will be mapped to a port number using the system function <b>getservbyname()</b>.</p>
<p><b>BIO_set_conn_address()</b> sets the address and port information using a <b>BIO_ADDR</b>(3ssl).</p>
<p><b>BIO_set_conn_ip_family()</b> sets the IP family.</p>
<p><b>BIO_get_conn_hostname()</b> returns the hostname of the connect BIO or NULL if the BIO is initialized but no hostname is set. This return value is an internal pointer which should not be modified.</p>
<p><b>BIO_get_conn_port()</b> returns the port as a string. This return value is an internal pointer which should not be modified.</p>
<p><b>BIO_get_conn_address()</b> returns the address information as a BIO_ADDR. This return value is an internal pointer which should not be modified.</p>
<p><b>BIO_get_conn_ip_family()</b> returns the IP family of the connect BIO.</p>
<p><b>BIO_set_nbio()</b> sets the non blocking I/O flag to <b>n</b>. If <b>n</b> is zero then blocking I/O is set. If <b>n</b> is 1 then non blocking I/O is set. Blocking I/O is the default. The call to <b>BIO_set_nbio()</b> should be made before the connection is established because non blocking I/O is set during the connect process.</p>
<p><b>BIO_do_connect()</b> attempts to connect the supplied BIO. This performs an SSL/TLS handshake as far as supported by the BIO. For non-SSL BIOs the connection is done typically at TCP level. If domain name resolution yields multiple IP addresses all of them are tried after <b>connect()</b> failures. The function returns 1 if the connection was established successfully. A zero or negative value is returned if the connection could not be established. The call <b>BIO_should_retry()</b> should be used for non blocking connect BIOs to determine if the call should be retried. If a connection has already been established this call has no effect.</p>
<p><b>BIO_set_sock_type()</b> can be used to set a socket type value as would be passed in a call to <b><a href="/docs/linux/man/2-socket/">socket</a></b>(2). The only currently supported values are <b>SOCK_STREAM</b> (the default) and <b>SOCK_DGRAM</b>. If <b>SOCK_DGRAM</b> is configured, the connection created is a UDP datagram socket handled via <b>BIO_s_datagram</b>(3). I/O calls such as <b>BIO_read</b>(3) and <b>BIO_write</b>(3) are forwarded transparently to an internal <b>BIO_s_datagram</b>(3) instance. The created <b>BIO_s_datagram</b>(3) instance can be retrieved using <b>BIO_get0_dgram_bio()</b> if desired, which writes a pointer to the <b>BIO_s_datagram</b>(3) instance to <i>*dgram_bio</i>. The lifetime of the internal <b>BIO_s_datagram</b>(3) is managed by <b>BIO_s_connect()</b> and does not need to be freed by the caller.</p>
<p><b>BIO_get_sock_type()</b> retrieves the value set using <b>BIO_set_sock_type()</b>.</p> <h2>NOTES</h2>
<p>If blocking I/O is set then a non positive return value from any I/O call is caused by an error condition, although a zero return will normally mean that the connection was closed.</p>
<p>If the port name is supplied as part of the hostname then this will override any value set with <b>BIO_set_conn_port()</b>. This may be undesirable if the application does not wish to allow connection to arbitrary ports. This can be avoided by checking for the presence of the ':' character in the passed hostname and either indicating an error or truncating the string at that point.</p>
<p>The values returned by <b>BIO_get_conn_hostname()</b>, <b>BIO_get_conn_address()</b>, and <b>BIO_get_conn_port()</b> are updated when a connection attempt is made. Before any connection attempt the values returned are those set by the application itself.</p>
<p>Applications do not have to call <b>BIO_do_connect()</b> but may wish to do so to separate the connection process from other I/O processing.</p>
<p>If non blocking I/O is set then retries will be requested as appropriate.</p>
<p>It addition to <b>BIO_should_read()</b> and <b>BIO_should_write()</b> it is also possible for <b>BIO_should_io_special()</b> to be true during the initial connection process with the reason BIO_RR_CONNECT. If this is returned then this is an indication that a connection attempt would block, the application should then take appropriate action to wait until the underlying socket has connected and retry the call.</p>
<p><b>BIO_set_conn_hostname()</b>, <b>BIO_set_conn_port()</b>, <b>BIO_get_conn_hostname()</b>, <b>BIO_set_conn_address()</b>, <b>BIO_get_conn_port()</b>, <b>BIO_get_conn_address()</b>, <b>BIO_set_conn_ip_family()</b>, <b>BIO_get_conn_ip_family()</b>, <b>BIO_set_nbio()</b>, and <b>BIO_do_connect()</b> are macros.</p> <h2>RETURN VALUES</h2>
<p><b>BIO_s_connect()</b> returns the connect BIO method.</p>
<p><b>BIO_set_conn_address()</b>, <b>BIO_set_conn_port()</b>, and <b>BIO_set_conn_ip_family()</b> return 1 or &lt;=0 if an error occurs.</p>
<p><b>BIO_set_conn_hostname()</b> returns 1 on success and &lt;=0 on failure.</p>
<p><b>BIO_get_conn_address()</b> returns the address information or NULL if none was set.</p>
<p><b>BIO_get_conn_hostname()</b> returns the connected hostname or NULL if none was set.</p>
<p><b>BIO_get_conn_ip_family()</b> returns the address family or -1 if none was set.</p>
<p><b>BIO_get_conn_port()</b> returns a string representing the connected port or NULL if not set.</p>
<p><b>BIO_set_nbio()</b> returns 1 or &lt;=0 if an error occurs.</p>
<p><b>BIO_do_connect()</b> returns 1 if the connection was successfully established and &lt;=0 if the connection failed.</p>
<p><b>BIO_set_sock_type()</b> returns 1 on success or 0 on failure.</p>
<p><b>BIO_get_sock_type()</b> returns a socket type or 0 if the call is not supported.</p>
<p><b>BIO_get0_dgram_bio()</b> returns 1 on success or 0 on failure.</p> <h2>EXAMPLES</h2>
<p>This is example connects to a webserver on the local host and attempts to retrieve a page and copy the result to standard output.</p>

<pre> BIO *cbio, *out;
 int len;
 char tmpbuf[1024];
 cbio = BIO_new_connect(&quot;localhost:http&quot;);
 out = BIO_new_fp(stdout, BIO_NOCLOSE);
 if (BIO_do_connect(cbio) &lt;= 0) {
     fprintf(stderr, &quot;Error connecting to server\n&quot;);
     ERR_print_errors_fp(stderr);
     exit(1);
 }
 BIO_puts(cbio, &quot;GET / HTTP/1.0\n\n&quot;);
 for (;;) {
     len = BIO_read(cbio, tmpbuf, 1024);
     if (len &lt;= 0)
         break;
     BIO_write(out, tmpbuf, len);
 }
 BIO_free(cbio);
 BIO_free(out);
</pre> <h2>SEE ALSO</h2>
<p><b>BIO_ADDR</b>(3), <b>BIO_parse_hostserv</b>(3)</p> <h2>HISTORY</h2>
<p><b>BIO_set_conn_int_port()</b>, <b>BIO_get_conn_int_port()</b>, <b>BIO_set_conn_ip()</b>, and <b>BIO_get_conn_ip()</b> were removed in OpenSSL 1.1.0. Use <b>BIO_set_conn_address()</b> and <b>BIO_get_conn_address()</b> instead.</p>
<p>Connect BIOs support <b>BIO_gets()</b>, <b>BIO_get0_dgram_bio()</b>, <b>BIO_get_sock_type()</b>, <b>BIO_set_sock_type()</b> were added in OpenSSL 3.2.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2000-2025 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
