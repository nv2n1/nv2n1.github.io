---

title: "libnutclient_general(3)"
name: "libnutclient_general"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libnutclient_general/"
description: "libnutclient_general, nutclient_destroy, strarr_alloc, strarr_free – General and utility functions in Network UPS Tools high-level client access library"
---

<p>libnutclient_general, nutclient_destroy, strarr_alloc, strarr_free – General and utility functions in Network UPS Tools high-level client access library</p> <h2>SYNOPSIS</h2>
<pre><code>        #include &lt;nutclient.h&gt;
        typedef void* NUTCLIENT_t;
        void nutclient_destroy(NUTCLIENT_t client);
        typedef char** strarr;
        strarr strarr_alloc(unsigned short count);
        void strarr_free(strarr arr);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>nutclient_destroy()</b> function destroys a <i>NUTCLIENT_t</i> or derived (like <i>NUTCLIENT_TCP_t</i>) connection object, and frees allocated memory.</p>

<p>•The <b>strarr</b> type represents an array of C strings (array of char pointer). The array must always be terminated by a NULL pointer.</p><p>Pointed strings must be allocated by (x)calloc or (x)strdup.</p> 
<p>•The <b>strarr_alloc()</b> function allocates a <i>strarr</i> array with the specified number of (non-initialized) string pointers.</p><p>Another additional pointer set to NULL is added at the end of the array.</p> 
<p>•The <b>strarr_free</b> function frees a <i>strarr</i> array. It also frees all pointed strings.</p>
<p>Common arguments:</p>

<p>•<i>dev</i> is the device name.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-libnutclient/">libnutclient</a></b>(3)</p>
