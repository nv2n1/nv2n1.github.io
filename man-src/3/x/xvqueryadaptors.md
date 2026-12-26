---
title: "xvqueryadaptors(3)"
name: "xvqueryadaptors"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xvqueryadaptors/"
description: "XvQueryAdaptors – return adaptor information for a screen"
---

<p>XvQueryAdaptors – return adaptor information for a screen</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;X11/extensions/Xvlib.h&gt;
int XvQueryAdaptors(Display *dpy, Window window,
                    unsigned int *p_num_adaptors,
                    XvAdaptorInfo **pp_adaptor_info);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt><i>dpy</i></dt> 
<dd>Specifies the connection to the X server.</dd> 
<dt><i>window</i></dt> 
<dd>Specifies a window of the screen for which the adaptor information is desired.</dd> 
<dt><i>p_num_adaptors</i></dt> 
<dd>A pointer to where the number of adaptors for the specified screen is returned.</dd> 
<dt><i>pp_adaptor_info</i></dt> 
<dd>A pointer to where the list of returned adaptor information is returned.</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b><a href="/docs/linux/man/3-xvqueryadaptors/">XvQueryAdaptors</a></b>(3) <br/> returns an video adaptor information for the screen of the specified drawable. The XvAdaptorInfo structure has the following organization:</p>
<pre>     typedef struct {
       XvPortID base_id;
       unsigned long num_ports;
       char type;
       char *name;
       unsigned long num_formats;
       XvFormat *formats;
       unsigned long num_adaptors;
     } XvAdaptorInfo;
</pre>
<dl> 
<dt><i>base_id</i></dt> 
<dd>The resource ID of the first adaptor port.</dd> 
<dt><i>num_ports</i></dt> 
<dd>The number of ports supported by the adaptor.</dd> 
<dt><i>type</i></dt> 
<dd>A bit mask with the value XvInputMask asserted if the adaptor supports video input, and value XvOutputMask asserted if the adaptor supports video output. In Xv protocol 2.2 and later, there are 3 new bits defined - XvVideoMask, XvStillMask and XvImageMask indicating that the adaptor is capable of video, still or image primitives respectively.</dd> 
<dt><i>name</i></dt> 
<dd>A vendor specific name that identifies the adaptor.</dd> 
<dt><i>num_formats</i></dt> 
<dd>The number of depth/visual id formats supported by the adaptor.</dd> 
<dt><i>formats</i></dt> 
<dd>A pointer to an array of XvFormat structures.</dd>
</dl>
<p>The XvFormat structure has the following organization:</p>
<pre>     typedef struct {
       char depth;
       unsigned long visual_id;
     } XvFormat;
</pre>
<dl> 
<dt><i>depth</i></dt> 
<dd>A drawable depth supported by the adaptor.</dd> 
<dt><i>visual_id</i></dt> 
<dd>A visual-id supported for the given depth by the adaptor.</dd>
</dl> <h2>RETURN VALUES</h2>
<dl> 
<dt>[Success]</dt> 
<dd>Returned if <b><a href="/docs/linux/man/3-xvqueryadaptors/">XvQueryAdaptors</a></b>(3) completed successfully.</dd> 
<dt>[XvBadExtension]</dt> 
<dd>Returned if the Xv extension is unavailable.</dd> 
<dt>[XvBadAlloc]</dt> 
<dd>Returned if <b><a href="/docs/linux/man/3-xvqueryadaptors/">XvQueryAdaptors</a></b>(3) failed to allocate memory to process the request.</dd>
</dl> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>[Drawable]</dt> 
<dd>Returned if the requested drawable does not exist.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xvfreeadaptorinfo/">XvFreeAdaptorInfo</a></b>(3)</p>
