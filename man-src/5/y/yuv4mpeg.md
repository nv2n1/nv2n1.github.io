---
title: "yuv4mpeg(5)"
name: "yuv4mpeg"
section: "5"
letter: "y"
url: "/docs/linux/man/5-yuv4mpeg/"
description: "YUV4MPEG2 – video stream format used by pipe-based MJPEGtools"
---

<p>YUV4MPEG2 – video stream format used by pipe-based MJPEGtools</p>
 <h2>DESCRIPTION</h2>
<p>Many of the MJPEGtools communicate via pipes and act as filters (or sources or sinks). The format of video data used in the pipes is referred to as &quot;YUV4MPEG&quot;, or, more precisely, &quot;YUV4MPEG2&quot;. (The format was extended and codified during v1.5.x of the tools.)</p>
<p>The basic structure is a stream header followed by an unlimited number of frames. Each frame itself consists of a header followed by video data. The headers are vaguely human-readable ASCII, but the video data is simple byte-size binary.</p>
<p>The MJPEGtools distribution has a C library (libmjpegutils) which contains functions for manipulating YUV4MPEG2 streams. We recommend that you use this library rather than writing your own code if possible. See the header file &quot;yuv4mpeg.h&quot; for a description of these functions.</p>
<p>Design Goals:</p>
<dl> 
<dt>o</dt> 
<dd>Easy to parse both via C or sh.</dd> 
<dt>o</dt> 
<dd>Extensible; easy to add new parameters while maintaining backwards compatibility.</dd> 
<dt>o</dt> 
<dd>Simple upgrade from original &quot;YUV4MPEG&quot; format.</dd>
</dl>
<p>Drawbacks:</p>
<dl> 
<dt>o</dt> 
<dd>Frame headers do not have constant size, so streams are not seekable.  </dd>
</dl> <h2>GRAMMAR</h2>
<p>The precise description of the the YUV4MPEG2 stream format is as follows:</p>

<p><i>STREAM</i> consists of</p>
<dl> 
<dt>-</dt> 
<dd>one <i>STREAM-HEADER</i></dd> 
<dt>-</dt> 
<dd>unlimited number of <i>FRAME</i>s</dd>
</dl>
<p><i>STREAM-HEADER</i> consists of</p>
<dl> 
<dt>-</dt> 
<dd>magic string &quot;YUV4MPEG2&quot;</dd> 
<dt>-</dt> 
<dd>unlimited number of <i>TAGGED-FIELD</i>s, each preceeded by a ' ' (single space) separator</dd> 
<dt>-</dt> 
<dd>single '\n' line terminator  </dd>
</dl>
<p><i>FRAME</i> consists of</p>
<dl> 
<dt>-</dt> 
<dd>one <i>FRAME-HEADER</i></dd> 
<dt>-</dt> 
<dd>&quot;length&quot; octets of planar YCbCr 4:2:0 image data (If the stream is interlaced, then the two fields per frame are interleaved, with proper spatial ordering.)</dd>
</dl>
<p><i>FRAME-HEADER</i> consists of</p>
<dl> 
<dt>-</dt> 
<dd>magic string &quot;FRAME&quot;</dd> 
<dt>-</dt> 
<dd>unlimited number of <i>TAGGED-FIELD</i>s, each preceeded by a ' ' (single space) separator</dd> 
<dt>-</dt> 
<dd>single '\n' line terminator  </dd>
</dl>
<p><i><i>TAGGED-FIELD</i></i> consists of</p>
<dl> 
<dt>-</dt> 
<dd>single ASCII character tag</dd> 
<dt>-</dt> 
<dd><i>VALUE</i> (which does not contain whitespace)</dd>
</dl>
<p><i>VALUE</i> consists of</p>
<dl> 
<dt>-</dt> 
<dd><i>RATIO</i>, <b>or</b></dd> 
<dt>-</dt> 
<dd>integer (base 10 ASCII representation), <b>or</b></dd> 
<dt>-</dt> 
<dd>single ascii character, <b>or</b></dd> 
<dt>-</dt> 
<dd>string (multiple ASCII characters)  </dd>
</dl>
<p><i>RATIO</i> consists of</p>
<dl> 
<dt>-</dt> 
<dd>numerator (base 10 ASCII integer)</dd> 
<dt>-</dt> 
<dd>':' (a colon)</dd> 
<dt>-</dt> 
<dd>denominator (base 10 ASCII integer)  </dd>
</dl>
<p>Header tags fall into three categories: <b>optional</b>, <b>required</b> and <b>has-default</b>. Optional tags are completely optional and may be omitted from a header. Required tags must be present in a header. Has-Default tags have a default value which is implied if the tag is not present. Independent of these categories, some tags allow an &quot;unknown&quot; value and some do not.</p>

<p>The supported tags for the <i>STREAM-HEADER</i>:</p> <p>W[integer] - frame width in pixels, must be &gt; 0 (<b>required</b>)</p>
<p>H[integer] - frame height in pixels, must be &gt; 0 (<b>required</b>)</p>
<p>C[string] - chroma subsampling, image data format (<b>has default</b>)</p>
<p><br/> 420jpeg  - 4:2:0 with JPEG/MPEG-1 siting (default)
<br/> 420mpeg2 - 4:2:0 with MPEG-2 siting
<br/> 420paldv - 4:2:0 with PAL-DV siting
<br/> 411  - 4:1:1, cosited
<br/> 422  - 4:2:2, cosited
<br/> 444  - 4:4:4 (no subsampling)
<br/> 444alpha - 4:4:4 with an alpha channel
<br/> mono  - luma (Y') plane only</p>
<p>I[char] - interlacing specification: (<b>has default</b>)</p>
<p><br/> ? - unknown (default)
<br/> p - progressive/none
<br/> t - top-field-first
<br/> b - bottom-field-first
<br/> m - mixed-mode: refer to 'I' tag in frame header</p>
<p>F[ratio] - frame-rate (<b>has default</b> of 0:0 == unknown)</p>
<p>A[ratio] - sample aspect ratio (<b>has default</b> of 0:0 == unknown)</p>
<p>X[string] - 'metadata' (<b>optional</b>; unparsed, but passed around)</p> 
<p>The currently supported tags for the <i>FRAME-HEADER</i>:</p> <p>I[string] - framing and sampling (<b>required if-and-only-if</b> Im is present in stream header). Value is a string of three characters &quot;xyz&quot; which have the following meanings:</p>
<p><br/> x: frame presentation
<br/> t - top-field-first
<br/> T - top-field-first and repeat
<br/> b - bottom-field-first
<br/> B - bottom-field-first and repeat
<br/> 1 - single progressive frame
<br/> 2 - double progressive frame (repeat)
<br/> 3 - triple progressive frame (repeat)
<br/> y: frame temporal sampling
<br/> p - progressive (fields sampled at same time)
<br/> i - interlaced (fields sampled at different times)
<br/> z: frame chroma-subsampling
<br/> p - progressive (subsampling over whole frame)
<br/> i - interlaced (each field subsampled independently)
<br/> ? - unknown (allowed only for non-4:2:0 subsampling)</p>
<p>X[string] - 'metadata' (<b>optional</b>; unparsed, but passed around)</p> 
<p>Note that a filter application must faithfully forward all &quot;X&quot; tags from input pipe to output pipe (unless it uses one of those tags, of course). The supplied library will do this automatically if the functions y4m_copy_stream_info() and y4m_copy_frame_info() are used appropriately.</p>
 <h2>NOTES ON IMAGE DATA</h2>
<p>All image data is in the CCIR-601 Y'CbCr colorspace, presented plane-by-plane in row-major order. Each sample within each plane is one octet (8-bits) in size. When all planes are present, they are transmitted in the order Y', Cb, Cr, potentially followed by an alpha/transparency mask plane (for the <b>444alpha</b> chroma format). The alpha channel data is follows the same range as the Y' luma channel: full transparency is at 16 and full opacity is at 235.</p>
<p>All Y' and alpha planes consist of (height X width) octets. The size of the chroma planes depends on the subsampling mode:</p>
<dl> 
<dt>-</dt> 
<dd>4:4:4 - (height X width) octets</dd> 
<dt>-</dt> 
<dd>4:2:2 - (height X width) / 2 octets</dd> 
<dt>-</dt> 
<dd>4:1:1 - (height X width) / 4 octets</dd> 
<dt>-</dt> 
<dd>4:2:0 - (height X width) / 4 octets  </dd>
</dl> <h2>NOTES ON FRAMING</h2>
<p>For more details about reading and writing yuv4mpeg files read the sources - there are many utility programs, some simple, some complex that can serve as guides.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-mjpegtools/">mjpegtools</a></b>(1), yuv4mpeg.h</p>
 <h2>AUTHOR</h2>
<p>This manual page Copyright 2004 Matthew J. Marjanovic.</p>
