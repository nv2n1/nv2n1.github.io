---

title: "nona(1)"
name: "nona"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nona/"
description: "nona – Stitch a panorama image"
---

<p>nona – Stitch a panorama image</p> <h2>SYNOPSIS</h2>
<pre><code>nona [options] -o output project_file (image files)</code></pre><h2>DESCRIPTION</h2>
<p><b>nona</b> uses the transform function from PanoTools, the stitching itself is quite simple, no seam feathering is done.</p>
<p>Only the non-antialiasing interpolators of PanoTools are supported.</p>
<p>The following output formats (<b>n</b> option of PanoTools <b>p</b> script line) are supported:</p>
<dl> 
<dt>JPEG, TIFF, PNG : Single image formats without feathered blending</dt> 
 
<dt>JPEG_m, TIFF_m, PNG_m : multiple tiff files</dt> 
 
<dt>TIFF_multilayer : Multilayer tiff files, readable by The Gimp 2.0</dt> 

</dl> <h2>OPTIONS</h2>
<p>General options:</p>
<dl> 
<dt><b>-c</b></dt> 
<dd>Create coordinate images (only TIFF_m output)</dd> 
<dt><b>-v</b></dt> 
<dd>Quiet, do not output progress indicators</dd> 
<dt><b>-d</b></dt> 
<dd>print detailed output for GPU processing</dd> 
<dt><b>-g</b></dt> 
<dd>perform image remapping on the GPU</dd>
</dl>
<p>The following options can be used to override settings in the project file:</p>
<dl> 
<dt><b>-i</b> <i>num</i></dt> 
<dd>Remap only image with number num (can be specified multiple times)</dd> 
<dt><b>-m</b> <i>str</i></dt> 
<dd>Set output file format (TIFF, TIFF_m, TIFF_multilayer, EXR, EXR_m, JPEG, JPEG_m, PNG, PNG_m)</dd> 
<dt><b>-r</b> <i>ldr</i>/<i>hdr</i></dt> 
<dd>Set output mode:</dd>
</dl> <dl> 
<dt>ldr - keep original bit depth and response</dt> 
 
<dt>hdr - merge to hdr</dt> 

</dl> 
<dl> 
<dt><b>-e</b> <i>exposure</i></dt> 
<dd>Set exposure for ldr mode</dd> 
<dt><b>-p</b> <i>TYPE</i></dt> 
<dd>Pixel type of the output. Can be one of:</dd>
</dl> <dl> 
<dt>UINT8 8 bit unsigned integer</dt> 
 
<dt>UINT16 16 bit unsigned integer</dt> 
 
<dt>INT16 16 bit signed integer</dt> 
 
<dt>UINT32 32 bit unsigned integer</dt> 
 
<dt>INT32 32 bit signed integer</dt> 
 
<dt>FLOAT 32 bit floating point</dt> 

</dl> 
<dl> 
<dt><b>-z|--compression</b></dt> 
<dd>Set compression type. Possible options for tiff output:</dd>
</dl> <dl> 
<dt>NONE no compression</dt> 
 
<dt>PACKBITS packbits compression</dt> 
 
<dt>LZW LZW compression</dt> 
 
<dt>DEFLATE deflate compression</dt> 
<dd>For JPEG output set quality number</dd>
</dl> 
<dl> 
<dt><b>--ignore-exposure</b></dt> 
<dd>Don't correct exposure. (This doesn't work with the -e switch)</dd> 
<dt><b>--save-intermediate-images</b></dt> 
<dd>Saves also the intermediate images (only when output is is TIFF, PNG or JPEG)</dd> 
<dt><b>--intermediate-suffix=SUFFIX</b></dt> 
<dd>Suffix for intermediate images</dd> 
<dt><b>--create-exposure-layers</b></dt> 
<dd>Create all exposure layers (this will always use TIFF)</dd> 
<dt><b>--clip-exposure[=lower cutoff:upper cutoff]</b></dt> 
<dd>Mask automatically all dark and bright pixels. Optionally you can specify the limits for the lower and upper cutoff (specify in range 0...1, relative the full range)</dd>
</dl> <h2>AUTHORS</h2>
<p>Written by Pablo d'Angelo. Also contains contributions from Douglas Wilkins, Ippei Ukai, Ed Halley, Bruno Postle, Gerry Patterson and Brent Townshend.</p>
<p>This man page was written by Cyril Brulebois &lt;cyril.brulebois@enst-bretagne.fr&gt; and updated by Terry Duell and is licensed under the same terms as the hugin package itself.</p>
