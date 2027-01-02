---
title: "pfspanoramic(1)"
name: "pfspanoramic"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pfspanoramic/"
description: "pfspanoramic – Perform projective transformations of spherical images"
---

<p>pfspanoramic – Perform projective transformations of spherical images</p> <h2>SYNOPSIS</h2>
<pre><code>pfspanoramic &lt;source projection&gt;+&lt;target projection&gt; [--width &lt;val&gt;] [--height &lt;val&gt;] [--oversample &lt;val&gt;] [--interpolate] [--xrotate &lt;angle&gt;] [--yrotate &lt;angle&gt;] [--zrotate &lt;angle&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>Transform spherical maps between various projections. Currently <b>polar</b> (latitude-longitude), <b>angular</b> (light probe), <b>mirrorball</b> and <b>cylindrical</b> are supported. The syntax for specifying the transformation is <i>source_projection</i>+<i>target_projection</i>, where <i>source_projection</i> is the current mapping that source image uses and <i>target_projection</i> is the projection you'd like it to be transformed to. If the projection has some optional parameters, you can specify them with syntax: &lt;source projection&gt;/&lt;argument&gt;/...+&lt;target projection&gt;/&lt;argument&gt;/...</p>
<p>As of now only <b>angular</b> supports a parameter - <b>angle</b> - which defines how many degrees from the viewing direction the projection should cover, e.g. angular+angular/angle=180 converts angular image to show only half of a hemisphere around the viewing direction.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>--width &lt;val&gt;, -w &lt;val&gt;</dt> 
 
<dt>--height &lt;val&gt;, -h &lt;val&gt;</dt> 
<dd> <p>Make the target image respectively &lt;val&gt; pixels wide and/or high. If only one is specified, the other is computed from the target projection's typical W/H ratio. If neither is specified, the width is taken from the source image and height is computed as above.</p>  </dd> 
<dt>--oversample &lt;val&gt;, -o &lt;val&gt;</dt> 
<dd> <p>Oversample each target pixel &lt;val&gt;x&lt;val&gt; times, improving quality in areas that are scaled down with respect to the source image. Reasonable values are 2 to 5, while setting it higher may make the reprojection unbearably slow.</p>  </dd> 
<dt>--interpolate, -i</dt> 
<dd> <p>Use bilinear interpolation when sampling the source image. Increases quality in magnified areas.</p>  </dd> 
<dt>--xrotate &lt;angle&gt;, -x &lt;angle&gt;</dt> 
<dd> <p>Rotate the spherical image &lt;angle&gt; degrees around X axis.</p>  </dd> 
<dt>--yrotate &lt;angle&gt;, -y &lt;angle&gt;</dt> 
<dd> <p>Rotate the spherical image &lt;angle&gt; degrees around Y axis.</p>  </dd> 
<dt>--zrotate &lt;angle&gt;, -z &lt;angle&gt;</dt> 
<dd> <p>Rotate the spherical image &lt;angle&gt; degrees around Z axis.</p>  </dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>pfsin grace_probe.hdr | pfspanoramic angular+polar -i -o 3 -y 90 -w 500 | pfsout grace.hdr</dt> 
<dd> <p>Transform grace angular map to polar (latitude-longitude) projection applying bilinear interpolation and 3x3 oversampling, while rotating it by 90 degrees around Y axis. The image will be resized to 500x250 pixels (as the polar projection has 2:1 width-to-height ratio) and finally saved in grace.hdr.</p>  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>pfsin</b>(1) <b>pfsout</b>(1)</p> <h2>BUGS</h2>
<p>Please report bugs and comments to Miloslaw Smyk &lt;thorgal@wfmh.org.pl&gt;.</p>
