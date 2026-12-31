---

title: "pano_modify(1)"
name: "pano_modify"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pano_modify/"
description: "pano_modify – Change output parameters of project file"
---

<p>pano_modify – Change output parameters of project file</p> <h2>SYNOPSIS</h2>
<pre><code>pano_modify [options] input.pto</code></pre><h2>DESCRIPTION</h2>
<p><b>pano_modify</b> modifies a single Hugin .pto project.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-o</b>, <b>--output=file.pto</b></dt> 
<dd>Output Hugin PTO file. Default: &lt;filename&gt;_mod.pto</dd> 
<dt><b>-p</b>, <b>--projection=NUMBER</b></dt> 
<dd>Sets the output projection to NUMBER <br/> RECTILINEAR = 0, <br/> PANORAMA (Circular) = 1, <br/> EQUIRECTANGULAR = 2, <br/> FISHEYE_FF = 3, <br/> STEREOGRAPHIC = 4, <br/> MERCATOR = 5, <br/> TRANS_MERCATOR = 6, <br/> SINUSOIDAL = 7, <br/> LAMBERT_EQUAL_AREA_CONIC = 8, <br/> LAMBERT_AZIMUTHAL = 9, <br/> ALBERS_EQUAL_AREA_CONIC = 10, <br/> MILLER_CYLINDRICAL = 11, <br/> PANINI = 12, <br/> ARCHITECTURAL = 13, <br/> ORTHOGRAPHIC = 14, <br/> EQUISOLID = 15, <br/> EQUI_PANINI = 16, <br/> BIPLANE = 17, <br/> TRIPLANE = 18, <br/> PANINI_GENERAL = 19, <br/> THOBY = 20, <br/> HAMMER = 21</dd> 
<dt><b>--fov=AUTO|HFOV|HFOVxVFOV</b></dt> 
<dd>Sets field of view. <p>AUTO: calculates optimal fov</p> <p>HFOV|HFOVxVFOV: set to given fov</p> </dd> 
<dt><b>-s</b>, <b>--straighten</b></dt> 
<dd>Straightens the panorama</dd> 
<dt><b>-c</b>, <b>--center</b></dt> 
<dd>Centers the panorama</dd> 
<dt><b>--canvas=AUTO|num%|WIDTHxHEIGHT</b></dt> 
<dd>Sets the output canvas size <p>AUTO: calculate optimal canvas size</p> <p>num%: scales the optimal size by given percent</p> <p>WIDTHxHEIGHT: set to given size</p> </dd> 
<dt><b>--crop=AUTO|AUTOHDR|left,right,top,bottom</b></dt> 
<dd>Sets the crop rectangle <p>AUTO: autocrop panorama</p> <p>AUTOHDR: autocrop HDR panorama</p> <p>left,right,top,bottom: to given size</p> </dd> 
<dt><b>--output-exposure=AUTO|num</b></dt> 
<dd>Sets the output exposure value to the mean exposure (AUTO) or to given value</dd> 
<dt><b>--output-type=str</b></dt> 
<dd>Sets the type of output <p>Valid items are (multiple items to be separated by a comma)</p> <p>NORMAL|N: normal panorama</p> <p>STACKSFUSEDBLENDED|BF: LDR panorama with blended stacks</p> <p>EXPOSURELAYERSFUSED|FB: LDR panorama with fused exposure layers (any arrangement)</p> <p>HDR: HDR panorama</p> <p>REMAP: remapped images with corrected exposure</p> <p>REMAPORIG: remapped images with uncorrected exposure</p> <p>HDRREMAP: remapped images in linear color space</p> <p>FUSEDSTACKS: exposure fused stacks</p> <p>HDRSTACKS: HDR stacks</p> <p>EXPOSURELAYERS: blended exposure layers</p> </dd> 
<dt><b>--ldr-file=JPG|TIF|PNG</b></dt> 
<dd>Sets the filetype for LDR panorama output</dd> 
<dt><b>--ldr-compression=str</b></dt> 
<dd>Sets the compression for LDR panorama output <p>For TIF: NONE|PACKBITS|LZW|DEFLATE</p> <p>For JPG: quality as number</p> </dd> 
<dt><b>--hdr-file=EXR|TIF</b></dt> 
<dd>Sets the filetype for HDR panorama output</dd> 
<dt><b>--hdr-compression=str</b></dt> 
<dd>Sets the compression for HDR panorama output <p>For TIF: NONE|PACKBITS|LZW|DEFLATE</p> </dd> 
<dt><b>--blender=ENBLEND|INTERNAL</b></dt> 
<dd>Sets the blender to be used at stitching stage</dd> 
<dt><b>--rotate=yaw,pitch,roll</b></dt> 
<dd>Rotates the whole panorama with the given angles</dd> 
<dt><b>--translate=x,y,z</b></dt> 
<dd>Translates the whole panorama with the given values</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Shows help</dd>
</dl> <h2>AUTHORS</h2>
<p>Thomas Modes</p>
