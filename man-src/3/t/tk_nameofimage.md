---
title: "tk_nameofimage(3)"
name: "tk_nameofimage"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk_nameofimage/"
description: "Tk_NameOfImage – Return name of image."
---

<p>Tk_NameOfImage – Return name of image.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tk.h&gt;
const char *
Tk_NameOfImage(imageMaster)</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Tk_ImageMaster <i>imageMaster</i> (in)</dt> 
<dd>Token for image, which was passed to image manager's <i>createProc</i> when the image was created.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This procedure is invoked by image managers to find out the name of an image. Given the token for the image, it returns the string name for the image.</p>
<p><i>Tk_ImageModel</i> is synonym for <i>Tk_ImageMaster</i></p> <h2>KEYWORDS</h2>
<p>image manager, image name</p>
