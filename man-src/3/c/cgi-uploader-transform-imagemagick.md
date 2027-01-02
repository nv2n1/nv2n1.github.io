---
title: "CGI::Uploader::Transform::ImageMagick(3)"
name: "cgi-uploader-transform-imagemagick"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cgi-uploader-transform-imagemagick/"
description: "CGI::Uploader::Transform::ImageMagick – generate thumbnails with ImageMagick"
---

<p>CGI::Uploader::Transform::ImageMagick – generate thumbnails with ImageMagick</p> <h2>METHODS</h2> <h3><b>gen_thumb()</b></h3>
<pre>  use CGI::Uploader::Transform::ImageMagick;
</pre>
<p>As a class method:</p>

<pre> ($thumb_tmp_filename)  = CGI::Uploader::Transform::ImageMagick-&gt;gen_thumb({
    filename =&gt; $orig_filename,
           w =&gt; $width,
           h =&gt; $height
    });
</pre>
<p>Within a CGI::Uploader &quot;spec&quot;:</p>

<pre>    gen_files =&gt; {
      my_thumb =&gt; gen_thumb({ w =&gt; $width, h =&gt; $height }),
    }
</pre>
<p>Looking for a different syntax? See &quot;BACKWARDS COMPATIBILITY&quot;</p>
<p>This function creates a copy of given image file and resizes the copy to the provided width and height.</p>
<p>&quot;gen_thumb&quot; can be called as object or class method. As a class method, there there is no need to call new() before calling this method.</p>
<p>Graphics::Magick is used as the first choice image service module. Image::Magick is tried next.</p>
<p>Input:</p>

<pre>    filename - filename of source image
    w        - max width of thumbnail
    h        - max height of thumbnail
</pre>
<p>One or both of &quot;w&quot; or &quot;h&quot; is required.</p>
<p>Output: <br/> - filename of generated tmp file for the thumbnail <br/> - the initialized image generation object. (You generally shouldn't need this)</p> <h2>BACKWARDS COMPATIBILITY</h2>
<p>These older, more awkward syntaxes are still supported:</p>
<p>As a class method:</p>

<pre> ($thumb_tmp_filename)  = CGI::Uploader::Transform::ImageMagick-&gt;gen_thumb(
    $orig_filename,
    [ w =&gt; $width, h =&gt; $height ]
    );
</pre>
<p>In a &quot;CGI::Uploader&quot; &quot;spec&quot;:</p>
<p>'my_img_field_name' =&gt; { <br/> transform_method =&gt; \&amp;gen_thumb, <br/> params =&gt; [ w =&gt; 100, h =&gt; 100 ], <br/> }</p>
<p>1;</p>
