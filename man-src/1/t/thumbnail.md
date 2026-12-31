---

title: "thumbnail(1)"
name: "thumbnail"
section: "1"
letter: "t"
url: "/docs/linux/man/1-thumbnail/"
description: "thumbnail – create a TIFF file with thumbnail images"
---

<p>thumbnail – create a TIFF file with thumbnail images</p> <h2>SYNOPSIS</h2>
<pre><code>thumbnail [ options ] input.tif output.tif</code></pre><h2>DESCRIPTION</h2>
<p><b>thumbnail</b> is a program written to show how one might use the <b>SubIFD</b> tag (#330) to store thumbnail images. <b>thumbnail</b> copies a TIFF Class F facsimile file to the output file and for each image an 8-bit greyscale &quot;thumbnail sketch&quot; is created. The output file contains the thumbnail image with the associated full-resolution page linked below with the SubIFD tag.</p>
<p>By default, thumbnail images are 216 pixels wide by 274 pixels high. Pixels are calculated by sampling and filtering the input image with each pixel value passed through a contrast curve.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-w width</b></dt> 
<dd>Specify the width of thumbnail images in pixels.</dd>
</dl><dl> 
<dt><b>-h height</b></dt> 
<dd>Specify the height of thumbnail images in pixels.</dd>
</dl><dl> 
<dt><b>-c contrast</b></dt> 
<dd>Specify a contrast curve to apply in generating the thumbnail images. By default pixels values are passed through a linear contrast curve that simply maps the pixel value ranges. Alternative curves are: <table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Curve</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">exp50</td> <td>50% exponential curve</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">exp60</td> <td>60% exponential curve</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">exp70</td> <td>70% exponential curve</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">exp80</td> <td>80% exponential curve</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">exp90</td> <td>90% exponential curve</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">exp</td> <td>pure exponential curve</td> </tr> <tr> <td style="border-right-style: solid;">linear</td> <td>linear curve</td> </tr> </table> </dd>
</dl><h2>BUGS</h2>
<p>There are no options to control the format of the saved thumbnail images.</p> <h2>SEE ALSO</h2>
<p>tiffdump (1), tiffgt (1), tiffinfo (1), libtiff (3tiff),</p> <h2>Author</h2>
<p>LibTIFF contributors</p> <h2>Copyright</h2>
<p>1988-2025, LibTIFF contributors</p>
