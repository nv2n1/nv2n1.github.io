---
title: "render(1)"
name: "render"
section: "1"
letter: "r"
url: "/docs/linux/man/1-render/"
description: "render – Raster3D molecular graphics package rendering program"
---

<p>render – Raster3D molecular graphics package rendering program</p> <h2>SYNOPSIS</h2>
<p>render &lt; infile.r3d &gt; outfile.png</p><p>render -png &lt; infile.r3d &gt; outfile.png</p><p>render -avs &lt; infile.r3d &gt; outfile.avs</p><p>render [-quality NN] -jpeg &lt; infile.r3d &gt; outfile.jpeg</p><p>render -tiff outfile.tiff &lt; infile.r3d</p><p>render -sgi [outfile.rgb] &lt; infile.r3d</p><p>Render reads an ascii file consisting of several header lines followed by individual object descriptors. The objects are rendered using a fast Z-buffer algorithm to produce a high quality pixel image which contains one light source, additional non-shadowing light sources, specular highlighting, transparency, and Phong shaded surfaces. Output is to stdout [or optional file] in the form of a pixel image with 24 bits of color information per pixel. The default output format is PNG.</p><h2>OPTIONS</h2>
<dl> 
<dt><b>-aa</b></dt> 
<dd> <p>Force anti-aliasing (SCHEME 4)</p>  </dd> 
<dt><b>-alpha</b></dt> 
<dd> <p>Force output of transparency information (SCHEME 0). This only works if the output image format supports an alpha channel (AVS, TIFF, but not JPEG). Note that this turns off anti-aliasing.</p>  </dd> 
<dt><b>-avs [outfile.avs]</b></dt> 
<dd> <p>By default <i>render</i> will produce an PNG image on stdout. The -avs flag will cause it to output an AVS image file instead, or stream the output to stdout if no file is specified.</p>  </dd> 
<dt><b>-bg white|black|#RRGGBB</b></dt> 
<dd> <p>Set background color. #RRGGBB is a hexadecimal number representing the red, green and blue components.</p>  </dd> 
<dt><b>-draft</b></dt> 
<dd> <p>Turn off anti-aliasing (SCHEME 1) to increase rendering speed.</p>  </dd> 
<dt><b>-fontscale</b></dt> 
<dd> <p>Only meaningful in conjunction with the -labels option. Modifies the interpretation of font sizes during label processing. Defaults to -fontscale 3.0, which will generate images whose labels are at the correct nominal font size when printed at 300 dpi. For images to be viewed on the screen, you probably want to set -fontscale 1.</p>  </dd> 
<dt><b>-gamma GG</b></dt> 
<dd> <p>Apply gamma correction to output image.</p>  </dd> 
<dt><b>-help</b></dt> 
<dd> <p>Prints a short summary of command line options.</p>  </dd> 
<dt><b>-invert</b></dt> 
<dd> <p>Invert image top-to-bottom. This may be necessary if you are using some odd viewing program.</p>  </dd> 
<dt><b>-jpeg [outfile.jpeg]</b></dt> 
<dd> <p>By default <i>render</i> will produce an PNG image on stdout. The -jpeg flag will cause it to output a JPEG image file instead, or stream the output to stdout if no file is specified.</p>  </dd> 
<dt><b>-labels</b></dt> 
<dd> <p>Process labels (object types 10, 11, 12) and include them in the rendered image.</p>  </dd> 
<dt><b>-png [outfile.png]</b></dt> 
<dd> <p>This is now the default output format. The -png flag will stream the output to stdout if no file is specified.</p>  </dd> 
<dt><b>-quality</b></dt> 
<dd> <p>Only meaningful in conjunction with -jpeg option; sets the quality (compression level) of the output image. Allowable values 1 - 100 (default 90).</p>  </dd> 
<dt><b>-[no]shadow</b></dt> 
<dd> <p>Turn shadowing on or off.</p>  </dd> 
<dt><b>-size HHHxVVV</b></dt> 
<dd> <p>Override the image size parameters (NTX,NTY,NPX,NPY) in file header and produce an output image that is exactly HHH pixels in the horizontal and VVV pixels in the vertical.</p>  </dd> 
<dt><b>-sgi [filename.rgb]</b></dt> 
<dd> <p>Only if compiled with -DLIBIMAGE_SUPPORT. The -sgi flag will cause render to output an SGI libimage style *.rgb file instead of writing to stdout. The filename defaults to render.rgb, but specifying a file on the command line will override this default.</p>  </dd> 
<dt><b>-tiff filename</b></dt> 
<dd> <p>Only if compiled with -DTIFF_SUPPORT. The -tiff flag will cause render to output a TIFF image to the specified file instead of writing to stdout.</p>  </dd> 
<dt><b>-transparent</b></dt> 
<dd> <p>(same as -alpha). Force output of transparency information (SCHEME 0). This only works if the output image format supports an alpha channel (AVS, TIFF, but not JPEG). Note that this turns off anti-aliasing.</p>  </dd> 
<dt><b>-zoom ZZ[%]</b></dt> 
<dd> <p>Rescale image by factor ZZ (ZZ% if the % sign is present).</p>  </dd>
</dl> <h2>HEADER RECORDS</h2>
<dl> 
<dt><b>TITLE</b></dt> 
<dd>Anything you like, up to 80 characters.</dd> 
<dt><b>NTX,NTY</b></dt> 
<dd>Number of &quot;tiles&quot; in each direction. (The image is rendered piecemeal by dividing it into an array of equal size rectangular tiles.) The width of the output image in pixels is NTX*NPX by NTY*NPY. The speed of the program is sensitive to the number of tiles. However, as a convenience you can set NPX and NPY to zero and use NTX, NTY to provide the net size of the output image in pixels. In this case the program will choose the number of tiles itself so that you don't have to worry about it.</dd> 
<dt><b>NPX,NPY</b></dt> 
<dd>Number of computing pixels per tile in each direction. Maximum = 36 (MAXNPX, MAXNPY in render.f). If you set NPX and NPY to zero, the program will use NTX and NTY as the net size of the image in pixels.</dd> 
<dt><b>SCHEME</b></dt> 
<dd>Pixel averaging (anti-aliasing) scheme. Anti-aliasing reduces the jaggedness of edges at the cost of additional computation. <br/> 0 no anti-aliasing, include alpha blend (matte) channel <br/> 1 no anti-alaising, no matte channel <br/> 2 anti-alias by averaging 2x2 block of computed pixels for <br/> each output pixel. Resulting image dimensions are 1/2 of <br/> the nominal requested size. <br/> 3 anti-alias by averaging 3x3 block of computed pixels for <br/> each 2x2 block of output pixels. Resulting image <br/> dimensions are 2/3 of the nominal requested size. <br/> (obsolete - use scheme 4 instead) <br/> 4 anti-alias as in scheme 3, but output image dimensions <br/> are exactly as requested. <p>I.e. schemes 0, 1, and 4 produce a NTX*NPX by NTY*NPY pixel image; scheme 3 produces a (2/3)NTX*NPX by (2/3)NTY*NPY image. Scheme 3 requires NPX and NPY to be divisible by 3. Schemes 2 and 4 require NPX and NPY to be divisible by 2.</p> </dd> 
<dt><b>BKGND</b></dt> 
<dd>Background colour (red, green, and blue components, each in the range 0 to 1).</dd> 
<dt><b>SHADOW</b></dt> 
<dd>T to calculate shadowing within the scene, F to omit shadows</dd> 
<dt><b>IPHONG</b></dt> 
<dd>Phong power (e.g., 25) for specular reflections. A smaller value results in a larger spot.</dd> 
<dt><b>STRAIT</b></dt> 
<dd>Straight-on (secondary) light source contribution (e.g., 0.15). The primary light source contribution (see also SOURCE below) is given by PRIMAR = 1 - STRAIT.</dd> 
<dt><b>AMBIEN</b></dt> 
<dd>Ambient reflection quantity (e.g., 0.05).</dd> 
<dt><b>SPECLR</b></dt> 
<dd>Specular reflection quantity (e.g., 0.25). The diffuse reflection quantity is given by DIFFUS = 1 - (AMBIEN+SPECLR). Ambient and diffuse reflections are chromatic, taking on the specified colour of each object, whereas specular reflections are white.</dd> 
<dt><b>EYEPOS</b></dt> 
<dd>You can think of the image produced by Raster3D as corresponding to a photograph taken by a camera placed a certain distance away from the objects making up the scene. This distance is controlled by the EYEPOS parameter. EYEPOS = 4 describes a perspective corresponding to a viewing distance 4 times the narrow dimension of the described scene. EYEPOS = 0 disables perspective.</dd> 
<dt><b>SOURCE</b></dt> 
<dd>Primary light source position (e.g., 1 1 1). This is a white light point source at infinite distance in the direction of this vector (see note on co-ordinate convention below). The secondary light source is always haed-on. Only the primary light source casts shadows.</dd> 
<dt><b>TMAT</b></dt> 
<dd>Homogeneous global transformation for input objects, given as a 4x4 matrix on 4 lines just as you would write it if you intended it to be a postfix (suffix) operator. The upper left 3x3 submatrix expresses a pure rotation, the lower left 1x3 submatrix gives a translation, the upper right 3x1 submatrix should be zero (otherwise extra perspective is introduced), and the lower right scalar produces global scaling. Coordinate vectors [x y z] are extended with a 1 to make them homogeneous, and then postmultiplied by the entire matrix; <br/> i.e., if <br/> [x' y' z' h'] = [x y z 1][TMAT], <br/> then the ultimate co-ordinates are <br/> [x&quot; y&quot; z&quot;] = (1/h')[x' y' z'].</dd> 
<dt><b>INMODE</b></dt> 
<dd>Object input mode (1, 2, or 3), where mode 1 means that all objects are triangles, mode 2 means that all objects are spheres, and mode 3 means that each object will be preceded by a record containing a single number indicating its type. The Raster3D programs always use mode INMODE 3. <br/> type 1 = triangle <br/> type 2 = sphere <br/> type 3 = round-ended cylinder <br/> type 4 (not used) <br/> type 5 = flat-ended cylinder <br/> type 6 = plane (triangle with infinite extent) <br/> type 7 = normals at vertices of previous triangle <br/> type 8 = material properties for subsequent objects <br/> type 9 = terminate previous material properties <br/> type 10/11/12 = reserved for label processing <br/> type 13 = glow light source <br/> type 14 = quadric surface <br/> type 15 = do not apply TMAT to subsequent objects <br/> type 16 = global rendering properties <br/> type 17 = colors for vertices of preceding triangle or cylinder <br/> type 0 = end of input file</dd> 
<dt><b>INFMT or INFMTS</b></dt> 
<dd>Object input format specifier(s). Normally * for free-format input.  </dd> 
<dt><b>SAMPLE HEADER</b></dt> 
<dd> <p> <br/> Title (This is a 1280x1024 pixel anti-aliased image) <br/> 80 64 tiles in x,y <br/> 24 24 pixels (x,y) per tile <br/> 3 anti-aliasing level 3; 3x3-&gt;2x2 <br/> 0 0 0 black background <br/> F no shadows cast <br/> 25 Phong power <br/> 0.25 secondary light contribution <br/> 0.05 ambient light contribution <br/> 0.25 specular reflection component <br/> 4.0 eye position <br/> 1 1 1 main light source (from over right shoulder) <br/> 1 0 0 0 TMAT matrix describing <br/> 0 1 0 0 input coordinate transformation <br/> 0 0 1 0 <br/> 0 0 0 0.6 enlarge by 40% (smaller scalar -&gt; bigger objects) <br/> 3 mixed objects <br/> * (free format triangle descriptors) <br/> * (free format sphere descriptors) <br/> * (free format cylinder descriptors)</p>   </dd>
</dl> <h2>FILE INDIRECTION</h2>
<p>At any point in the input stream to render where an object descriptor would be legal, it is also legal to insert a line beginning with `@'. In this case the remainder of the line is interpreted as the name of a file from which further input is taken. This mechanism makes it possible to re-use standard objects in multiple rendered scenes, e.g. a set of bounding planes or standard definitions of material properties. When input from this level of file indirection is terminated by encountering an object descriptor of type 0, control returns to the previous input stream. Multiple levels of file indirection are possible.</p>
<p>Files are first searched for in the current directory. If this search fails, they are sought relative to the library directory specified by the environmental variable R3D_LIB.</p>
 <h2>RASTER3D OBJECT TYPES</h2>
<p>For Raster3D object types and object descriptor formats, see the man page for <b>r3d_objects</b>.</p>
 <h2>ERROR MESSAGES</h2>
<p>Some error messages may be safely ignored.</p>
<p>	Possible shadowing error NSXMAX= xxx</p>
<p>This is most usually caused by an object which projects far out of the field of view, for example a plane surface. In most cases the shadowing &quot;error&quot; refers to a shadow which lies outside of the image entirely. However, if your image does in fact contain missing or truncated shadows you can overcome this problem by re-compiling the render program with larger values of NSX and NSY as indicated by the error message.</p>
 <h2>SOURCE</h2>
<p><b>web URL:</b> <br/> http://www.bmsc.washington.edu/raster3d/raster3d.html</p>
<p><b>contact:		</b> <br/> Ethan A Merritt <br/> University of Washington, Seattle WA 98195 <br/> merritt@u.washington.edu</p>
 <h2>SEE ALSO</h2>
<p>HTML and PostScript documentation <br/> r3d_objects(l), avs2ps(l), rastep(l), rods(l), ribbon(l), balls(l), stereo3d(l)</p> <h2>AUTHORS</h2>
<p>Originally written by David J. Bacon. <br/> Extensions, revisions, and modifications by Ethan A Merritt.</p>
