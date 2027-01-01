---
title: "nbd_opt_list(3)"
name: "nbd_opt_list"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nbd_opt_list/"
description: "nbd_opt_list – request the server to list all exports during negotiation"
---

<p>nbd_opt_list – request the server to list all exports during negotiation</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;libnbd.h&gt;
 typedef struct {
   int (*callback) (void *user_data, const char *name,
                    const char *description);
   void *user_data;
   void (*free) (void *user_data);
 } nbd_list_callback;
 int nbd_opt_list (
       struct nbd_handle *h,
       nbd_list_callback list_callback
     );</code></pre><h2>DESCRIPTION</h2>
<p>Request that the server list all exports that it supports. This can only be used if <b>nbd_set_opt_mode</b>(3) enabled option mode.</p>
<p>The &quot;list&quot; function is called once per advertised export, with any &quot;user_data&quot; passed to this function, and with &quot;name&quot; and &quot;description&quot; supplied by the server. Many servers omit descriptions, in which case &quot;description&quot; will be an empty string. Remember that it is not safe to call <b>nbd_set_export_name</b>(3) from within the context of the callback function; rather, your code must copy any &quot;name&quot; needed for later use after this function completes. At present, the return value of the callback is ignored, although a return of -1 should be avoided.</p>
<p>For convenience, when this function succeeds, it returns the number of exports that were advertised by the server.</p>
<p>Not all servers understand this request, and even when it is understood, the server might intentionally send an empty list to avoid being an information leak, may encounter a failure after delivering partial results, or may refuse to answer more than one query per connection in the interest of avoiding negotiation that does not resolve. Thus, this function may succeed even when no exports are reported, or may fail but have a non-empty list. Likewise, the NBD protocol does not specify an upper bound for the number of exports that might be advertised, so client code should be aware that a server may send a lengthy list.</p>
<p>For <b><a href="/docs/linux/man/1-nbd-server/">nbd-server</a></b>(1) you will need to allow clients to make list requests by adding &quot;allowlist=true&quot; to the &quot;[generic]&quot; section of <i>/etc/nbd-server/config</i>. For <b><a href="/docs/linux/man/8-qemu-nbd/">qemu-nbd</a></b>(8), a description is set with <i>-D</i>.</p> <h2>RETURN VALUE</h2>
<p>This call returns an integer ≥ 0.</p> <h2>ERRORS</h2>
<p>On error -1 is returned.</p>
<p>Refer to &quot;ERROR HANDLING&quot; in <b>libnbd</b>(3) for how to get further details of the error.</p>
<p>The following parameters must not be NULL: &quot;h&quot;. For more information see &quot;Non-NULL parameters&quot; in <b>libnbd</b>(3).</p> <h2>HANDLE STATE</h2>
<p>nbd_opt_list can be called when the handle is in the following state:</p>

<pre> ┌─────────────────────────────────────┬─────────────────────────┐
 │ Handle created, before connecting   │ ❌ error                │
 │ Connecting                          │ ❌ error                │
 │ Connecting &amp; handshaking (opt_mode) │ ✅ allowed              │
 │ Connected to the server             │ ❌ error                │
 │ Connection shut down                │ ❌ error                │
 │ Handle dead                         │ ❌ error                │
 └─────────────────────────────────────┴─────────────────────────┘
</pre> <h2>VERSION</h2>
<p>This function first appeared in libnbd 1.4.</p>
<p>If you need to test if this function is available at compile time check if the following macro is defined:</p>

<pre> #define LIBNBD_HAVE_NBD_OPT_LIST 1
</pre> <h2>EXAMPLE</h2>
<p>This example is also available as <i>examples/list-exports.c</i> in the libnbd source code.</p>

<pre> /* This example shows how to list NBD exports.
  *
  * To test this with qemu-nbd:
  *   $ qemu-nbd -x &quot;hello&quot; -t -k /tmp/sock disk.img
  *   $ ./run examples/list-exports /tmp/sock
  *   [0] hello
  *   Which export to connect to (-1 to quit)? 0
  *   Connecting to hello ...
  *   /tmp/sock: hello: size = 2048 bytes
  *
  * To test this with nbdkit (requires 1.22):
  *   $ nbdkit -U /tmp/sock sh - &lt;&lt;\EOF
  *   case $1 in
  *     list_exports) echo NAMES; echo foo; echo foobar ;;
  *     open) echo &quot;$3&quot; ;;
  *     get_size) echo &quot;$2&quot; | wc -c ;;
  *     pread) echo &quot;$2&quot; | dd bs=1 skip=$4 count=$3 ;;
  *     *) exit 2 ;;
  *   esac
  *   EOF
  *   $ ./run examples/list-exports /tmp/sock
  *   [0] foo
  *   [1] foobar
  *   Which export to connect to (-1 to quit)? 1
  *   Connecting to foobar ...
  *   /tmp/sock: foobar: size = 7 bytes
  */
 #include &lt;stdio.h&gt;
 #include &lt;stdlib.h&gt;
 #include &lt;stdbool.h&gt;
 #include &lt;stdint.h&gt;
 #include &lt;string.h&gt;
 #include &lt;inttypes.h&gt;
 #include &lt;errno.h&gt;
 #include &lt;libnbd.h&gt;
 struct export_list {
   int i;
   char **names;
 };
 /* Callback function for nbd_opt_list */
 static int
 list_one (void *opaque, const char *name,
           const char *description)
 {
   struct export_list *l = opaque;
   char **names;
   printf (&quot;[%d] %s\n&quot;, l-&gt;i, name);
   if (*description)
     printf (&quot;  (%s)\n&quot;, description);
   names = realloc (l-&gt;names,
                    (l-&gt;i + 1) * sizeof *names);
   if (!names) {
     perror (&quot;realloc&quot;);
     exit (EXIT_FAILURE);
   }
   names[l-&gt;i] = strdup (name);
   if (!names[l-&gt;i]) {
     perror (&quot;strdup&quot;);
     exit (EXIT_FAILURE);
   }
   l-&gt;names = names;
   l-&gt;i++;
   return 0;
 }
 int
 main (int argc, char *argv[])
 {
   struct nbd_handle *nbd;
   int i;
   const char *name;
   int64_t size;
   struct export_list list = { 0 };
   if (argc != 2) {
     fprintf (stderr, &quot;%s socket\n&quot;, argv[0]);
     exit (EXIT_FAILURE);
   }
   /* Create the libnbd handle. */
   nbd = nbd_create ();
   if (nbd == NULL) {
     fprintf (stderr, &quot;%s\n&quot;, nbd_get_error ());
     exit (EXIT_FAILURE);
   }
   /* Set opt mode. */
   nbd_set_opt_mode (nbd, true);
   /* Connect to the NBD server over a
    * Unix domain socket.  If we did not
    * end up in option mode, then a
    * listing is not possible.
    */
   if (nbd_connect_unix (nbd, argv[1]) == -1) {
     fprintf (stderr, &quot;%s\n&quot;, nbd_get_error ());
     exit (EXIT_FAILURE);
   }
   if (!nbd_aio_is_negotiating (nbd)) {
     fprintf (stderr, &quot;Server does not support &quot;
              &quot;listing exports.\n&quot;);
     exit (EXIT_FAILURE);
   }
   /* Print the export list. */
   if (nbd_opt_list (nbd,
                     (nbd_list_callback) {
                       .callback = list_one,
                       .user_data = &amp;list, }) == -1) {
     fprintf (stderr, &quot;%s\n&quot;, nbd_get_error ());
     exit (EXIT_FAILURE);
   }
   /* Display the list of exports. */
   printf (&quot;Which export to connect to? &quot;);
   if (scanf (&quot;%d&quot;, &amp;i) != 1) exit (EXIT_FAILURE);
   if (i == -1) {
     if (nbd_opt_abort (nbd) == -1) {
       fprintf (stderr, &quot;%s\n&quot;, nbd_get_error ());
       exit (EXIT_FAILURE);
     }
     nbd_close (nbd);
     exit (EXIT_SUCCESS);
   }
   if (i &lt; 0 || i &gt;= list.i) {
     fprintf (stderr, &quot;index %d out of range&quot;, i);
     exit (EXIT_FAILURE);
   }
   name = list.names[i];
   printf (&quot;Connecting to %s ...\n&quot;, name);
   /* Resume connecting to the chosen export. */
   if (nbd_set_export_name (nbd, name) == -1 ||
       nbd_opt_go (nbd) == -1) {
     fprintf (stderr, &quot;%s\n&quot;, nbd_get_error ());
     exit (EXIT_FAILURE);
   }
   if (!nbd_aio_is_ready (nbd)) {
     fprintf (stderr, &quot;server closed early\n&quot;);
     exit (EXIT_FAILURE);
   }
   /* Read the size in bytes and print it. */
   size = nbd_get_size (nbd);
   if (size == -1) {
     fprintf (stderr, &quot;%s\n&quot;, nbd_get_error ());
     exit (EXIT_FAILURE);
   }
   printf (&quot;%s: %s: size = %&quot; PRIi64 &quot; bytes\n&quot;,
           argv[1], name, size);
   /* Close the libnbd handle. */
   nbd_close (nbd);
   for (i = 0; i &lt; list.i; i++)
     free (list.names[i]);
   free (list.names);
   exit (EXIT_SUCCESS);
 }
</pre> <h2>SEE ALSO</h2>
<p><b>nbd_aio_opt_list</b>(3), <b>nbd_create</b>(3), <b>nbd_opt_go</b>(3), <b>nbd_set_export_name</b>(3), <b>nbd_set_opt_mode</b>(3), <b>libnbd</b>(3).</p> <h2>AUTHORS</h2>
<p>Eric Blake</p>
<p>Richard W.M. Jones</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the GNU Lesser General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This library is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU Lesser General Public License for more details.</p>
<p>You should have received a copy of the GNU Lesser General Public License along with this library; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA</p>
