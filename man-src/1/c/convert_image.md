---
title: "convert_image(1)"
name: "convert_image"
section: "1"
letter: "c"
url: "/docs/linux/man/1-convert_image/"
description: "convert_image – convert images to CBF format using a template"
---

<p>convert_image – convert images to CBF format using a template</p> <h2>SYNOPSIS</h2>
<pre><code>convert_image [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>convert_image</b> is a program that can convert images from a MAR180, MAR300, MAR345 or ADSC CCD detector and convert them to CBF format.</p>
<p><b>convert_image</b> requires two arguments: imagefile and cbffile. Those are the primary input and output. The detector type is extracted from the image file or from the command line, converted to lower case and used to construct the name of a template cbf file to use for the copy. The template file name is of the form template_name_columnsxrows.</p>
<p>To run makecbf with the example image, type:</p>
<dl> 
<dt>makecbf example.mar2300 test.cbf</dt> 

</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-i</b><i> input_img</i></dt> 
<dd>(default: stdin) the input file as an image in smv, mar300, or mar345 format. If input_img is not specified or is given as &quot;-&quot;, it is copied from stdin to a temporary file.</dd> 
<dt><b>-p</b><i> template_cbf</i></dt> 
<dd>the template for the final cbf to be produced. If template_cbf is not specified the name is constructed from the first token of the detector name and the image size as template_&lt;type&gt;_&lt;columns&gt;x&lt;rows&gt;.cbf</dd> 
<dt><b>-o</b><i> output_cbf</i></dt> 
<dd>(default: stdout ) the output cbf combining the image and the template. If the output_cbf is not specified or is given as &quot;-&quot;, it is written to stdout.</dd> 
<dt><b>-d</b><i> detectorname</i></dt> 
<dd>a detector name to be used if none is provided in the image header.</dd> 
<dt><b>-F</b></dt> 
<dd>when writing packed compression, treat the entire image as one line with no averaging</dd> 
<dt><b>-m</b><i> [x|y|x=y]</i></dt> 
<dd>(default x=y, square arrays only) mirror the array in the x-axis (y -&gt; -y) in the y-axis (x -&gt; -x) or in x=y ( x -&gt; y, y-&gt; x)</dd> 
<dt><b>-r</b><i> n</i></dt> 
<dd>rotate the array n times 90 degrees counter clockwise x -&gt; y, y -&gt; -x for each rotation, n = 1, 2 or 3</dd> 
<dt><b>-R</b></dt> 
<dd>if setting a beam center, set reference values of axis settings as well as standard settings</dd> 
<dt><b>-z</b><i> distance</i></dt> 
<dd>detector distance along Z-axis</dd> 
<dt><b>-c</b><i> category_alias=category_root</i></dt> 
 
<dt><b>-t</b><i> tag_alias=tagroot</i></dt> 
<dd>map the given alias to the given root, so that instead of outputting the alias, the root will be presented in the output cbf instead. These options may be repeated as many times as needed.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>cif2cbf</b>(1), <b>img2cif</b>(1), <b>makecbf</b>(1).</p>
 <h2>AUTHOR</h2>
<p><b>convert_image</b> was written by Herbert J. Bernstein.</p>
<p>This manual page was written by Morten Kjeldgaard &lt;mok@bioxray.au.dk&gt;, for the Debian project (but may be used by others).</p>
