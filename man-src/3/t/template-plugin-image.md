---
title: "Template::Plugin::Image(3)"
name: "template-plugin-image"
section: "3"
letter: "t"
url: "/docs/linux/man/3-template-plugin-image/"
description: "Template::Plugin::Image – Plugin access to image sizes"
---

<p>Template::Plugin::Image – Plugin access to image sizes</p> <h2>SYNOPSIS</h2>
<pre><code>    [% USE Image(filename) %]
    [% Image.width %]
    [% Image.height %]
    [% Image.size.join(', ') %]
    [% Image.attr %]
    [% Image.tag %]</code></pre><h2>DESCRIPTION</h2>
<p>This plugin provides an interface to the Image::Info or Image::Size modules for determining the size of image files.</p>
<p>You can specify the plugin name as either '&quot;Image&quot;' or '&quot;image&quot;'. The plugin object created will then have the same name. The file name of the image should be specified as a positional or named argument.</p>

<pre>    [% # all these are valid, take your pick %]
    [% USE Image('foo.gif') %]
    [% USE image('bar.gif') %]
    [% USE Image 'ping.gif' %]
    [% USE image(name='baz.gif') %]
    [% USE Image name='pong.gif' %]
</pre>
<p>A &quot;root&quot; parameter can be used to specify the location of the image file:</p>

<pre>    [% USE Image(root='/path/to/root', name='images/home.png') %]
    # image path: /path/to/root/images/home.png
    # img src: images/home.png
</pre>
<p>In cases where the image path and image url do not match up, specify the file name directly:</p>

<pre>    [% USE Image(file='/path/to/home.png', name='/images/home.png') %]
</pre>
<p>The &quot;alt&quot; parameter can be used to specify an alternate name for the image, for use in constructing an XHTML element (see the tag() method below).</p>

<pre>    [% USE Image('home.png', alt=&quot;Home&quot;) %]
</pre>
<p>You can also provide an alternate name for an &quot;Image&quot; plugin object.</p>

<pre>    [% USE img1 = image 'foo.gif' %]
    [% USE img2 = image 'bar.gif' %]
</pre>
<p>The &quot;name&quot; method returns the image file name.</p>

<pre>    [% img1.name %]     # foo.gif
</pre>
<p>The &quot;width&quot; and &quot;height&quot; methods return the width and height of the image, respectively. The &quot;size&quot; method returns a reference to a 2 element list containing the width and height.</p>

<pre>    [% USE image 'foo.gif' %]
    width: [% image.width %]
    height: [% image.height %]
    size: [% image.size.join(', ') %]
</pre>
<p>The &quot;modtime&quot; method returns the modification time of the file in question, suitable for use with the Date plugin, for example:</p>

<pre>    [% USE image 'foo.gif' %]
    [% USE date %]
    [% date.format(image.modtime, &quot;%B, %e %Y&quot;) %]
</pre>
<p>The &quot;attr&quot; method returns the height and width as HTML/XML attributes.</p>

<pre>    [% USE image 'foo.gif' %]
    [% image.attr %]
</pre>
<p>Typical output:</p>

<pre>    width=&quot;60&quot; height=&quot;20&quot;
</pre>
<p>The &quot;tag&quot; method returns a complete XHTML tag referencing the image.</p>

<pre>    [% USE image 'foo.gif' %]
    [% image.tag %]
</pre>
<p>Typical output:</p>

<pre>    &lt;img src=&quot;foo.gif&quot; width=&quot;60&quot; height=&quot;20&quot; alt=&quot;&quot; /&gt;
</pre>
<p>You can provide any additional attributes that should be added to the XHTML tag.</p>

<pre>    [% USE image 'foo.gif' %]
    [% image.tag(class=&quot;logo&quot; alt=&quot;Logo&quot;) %]
</pre>
<p>Typical output:</p>

<pre>    &lt;img src=&quot;foo.gif&quot; width=&quot;60&quot; height=&quot;20&quot; alt=&quot;Logo&quot; class=&quot;logo&quot; /&gt;
</pre>
<p>Note that the &quot;alt&quot; attribute is mandatory in a strict XHTML &quot;img&quot; element (even if it's empty) so it is always added even if you don't explicitly provide a value for it. You can do so as an argument to the &quot;tag&quot; method, as shown in the previous example, or as an argument</p>

<pre>    [% USE image('foo.gif', alt='Logo') %]
</pre> <h2>CATCHING ERRORS</h2>
<p>If the image file cannot be found then the above methods will throw an &quot;Image&quot; error. You can enclose calls to these methods in a &quot;TRY...CATCH&quot; block to catch any potential errors.</p>

<pre>    [% TRY;
         image.width;
       CATCH;
         error;      # print error
       END
    %]
</pre> <h2>USING Image::Info</h2>
<p>At run time, the plugin tries to load Image::Info in preference to Image::Size. If Image::Info is found, then some additional methods are available, in addition to &quot;size&quot;, &quot;width&quot;, &quot;height&quot;, &quot;attr&quot;, and &quot;tag&quot;. These additional methods are named after the elements that Image::Info retrieves from the image itself. The types of methods available depend on the type of image (see Image::Info for more details). These additional methods will always include the following:</p> <h3>file_media_type</h3>
<p>This is the MIME type that is appropriate for the given file format. The corresponding value is a string like: &quot;&quot;image/png&quot;&quot; or &quot;&quot;image/jpeg&quot;&quot;.</p> <h3>file_ext</h3>
<p>The is the suggested file name extension for a file of the given file format. The value is a 3 letter, lowercase string like &quot;&quot;png&quot;&quot;, &quot;&quot;jpg&quot;&quot;.</p> <h3>color_type</h3>
<p>The value is a short string describing what kind of values the pixels encode. The value can be one of the following:</p>

<pre>    Gray
    GrayA
    RGB
    RGBA
    CMYK
    YCbCr
    CIELab
</pre>
<p>These names can also be prefixed by &quot;&quot;Indexed-&quot;&quot; if the image is composed of indexes into a palette. Of these, only &quot;&quot;Indexed-RGB&quot;&quot; is likely to occur.</p>
<p>(It is similar to the TIFF field PhotometricInterpretation, but this name was found to be too long, so we used the PNG inspired term instead.)</p> <h3>resolution</h3>
<p>The value of this field normally gives the physical size of the image on screen or paper. When the unit specifier is missing then this field denotes the squareness of pixels in the image.</p>
<p>The syntax of this field is:</p>

<pre>   &lt;res&gt; &lt;unit&gt;
   &lt;xres&gt; &quot;/&quot; &lt;yres&gt; &lt;unit&gt;
   &lt;xres&gt; &quot;/&quot; &lt;yres&gt;
</pre>
<p>The &quot;&lt;res&gt;&quot;, &quot;&lt;xres&gt;&quot; and &quot;&lt;yres&gt;&quot; fields are numbers. The &quot;&lt;unit&gt;&quot; is a string like &quot;dpi&quot;, &quot;dpm&quot; or &quot;dpcm&quot; (denoting &quot;dots per inch/cm/meter).</p> <h3>SamplesPerPixel</h3>
<p>This says how many channels there are in the image. For some image formats this number might be higher than the number implied from the &quot;color_type&quot;.</p> <h3>BitsPerSample</h3>
<p>This says how many bits are used to encode each of samples. The value is a reference to an array containing numbers. The number of elements in the array should be the same as &quot;SamplesPerPixel&quot;.</p> <h3>Comment</h3>
<p>Textual comments found in the file. The value is a reference to an array if there are multiple comments found.</p> <h3>Interlace</h3>
<p>If the image is interlaced, then this returns the interlace type.</p> <h3>Compression</h3>
<p>This returns the name of the compression algorithm is used.</p> <h3>Gamma</h3>
<p>A number indicating the gamma curve of the image (e.g. 2.2)</p> <h2>AUTHOR</h2>
<p>Andy Wardley &lt;abw@wardley.org&gt; &lt;http://wardley.org/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 1996-2022 Andy Wardley. All Rights Reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Template::Plugin, Image::Info</p>
