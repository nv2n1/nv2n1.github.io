---
title: "nbd_set_tls(3)"
name: "nbd_set_tls"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nbd_set_tls/"
description: "nbd_set_tls – enable or require TLS (authentication and encryption)"
---

<p>nbd_set_tls – enable or require TLS (authentication and encryption)</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;libnbd.h&gt;
 int nbd_set_tls (
       struct nbd_handle *h, int tls
     );</code></pre><h2>DESCRIPTION</h2>
<p>Enable or require TLS (authenticated and encrypted connections) to the NBD server. The possible settings are:</p>
<dl> 
<dt>&quot;LIBNBD_TLS_DISABLE&quot;</dt> 
<dd>Disable TLS. (The default setting, unless using <b>nbd_connect_uri</b>(3) with a URI that requires TLS). <p>This setting is also necessary if you use <b>nbd_set_opt_mode</b>(3) and want to interact in plaintext with a server that implements the NBD protocol's &quot;SELECTIVETLS&quot; mode, prior to enabling TLS with <b>nbd_opt_starttls</b>(3). Most NBD servers with TLS support prefer the NBD protocol's &quot;FORCEDTLS&quot; mode, so this sort of manual interaction tends to be useful mainly during integration testing.</p> </dd> 
<dt>&quot;LIBNBD_TLS_ALLOW&quot;</dt> 
<dd>Enable TLS if possible. <p>This option is insecure (or best effort) in that in some cases it will fall back to an unencrypted and/or unauthenticated connection if TLS could not be established. Use &quot;LIBNBD_TLS_REQUIRE&quot; below if the connection must be encrypted.</p> <p>Some servers will drop the connection if TLS fails so fallback may not be possible.</p> </dd> 
<dt>&quot;LIBNBD_TLS_REQUIRE&quot;</dt> 
<dd>Require an encrypted and authenticated TLS connection. Always fail to connect if the connection is not encrypted and authenticated.</dd>
</dl>
<p>As well as calling this you may also need to supply the path to the certificates directory (<b>nbd_set_tls_certificates</b>(3)), the username (<b>nbd_set_tls_username</b>(3)) and/or the Pre-Shared Keys (PSK) file (<b>nbd_set_tls_psk_file</b>(3)). For now, when using <b>nbd_connect_uri</b>(3), any URI query parameters related to TLS are not handled automatically. Setting the level higher than zero will fail if libnbd was not compiled against gnutls; you can test whether this is the case with <b>nbd_supports_tls</b>(3).</p> <h2>RETURN VALUE</h2>
<p>If the call is successful the function returns 0.</p> <h2>ERRORS</h2>
<p>On error -1 is returned.</p>
<p>Refer to &quot;ERROR HANDLING&quot; in <b>libnbd</b>(3) for how to get further details of the error.</p>
<p>The following parameters must not be NULL: &quot;h&quot;. For more information see &quot;Non-NULL parameters&quot; in <b>libnbd</b>(3).</p> <h2>HANDLE STATE</h2>
<p>nbd_set_tls can be called when the handle is in the following state:</p>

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

<pre> #define LIBNBD_HAVE_NBD_SET_TLS 1
</pre> <h2>EXAMPLE</h2>
<p>This example is also available as <i>examples/encryption.c</i> in the libnbd source code.</p>

<pre> /* An example showing how to connect to a server which is
  * using TLS encryption.
  *
  * This requires nbdkit, and psktool from gnutls.
  *
  * Both libnbd and nbdkit support TLS-PSK which is a
  * simpler-to-deploy form of encryption.  (Of course
  * certificate-based encryption is also supported, but
  * it’s harder to make a self-contained example).
  */
 #include &lt;stdio.h&gt;
 #include &lt;stdlib.h&gt;
 #include &lt;string.h&gt;
 #include &lt;unistd.h&gt;
 #include &lt;libnbd.h&gt;
 #define TMPDIR &quot;/tmp/XXXXXX&quot;
 #define KEYS &quot;keys.psk&quot;
 #define USERNAME &quot;alice&quot;
 static char dir[] = TMPDIR;
 static char keys[] = TMPDIR &quot;/&quot; KEYS;
 static char cmd[] =
   &quot;psktool -u &quot; USERNAME &quot; -p &quot; TMPDIR &quot;/&quot; KEYS;
 /* Remove the temporary keys file when the program
  * exits.
  */
 static void
 cleanup_keys (void)
 {
   unlink (keys);
   rmdir (dir);
 }
 /* Create the temporary keys file to share with the
  * server.
  */
 static void
 create_keys (void)
 {
   size_t i;
   if (mkdtemp (dir) == NULL) {
     perror (&quot;mkdtemp&quot;);
     exit (EXIT_FAILURE);
   }
   i = strlen (cmd) - strlen (TMPDIR) - strlen (KEYS) - 1;
   memcpy (&amp;cmd[i], dir, strlen (TMPDIR));
   memcpy (keys, dir, strlen (TMPDIR));
   if (system (cmd) != 0) {
     fprintf (stderr, &quot;psktool command failed\n&quot;);
     exit (EXIT_FAILURE);
   }
   atexit (cleanup_keys);
 }
 int
 main (int argc, char *argv[])
 {
   struct nbd_handle *nbd;
   char buf[512];
   create_keys ();
   /* Create the libnbd handle. */
   nbd = nbd_create ();
   if (nbd == NULL) {
     fprintf (stderr, &quot;%s\n&quot;, nbd_get_error ());
     exit (EXIT_FAILURE);
   }
   /* Enable TLS in the client. */
   if (nbd_set_tls (nbd, LIBNBD_TLS_REQUIRE) == -1) {
     fprintf (stderr, &quot;%s\n&quot;, nbd_get_error ());
     exit (EXIT_FAILURE);
   }
   /* Enable TLS-PSK and pass the keys filename. */
   if (nbd_set_tls_psk_file (nbd, keys) == -1) {
     fprintf (stderr, &quot;%s\n&quot;, nbd_get_error ());
     exit (EXIT_FAILURE);
   }
   /* Set the local username for authentication. */
   if (nbd_set_tls_username (nbd, USERNAME) == -1) {
     fprintf (stderr, &quot;%s\n&quot;, nbd_get_error ());
     exit (EXIT_FAILURE);
   }
   /* Run nbdkit as a subprocess, enabling and requiring
    * TLS-PSK encryption.
    */
   char *args[] = {
     &quot;nbdkit&quot;, &quot;-s&quot;, &quot;--exit-with-parent&quot;,
     &quot;--tls&quot;, &quot;require&quot;, &quot;--tls-psk&quot;, keys,
     &quot;pattern&quot;, &quot;size=1M&quot;, NULL
   };
   if (nbd_connect_command (nbd, args) == -1) {
     fprintf (stderr, &quot;%s\n&quot;, nbd_get_error ());
     exit (EXIT_FAILURE);
   }
   /* Read the first sector. */
   if (nbd_pread (nbd, buf, sizeof buf, 0, 0) == -1) {
     fprintf (stderr, &quot;%s\n&quot;, nbd_get_error ());
     exit (EXIT_FAILURE);
   }
   /* TLS connections must be shut down. */
   if (nbd_shutdown (nbd, 0) == -1) {
     fprintf (stderr, &quot;%s\n&quot;, nbd_get_error ());
     exit (EXIT_FAILURE);
   }
   /* Close the libnbd handle. */
   nbd_close (nbd);
   exit (EXIT_SUCCESS);
 }
</pre> <h2>SEE ALSO</h2>
<p><b>nbd_connect_uri</b>(3), <b>nbd_create</b>(3), <b>nbd_get_tls</b>(3), <b>nbd_get_tls_negotiated</b>(3), <b>nbd_opt_starttls</b>(3), <b>nbd_set_opt_mode</b>(3), <b>nbd_set_tls_certificates</b>(3), <b>nbd_set_tls_priority</b>(3), <b>nbd_set_tls_psk_file</b>(3), <b>nbd_set_tls_username</b>(3), <b>nbd_supports_tls</b>(3), &quot;ENCRYPTION AND AUTHENTICATION&quot; in <b>libnbd</b>(3), <b>libnbd</b>(3).</p> <h2>AUTHORS</h2>
<p>Eric Blake</p>
<p>Richard W.M. Jones</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the GNU Lesser General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This library is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU Lesser General Public License for more details.</p>
<p>You should have received a copy of the GNU Lesser General Public License along with this library; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA</p>
