---
title: "xvshmputimage(3)"
name: "xvshmputimage"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xvshmputimage/"
description: "XvPutImage, XvShmPutImage – display an XvImage"
---

<p>XvPutImage, XvShmPutImage – display an XvImage</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;X11/extensions/Xvlib.h&gt;
int XvPutImage (Display *dpy, XvPortID port,
                Drawable d, GC gc, XvImage *image,
                int src_x, int src_y,
                unsigned int src_w, unsigned int src_h,
                int dest_x, int dest_y,
                unsigned int dest_w, unsigned int dest_h);
int XvShmPutImage (Display *dpy, XvPortID port,
                   Drawable d, GC gc, XvImage *image,
                   int src_x, int src_y,
                   unsigned int src_w, unsigned int src_h,
                   int dest_x, int dest_y,
                   unsigned int dest_w, unsigned int dest_h,
                   Bool send_event);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt><i>dpy</i></dt> 
<dd>Specifies the connection to the X server.</dd> 
<dt><i>port</i></dt> 
<dd>The port id of a port on an XvImage capable adaptor.</dd> 
<dt><i>d</i></dt> 
 
<dt><i>gc</i></dt> 
<dd>the graphics context specifying the clip mask to use, if any.</dd> 
<dt><i>image</i></dt> 
<dd>A pointer to the XvImage to be displayed.</dd> 
<dt><i>src_?</i></dt> 
<dd>The portion of the XvImage to be displayed.</dd> 
<dt><i>dest_?</i></dt> 
<dd>The portion of the destination drawable to be filled by the image.</dd> 
<dt><i>send_event</i></dt> 
<dd>Indicates whether or not an XShmCompletionEvent should be sent. If sent, the event's major_code and minor_code fields will indicate the Xv extension's major code and XvShmPutImage's minor code.</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b><a href="/docs/linux/man/3-xvputimage/">XvPutImage</a></b>(3) is similar to <b><a href="/docs/linux/man/3-xputimage/">XPutImage</a></b>(3). <b><a href="/docs/linux/man/3-xvshmputimage/">XvShmPutImage</a></b>(3) is similar to <b><a href="/docs/linux/man/3-xshmputimage/">XShmPutImage</a></b>(3). The library will allocate the XvImage structure and fill out all fields except for <i>data</i>. <i>Width</i> and <i>height</i> may be enlarged in some YUV formats. The size of the data buffer that needs to be allocated will be given in the <i>data_size</i> field in the XvImage. Image data is not allocated by this function. The client may pass a pointer to the preallocated memory as <i>data</i> or may allocate the memory and fill in the XvImage structure's data field after the <i>data_size</i> field has been filled out by the server. The XvImage structure may be freed by <b><a href="/docs/linux/man/3-xfree/">XFree</a></b>(3).</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>[XvBadPort]</dt> 
<dd>Generated if the requested port does not exist.</dd> 
<dt>[XvBadAlloc]</dt> 
<dd>Generated if the X server was unable to allocate resources required to complete the operation.</dd> 
<dt>[BadMatch]</dt> 
<dd>Generated if incompatible arguments were supplied, such as a port that isn't capable of displaying XvImages.</dd> 
<dt>[BadShmSegCode]</dt> 
<dd>Generated if an invalid shared memory segment is specified.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xvlistimageformats/">XvListImageFormats</a></b>(3), <b><a href="/docs/linux/man/3-xvcreateimage/">XvCreateImage</a></b>(3), <b><a href="/docs/linux/man/3-xvshmcreateimage/">XvShmCreateImage</a></b>(3) <b><a href="/docs/linux/man/3-xputimage/">XPutImage</a></b>(3), <b><a href="/docs/linux/man/3-xshmputimage/">XShmPutImage</a></b>(3)</p>
