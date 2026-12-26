---

title: "libmicrohttpd(3)"
name: "libmicrohttpd"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libmicrohttpd/"
description: "libmicrohttpd – library for embedding HTTP servers"
---

<p><code>libmicrohttpd</code> – library for embedding HTTP servers</p> <h2>LIBRARY</h2>
<p>library “libmicrohttpd”</p> <h2>SYNOPSIS</h2>
<pre><code>#include
    &lt;microhttpd.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>GNU libmicrohttpd (short MHD) allows applications to easily integrate the functionality of a simple HTTP server. MHD is a GNU package.</p>
<p>The details of the API are described in comments in the header file, a detailed reference documentation in Texinfo, a tutorial, and in brief on the MHD webpage.</p> <h2>LEGAL NOTICE</h2>
<p>libmicrohttpd is released under both the LGPL Version 2.1 or higher and the GNU GPL with eCos extension. For details on both licenses please read the respective appendix in the Texinfo manual.</p> <h2>FILES</h2>
<dl> 
<dt>microhttpd.h</dt> 
<dd>libmicrohttpd include file</dd> 
<dt>libmicrohttpd.so</dt> 
<dd>libmicrohttpd library</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-curl/">curl</a>(1), <a href="/docs/linux/man/3-libcurl/">libcurl</a>(3), info libmicrohttpd</p> <h2>AUTHORS</h2>
<p>GNU <code>libmicrohttpd</code> was originally designed by Christian Grothoff &lt;<a href="mailto:christian@grothoff.org">christian@grothoff.org</a>&gt; and Chris GauthierDickey &lt;<a href="mailto:chrisg@cs.du.edu">chrisg@cs.du.edu</a>&gt;. The original implementation was done by Daniel Pittman &lt;<a href="mailto:depittman@gmail.com">depittman@gmail.com</a>&gt; and Christian Grothoff. SSL/TLS support was added by Sagie Amir using code from GnuTLS. See the AUTHORS file in the distribution for a more detailed list of contributors.</p> <h2>AVAILABILITY</h2>
<p>You can obtain the latest version from <a href="https://www.gnu.org/software/libmicrohttpd/">https://www.gnu.org/software/libmicrohttpd/</a>.</p> <h2>BUGS</h2>
<p>Report bugs by using <a href="https://bugs.gnunet.org/set_project.php?project_id=10">Mantis</a>.</p>
