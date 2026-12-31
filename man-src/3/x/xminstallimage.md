---
title: "xminstallimage(3)"
name: "xminstallimage"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xminstallimage/"
description: "XmInstallImage – A pixmap caching function that adds an image to the image cache \"XmInstallImage\" \"pixmaps\""
---

<p><b>XmInstallImage</b> – A pixmap caching function that adds an image to the image cache &quot;XmInstallImage&quot; &quot;pixmaps&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Xm.h&gt;
Boolean XmInstallImage(
XImage * image,
char * image_name);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmInstallImage</b> stores an image in an image cache that can later be used to generate a pixmap. Part of the installation process is to extend the resource converter used to reference these images. The resource converter is given the image name so that the image can be referenced in a <b>.Xdefaults</b> file. Since an image can be referenced by a widget through its pixmap resources, it is up to the application to ensure that the image is installed before the widget is created.</p>
<dl> 
<dt><i>image</i></dt> 
<dd>Points to the image structure to be installed. The installation process does not make a local copy of the image. Therefore, the application should not destroy the image until it is uninstalled from the caching functions.</dd> 
<dt><i>image_name</i></dt> 
<dd>Specifies a string that the application uses to name the image. After installation, this name can be used in <b>.Xdefaults</b> for referencing the image. A local copy of the name is created by the image caching functions.</dd>
</dl>
<p>The image caching functions provide a set of eight preinstalled images. These names can be used within a <b>.Xdefaults</b> file for generating pixmaps for the resource for which they are provided.</p>
<table style="border-style: solid;"> <tr> <td style="border-right-style: solid;"><b>Image Name</b></td> <td><b>Description</b></td> </tr> <tr> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">background</td> <td>A tile of solid background</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">25_foreground</td> <td>A tile of 25% foreground, 75% background</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">50_foreground</td> <td>A tile of 50% foreground, 50% background</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">75_foreground</td> <td>A tile of 75% foreground, 25% background</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">horizontal</td> <td>A tile of horizontal lines of the two colors</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">vertical</td> <td>A tile of vertical lines of the two colors</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">slant_right</td> <td>A tile of slanting lines of the two colors</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">slant_left</td> <td>A tile of slanting lines of the two colors</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">menu_cascade</td> <td>A tile of an arrow of the foreground color</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">menu_checkmark</td> <td>A tile of a checkmark of the foreground color</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">menu_dash</td> <td>A tile of one horizontal line of the foreground color</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td></td> </tr>
</table> <h2>RETURN</h2>
<p>Returns True when successful; returns False if NULL <i>image</i>, NULL <i>image_name</i>, or duplicate <i>image_name</i> is used as a parameter value.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmuninstallimage/">XmUninstallImage</a></b>(3), <b><a href="/docs/linux/man/3-xmgetpixmap/">XmGetPixmap</a></b>(3), and <b><a href="/docs/linux/man/3-xmdestroypixmap/">XmDestroyPixmap</a></b>(3).</p>
