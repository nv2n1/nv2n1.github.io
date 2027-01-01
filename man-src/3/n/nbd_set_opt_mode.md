---
title: "nbd_set_opt_mode(3)"
name: "nbd_set_opt_mode"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nbd_set_opt_mode/"
description: "nbd_set_opt_mode – control option mode, for pausing during option negotiation"
---

<p>nbd_set_opt_mode – control option mode, for pausing during option negotiation</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;libnbd.h&gt;
 int nbd_set_opt_mode (
       struct nbd_handle *h, bool enable
     );</code></pre><h2>DESCRIPTION</h2>
<p>Set this flag to true in order to request that a connection command &quot;nbd_connect_*&quot; will pause for negotiation options rather than proceeding all the way to the ready state, when communicating with a newstyle server. This setting has no effect when connecting to an oldstyle server.</p>
<p>Note that libnbd defaults to attempting &quot;NBD_OPT_STARTTLS&quot;, &quot;NBD_OPT_EXTENDED_HEADERS&quot;, and &quot;NBD_OPT_STRUCTURED_REPLY&quot; before letting you control remaining negotiation steps; if you need control over these steps as well, first set <b>nbd_set_tls</b>(3) to &quot;LIBNBD_TLS_DISABLE&quot;, and <b>nbd_set_request_extended_headers</b>(3) or <b>nbd_set_request_structured_replies</b>(3) to false, before starting the connection attempt.</p>
<p>When option mode is enabled, you have fine-grained control over which options are negotiated, compared to the default of the server negotiating everything on your behalf using settings made before starting the connection. To leave the mode and proceed on to the ready state, you must use <b>nbd_opt_go</b>(3) successfully; a failed <b>nbd_opt_go</b>(3) returns to the negotiating state to allow a change of export name before trying again. You may also use <b>nbd_opt_abort</b>(3) or <b>nbd_shutdown</b>(3) to end the connection without finishing negotiation.</p> <h2>RETURN VALUE</h2>
<p>If the call is successful the function returns 0.</p> <h2>ERRORS</h2>
<p>On error -1 is returned.</p>
<p>Refer to &quot;ERROR HANDLING&quot; in <b>libnbd</b>(3) for how to get further details of the error.</p>
<p>The following parameters must not be NULL: &quot;h&quot;. For more information see &quot;Non-NULL parameters&quot; in <b>libnbd</b>(3).</p> <h2>HANDLE STATE</h2>
<p>nbd_set_opt_mode can be called when the handle is in the following state:</p>

<pre> ┌─────────────────────────────────────┬─────────────────────────┐
 │ Handle created, before connecting   │ ✅ allowed              │
 │ Connecting                          │ ❌ error                │
 │ Connecting &amp; handshaking (opt_mode) │ ❌ error                │
 │ Connected to the server             │ ❌ error                │
 │ Connection shut down                │ ❌ error                │
 │ Handle dead                         │ ❌ error                │
 └─────────────────────────────────────┴─────────────────────────┘
</pre> <h2>VERSION</h2>
<p>This function first appeared in libnbd 1.4.</p>
<p>If you need to test if this function is available at compile time check if the following macro is defined:</p>

<pre> #define LIBNBD_HAVE_NBD_SET_OPT_MODE 1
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
<p><b>nbd_aio_connect</b>(3), <b>nbd_aio_is_negotiating</b>(3), <b>nbd_create</b>(3), <b>nbd_get_opt_mode</b>(3), <b>nbd_opt_abort</b>(3), <b>nbd_opt_go</b>(3), <b>nbd_opt_info</b>(3), <b>nbd_opt_list</b>(3), <b>nbd_opt_list_meta_context</b>(3), <b>nbd_opt_set_meta_context</b>(3), <b>nbd_opt_starttls</b>(3), <b>nbd_opt_structured_reply</b>(3), <b>nbd_set_request_extended_headers</b>(3), <b>nbd_set_request_structured_replies</b>(3), <b>nbd_set_tls</b>(3), <b>nbd_shutdown</b>(3), <b>libnbd</b>(3).</p> <h2>AUTHORS</h2>
<p>Eric Blake</p>
<p>Richard W.M. Jones</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the GNU Lesser General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This library is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU Lesser General Public License for more details.</p>
<p>You should have received a copy of the GNU Lesser General Public License along with this library; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA</p>
