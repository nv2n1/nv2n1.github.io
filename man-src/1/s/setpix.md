---

title: "setpix(1)"
name: "setpix"
section: "1"
letter: "s"
url: "/docs/linux/man/1-setpix/"
description: "setpix – Set FITS or IRAF image values"
---

<p>setpix - Set FITS or IRAF image values</p> <h2>Synopsis</h2>
<pre><code>setpix [-vn] file.fts [x_range y_range value] [@valuefile]</code></pre><h2>Description</h2>
<p>Set a specified pixel or range of pixels in a FITS or IRAF image to a specified value. More than one range of pixels and values may be specified on one command line. A file of xrange yrange value triplets may be used to set multiple regions at once. The image may be overwritten or a new image created.</p> <h2>Options</h2>
<dl> 
<dt><b>filename</b></dt> 
<dd>Name of IRAF image header file or FITS file. This must be present.</dd> 
<dt><b>@coordfile</b></dt> 
<dd>Name of file containing lines of the format <br/> xrange yrange value where xrange and yrange are of the format n or n-n or n,n,n or n-n,n-n and value my be integer or floating point. value will be converted to the type of the image. If a range is 0, the entire row or column specified by the other non-zero range will be set to the indicated value. If both ranges are zero, the entire image will be set to the specified value. New in version 2.6.4.</dd> 
<dt><b>xrange yrange value</b></dt> 
<dd>Image coordinate x and y ranges and the value to which that region will be set. Either one of these triplets or a file of triplets, specified by @filename, must be present. xrange and yrange are of the format n or n-n or n,n,n or n-n,n-n and value my be integer or floating point. value will be converted to the type of the image. If a range is 0, the entire row or column specified by the other non-zero range will be set to the indicated value. If both ranges are zero, the entire image will be set to the specified value. Ranges new in version 2.6.4.</dd> 
<dt><b>-a &lt;number&gt;</b></dt> 
<dd>Add constant to pixels</dd> 
<dt><b>-d &lt;number&gt;</b></dt> 
<dd>Divide pixels by constant</dd> 
<dt><b>-i</b></dt> 
<dd>List each line which is dropped</dd> 
<dt><b>-m &lt;number&gt;</b></dt> 
<dd>Multiply pixels by constant</dd> 
<dt><b>-n</b></dt> 
<dd>Write the output to a new file which is named by inserting an e before the file extension. The new file is always written to the current working directory.</dd> 
<dt><b>-s &lt;number&gt;</b></dt> 
<dd>Subtract constant from pixels</dd> 
<dt><b>-v</b></dt> 
<dd>Print more information about the process  </dd>
</dl> <h2>Author</h2>
<p>Jessica Mink, SAO (jmink@cfa.harvard.edu)</p>
