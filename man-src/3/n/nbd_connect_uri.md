---
title: "nbd_connect_uri(3)"
name: "nbd_connect_uri"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nbd_connect_uri/"
description: "nbd_connect_uri – connect to NBD URI"
---

<p>nbd_connect_uri – connect to NBD URI</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;libnbd.h&gt;
 int nbd_connect_uri (
       struct nbd_handle *h, const char *uri
     );</code></pre><h2>DESCRIPTION</h2>
<p>Connect (synchronously) to an NBD server and export by specifying the NBD URI. NBD URIs are a standard way to specify a network block device endpoint, using a syntax like &quot;nbd://example.com&quot; which is convenient, well defined and future proof.</p>
<p>This call works by parsing the URI parameter and calling <b>nbd_set_export_name</b>(3) and <b>nbd_set_tls</b>(3) and other calls as needed, followed by <b>nbd_connect_tcp</b>(3), <b>nbd_connect_unix</b>(3) or <b>nbd_connect_vsock</b>(3).</p>
<p>This call returns when the connection has been made. By default, this proceeds all the way to transmission phase, but <b>nbd_set_opt_mode</b>(3) can be used for manual control over option negotiation performed before transmission phase.</p> <h3>Example URIs supported</h3>
<dl> 
<dt>&quot;nbd://example.com&quot;</dt> 
<dd>Connect over TCP, unencrypted, to &quot;example.com&quot; port 10809.</dd> 
<dt>&quot;nbds://example.com&quot;</dt> 
<dd>Connect over TCP with TLS, to &quot;example.com&quot; port 10809. If the server does not support TLS then this will fail.</dd> 
<dt>&quot;nbd+unix:///foo?socket=/tmp/nbd.sock&quot;</dt> 
<dd>Connect over the Unix domain socket <i>/tmp/nbd.sock</i> to an NBD server running locally. The export name is set to &quot;foo&quot; (note without any leading &quot;/&quot; character).</dd> 
<dt>&quot;nbds+unix://alice@/?socket=/tmp/nbd.sock&amp;tls-certificates=certs&quot;</dt> 
<dd>Connect over a Unix domain socket, enabling TLS and setting the path to a directory containing certificates and keys.</dd> 
<dt>&quot;nbd+vsock:///&quot;</dt> 
<dd>In this scenario libnbd is running in a virtual machine. Connect over &quot;AF_VSOCK&quot; to an NBD server running on the hypervisor.</dd> 
<dt>&quot;nbd+ssh://server/&quot;</dt> 
<dd>Connect to remote &quot;server&quot; using Secure Shell, and tunnel NBD to an NBD server listening on port 10809.</dd>
</dl> <h3>NBD URI standard</h3>
<p>https://github.com/NetworkBlockDevice/nbd/blob/master/doc/uri.md documents the NBD URI standard.</p>
<p>In the documentation below, <i>Non-standard</i> indicates features supported in libnbd which are not a part of the NBD URI standard, meaning that other NBD URI parsers might not support them or might implement things differently.</p> <h3>URI scheme</h3>
<p>The scheme is the part before the first &quot;:&quot;. The following schemes are supported in the current version of libnbd:</p>
<dl> 
<dt>&quot;nbd:&quot;</dt> 
<dd>Connect over TCP without using TLS.</dd> 
<dt>&quot;nbds:&quot;</dt> 
<dd>Connect over TCP. TLS is required and the connection will fail if the server does not support TLS.</dd> 
<dt>&quot;nbd+unix:&quot;</dt> 
 
<dt>&quot;nbds+unix:&quot;</dt> 
<dd>Connect over a Unix domain socket, without or with TLS respectively. The &quot;socket&quot; parameter is required.</dd> 
<dt>&quot;nbd+vsock:&quot;</dt> 
 
<dt>&quot;nbds+vsock:&quot;</dt> 
<dd><i>Non-standard</i> <p>Connect over the &quot;AF_VSOCK&quot; transport, without or with TLS respectively. You can use <b>nbd_supports_vsock</b>(3) to see if this build of libnbd supports &quot;AF_VSOCK&quot;.</p> </dd> 
<dt>&quot;nbd+ssh:&quot;</dt> 
 
<dt>&quot;nbds+ssh:&quot;</dt> 
<dd><i>Non-standard, libnbd ≥ 1.22</i> <p>Tunnel NBD over a Secure Shell connection. This requires that <b><a href="/docs/linux/man/1-ssh/">ssh</a></b>(1) is installed locally, and that <b><a href="/docs/linux/man/1-nc/">nc</a></b>(1) (from the nmap project) is installed on the remote server.</p> </dd>
</dl> <h3>URI authority</h3>
<p>The authority part of the URI &quot;[username@][servername][:port]&quot; is parsed depending on the transport. For TCP it specifies the server to connect to and optional port number. For &quot;+unix&quot; it should not be present. For &quot;+vsock&quot; the server name is the numeric CID (eg. 2 to connect to the host), and the optional port number may be present. For &quot;+ssh&quot; the Secure Shell server and optional port. If the &quot;username&quot; is present it is used for TLS authentication or the SSH username.</p> <h3>URI export name</h3>
<p>For all transports, an export name may be present, parsed in accordance with the NBD URI specification. Note that the initial &quot;/&quot; character is not part of the export name:</p>

<pre> URI                    export name
 nbd://localhost/       &quot;&quot;        (empty string)
 nbd://localhost/export &quot;export&quot;
</pre>
<p>It is possible to override the export name programmatically by using <b>nbd_set_opt_mode</b>(3) to enable option mode, then using <b>nbd_set_export_name</b>(3) and <b>nbd_opt_go</b>(3) as part of subsequent negotiation.</p> <h3>URI query</h3>
<p>Finally the query part of the URI can contain:</p>
<dl> 
<dt><b>compress=true</b></dt> 
<dd><i>Non-standard, libnbd ≥ 1.24</i> <p>For SSH transport only, enable compression. The default is false.</p> </dd> 
<dt><b>nbd-port=</b>&quot;PORT&quot;</dt> 
<dd><i>Non-standard, libnbd ≥ 1.24</i> <p>Override the port number from the authority part of the URI.</p> <p>For SSH transport, this specifies the port used to connect to the NBD server, but the port in the authority field is used for the SSH connection.</p> </dd> 
<dt><b>socket=</b><i>SOCKET</i></dt> 
<dd>Specifies the Unix domain socket to connect on. Must be present for the &quot;+unix&quot; transport, optional for &quot;+ssh&quot;, and must not be present for the other transports.</dd> 
<dt><b>tls-certificates=</b><i>DIR</i></dt> 
<dd><i>Non-standard, libnbd ≥ 1.10</i> <p>Set the certificates directory. See <b>nbd_set_tls_certificates</b>(3). Note this is not allowed by default - see next section.</p> </dd> 
<dt><b>tls-hostname=</b>&quot;SERVER&quot;</dt> 
<dd><i>libnbd ≥ 1.22</i> <p>Set the TLS hostname. See <b>nbd_set_tls_hostname</b>(3).</p> </dd> 
<dt><b>tls-priority=</b>&quot;PRIORITY&quot;</dt> 
<dd><i>Non-standard, libnbd ≥ 1.24</i> <p>Override the TLS priority string. See <b>nbd_set_tls_priority</b>(3). This is not allowed by default - see next section.</p> </dd> 
<dt><b>tls-psk-file=</b><i>PSKFILE</i></dt> 
<dd><i>Non-standard</i> <p>Set the PSK file. See <b>nbd_set_tls_psk_file</b>(3). Note this is not allowed by default - see next section.</p> </dd> 
<dt><b>tls-username=</b>&quot;USER&quot;</dt> 
<dd><i>Non-standard, libnbd ≥ 1.24</i> <p>Override the username from the authority part of the URI.</p> <p>For SSH transport, this specifies the TLS username for connecting to the NBD server, but the user in the authority field is used for the SSH connection.</p> </dd> 
<dt><b>tls-verify-peer=false</b></dt> 
<dd>Do not verify the server certificate. See <b>nbd_set_tls_verify_peer</b>(3). The default is &quot;true&quot;.</dd>
</dl> <h3>Disabling URI features</h3>
<p>For security reasons you might want to disable certain URI features. Pre-filtering URIs is error-prone and should not be attempted. Instead use the libnbd APIs below to control what can appear in URIs. Note you must call these functions on the same handle before calling <b>nbd_connect_uri</b>(3) or <b>nbd_aio_connect_uri</b>(3).</p>
<dl> 
<dt>TCP, Unix domain socket, &quot;AF_VSOCK&quot; or SSH transports</dt> 
<dd>Default: all allowed <p>To select which transports are allowed call <b>nbd_set_uri_allow_transports</b>(3).</p> </dd> 
<dt>TLS</dt> 
<dd>Default: both non-TLS and TLS connections allowed <p>To force TLS off or on in URIs call <b>nbd_set_uri_allow_tls</b>(3).</p> </dd> 
<dt>TLS priority</dt> 
<dd>Default: denied <p>To allow the TLS priority to be set in URIs call <b>nbd_set_uri_allow_tls_priority</b>(3).</p> </dd> 
<dt>Connect to Unix domain socket in the local filesystem</dt> 
<dd>Default: allowed <p>To prevent this you must disable the &quot;+unix&quot; transport using <b>nbd_set_uri_allow_transports</b>(3).</p> </dd> 
<dt>Read from local files</dt> 
<dd>Default: denied <p>To allow URIs to contain references to local files (eg. for parameters like &quot;tls-psk-file&quot;) call <b>nbd_set_uri_allow_local_file</b>(3).</p> </dd>
</dl> <h3>Optional features</h3>
<p>This call will fail if libnbd was not compiled with libxml2; you can test whether this is the case with <b>nbd_supports_uri</b>(3).</p>
<p>Support for URIs that require TLS will fail if libnbd was not compiled with gnutls; you can test whether this is the case with <b>nbd_supports_tls</b>(3).</p> <h3>Constructing a URI from an existing connection</h3>
<p>See <b>nbd_get_uri</b>(3).</p> <h3>See if a string is an NBD URI</h3>
<p>See <b>nbd_is_uri</b>(3).</p> <h3>Differences from qemu and glib parsing of NBD URIs</h3>
<p><b><a href="/docs/linux/man/1-qemu/">qemu</a></b>(1) also supports NBD URIs and has a separate URI parser. In qemu ≤ 9.0 this was done using their own parser. In qemu ≥ 9.1 this is done using glib &quot;g_uri&quot; functions. The current (glib-based) parser does not parse the export name part of the URI in exactly the same way as libnbd, which may cause URIs to work in libnbd but not in qemu or <i>vice versa</i>. Only URIs using exportnames should be affected. For details see https://gitlab.com/qemu-project/qemu/-/issues/2584.</p> <h3>Limitations on vsock port numbers</h3>
<p>The <b><a href="/docs/linux/man/7-vsock/">vsock</a></b>(7) protocol allows 32 bit unsigned ports, reserving ports 0, 1 and 2 for special purposes. In Linux, ports &lt; 1024 are reserved for privileged processes.</p>
<p>libxml2 (used to parse the URI) imposes additional restrictions. libxml2 &lt; 2.9 limited port numbers to 99,999,999. libxml2 ≥ 2.9 limits port numbers to ≤ 0x7fff_ffff (31 bits).</p>
<p>libnbd ≥ 1.24 allows you to override the port field by adding &quot;?nbd-port=PORT&quot; to the URI, allowing you to use any vsock port number.</p> <h2>RETURN VALUE</h2>
<p>If the call is successful the function returns 0.</p> <h2>ERRORS</h2>
<p>On error -1 is returned.</p>
<p>Refer to &quot;ERROR HANDLING&quot; in <b>libnbd</b>(3) for how to get further details of the error.</p>
<p>The following parameters must not be NULL: &quot;h&quot;, &quot;uri&quot;. For more information see &quot;Non-NULL parameters&quot; in <b>libnbd</b>(3).</p> <h2>HANDLE STATE</h2>
<p>nbd_connect_uri can be called when the handle is in the following state:</p>

<pre> ┌─────────────────────────────────────┬─────────────────────────┐
 │ Handle created, before connecting   │ ✅ allowed              │
 │ Connecting                          │ ❌ error                │
 │ Connecting &amp; handshaking (opt_mode) │ ❌ error                │
 │ Connected to the server             │ ❌ error                │
 │ Connection shut down                │ ❌ error                │
 │ Handle dead                         │ ❌ error                │
 └─────────────────────────────────────┴─────────────────────────┘
</pre> <h2>VERSION</h2>
<p>This function first appeared in libnbd 1.0.</p>
<p>If you need to test if this function is available at compile time check if the following macro is defined:</p>

<pre> #define LIBNBD_HAVE_NBD_CONNECT_URI 1
</pre> <h2>EXAMPLE</h2>
<p>This example is also available as <i>examples/connect-uri.c</i> in the libnbd source code.</p>

<pre> /* This example shows how to connect to an NBD
  * server using the server's NBD URI.
  *
  * To test this with a recent version of nbdkit
  * that supports the '$uri' syntax, do:
  *
  * nbdkit -U - random 1M \
  *   --run './connect-uri $uri'
  *
  * To test connecting to a remote NBD server
  * listening on port 10809, do:
  *
  * ./connect-uri nbd://remote/
  */
 #include &lt;stdio.h&gt;
 #include &lt;stdlib.h&gt;
 #include &lt;stdbool.h&gt;
 #include &lt;string.h&gt;
 #include &lt;stdint.h&gt;
 #include &lt;inttypes.h&gt;
 #include &lt;libnbd.h&gt;
 int
 main (int argc, char *argv[])
 {
   struct nbd_handle *nbd;
   char *s;
   int64_t size;
   if (argc != 2) {
     fprintf (stderr, &quot;usage: %s URI\n&quot;,
              argv[0]);
     exit (EXIT_FAILURE);
   }
   /* Create the libnbd handle. */
   nbd = nbd_create ();
   if (nbd == NULL) {
     fprintf (stderr, &quot;%s\n&quot;, nbd_get_error ());
     exit (EXIT_FAILURE);
   }
   /* Request full information
    * (for nbd_get_canonical_export_name below)
    */
 #if LIBNBD_HAVE_NBD_SET_FULL_INFO
   if (nbd_set_full_info (nbd, true) == -1) {
     fprintf (stderr, &quot;%s\n&quot;, nbd_get_error ());
     exit (EXIT_FAILURE);
   }
 #endif
   /* Connect to the NBD URI. */
   printf (&quot;connecting to %s ...\n&quot;, argv[1]);
   fflush (stdout);
   if (nbd_connect_uri (nbd, argv[1]) == -1) {
     fprintf (stderr, &quot;%s\n&quot;, nbd_get_error ());
     exit (EXIT_FAILURE);
   }
   printf (&quot;connected\n&quot;);
   /* Print the URI, export name, size and other info. */
   printf (&quot;requested URI: %s\n&quot;, argv[1]);
   s = nbd_get_uri (nbd);
   printf (&quot;generated URI: %s\n&quot;, s ? s : &quot;NULL&quot;);
   free (s);
   size = nbd_get_size (nbd);
   if (size == -1) {
     fprintf (stderr, &quot;%s\n&quot;, nbd_get_error ());
     exit (EXIT_FAILURE);
   }
   printf (&quot;size: %&quot; PRIi64 &quot;\n&quot;, size);
   s = nbd_get_export_name (nbd);
   printf (&quot;requested export name: %s\n&quot;, s ? s : &quot;NULL&quot;);
   free (s);
 #if LIBNBD_HAVE_NBD_GET_CANONICAL_EXPORT_NAME
   s = nbd_get_canonical_export_name (nbd);
   printf (&quot;canonical export name: %s\n&quot;, s ? s : &quot;NULL&quot;);
   free (s);
 #endif
 #if LIBNBD_HAVE_NBD_GET_EXPORT_DESCRIPTION
   s = nbd_get_export_description (nbd);
   printf (&quot;export description: %s\n&quot;, s ? s : &quot;NULL&quot;);
   free (s);
 #endif
   /* Close the libnbd handle. */
   nbd_close (nbd);
   exit (EXIT_SUCCESS);
 }
</pre> <h2>SEE ALSO</h2>
<p><b>nbd_aio_connect_uri</b>(3), <b>nbd_connect_tcp</b>(3), <b>nbd_connect_unix</b>(3), <b>nbd_connect_uri</b>(3), <b>nbd_connect_vsock</b>(3), <b>nbd_create</b>(3), <b>nbd_get_uri</b>(3), <b>nbd_is_uri</b>(3), <b>nbd_opt_go</b>(3), <b>nbd_set_export_name</b>(3), <b>nbd_set_opt_mode</b>(3), <b>nbd_set_tls</b>(3), <b>nbd_set_tls_certificates</b>(3), <b>nbd_set_tls_hostname</b>(3), <b>nbd_set_tls_priority</b>(3), <b>nbd_set_tls_psk_file</b>(3), <b>nbd_set_tls_verify_peer</b>(3), <b>nbd_set_uri_allow_local_file</b>(3), <b>nbd_set_uri_allow_tls</b>(3), <b>nbd_set_uri_allow_tls_priority</b>(3), <b>nbd_set_uri_allow_transports</b>(3), <b>nbd_supports_tls</b>(3), <b>nbd_supports_uri</b>(3), <b>nbd_supports_vsock</b>(3), <b>libnbd</b>(3), <b><a href="/docs/linux/man/1-nbdkit-ssh-plugin/">nbdkit-ssh-plugin</a></b>(1), <b><a href="/docs/linux/man/1-nc/">nc</a></b>(1), <b><a href="/docs/linux/man/1-qemu/">qemu</a></b>(1), <b><a href="/docs/linux/man/1-ssh/">ssh</a></b>(1), <b><a href="/docs/linux/man/7-vsock/">vsock</a></b>(7), https://github.com/NetworkBlockDevice/nbd/blob/master/doc/uri.md.</p> <h2>AUTHORS</h2>
<p>Eric Blake</p>
<p>Richard W.M. Jones</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the GNU Lesser General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This library is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU Lesser General Public License for more details.</p>
<p>You should have received a copy of the GNU Lesser General Public License along with this library; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA</p>
