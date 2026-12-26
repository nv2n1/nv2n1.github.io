---
title: "xvqueryencodings(3)"
name: "xvqueryencodings"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xvqueryencodings/"
description: "XvQueryEncodings – return list of encodings for an adaptor"
---

<p>XvQueryEncodings – return list of encodings for an adaptor</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;X11/extensions/Xvlib.h&gt;
int XvQueryEncodings(Display *dpy, XvPortID port,
                     unsigned int *p_num_encodings,
                     XvEncodingInfo **pp_encoding_info);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt><i>dpy</i></dt> 
<dd>Specifies the connection to the X server.</dd> 
<dt><i>port</i></dt> 
<dd>Specifies the port whose adaptor is to be queried for its list of encodings.</dd> 
<dt><i>p_num_encodings</i></dt> 
<dd>A pointer to where the number of encodings supported by the adaptor is written.</dd> 
<dt><i>pp_encoding_info</i></dt> 
<dd>A pointer to where the list of returned encoding information is returned. XvEncodingInfo has the following structure: <pre>    typedef struct {
      XvEncodingID encoding_id;
      char *name;
      unsigned long width;
      unsigned long height;
      XvRational rate;
      unsigned long num_encodings;
    } XvEncodingInfo;
    </pre> </dd> 
<dt><i>encoding_id</i></dt> 
<dd>Specifies the encoding-id of the encoding. The encoding-id is used to identify an encoding when a port's encoding attribute is changed.</dd> 
<dt><i>name</i></dt> 
<dd>A pointer to a formatted string that identifies the encoding. The string has the format &quot;<i>timing</i>-<i>signaltype</i>&quot;. For example &quot;ntsc-composite&quot;.</dd> 
<dt><i>width,height</i></dt> 
<dd>The width and height, in pixels, of the decoded video image.</dd> 
<dt><i>rate</i></dt> 
<dd>The field rate of the decoded video.</dd>
</dl>
<p>The XvRational structure is used to specify a fractional number. It has the following structure:</p>
<pre>    typedef struct {
      int numerator;
      int denominator;
    } XvRational;
</pre>
<p>The <i>numerator</i> and <i>denominator</i> fields specify the appropriate parts of a fractional number.</p> <h2>DESCRIPTION</h2>
<p><b><a href="/docs/linux/man/3-xvqueryencodings/">XvQueryEncodings</a></b>(3) returns encoding information about an adaptor. Each encoding is described by the XvEncodingInfo structure described above. The encodings are identified by an encoding-id, which can be used to set or get the encoding attribute of a port.</p> <h2>RETURN VALUES</h2>
<dl> 
<dt>[Success]</dt> 
<dd>Returned if <b><a href="/docs/linux/man/3-xvqueryencodings/">XvQueryEncodings</a></b>(3) completed successfully.</dd> 
<dt>[XvBadExtension]</dt> 
<dd>Returned if the Xv extension is unavailable.</dd> 
<dt>[XvBadAlloc]</dt> 
<dd>Returned if <b><a href="/docs/linux/man/3-xvqueryencodings/">XvQueryEncodings</a></b>(3) failed to allocate memory to process the request.</dd>
</dl> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>[XvBadPort]</dt> 
<dd>Generated if the requested port does not exist.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xvfreeencodinginfo/">XvFreeEncodingInfo</a></b>(3)</p>
