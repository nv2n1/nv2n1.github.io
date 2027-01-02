---
title: "ImageMagick-im7.q16hdri(1)"
name: "imagemagick-im7-q16hdri"
section: "1"
letter: "i"
url: "/docs/linux/man/1-imagemagick-im7-q16hdri/"
description: "ImageMagick – a free software suite for the creation, modification and display of bitmap images."
---

<p>ImageMagick – a free software suite for the creation, modification and display of bitmap images.</p>
 <h2>SYNOPSIS</h2>
<pre><code>magick-im7.q16hdri [options|input-file]... output-file magick-script-im7.q16hdri script-file [script-arguments]...</code></pre><h2>OVERVIEW</h2>
<p>Use ImageMagick® to create, edit, compose, or convert bitmap images. It can read and write images in a variety of formats (over 200) including PNG, JPEG, GIF, HEIC, TIFF, DPX, EXR, WebP, Postscript, PDF, and SVG. Use ImageMagick to resize, flip, mirror, rotate, distort, shear and transform images, adjust image colors, apply various special effects, or draw text, lines, polygons, ellipses and Bézier curves.</p>
<p>The functionality of ImageMagick is typically utilized from the command-line. It can also be accessed from programs written in your favorite language using the corresponding interface: G2F (Ada), MagickCore (C), MagickWand (C), ChMagick (Ch), ImageMagickObject (COM+), Magick++ (C++), JMagick (Java), JuliaIO (Julia), L-Magick (Lisp), Lua (LuaJIT), NMagick (Neko/haXe), Magick.NET (.NET), PascalMagick (Pascal), ALImageMagick (Delphi), PerlMagick (Perl), MagickWand for PHP (PHP), IMagick (PHP), PythonMagick (Python), magick (R), RMagick (Ruby), or TclMagick (Tcl/TK). With a language interface, use ImageMagick to modify or create images dynamically and automagically.</p>
<p>ImageMagick utilizes multiple computational threads to increase performance. It can read, process, or write mega-, giga-, or tera-pixel image sizes.</p>
<p>ImageMagick is free software delivered as a ready-to-run binary distribution, or as source code that you may use, copy, modify, and distribute in both open and proprietary applications. It is distributed under a derived Apache 2.0 license.</p>
<p>The ImageMagick development process ensures a stable API and ABI. Before each ImageMagick release, we perform a comprehensive security assessment that includes memory error, thread data race detection, and continuous fuzzing to help prevent security vulnerabilities.</p>
<p>The current release is ImageMagick 7.0.8-11. It runs on Linux, Windows, macOS, iOS, Android OS, and others. We continue to maintain the legacy release of ImageMagick, version 6, at https://legacy.imagemagick.org.</p>
<p>The authoritative ImageMagick web site is https://imagemagick.org. The authoritative source code repository is https://github.com/ImageMagick. We maintain a source code mirror at https://gitlab.com/ImageMagick.</p>
<p>ImageMagick is a suite of command-line utilities for manipulating images. You may have edited images at one time or another using programs such as GIMP or Photoshop, which expose their functionality mainly through a graphical user interface. However, a GUI program is not always the right tool. Suppose you want to process an image dynamically from a web script, or you want to apply the same operations to many images, or repeat a specific operation at different times to the same or different image. For these types of operations, a command-line utility is more suitable.</p>
<p>The remaining of this manpage is a list of the available command-line utilities and their short descriptions. For further documentation concerning a particular command and its options, consult the corresponding manpage. If you are just getting acquainted with ImageMagick, start at the top of that list, the magick(1) program, and work your way down. Also, make sure to check out Anthony Thyssen's tutorial on how to use ImageMagick utilities to convert, compose, or edit images from the command-line.</p>

<dl> 
<dt><b>magick</b></dt> 
<dd>Read images into memory, perform operations on those images, and write them out to either the same or some other image file format. The &quot;-script&quot; option can be used to switch from processing command line options, to reading options from a file or pipeline.  </dd> 
<dt><b>magick-script</b></dt> 
<dd>This command is similar to magick(1) but with an implied &quot;-script&quot; option. It is useful in special &quot;#!/usr/bin/env magick-script&quot; scripts that search for the magick-script(1) command anywhere along the users PATH, rather than in a hardcoded command location.  </dd> 
<dt><b>convert</b></dt> 
<dd>Available for Backward compatibility with ImageMagick's version 6 <a href="/docs/linux/man/1-convert/">convert</a>(1). Essentially, it is just an alias to a restrictive form of the magick(1) command, which should be used instead.  </dd> 
<dt><b>mogrify</b></dt> 
<dd>Resize an image, blur, crop, despeckle, dither, draw on, flip, join, re-sample, and much more. This command overwrites the original image file, whereas <a href="/docs/linux/man/1-convert/">convert</a>(1) writes to a different image file.  </dd> 
<dt><b>identify</b></dt> 
<dd>Describe the format and characteristics of one or more image files.  </dd> 
<dt><b>composite</b></dt> 
<dd>Overlap one image over another.  </dd> 
<dt><b>montage</b></dt> 
<dd>Create a composite image by combining several separate ones. The images are tiled on the composite image, optionally adorned with a border, frame, image name, and more.  </dd> 
<dt><b>compare</b></dt> 
<dd>Mathematically and visually annotate the difference between an image and its reconstruction.  </dd> 
<dt><b>stream</b></dt> 
<dd>Stream one or more pixel components of the image or portion of the image to your choice of storage formats. It writes the pixel components as they are read from the input image, a row at a time, making <a href="/docs/linux/man/1-stream/">stream</a>(1) desirable when working with large images, or when you require raw pixel components.  </dd> 
<dt><b>display</b></dt> 
<dd>Display an image or image sequence on any X server.  </dd> 
<dt><b>animate</b></dt> 
<dd>Animate an image sequence on any X server.  </dd> 
<dt><b>import</b></dt> 
<dd>Save any visible window on any X server and output it as an image file. You can capture a single window, the entire screen, or any rectangular portion of the it.  </dd> 
<dt><b>conjure</b></dt> 
<dd>Interpret and execute scripts written in the Magick Scripting Language (MSL).  </dd>
</dl>
<p>For more information about the ImageMagick, point your browser to file:///usr/share/doc/imagemagick-7-common/html//index.html or https://imagemagick.org/.</p>
 <h2>SEE ALSO</h2>
<p>convert-im7.q16hdri(1), compare-im7.q16hdri(1), composite-im7.q16hdri(1), conjure-im7.q16hdri(1), identify-im7.q16hdri(1), import-im7.q16hdri(1), magick-im7.q16hdri(1), magick-script-im7.q16hdri(1), montage-im7.q16hdri(1), display-im7.q16hdri(1), animate-im7.q16hdri(1), import-im7.q16hdri(1), Magick++-config(1), <a href="/docs/linux/man/1-magickcore-config/">MagickCore-config</a>(1), <a href="/docs/linux/man/1-magickwand-config/">MagickWand-config</a>(1)</p>
 <h2>COPYRIGHT</h2>
<p><b>Copyright (C) 1999 ImageMagick Studio LLC. Additional copyrights and</b> <b>licenses apply to this software, see</b> <b>file:///usr/share/doc/imagemagick-7-common/html/ (on debian system you may install the imagemagick-7 package)/www/license.html or</b> <b>https://imagemagick.org/script/license.php</b></p>
