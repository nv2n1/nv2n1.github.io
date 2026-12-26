---
title: "xvshmcreateimage(3)"
name: "xvshmcreateimage"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xvshmcreateimage/"
description: "XvCreateImage, XvShmCreateImage – create an XvImage"
---

<p>XvCreateImage, XvShmCreateImage – create an XvImage</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;X11/extensions/Xvlib.h&gt;
XvImage * XvCreateImage (Display *dpy, XvPortID port,
                         int id, char *data,
                         int width, int height);
XvImage * XvShmCreateImage (Display *dpy, XvPortID port,
                            int id, char *data,
                            int width, int height,
                            XShmSegmentInfo *shminfo);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt><i>dpy</i></dt> 
<dd>Specifies the connection to the X server.</dd> 
<dt><i>port</i></dt> 
<dd>Specifies the port the XvImage will be used with.</dd> 
<dt><i>id</i></dt> 
<dd>Specifies the format of the image to be created by the XvImageFormatValues id.</dd> 
<dt><i>data</i></dt> 
<dd>Specifies the image data.</dd> 
<dt><i>width</i>, <i>height</i></dt> 
<dd>Specifies the desired width and height of the image.</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b><a href="/docs/linux/man/3-xvcreateimage/">XvCreateImage</a></b>(3) is similar to <b><a href="/docs/linux/man/3-xcreateimage/">XCreateImage</a></b>(3). <b><a href="/docs/linux/man/3-xvshmcreateimage/">XvShmCreateImage</a></b>(3) is similar to <b><a href="/docs/linux/man/3-xshmcreateimage/">XShmCreateImage</a></b>(3). The library will allocate the XvImage structure and fill out all fields except for <i>data</i>. <i>Width</i> and <i>height</i> may be enlarged in some YUV formats. The size of the data buffer that needs to be allocated will be given in the <i>data_size</i> field in the XvImage. Image data is not allocated by this function. The client may pass a pointer to the preallocated memory as <i>data</i> or may allocate the memory and fill in the XvImage structure's data field after the <i>data_size</i> field has been filled out by the server. The XvImage structure may be freed by <b><a href="/docs/linux/man/3-xfree/">XFree</a></b>(3). Shared memory segments are attached/detached with <b><a href="/docs/linux/man/3-xshmattach/">XShmAttach</a></b>(3)/<b><a href="/docs/linux/man/3-xshmdetach/">XShmDetach</a></b>(3).</p> <h2>RETURN VALUES</h2>
<p>XvImage has the following structure:</p>
<pre>typedef struct {
   int id;
   int width, height;
   int data_size;
   int num_planes;
   int *pitches;
   int *offsets;
   char *data;
   XPointer obdata;
} XvImage;
</pre>
<dl> 
<dt><i>id</i></dt> 
<dd>A descriptor for the format from the XvImageFormatValues structure returned by <b><a href="/docs/linux/man/3-xvlistimageformats/">XvListImageFormats</a></b>(3).</dd> 
<dt><i>width, height</i></dt> 
<dd>The width and height of the image in pixels.</dd> 
<dt><i>data_size</i></dt> 
<dd>The size of the data buffer in bytes.</dd> 
<dt><i>num_planes</i></dt> 
<dd>The number of image planes.</dd> 
<dt><i>pitches</i></dt> 
<dd>An array of size <i>num_planes</i> indicating the scanline pitch in bytes. Each plane may have a different pitch.</dd> 
<dt><i>offsets</i></dt> 
<dd>An array of size <i>num_planes</i> indicating the byte offset from <i>data</i> to the start of each plane.</dd> 
<dt><i>data</i></dt> 
<dd>A pointer to the start of the data buffer.</dd> 
<dt><i>obdata</i></dt> 
<dd>A private field for holding SHM info. This field will be set up by the client libraries so the programmer will generally need not be concerned with this field.</dd>
</dl> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>[XvBadPort]</dt> 
<dd>Generated if the requested port does not exist.</dd> 
<dt>[XvBadAlloc]</dt> 
<dd>Generated if the X server was unable to allocate resources required to complete the operation.</dd> 
<dt>[BadMatch]</dt> 
<dd>Generated if incompatible arguments were supplied, such as a port that isn't capable of displaying XvImages.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xvlistimageformats/">XvListImageFormats</a></b>(3), <b><a href="/docs/linux/man/3-xcreateimage/">XCreateImage</a></b>(3), <b><a href="/docs/linux/man/3-xshmcreateimage/">XShmCreateImage</a></b>(3), <b><a href="/docs/linux/man/3-xshmattach/">XShmAttach</a></b>(3), <b><a href="/docs/linux/man/3-xshmdetach/">XShmDetach</a></b>(3).</p>
