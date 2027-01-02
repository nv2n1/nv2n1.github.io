---
title: "vipsthumbnail(1)"
name: "vipsthumbnail"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vipsthumbnail/"
description: "vipsthumbnail – make thumbnails of image files"
---

<p>vipsthumbnail – make thumbnails of image files</p> <h2>SYNOPSIS</h2>
<pre><code>vipsthumbnail [flags] imagefile1 imagefile2 ...</code></pre><h2>DESCRIPTION</h2>
<p><b>vipsthumbnail(1)</b> processes each <b>imagefile</b> in turn, shrinking each image to fit within a 128 by 128 pixel square. The shrunk image is written to a new file named <b>tn_imagefile.jpg.</b> This program is typically faster and uses less memory than other image thumbnail programs.</p>
<p>For example:</p>
<p> <br/> $ vipsthumbnail fred.png jim.tif</p>
<p>will read image files <b>fred.png</b> and <b>jim.tif</b> and write thumbnails to the files <b>tn_fred.jpg</b> and <b>tn_jim.jpg.</b></p>
<p> <br/> $ vipsthumbnail --size=64 -o thumbnails/%s.png fred.jpg</p>
<p>will read image file <b>fred.jpg</b> and write a 64 x 64 pixel thumbnail to the file <b>thumbnails/fred.png.</b></p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-s N, --size=N</b></dt> 
<dd>Set the output thumbnail size to <b>N</b> x <b>N</b> pixels. <p>You can use &quot;MxN&quot; to specify a rectangular bounding box. The image is shrunk so that it just fits within this area, images which are smaller than this are expanded.</p> <p>Use &quot;xN&quot; or &quot;Mx&quot; to just resize on one axis.</p> <p>Append &quot;&lt;&quot; to only resize if the input image is smaller than the target, append &quot;&gt;&quot; to only resize if the input image is larger than the target.</p>  </dd> 
<dt><b>--path=FORMAT</b></dt> 
<dd>Set the output path format. Three substitutions are performed: <b>%s</b> is replaced by the input basename with any suffix removed, <b>%d</b> is replaced by the input dirname, and <b>%c</b> is replaced by the current working directory. <p>The default value is <b>%d/tn_%s.jpg</b> meaning JPEG output, to the same directory as the input file, with <b>tn_</b> prepended. You can add format options too, for example <b>%c/%s/tn_%s.jpg[Q=20]</b> will write JPEG images to a tree within the current directory with Q set to 20.</p>  </dd> 
<dt><b>-e PROFILE, --eprofile=PROFILE</b></dt> 
<dd>Export thumbnails with this ICC profile. Images are only colour-transformed if there is both an output and an input profile available. The input profile can either be embedded in the input image or supplied with the <b>--iprofile</b> option.  </dd> 
<dt><b>-i PROFILE, --iprofile=PROFILE</b></dt> 
<dd>Import images with this ICC profile, if no profile is embedded in the image. Images are only colour-transformed if there is both an output and an input profile available. The output profile should be supplied with the <b>--oprofile</b> option.  </dd> 
<dt><b>-c, --crop</b></dt> 
<dd>Crop the output image down. The image is shrunk so as to completely fill the bounding box in both axes, then any excess is cropped off.  </dd> 
<dt><b>-d, --delete</b></dt> 
<dd>Delete the output profile from the image. This can save a small amount of space.  </dd> 
<dt><b>-t, --rotate</b></dt> 
<dd>Auto-rotate images using EXIF orientation tags.  </dd> 
<dt><b>-a, --linear</b></dt> 
<dd>Shrink images in linear light colour space. This can be much slower.  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>returns 0 on success and non-zero on error. Error can mean one or more conversions failed.</p>
 <h2>SEE ALSO</h2>
<p>vipsheader(1)</p>
