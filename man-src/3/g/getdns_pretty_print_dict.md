---

title: "getdns_pretty_print_dict(3)"
name: "getdns_pretty_print_dict"
section: "3"
letter: "g"
url: "/docs/linux/man/3-getdns_pretty_print_dict/"
description: "getdns_pretty_print_dict – return a string representation of a getdns dict"
---

<p><b>getdns_pretty_print_dict</b> -- return a string representation of a getdns dict</p>
 <h2>LIBRARY</h2>
<p>DNS Resolver library (libgetdns, -lgetdns)</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;getdns.h&gt;
char *
getdns_pretty_print_dict (const getdns_dict *this_dict)</code></pre><h2>DESCRIPTION</h2>
<p>Helper function that returns a string of nicely formatted data including all of the elements in the dict.</p>

<p><i>this_dict</i> the dictionary to render as a string</p>
 <h2>RETURN VALUES</h2>
<p>Returns a string that the calling function must free (it is allocated using the system allocator not the user defined allocator). Returns NULL if there is an error.</p>
 <h2>EXAMPLES</h2>
<p>TBD</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-getdns_dict/">getdns_dict</a></b>(3) <b><a href="/docs/linux/man/3-libgetdns/">libgetdns</a></b>(3)</p>
