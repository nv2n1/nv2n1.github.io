---
title: "xpamacros(3)"
name: "xpamacros"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xpamacros/"
description: "XPAMacros – Server Callback Macros"
---

<p>XPAMacros – Server Callback Macros</p> <h2>SYNOPSIS</h2>
<pre><code>  #include &lt;xpa.h&gt;
  xpa_class, xpa_name, xpa_method, xpa_cmdfd, xpa_datafd,
  xpa_sendian, xpa_cendian</code></pre><h2>DESCRIPTION</h2>
<p>Server routines have access to information about the XPA being called via the following macros (each of which takes the xpa handle as an argument):</p>

<pre>  macro                 explanation
  ------                -----------
  xpa_class             class of this xpa
  xpa_name              name of this xpa
  xpa_method            method string (inet or local connect info)
  xpa_cmdfd             fd of command socket
  xpa_datafd            fd of data socket
  xpa_sendian           endian-ness of server (&quot;little&quot; or &quot;big&quot;)
  xpa_cendian           endian-ness of client (&quot;little&quot; or &quot;big&quot;
</pre>
<p>The argument to these macros is the call_data pointer that is passed to the server procedure. This pointer should be type case to XPA in the server routine:</p>

<pre>  XPA xpa = (XPA)call_data;
</pre>
<p>The most important of these macros is <i>xpa_datafd()</i>. A server routine that sets &quot;fillbuf=false&quot; in receive_mode or send_mode can use this macro to perform I/O directly to/from the client, rather than using buf.</p>
<p>The xpa_cendian and xpa_sendian macros can be used together to determine if the data transferred from the client is byte swapped with respect to the server. Values for these macros are: &quot;little&quot;, &quot;big&quot;, or &quot;?&quot;. In order to do a proper conversion, you still need to know the format of the data (i.e., byte swapping is dependent on the size of the data element being converted).</p> <h2>SEE ALSO</h2>
<p>See xpa(n) for a list of XPA help pages</p>
