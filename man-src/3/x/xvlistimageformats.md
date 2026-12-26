---
title: "xvlistimageformats(3)"
name: "xvlistimageformats"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xvlistimageformats/"
description: "XvListImageFormats – return list of image formats supported by a video port"
---

<p>XvListImageFormats – return list of image formats supported by a video port</p> <h2>SYNTAX</h2>
<p><b>#include &lt;X11/extensions/Xvlib.h&gt;</b></p>

<pre><b>XvImageFormatValues * XvListImageFormats (Display *</b><i>dpy</i><b>,</b>
<b>                 XvPortID </b><i>port</i><b>,  int *</b><i>p_num_formats</i><b>);</b></pre> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>dpy</i></dt> 
<dd>Specifies the connection to the X server.</dd> 
<dt><i>port</i></dt> 
<dd>Specifies the port whose adaptor is to be queried for its list of attributes.</dd> 
<dt><i>p_num_formats</i></dt> 
<dd>A pointer to where the number of formats returned in the array is written.</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b><a href="/docs/linux/man/3-xvlistimageformats/">XvListImageFormats</a></b>(3) returns the XvImageFormatValues supported by the specified port. This list should be freed with <b><a href="/docs/linux/man/3-xfree/">XFree</a></b>(3).</p> <h2>RETURN VALUES</h2>
<p>XvImageFormatValues has the following structure:</p>
<pre>    typedef struct {
      int id;                      /* Unique descriptor for the format */
      int type;                    /* XvRGB, XvYUV */
      int byte_order;              /* LSBFirst, MSBFirst */
      char guid[16];               /* Globally Unique IDentifier */
      int bits_per_pixel;
      int format;                  /* XvPacked, XvPlanar */
      int num_planes;
      /* for RGB formats */
      int depth;
      unsigned int red_mask;
      unsigned int green_mask;
      unsigned int blue_mask;
      /* for YUV formats */
      unsigned int y_sample_bits;
      unsigned int u_sample_bits;
      unsigned int v_sample_bits;
      unsigned int horz_y_period;
      unsigned int horz_u_period;
      unsigned int horz_v_period;
      unsigned int vert_y_period;
      unsigned int vert_u_period;
      unsigned int vert_v_period;
      char component_order[32];    /* eg. UYVY */
      int scanline_order;          /* XvTopToBottom, XvBottomToTop */
    } XvImageFormatValues;
</pre>
<dl> 
<dt><i>id</i></dt> 
<dd>A unique descriptor for the format. This is often the FOURCC for the format, when applicable. This id is used to describe the format during XvImage creation.</dd> 
<dt><i>type</i></dt> 
<dd>XvRGB or XvYUV.</dd> 
<dt><i>byte_order</i></dt> 
<dd>The byte order of the image. It is either LSBFirst or MSBFirst.</dd> 
<dt><i>guid</i></dt> 
<dd>The Globally Unique IDentifier (also known as Universally Unique IDentifier). When not applicable, all characters are NULL.</dd> 
<dt><i>bits_per_pixel</i></dt> 
<dd>The bits taken up (but not necessarily used) by each pixel. Note that for some planar formats which have fractional bits per pixel (such as IF09) this number may be rounded _down_.</dd> 
<dt><i>format</i></dt> 
<dd>XvPacked or XvPlanar.</dd> 
<dt><i>num_planes</i></dt> 
<dd>The number of planes in planar formats.</dd> 
<dt><i>depth</i></dt> 
<dd>Significant bits per pixel.</dd> 
<dt><i>red_mask, green_mask, blue_mask</i></dt> 
<dd>The red, green and blue bitmasks (RGB formats only).</dd> 
<dt><i>?_sample_bits</i></dt> 
<dd>The size of each sample in bits (YUV formats only).</dd> 
<dt><i>horz_?_period, vert_?_period</i></dt> 
<dd>The period (in pixels) on which samples occur in the horizontal and vertical directions (YUV formats only).</dd> 
<dt><i>component_order</i></dt> 
<dd>Upper case ascii characters representing the order that samples are stored within packed formats. For planar formats this represents the ordering of the planes.</dd> 
<dt><i>scanline_order</i></dt> 
<dd>XvTopToBottom or XvBottomToTop.</dd>
</dl> <h2>NOTES</h2>
<p>Since some formats (particularly some planar YUV formats) may not be completely defined by the parameters above, the guid, when available, should provide the most accurate description of the format.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>[XvBadPort]</dt> 
<dd>Generated if the requested port does not exist.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xvcreateimage/">XvCreateImage</a></b>(3), <b>XvCreateShmImage</b>(3)</p>
