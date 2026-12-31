---

title: "gm(1)"
name: "gm"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gm/"
description: "gm – command-line utility to create, edit, compare, convert, or display images"
---

<p>gm – command-line utility to create, edit, compare, convert, or display images</p>
 <h2>SYNOPSIS</h2>
<p>gm animate [ options ... ] file [ [ options ... ] file ... ]</p><p>gm batch [ options ... ] [ script ]</p><p>gm benchmark [ options ... ] subcommand</p><p>gm compare [ options ... ] reference-image [ options ... ] compare-image [ options ... ]</p><p>gm composite [ options ... ] change-image base-image [ mask-image ] output-image</p><p>gm conjure [ options ] script.msl [ [ options ] script.msl ]</p><p>gm convert [ [ options ... ] [ input-file ... ] [ options ... ] ] output-file</p><p>gm display [ options ... ] file ... [ [options ... ]file ... ]</p><p>gm identify file [ file ... ]</p><p>gm import [ options ... ] file</p><p>gm mogrify [ options ... ] file ...</p><p>gm montage [ options ... ] file [ [ options ... ] file ... ] output-file</p><p>gm time subcommand</p><p>gm version</p><h2>DESCRIPTION</h2>
<p>GraphicsMagick's <b>gm</b> provides a suite of utilities for creating, comparing, converting, editing, and displaying images. All of the utilities are provided as sub-commands of a single <b>gm</b> executable. The <b>gm</b> executable returns the exit code 0 to indicate success, or 1 to indicate failure:</p>
<p><b>animate</b> displays an animation (e.g. a GIF file) on any workstation display running an <i>X</i> server.</p>
<p><b>batch</b> executes an arbitrary number of the utility commands (e.g. <b>convert</b>) in the form of a simple linear batch script in order to improve execution efficiency, and/or to allow use as a subordinate co-process under the control of an arbitrary script or program.</p>
<p><b>benchmark</b> executes one of the other utility commands (e.g. <b>convert</b>) for a specified number of iterations, or execution time, and reports execution time and other profiling information such as CPU utilization. <b>Benchmark</b> provides various operating modes including executing the command with a varying number of threads, and alternate reporting formats such as comma-separated value (CSV).</p>
<p><b>compare</b> compares two images and reports difference statistics according to specified metrics and/or outputs an image with a visual representation of the differences. It may also be used to test if images are similar within a particular range and specified metric, returning a truth value to the executing environment.</p>
<p><b>composite</b> composites images (blends or merges images together) to create new images.</p>
<p><b>conjure</b> interprets and executes scripts in the Magick Scripting Language (MSL).</p>
<p><b>convert</b> converts an input file using one image format to an output file with the same or differing image format while applying an arbitrary number of image transformations.</p>
<p><b>display</b> is a machine architecture independent image processing and display facility. It can display an image on any workstation display running an <i>X</i> server.</p>
<p><b>identify</b> describes the format and characteristics of one or more image files. It will also report if an image is incomplete or corrupt.</p>
<p><b>import</b> reads an image from any visible window on an <i>X</i> server and outputs it as an image file. You can capture a single window, the entire screen, or any rectangular portion of the screen.</p>
<p><b>mogrify</b> transforms an image or a sequence of images. These transforms include <b>image scaling</b>, <b>image rotation</b>, <b>color reduction</b>, and others. The transmogrified image <b>overwrites</b> the original image.</p>
<p><b>montage</b> creates a composite by combining several separate images. The images are tiled on the composite image with the name of the image optionally appearing just below the individual tile.</p>
<p><b>time</b> executes a subcommand and reports the user, system, and total execution time consumed.</p>
<p><b>version</b> reports the GraphicsMagick release version, maximum sample-depth, copyright notice, supported features, and the options used while building the software.</p>
<p>The <b>GraphicsMagick</b> utilities recognize the following image formats:</p>

<p><b>Name</b> <b>Mode</b> <b>Description</b> <br/> o 3FR r-- Hasselblad Photo RAW <br/> o 8BIM rw- Photoshop resource format <br/> o 8BIMTEXT rw- Photoshop resource text format <br/> o 8BIMWTEXT rw- Photoshop resource wide text format <br/> o APP1 rw- Raw application information <br/> o APP1JPEG rw- Raw JPEG binary data <br/> o ART r-- PF1: 1st Publisher <br/> o ARW r-- Sony Alpha DSLR RAW <br/> o AVS rw+ AVS X image <br/> o BIE rw- Joint Bi-level Image experts Group <br/> interchange format <br/> o BMP rw+ Microsoft Windows bitmap image <br/> o BMP2 -w- Microsoft Windows bitmap image v2 <br/> o BMP3 -w- Microsoft Windows bitmap image v3 <br/> o CACHE --- Magick Persistent Cache image format <br/> o CALS rw- Continuous Acquisition and Life-cycle <br/> Support Type 1 image <br/> o CAPTION r-- Caption (requires separate size info) <br/> o CIN rw- Kodak Cineon Format <br/> o CMYK rw- Raw cyan, magenta, yellow, and black <br/> samples (8 or 16 bits, depending on <br/> the image depth) <br/> o CMYKA rw- Raw cyan, magenta, yellow, black, and <br/> matte samples (8 or 16 bits, depending <br/> on the image depth) <br/> o CR2 r-- Canon Photo RAW <br/> o CRW r-- Canon Photo RAW <br/> o CUR r-- Microsoft Cursor Icon <br/> o CUT r-- DR Halo <br/> o DCM r-- Digital Imaging and Communications in <br/> Medicine image <br/> o DCR r-- Kodak Photo RAW <br/> o DCX rw+ ZSoft IBM PC multi-page Paintbrush <br/> o DNG r-- Adobe Digital Negative <br/> o DPX rw- Digital Moving Picture Exchange <br/> o EPDF rw- Encapsulated Portable Document Format <br/> o EPI rw- Adobe Encapsulated PostScript <br/> Interchange format <br/> o EPS rw- Adobe Encapsulated PostScript <br/> o EPS2 -w- Adobe Level II Encapsulated PostScript <br/> o EPS3 -w- Adobe Level III Encapsulated PostScript <br/> o EPSF rw- Adobe Encapsulated PostScript <br/> o EPSI rw- Adobe Encapsulated PostScript <br/> Interchange format <br/> o EPT rw- Adobe Encapsulated PostScript with MS-DOS <br/> TIFF preview <br/> o EPT2 rw- Adobe Level II Encapsulated PostScript <br/> with MS-DOS TIFF preview <br/> o EPT3 rw- Adobe Level III Encapsulated PostScript <br/> with MS-DOS TIFF preview <br/> o EXIF rw- Exif digital camera binary data <br/> o FAX rw+ Group 3 FAX (Not TIFF Group3 FAX!) <br/> o FITS rw- Flexible Image Transport System <br/> o FRACTAL r-- Plasma fractal image <br/> o FPX rw- FlashPix Format <br/> o GIF rw+ CompuServe graphics interchange format <br/> o GIF87 rw- CompuServe graphics interchange format <br/> (version 87a) <br/> o GRADIENT r-- Gradual passing from one shade to <br/> another <br/> o GRAY rw+ Raw gray samples (8/16/32 bits, <br/> depending on the image depth) <br/> o HISTOGRAM -w- Histogram of the image <br/> o HRZ r-- HRZ: Slow scan TV <br/> o HTML -w- Hypertext Markup Language and a <br/> client-side image map <br/> o ICB rw+ Truevision Targa image <br/> o ICC rw- ICC Color Profile <br/> o ICM rw- ICC Color Profile <br/> o ICO r-- Microsoft icon <br/> o ICON r-- Microsoft icon <br/> o IDENTITY r-- Hald CLUT identity image <br/> o IMAGE r-- GraphicsMagick Embedded Image <br/> o INFO -w+ Image descriptive information and <br/> statistics <br/> o IPTC rw- IPTC Newsphoto <br/> o IPTCTEXT rw- IPTC Newsphoto text format <br/> o IPTCWTEXT rw- IPTC Newsphoto wide text format <br/> o JBG rw+ Joint Bi-level Image experts Group <br/> interchange format <br/> o JBIG rw+ Joint Bi-level Image experts Group <br/> interchange format <br/> o JNG rw- JPEG Network Graphics <br/> o JP2 rw- JPEG-2000 JP2 File Format Syntax <br/> o JPC rw- JPEG-2000 Code Stream Syntax <br/> o JPEG rw- Joint Photographic Experts Group <br/> JFIF format <br/> o JPG rw- Joint Photographic Experts Group <br/> JFIF format <br/> o K25 r-- Kodak Photo RAW <br/> o KDC r-- Kodak Photo RAW <br/> o LABEL r-- Text image format <br/> o M2V rw+ MPEG-2 Video Stream <br/> o MAP rw- Colormap intensities and indices <br/> o MAT r-- MATLAB image format <br/> o MATTE -w+ MATTE format <br/> o MIFF rw+ Magick Image File Format <br/> o MNG rw+ Multiple-image Network Graphics <br/> o MONO rw- Bi-level bitmap in least-significant- <br/> -byte-first order <br/> o MPC rw+ Magick Persistent Cache image format <br/> o MPEG rw+ MPEG-1 Video Stream <br/> o MPG rw+ MPEG-1 Video Stream <br/> o MRW r-- Minolta Photo Raw <br/> o MSL r-- Magick Scripting Language <br/> o MTV rw+ MTV Raytracing image format <br/> o MVG rw- Magick Vector Graphics <br/> o NEF r-- Nikon Electronic Format <br/> o NULL r-- Constant image of uniform color <br/> o OTB rw- On-the-air bitmap <br/> o P7 rw+ Xv thumbnail format <br/> o PAL rw- 16bit/pixel interleaved YUV <br/> o PALM rw- Palm Pixmap <br/> o PBM rw+ Portable bitmap format (black and white) <br/> o PCD rw- Photo CD <br/> o PCDS rw- Photo CD <br/> o PCL -w- Page Control Language <br/> o PCT rw- Apple Macintosh QuickDraw/PICT <br/> o PCX rw- ZSoft IBM PC Paintbrush <br/> o PDB rw+ Palm Database ImageViewer Format <br/> o PDF rw+ Portable Document Format <br/> o PEF r-- Pentax Electronic File <br/> o PFA r-- TrueType font <br/> o PFB r-- TrueType font <br/> o PGM rw+ Portable graymap format (gray scale) <br/> o PGX r-- JPEG-2000 VM Format <br/> o PICON rw- Personal Icon <br/> o PICT rw- Apple Macintosh QuickDraw/PICT <br/> o PIX r-- Alias/Wavefront RLE image format <br/> o PLASMA r-- Plasma fractal image <br/> o PNG rw- Portable Network Graphics <br/> o PNG24 rw- Portable Network Graphics, 24 bit RGB <br/> opaque only <br/> o PNG32 rw- Portable Network Graphics, 32 bit RGBA <br/> semitransparency OK <br/> o PNG8 rw- Portable Network Graphics, 8-bit <br/> indexed, binary transparency only <br/> o PNM rw+ Portable anymap <br/> o PPM rw+ Portable pixmap format (color) <br/> o PREVIEW -w- Show a preview an image enhancement, <br/> effect, or f/x <br/> o PS rw+ Adobe PostScript <br/> o PS2 -w+ Adobe Level II PostScript <br/> o PS3 -w+ Adobe Level III PostScript <br/> o PSD rw- Adobe Photoshop bitmap <br/> o PTIF rw- Pyramid encoded TIFF <br/> o PWP r-- Seattle Film Works <br/> o RAF r-- Fuji Photo RAW <br/> o RAS rw+ SUN Rasterfile <br/> o RGB rw+ Raw red, green, and blue samples <br/> o RGBA rw+ Raw red, green, blue, and matte samples <br/> o RLA r-- Alias/Wavefront image <br/> o RLE r-- Utah Run length encoded image <br/> o SCT r-- Scitex HandShake <br/> o SFW r-- Seattle Film Works <br/> o SGI rw+ Irix RGB image <br/> o SHTML -w- Hypertext Markup Language and a <br/> client-side image map <br/> o STEGANO r-- Steganographic image <br/> o SUN rw+ SUN Rasterfile <br/> o SVG rw+ Scalable Vector Gaphics <br/> o TEXT rw+ Raw text <br/> o TGA rw+ Truevision Targa image <br/> o TIFF rw+ Tagged Image File Format <br/> o TILE r-- Tile image with a texture <br/> o TIM r-- PSX TIM <br/> o TOPOL r-- TOPOL X Image <br/> o TTF r-- TrueType font <br/> o TXT rw+ Raw text <br/> o UIL -w- X-Motif UIL table <br/> o UYVY rw- 16bit/pixel interleaved YUV <br/> o VDA rw+ Truevision Targa image <br/> o VICAR rw- VICAR rasterfile format <br/> o VID rw+ Visual Image Directory <br/> o VIFF rw+ Khoros Visualization image <br/> o VST rw+ Truevision Targa image <br/> o WBMP rw- Wireless Bitmap (level 0) image <br/> o WMF r-- Windows Metafile <br/> o WPG r-- Word Perfect Graphics <br/> o X rw- X Image <br/> o X3F r-- Foveon X3 (Sigma/Polaroid) RAW <br/> o XBM rw- X Windows system bitmap (black <br/> and white) <br/> o XC r-- Constant image uniform color <br/> o XCF r-- GIMP image <br/> o XMP rw- Adobe XML metadata <br/> o XPM rw- X Windows system pixmap (color) <br/> o XV rw+ Khoros Visualization image <br/> o XWD rw- X Windows system window dump (color) <br/> o YUV rw- CCIR 601 4:1:1 or 4:2:2 (8-bit only)</p>
<p> <br/> Modes: <br/> r Read <br/> w Write <br/> + Multi-image</p>

<p><i>Support for some of these formats require additional programs or libraries.</i> <i>See README</i> <i>in the source package for where to find optional additional software</i>.</p>
<p>Note, a format delineated with + means that if more than one image is specified, frames are combined into a single multi-image file. Use <b>+adjoin</b> if you want a single image produced for each frame.</p>
<p>Your installation might not support all of the formats in the list. To get an accurate listing of the formats supported by your particular configuration, run &quot;gm convert -list format&quot;.</p>
<p>Raw images are expected to have one byte per pixel unless <b>gm</b> is compiled in 16-bit quantum mode or in 32-bit quantum mode. Here, the raw data is expected to be stored two or four bytes per pixel, respectively, in most-significant-byte-first order. For example, you can tell if <b>gm</b> was compiled in 16-bit mode by typing &quot;gm version&quot; without any options, and looking for &quot;Q:16&quot; in the first line of output.</p> <h2>FILES AND FORMATS</h2>
<p>By default, the image format is determined by its magic number, i.e., the first few bytes of the file. To specify a particular image format, precede the filename with an image format name and a colon (<i>i.e.</i><b>ps:image</b>) or specify the image type as the filename suffix (<i>i.e.</i><b>image.ps</b>). The magic number takes precedence over the filename suffix and the prefix takes precedence over the magic number and the suffix in input files. When a file is read, its magic number is stored in the &quot;image-&gt;magick&quot; string. In output files, the prefix takes precedence over the filename suffix, and the filename suffix takes precedence over the &quot;image-&gt;magick&quot; string.</p>
<p>To read the &quot;built-in&quot; formats (GRANITE, H, LOGO, NETSCAPE, PLASMA, and ROSE) use a prefix (including the colon) without a filename or suffix. To read the XC format, follow the colon with a color specification. To read the CAPTION format, follow the colon with a text string or with a filename prefixed with the at symbol (<b>@</b>).</p>

<p>When you specify <b>X</b> as your image type, the filename has special meaning. It specifies an X window by <b>id, name</b>, or <b>root</b>. If no filename is specified, the window is selected by clicking the mouse in the desired window.</p>
<p>Specify <i>input_file</i> as <b>-</b> for standard input, <i>output_file</i> as <b>-</b> for standard output. If <i>input_file</i> has the extension <b>.Z</b> or <b>.gz</b>, the file is uncompressed with <b>uncompress</b> or <b>gunzip</b> respectively. If <i>output_file</i> has the extension <b>.Z</b> or <b>.gz</b>, the file is compressed using with <i>compress</i> or <i>gzip</i> respectively.</p>
<p>Use an optional index enclosed in brackets after an input file name to specify a desired subimage of a multi-resolution image format like Photo CD (e.g. &quot;img0001.pcd[4]&quot;) or a range for MPEG images (e.g. &quot;video.mpg[50-75]&quot;). A subimage specification can be disjoint (e.g. &quot;image.tiff[2,7,4]&quot;). For raw images, specify a subimage with a geometry (e.g. -size 640x512 &quot;image.rgb[320x256+50+50]&quot;). Surround the image name with quotation marks to prevent your shell from interpreting the square brackets. Single images are written with the filename you specify. However, multi-part images (e.g., a multi-page PostScript document with <b>+adjoin</b> specified) may be written with the scene number included as part of the filename. In order to include the scene number in the filename, it is necessary to include a printf-style %d format specification in the file name and use the +adjoin option. For example,</p>

<pre>    image%02d.miff</pre>
<p>writes files <i>image00.miff, image01.miff,</i> etc. Only a single specification is allowed within an output filename. If more than one specification is present, it will be ignored. It is best to embed the scene number in the base part of the file name, not in the extension, because the extension will not be a recognizable image type.</p>
<p>When running a commandline utility, you can prepend an at sign @ to a filename to read a list of image filenames from that file. This is convenient in the event you have too many image filenames to fit on the command line.</p> <h2>OPTIONS</h2>
<p>Options are processed in command line order. Any option you specify on the command line remains in effect for the set of images that follows, until the set is terminated by the appearance of any option or <b>-noop</b>. Some options only affect the decoding of images and others only the encoding. The latter can appear after the final group of input images.</p>
<p>This is a combined list of the command-line options used by the GraphicsMagick utilities (<i>animate</i>, <i>compare</i>, <i>composite</i>, <i>convert</i>, <i>display</i>, <i>identify</i>, <i>import</i>, <i>mogrify</i> and <i>montage</i>).</p>

<p>In this document, angle brackets (&quot;&lt;&gt;&quot;) enclose variables and curly brackets (&quot;{}&quot;) enclose optional parameters. For example, &quot;<b>-fuzz &lt;distance&gt;{%}</b>&quot; means you can use the option &quot;-fuzz 10&quot; or &quot;-fuzz 2%&quot;.</p>

<dl> 
<dt><b>-adjoin</b></dt> 
<dd>join images into a single multi-image file <p>By default, all images of an image sequence are stored in the same file. However, some formats (e.g. JPEG) do not support storing more than one image per file and only the first frame in an image sequence will be saved unless the result is saved to separate files. Use <b>+adjoin</b> to force saving multiple frames to multiple numbered files. If <b>+adjoin</b> is used, then the output filename must include a printf style formatting specification for the numeric part of the filename. For example,</p>  <pre>    image%02d.miff</pre> </dd> 
<dt><b>-affine <i>&lt;matrix&gt; </i></b></dt> 
<dd>drawing transform matrix <p>This option provides a transform matrix {sx,rx,ry,sy,tx,ty} for use by subsequent <b>-draw</b> or <b>-transform</b> options.</p> </dd> 
<dt><b>-antialias</b></dt> 
<dd>remove pixel aliasing <p>By default antialiasing algorithms are used when drawing objects (e.g. lines) or rendering vector formats (e.g. WMF and Postscript). Use +antialias to disable use of antialiasing algorithms. Reasons to disable antialiasing include avoiding increasing colors in the image, or improving rendering speed.</p> </dd> 
<dt><b>-append</b></dt> 
<dd>append a set of images <p>This option creates a single image where the images in the original set are stacked top-to-bottom. If they are not of the same width, any narrow images will be expanded to fit using the background color. Use <b>+append</b> to stack images left-to-right. The set of images is terminated by the appearance of any option. If the <b>-append</b> option appears after all of the input images, all images are appended.</p> </dd> 
<dt><b>-asc-cdl <i>&lt;spec&gt; </i></b></dt> 
<dd>apply ASC CDL color transform <p>Applies (&quot;bakes in&quot;) the ASC CDL, which is a format for the exchange of basic primary color grading information between equipment and software from different manufacturers. The format defines the math for three functions: slope, offset and power. Each function uses a number for the red, green, and blue color channels for a total of nine numbers comprising a single color decision. The tenth number (optional) is for chromiance (saturation) as specified by ASC CDL 1.2.</p> <p>The argument string is comma delimited and is in the following form (but without invervening spaces or line breaks)</p>  <pre>    redslope,redoffset,redpower:
    greenslope,greenoffset,greenpower:
    blueslope,blueoffset,bluepower:
    saturation</pre> <p>with the unity (no change) specification being:</p>  <pre>    &quot;1.0,0.0,1.0:1.0,0.0,1.0:1.0,0.0,1.0:1.0&quot;</pre> </dd> 
<dt><b>-authenticate <i>&lt;string&gt; </i></b></dt> 
<dd>decrypt image with this password <p>Use this option to supply a password for decrypting an image or an image sequence, if it is being read from a format such as PDF that supports encryption. Encrypting images being written is not supported.</p> </dd> 
<dt><b>-auto-orient</b></dt> 
<dd>orient (rotate) image so it is upright <p>Adjusts the image orientation so that it is suitable for viewing. Uses the orientation tag obtained from the image file or as supplied by the <b>-orient</b> option.</p> </dd> 
<dt><b>-average</b></dt> 
<dd>average a set of images <p>The set of images is terminated by the appearance of any option. If the <b>-average</b> option appears after all of the input images, all images are averaged.</p> </dd> 
<dt><b>-backdrop</b></dt> 
<dd>display the image centered on a backdrop. <p>This backdrop covers the entire workstation screen and is useful for hiding other X window activity while viewing the image. The color of the backdrop is specified as the foreground color (X11 default is black). Refer to &quot;X Resources&quot;, below, for details.</p> </dd> 
<dt><b>-background <i>&lt;color&gt; </i></b></dt> 
<dd>the background color <p>The color is specified using the format described under the <b>-fill</b> option.</p> </dd> 
<dt><b>-black-threshold <i>red[,green][,blue][,opacity] </i></b></dt> 
<dd>pixels below the threshold become black <p>Use <b>-black-threshold</b> to set pixels with values below the specified threshold to minimum value (black). If only one value is supplied, or the red, green, and blue values are identical, then intensity thresholding is used. If the color threshold values are not identical then channel-based thresholding is used, and color distortion will occur. Specify a negative value (e.g. -1) if you want a channel to be ignored but you do want to threshold a channel later in the list. If a percent (%) symbol is appended, then the values are treated as a percentage of maximum range.</p> </dd> 
<dt><b>-blue-primary <i>&lt;x&gt;,&lt;y&gt; </i></b></dt> 
<dd>blue chromaticity primary point</dd> 
<dt><b>-blur <i>&lt;radius&gt;{x&lt;sigma&gt;} </i></b></dt> 
<dd>blur the image with a Gaussian operator <p>Blur with the given radius and standard deviation (sigma).</p> </dd> 
<dt><b>-border <i>&lt;width&gt;x&lt;height&gt; </i></b></dt> 
<dd>surround the image with a border of color <p>See <b>-geometry</b> for details about the geometry specification.</p> </dd> 
<dt><b>-bordercolor <i>&lt;color&gt; </i></b></dt> 
<dd>the border color <p>The color is specified using the format described under the <b>-fill</b> option.</p> </dd> 
<dt><b>-borderwidth <i>&lt;geometry&gt; </i></b></dt> 
<dd>the border width</dd> 
<dt><b>-box <i>&lt;color&gt; </i></b></dt> 
<dd>set the color of the annotation bounding box <p>The color is specified using the format described under the <b>-fill</b> option.</p> <p>See <b>-draw</b> for further details.</p> </dd> 
<dt><b>-channel <i>&lt;type&gt; </i></b></dt> 
<dd>the type of channel <p>Choose from: <b>Red</b>, <b>Green</b>, <b>Blue</b>, <b>Opacity</b>, <b>Matte</b>, <b>Cyan</b>, <b>Magenta</b>, <b>Yellow</b>, <b>Black</b>, or <b>Gray</b>.</p> <p>Use this option to extract a particular <i>channel</i> from the image. <b>Opacity</b>, for example, is useful for extracting the opacity values from an image.</p> </dd> 
<dt><b>-charcoal <i>&lt;factor&gt; </i></b></dt> 
<dd>simulate a charcoal drawing</dd> 
<dt><b>-chop <i>&lt;width&gt;x&lt;height&gt;{+-}&lt;x&gt;{+-}&lt;y&gt;{%} </i></b></dt> 
<dd>remove pixels from the interior of an image <p><i>Width</i> and <i>height</i> give the number of columns and rows to remove, and <i>x</i> and <i>y</i> are offsets that give the location of the leftmost column and topmost row to remove.</p> <p>The <i>x</i> offset normally specifies the leftmost column to remove. If the <b>-gravity</b> option is present with <i>NorthEast, East,</i> or <i>SouthEast</i> gravity, it gives the distance leftward from the right edge of the image to the rightmost column to remove. Similarly, the <i>y</i> offset normally specifies the topmost row to remove, but if the <b>-gravity</b> option is present with <i>SouthWest, South,</i> or <i>SouthEast</i> gravity, it specifies the distance upward from the bottom edge of the image to the bottom row to remove.</p> <p>The <b>-chop</b> option removes entire rows and columns, and moves the remaining corner blocks leftward and upward to close the gaps.</p> </dd> 
<dt><b>-clip</b></dt> 
<dd>apply the clipping path, if one is present <p>If a clipping path is present, it will be applied to subsequent operations.</p> <p>For example, if you type the following command:</p>  <pre>    gm convert -clip -negate cockatoo.tif negated.tif</pre> <p>only the pixels within the clipping path are negated.</p> <p>The <b>-clip</b> feature requires the XML library. If the XML library is not present, the option is ignored.</p> </dd> 
<dt><b>-coalesce</b></dt> 
<dd>merge a sequence of images <p>Each image N in the sequence after Image 0 is replaced with the image created by flattening images 0 through N.</p> <p>The set of images is terminated by the appearance of any option. If the <b>-coalesce</b> option appears after all of the input images, all images are coalesced.</p> </dd> 
<dt><b>-colorize <i>&lt;value&gt; </i></b></dt> 
<dd>colorize the image with the pen color <p>Specify the amount of colorization as a percentage. You can apply separate colorization values to the red, green, and blue channels of the image with a colorization value list delimited with slashes (e.g. 0/0/50).</p> <p>The <b>-colorize</b> option may be used in conjunction with <b>-modulate</b> to produce a nice sepia toned image like:</p>  <pre>    gm convert input.ppm -modulate 115,0,100 \
              -colorize 7,21,50 output.ppm.</pre> </dd> 
<dt><b>-colormap <i>&lt;type&gt; </i></b></dt> 
<dd>define the colormap type <p>Choose between <b>shared</b> or <b>private</b>.</p> <p>This option only applies when the default X server visual is <i>PseudoColor</i> or <i>GRAYScale</i>. Refer to <b>-visual</b> for more details. By default, a shared colormap is allocated. The image shares colors with other X clients. Some image colors could be approximated, therefore your image may look very different than intended. Choose <b>Private</b> and the image colors appear exactly as they are defined. However, other clients may go <i>technicolor</i> when the image colormap is installed.</p> </dd> 
<dt><b>-colors <i>&lt;value&gt; </i></b></dt> 
<dd>preferred number of colors in the image <p>The actual number of colors in the image may be less than your request, but never more. Note, this is a color reduction option. Images with less unique colors than specified with this option will have any duplicate or unused colors removed. The ordering of an existing color palette may be altered. When converting an image from color to grayscale, convert the image to the gray colorspace before reducing the number of colors since doing so is most efficient. Refer to &lt;a href=&quot;quantize.html&quot;&gt;quantize for more details.</p> <p>Note, options <b>-dither</b>, <b>-colorspace</b>, and <b>-treedepth</b> affect the color reduction algorithm.</p> </dd> 
<dt><b>-colorspace <i>&lt;value&gt; </i></b></dt> 
<dd>the type of colorspace <p>Choices are: <b>CineonLog</b>, <b>CMYK</b>, <b>GRAY</b>, <b>HSL</b>, <b>HWB</b>, <b>OHTA</b>, <b>RGB</b>, <b>Rec601Luma</b>, <b>Rec709Luma</b>, <b>Rec601YCbCr</b>, <b>Rec709YCbCr</b>, <b>Transparent</b>, <b>XYZ</b>, <b>YCbCr</b>, <b>YIQ</b>, <b>YPbPr</b>, or <b>YUV</b>.</p> <p>Color reduction, by default, takes place in the RGB color space. Empirical evidence suggests that distances in color spaces such as YUV or YIQ correspond to perceptual color differences more closely than do distances in RGB space. These color spaces may give better results when color reducing an image. Refer to quantize for more details. Two gray colorspaces are supported. The <b>Rec601Luma</b> space is based on the recommendations for legacy NTSC television (ITU-R BT.601-5). The <b>Rec709Luma</b> space is based on the recommendations for HDTV (Rec. ITU-R BT.709-5) and is suitable for use with computer graphics, and for contemporary CRT displays. The <b>GRAY</b> colorspace currently selects the <b>Rec601Luma</b> colorspace by default for backwards compatibly reasons. This default may be re-considered in the future.</p> <p>Two YCbCr colorspaces are supported. The <b>Rec601YCbCr</b> space is based on the recommendations for legacy NTSC television (ITU-R BT.601-5). The <b>Rec709CbCr</b> space is based on the recommendations for HDTV (Rec. ITU-R BT.709-5) and is suitable for suitable for use with computer graphics, and for contemporary CRT displays. The <b>YCbCr</b> colorspace specification is equivalent to<b>Rec601YCbCr</b>.</p>  <p>The <b>Transparent</b> color space behaves uniquely in that it preserves the matte channel of the image if it exists.</p> <p>The <b>-colors</b> or <b>-monochrome</b> option, or saving to a file format which requires color reduction, is required for this option to take effect.</p> </dd> 
<dt><b>-comment <i>&lt;string&gt; </i></b></dt> 
<dd>annotate an image with a comment <p>Use this option to assign a specific comment to the image, when writing to an image format that supports comments. You can include the image filename, type, width, height, or other image attribute by embedding special format characters listed under the <b>-format</b> option. The comment is not drawn on the image, but is embedded in the image datastream via a &quot;Comment&quot; tag or similar mechanism. If you want the comment to be visible on the image itself, use the <b>-draw</b> option instead.</p> <p>For example,</p>  <pre>     -comment &quot;%m:%f %wx%h&quot;</pre> <p>produces an image comment of <b>MIFF:bird.miff 512x480</b> for an image titled <b>bird.miff</b> and whose width is 512 and height is 480.</p> <p>If the first character of <i>string</i> is <i>@</i>, the image comment is read from a file titled by the remaining characters in the string. Please note that if the string comes from an untrusted source that it should be sanitized before use since otherwise the content of an arbitrary readable file could be incorporated in a comment in the output file (a security risk).</p> <p>If the -comment option appears multiple times, only the last comment is stored.</p> <p>In PNG images, the comment is stored in a <b>tEXt</b> or <b>zTXt</b> chunk with the keyword &quot;comment&quot;.</p> </dd> 
<dt><b>-compose <i>&lt;operator&gt; </i></b></dt> 
<dd>the type of image composition <p>The description of composition uses abstract terminology in order to allow the the description to be more clear, while avoiding constant values which are specific to a particular build configuration. Each image pixel is represented by red, green, and blue levels (which are equal for a gray pixel). MaxRGB is the maximum integral value which may be stored in the red, green, or blue channels of the image. Each image pixel may also optionally (if the image matte channel is enabled) have an associated level of opacity (ranging from opaque to transparent), which may be used to determine the influence of the pixel color when compositing the pixel with another image pixel. If the image matte channel is disabled, then all pixels in the image are treated as opaque. The color of an <i>opaque</i> pixel is fully visible while the color of a <i>transparent</i> pixel color is entirely absent (pixel color is ignored).</p> <p>By definition, raster images have a rectangular shape. All image rows are of equal length, and all image columns have the same number of rows. By treating the opacity channel as a visual &quot;mask&quot; the rectangular image may be given a &quot;shape&quot; by treating the opacity channel as a cookie-cutter for the image. Pixels within the shape are opaque, while pixels outside the shape are transparent. Pixels on the boundary of the shape may be between opaque and transparent in order to provide antialiasing (visually smooth edges). The description of the composition operators use this concept of image &quot;shape&quot; in order to make the description of the operators easier to understand. While it is convenient to describe the operators in terms of &quot;shapes&quot; they are by no means limited to mask-style operations since they are based on continuous floating-point mathematics rather than simple boolean operations.</p> <p>By default, the <i>Over</i> composite operator is used. The following composite operators are available:</p>  <pre>     Over
     In
     Out
     Atop
     Xor
     Plus
     Minus
     Add
     Subtract
     Difference
     Divide
     Multiply
     Bumpmap
     Copy
     CopyRed
     CopyGreen
     CopyBlue
     CopyOpacity
     CopyCyan
     CopyMagenta
     CopyYellow
     CopyBlack</pre> <p>The behavior of each operator is described below.</p>  <p> <br/> <b>Over</b> <br/> <br/> <br/> The result will be the union of the two image shapes, with opaque areas of <i>change-image</i> obscuring <i>base-image</i> in the region of overlap.</p> <p> <br/> <br/> <b>In</b> <br/> <br/> <br/> The result is simply <i>change-image</i> cut by the shape of <i>base-image</i>. None of the image data of <i>base-image</i> will be in the result.</p> <p> <br/> <br/> <b>Out</b> <br/> <br/> <br/> The resulting image is <i>change-image</i> with the shape of <i>base-image</i> cut out.</p> <p> <br/> <br/> <b>Atop</b> <br/> <br/> <br/> The result is the same shape as <i>base-image</i>, with <i>change-image</i> obscuring <i>base-image</i> where the image shapes overlap. Note this differs from <b>over</b> because the portion of <i>change-image</i> outside <i>base-image</i>'s shape does not appear in the result.</p> <p> <br/> <br/> <b>Xor</b> <br/> <br/> <br/> The result is the image data from both <i>change-image</i> and <i>base-image</i> that is outside the overlap region. The overlap region will be blank.</p> <p> <br/> <br/> <b>Plus</b> <br/> <br/> <br/> The result is just the sum of the image data. Output values are cropped to MaxRGB (no overflow). This operation is independent of the matte channels.</p> <p> <br/> <br/> <b>Minus</b> <br/> <br/> <br/> The result of <i>change-image</i> - <i>base-image</i>, with underflow cropped to zero. The matte channel is ignored (set to opaque, full coverage).</p> <p> <br/> <br/> <b>Add</b> <br/> <br/> <br/> The result of <i>change-image</i> + <i>base-image</i>, with overflow wrapping around (<i>mod</i> MaxRGB+1).</p> <p> <br/> <br/> <b>Subtract</b> <br/> <br/> <br/> The result of <i>change-image</i> - <i>base-image</i>, with underflow wrapping around (<i>mod</i> MaxRGB+1). The <b>add</b> and <b>subtract</b> operators can be used to perform reversible transformations.</p> <p> <br/> <br/> <b>Difference</b> <br/> <br/> <br/> The result of abs(<i>change-image</i> - <i>base-image</i>). This is useful for comparing two very similar images.</p> <p> <br/> <br/> <b>Divide</b> <br/> <br/> <br/> The result of <i>change-image</i> / <i>base-image</i>. This is useful for improving the readability of text on unevenly illuminated photos (by using a gaussian blurred copy of change-image as base-image).</p> <p> <br/> <br/> <b>Multiply</b> <br/> <br/> <br/> The result of <i>change-image</i> * <i>base-image</i>. This is useful for the creation of drop-shadows.</p> <p> <br/> <br/> <b>Bumpmap</b> <br/> <br/> <br/> The result <i>base-image</i> shaded by <i>change-image</i>.</p> <p> <br/> <br/> <b>Copy</b> <br/> <br/> <br/> The resulting image is <i>base-image</i> replaced with <i>change-image</i>. Here the matte information is ignored.</p> <p> <br/> <br/> <b>CopyRed</b> <br/> <br/> <br/> The resulting image is the red channel in <i>base-image</i> replaced with the red channel in <i>change-image</i>. The other channels are copied untouched.</p> <p> <br/> <br/> <b>CopyGreen</b> <br/> <br/> <br/> The resulting image is the green channel in <i>base-image</i> replaced with the green channel in <i>change-image</i>. The other channels are copied untouched.</p> <p> <br/> <br/> <b>CopyBlue</b> <br/> <br/> <br/> The resulting image is the blue channel in <i>base-image</i> replaced with the blue channel in <i>change-image</i>. The other channels are copied untouched.</p> <p> <br/> <br/> <b>CopyOpacity</b> <br/> <br/> <br/> The resulting image is the opacity channel in <i>base-image</i> replaced with the opacity channel in <i>change-image</i>. The other channels are copied untouched.</p> <p> <br/> <br/> <b>CopyCyan</b> <br/> <br/> <br/> The resulting image is the cyan channel in <i>base-image</i> replaced with the cyan channel in <i>change-image</i>. The other channels are copied untouched. Use of this operator requires that base-image be in CMYK(A) colorspace.</p> <p> <br/> <br/> <b>CopyMagenta</b> <br/> <br/> <br/> The resulting image is the magenta channel in <i>base-image</i> replaced with the magenta channel in <i>change-image</i>. The other channels are copied untouched. Use of this operator requires that base-image be in CMYK(A) colorspace.</p> <p> <br/> <br/> <b>CopyYellow</b> <br/> <br/> <br/> The resulting image is the yellow channel in <i>base-image</i> replaced with the yellow channel in <i>change-image</i>. The other channels are copied untouched. Use of this operator requires that base-image be in CMYK(A) colorspace.</p> <p> <br/> <br/> <b>CopyBlack</b> <br/> <br/> <br/> The resulting image is the black channel in <i>base-image</i> replaced with the black channel in <i>change-image</i>. The other channels are copied untouched. Use of this operator requires that base-image be in CMYK(A) colorspace. If change-image is not in CMYK space, then the change-image pixel intensities are used.</p>    </dd> 
<dt><b>-compress <i>&lt;type&gt; </i></b></dt> 
<dd>the type of image compression <p>Choices are: <i>None</i>, <i>BZip</i>, <i>Fax</i>, <i>Group3</i>, <i>Group4</i>, <i>JPEG</i>, <i>Lossless</i>, <i>LZW</i>, <i>RLE</i>, <i>Zip</i>, <i>LZMA</i>, <i>JPEG2000</i>, <i>JPEG2000</i>, <i>JBIG</i>, <i>JBIG2</i>, <i>WebP</i>, or <i>ZSTD</i>.</p>  <p>Specify <b>+compress</b> to store the binary image in an uncompressed format. The default is the compression type of the specified image file.</p> <p><i>&quot;Lossless&quot;</i> refers to lossless JPEG, which is only available if the JPEG library has been patched to support it. Use of lossless JPEG is generally not recommended.</p> <p>Use the <b>-quality</b> option to set the compression level to be used by the JPEG, JPEG-2000, PNG, MIFF, MPEG, and TIFF encoders. Use the <b>-sampling-factor</b> option to set the sampling factor to be used by the DPX, JPEG, MPEG, and YUV encoders for downsampling the chroma channels.</p> </dd> 
<dt><b>-contrast</b></dt> 
<dd>enhance or reduce the image contrast <p>This option enhances the intensity differences between the lighter and darker elements of the image. Use <b>-contrast</b> to enhance the image or <b>+contrast</b> to reduce the image contrast.</p>  <p>For a more pronounced effect you can repeat the option:</p>  <pre>    gm convert rose: -contrast -contrast rose_c2.png</pre> </dd> 
<dt><b>-convolve <i>&lt;kernel&gt; </i></b></dt> 
<dd>convolve image with the specified convolution kernel <p>The kernel is specified as a comma-separated list of floating point values, ordered left-to right, starting with the top row. The order of the kernel is determined by the square root of the number of entries. Presently only square kernels are supported.</p> </dd> 
<dt><b>-create-directories</b></dt> 
<dd>create output directory if required <p>Use this option with <b>-output-directory</b> if the input paths contain subdirectories and it is desired to create similar subdirectories in the output directory. Without this option, <b>mogrify</b> will fail if the required output directory does not exist.</p> </dd> 
<dt><b>-crop <i>&lt;width&gt;x&lt;height&gt;{+-}&lt;x&gt;{+-}&lt;y&gt;{%} </i></b></dt> 
<dd>preferred size and location of the cropped image <p>See <b>-geometry</b> for details about the geometry specification.</p> <p>The width and height give the size of the image that remains after cropping, and <i>x</i> and <i>y</i> are offsets that give the location of the top left corner of the cropped image with respect to the original image. To specify the amount to be removed, use <b>-shave</b> instead.</p> <p>If the <i>x</i> and <i>y</i> offsets are present, a single image is generated, consisting of the pixels from the cropping region. The offsets specify the location of the upper left corner of the cropping region measured downward and rightward with respect to the upper left corner of the image. If the <b>-gravity</b> option is present with <i>NorthEast, East,</i> or <i>SouthEast</i> gravity, it gives the distance leftward from the right edge of the image to the right edge of the cropping region. Similarly, if the <b>-gravity</b> option is present with <i>SouthWest, South,</i> or <i>SouthEast</i> gravity, the distance is measured upward between the bottom edges.</p> <p>If the <i>x</i> and <i>y</i> offsets are omitted, a set of tiles of the specified geometry, covering the entire input image, is generated. The rightmost tiles and the bottom tiles are smaller if the specified geometry extends beyond the dimensions of the input image.</p> </dd> 
<dt><b>-cycle <i>&lt;amount&gt; </i></b></dt> 
<dd>displace image colormap by amount <p><i>Amount</i> defines the number of positions each colormap entry isshifted.</p>  </dd> 
<dt><b>-debug <i>&lt;events&gt; </i></b></dt> 
<dd>enable debug printout <p>The events parameter specifies which events are to be logged. It can be either None, All, or a comma-separated list consisting of one or more of the following domains: Annotate, Blob, Cache, Coder, Configure, Deprecate, Error, Exception, FatalError, Information, Locale, Option, Render, Resource, TemporaryFile, Transform, User, Warning, or X11, For example, to log cache and blob events, use</p>  <pre>    gm convert -debug &quot;Cache,Blob&quot; rose: rose.png</pre> <p>The &quot;User&quot; domain is normally empty, but developers can log &quot;User&quot; events in their private copy of GraphicsMagick.</p> <p>Use the <b>-log</b> option to specify the format for debugging output.</p> <p>Use <b>+debug</b> to turn off all logging.</p> <p>An alternative to using <b>-debug</b> is to use the <b>MAGICK_DEBUG</b> environment variable. The allowed values for the <b>MAGICK_DEBUG</b> environment variable are the same as for the <b>-debug</b> option.</p> </dd> 
<dt><b>-deconstruct</b></dt> 
<dd>break down an image sequence into constituent parts <p>This option compares each image with the next in a sequence and returns the maximum bounding region of any pixel differences it discovers. This method can undo a coalesced sequence returned by the <b>-coalesce</b> option, and is useful for removing redundant information from a GIF or MNG animation.</p> <p>The sequence of images is terminated by the appearance of any option. If the <b>-deconstruct</b> option appears after all of the input images, all images are deconstructed.</p> </dd> 
<dt><b>-define <i>&lt;key&gt;{=&lt;value&gt;},... </i></b></dt> 
<dd>add coder/decoder specific options This option creates one or more definitions for coders and decoders to use while reading and writing image data. Definitions may be passed to coders and decoders to control options that are specific to certain image formats. If <i>value</i> is missing for a definition, an empty-valued definition of a flag will be created with that name. This is used to control on/off options. Use +define &lt;key&gt;,... to remove definitions previously created. Use +define &quot;*&quot; to remove all existing definitions. <p>The following definitions may be created:</p>  <p> <br/> <b>bmp:allow-jpeg={true|false}</b> <br/> <br/> <br/> If the bmp:allow-jpeg value is set to true, then enable BMP files using JPEG compression, under control of the compression option (which may be JPEG already if the input file is JPEG). JPEG-compressed BMP files are very rare so this option acts as a safeguard to assure that the current compression setting does not accidentally produce JPEG-compressed BMP files which most other software is unable to read.</p> <p> <br/> <br/> <b>cineon:colorspace={rgb|cineonlog}</b> <br/> <br/> <br/> Use the cineon:colorspace option when reading a Cineon file to specify the colorspace the Cineon file uses. This overrides the colorspace type implied by the DPX header (if any).</p> <p> <br/> <br/> <b>dpx:bits-per-sample=&lt;value&gt;</b> <br/> <br/> <br/> If the dpx:bits-per-sample key is defined, GraphicsMagick will write DPX images with the specified bits per sample, overriding any existing depth value. If this option is not specified, then the value is based on the existing image depth value from the original image file. The DPX standard supports bits per sample values of 1, 8, 10, 12, and 16. Many DPX readers demand a sample size of 10 bits with type A padding (see below).</p> <p> <br/> <br/> <b>dpx:colorspace={rgb|cineonlog}</b> <br/> <br/> <br/> Use the dpx:colorspace option when reading a DPX file to specify the colorspace the DPX file uses. This overrides the colorspace type implied by the DPX header (if any).</p> <p> <br/> <br/> <b>dpx:packing-method={packed|a|b|lsbpad|msbpad}</b> <br/> <br/> <br/> DPX samples are output within 32-bit words. They may be tightly packed end-to-end within the words (&quot;packed&quot;), padded with null bits to the right of the sample (&quot;a&quot; or &quot;lsbpad&quot;), or padded with null bits to the left of the sample (&quot;b&quot; or &quot;msbpad&quot;). This option only has an effect for sample sizes of 10 or 12 bits. If samples are not packed, the DPX standard recommends type A padding. Many DPX readers demand a sample size of 10 bits with type A padding.</p> <p> <br/> <br/> <b>dpx:pixel-endian={lsb|msb}</b> <br/> <br/> <br/> Allows the user to specify the endian order of the pixels when reading or writing the DPX files. Sometimes this is useful if the file is (or must be) written incorrectly so that the file header and the pixels use different endianness.</p> <p> <br/> <br/> <b>dpx:swap-samples={true|false}</b> <br/> <br/> <br/> <b>dpx:swap-samples-read={true|false}</b> <br/> <br/> <br/> <b>dpx:swap-samples-write={true|false}</b> <br/> <br/> <br/> GraphicsMagick strives to adhere to the DPX standard but certain aspects of the standard can be quite confusing. As a result, some 10-bit DPX files have Red and Blue interchanged, or Cb and Cr interchanged due to an different interpretation of the standard, or getting the wires crossed. The swap-samples option may be supplied when reading or writing in order to read or write using the necessary sample order. Use swap-samples-read when swapping should only occur in the reader, or swap-samples-write when swapping should only occur in the writer.</p> <p> <br/> <br/> <b>heif:ignore-transformations={true|false}</b> <br/> <br/></p> <p>Return HEIF (e.g. HEIC/AVIF) image without any transformations (e.g. rotation) applied. In 'ping' mode (the identify default) the default value is true, but is otherwise false. When ignore-transformations is false, identify may be much slower.</p> <p> <br/> <br/> <b>heif:interleaved-rgb-decode={true|false}</b> <br/> <br/></p> <p>Requests that libheif return pixels in interleaved representation rather than in a planar representation. This should have no influence on the decoded result, but the performance may be different.</p> <p> <br/> <br/> <b>heif:preserve-colorspace={true|false}</b> <br/> <br/> <br/> <br/> Return HEIF image in its original colorspace. This allows an image to be returned in the original YCbCr colorspace rather than RGB.</p> <p> <br/> <br/> <b>heif:tile-threads=number</b> <br/> <br/></p> <p>If a HEIF image is comprised of multiple tiles, each tile may be decoded by one thread, and several tiles may be decoded at once by using more threads. The maximum reasonable value is the minimum of the number of CPU cores available, or the number of tiles in the HEIF file, whichever is smaller. If OpenMP is available, the default is the number of OpenMP threads, otherwise the default is 4.</p> <p> <br/> <br/> <b>heif:max-image-size-pixels=number</b> <br/> <br/></p> <p>An image may be comprised of many pixels. If there are a huge number of pixels, it may take a long time to return an image. Please refer to libheif source code (or documentation) for 'max_image_size_pixels'. Please note that GraphicsMagick already computes a value for this parameter based on total pixel limits, or width/height limits so supplying this parameter will override that.</p> <p> <br/> <br/> <b>heif:max-number-of-tiles=number</b> <br/> <br/></p> <p>An image may be comprised of many tiles. If there are a huge number of tiles, it may take a long time to return an image. Please refer to libheif source code (or documentation) for 'max_number_of_tiles'.</p> <p> <br/> <br/> <b>heif:max-bayer-pattern-pixels=number</b> <br/> <br/></p> <p>Please refer to libheif source code (or documentation) for ´max_bayer_pattern_pixels'.</p> <p> <br/> <br/> <b>heif:max-items=number</b> <br/> <br/></p> <p>Please refer to libheif source code (or documentation) for 'max_items'.</p> <p> <br/> <br/> <b>heif:max-color-profile-size=number</b> <br/> <br/></p> <p>Please refer to libheif source code (or documentation) for 'max_color_profile_size'.</p> <p> <br/> <br/> <b>heif:max-memory-block-size=number</b> <br/> <br/></p> <p>Please refer to libheif source code (or documentation) for 'max_memory_block_size'.</p> <p> <br/> <br/> <b>heif:max-components=number</b> <br/> <br/></p> <p>Please refer to libheif source code (or documentation) for 'max_components'.</p> <p> <br/> <br/> <b>heif:max-iloc-extents-per-item=number</b> <br/> <br/></p> <p>Please refer to libheif source code (or documentation) for ´max_iloc_extents_per_item'.</p> <p> <br/> <br/> <b>heif:max-size-entity-group=number</b> <br/> <br/></p> <p>Please refer to libheif source code (or documentation) for ´max_size_entity_group'.</p> <p> <br/> <br/> <b>heif:max-children-per-box=number</b> <br/> <br/></p> <p>Please refer to libheif source code (or documentation) for ´max_children_per_box'.</p> <p> <br/> <br/> <b>heif:max-total-memory=number</b> <br/> <br/></p> <p>Please refer to libheif source code (or documentation) for ´max_total_memory'.</p> <p> <br/> <br/> <b>heif:max-sample-description-box-entries=number</b> <br/> <br/></p> <p>Please refer to libheif source code (or documentation) for ´max_sample_description_box_entries'.</p> <p> <br/> <br/> <b>heif:max-sample-group-description-box-entries=number</b> <br/> <br/></p> <p>Please refer to libheif source code (or documentation) for ´max_sample_group_description_box_entries'.</p> <p> <br/> <br/> <b>gradient:direction={South|North|West|East|NorthWest|NorthEast|SouthWest|SouthEast}</b> <br/> <br/> <br/> By default, the gradient coder produces a gradient from top to bottom (&quot;South&quot;). Since GraphicsMagick 1.3.35, the gradient direction may be specified to produce gradient vectors according to a gravity-like specification. The arguments are <b>South</b> (Top to Bottom), <b>North</b> (Bottom to Top), <b>West</b> (Right to Left), <b>East</b> (Left to Right), <b>NorthWest</b> (Bottom-Right to Top-Left), <b>NorthEast</b> (Bottom-Left to Top-Right), <b>SouthWest</b> (Top-Right Bottom-Left), and <b>SouthEast</b> (Top-Left to Bottom-Right).</p> <p> <br/> <br/> <b>jp2:rate=&lt;value&gt;</b> <br/> <br/> <br/> Specify the compression factor to use while writing JPEG-2000 files. The compression factor is the reciprocal of the compression ratio. The valid range is 0.0 to 1.0, with 1.0 indicating lossless compression. If defined, this value overrides the -quality setting. The default quality setting of 75 results in a rate value of 0.06641.</p> <p> <br/> <br/> <b>jpeg:arithmetic-coding={true|false}</b> <br/> <br/> <br/> Enables or disables arithmetic encoding if the JPEG library supports it (default disabled). When this is enabled, optimize-coding is necessarily disabled.</p> <p> <br/> <br/> <b>jpeg:block-smoothing={true|false}</b> <br/> <br/> <br/> Enables or disables block smoothing when reading a JPEG file (default enabled).</p> <p> <br/> <br/> <b>jpeg:dct-method=&lt;value&gt;</b> <br/> <br/> <br/> Selects the IJG JPEG library DCT implementation to use. The encoding implementations vary in speed and encoding error. The available choices for <b>value</b> are <b>islow</b>, <b>ifast</b>, <b>float</b>, <b>default</b> and <b>fastest</b>. Note that <b>fastest</b> might not necessarily be fastest on your CPU, depending on the choices made when the JPEG library was built and how your CPU behaves.</p> <p> <br/> <br/> <b>jpeg:fancy-upsampling={true|false}</b> <br/> <br/> <br/> Enables or disables fancy upsampling when reading a JPEG file (default enabled).</p> <p> <br/> <br/> <b>jpeg:data-precision=&lt;value&gt;</b> <br/> <br/> <br/> Selects the JPEG sample storage size. Normal JPEG uses 8. Turbo-jpeg and some variants of IJG JPEG also support 12 and 16 bits.</p> <p> <br/> <br/> <b>jpeg:lossless-precision=&lt;value&gt;</b> <br/> <br/> <br/> Selects a degree of precision to use while performing DPCM-based compression. The available range 0 to precision-1. For example, if the output depth is 16, then the available range is 0 to 15. When the precision is non-zero, then the pixels are right-shifted to effectively support fewer bits (fewer colors), but offering an improved compression ratio. Use a value of 0 to achieve lossless compression.</p> <p> <br/> <br/> <b>jpeg:lossless-predictor=&lt;value&gt;</b> <br/> <br/> <br/> Selects the predictor to use for lossless compression. The supported values are in the range of 1 to 7 and select a pre-defined predictor algorithm to use, which considers surrounding pixels. The best predictor for a particular image depends on the image.</p> <p> <br/> <br/> <b>jpeg:max-scan-number=&lt;value&gt;</b> <br/> <br/> <br/> Specifies an integer value for the maximum number of progressive scans allowed in a JPEG file. The default maximum is 100 scans. This limit is imposed due to a weakness in the JPEG standard which allows small JPEG files to take many minutes or hours to be read.</p> <p> <br/> <br/> <b>jpeg:max-warnings=&lt;value&gt;</b> <br/> <br/> <br/> Specifies an integer value for how many warnings are allowed for any given error type before being promoted to a hard error. JPEG files producing excessive warnings indicate a problem with the file.</p> <p> <br/> <br/> <b>jpeg:optimize-coding={true|false}</b> <br/> <br/> <br/> Selects if huffman encoding should be used. Huffman encoding is enabled by default, but may be disabled for very large images since it encoding requires that the entire image be buffered in memory. Huffman encoding produces smaller JPEG files at the expense of added compression time and memory consumption.</p> <p> <br/> <br/> <b>jpeg:preserve-settings</b> <br/> <br/> <br/> If the jpeg:preserve-settings flag is defined, the JPEG encoder will use the same &quot;quality&quot; and &quot;sampling-factor&quot; settings that were found in the input file, if the input was in JPEG format. These settings are also preserved if the input is a JPEG file and the output is a JNG file. If the colorspace of the output file differs from that of the input file, the quality setting is preserved but the sampling-factors are not.</p> <p> <br/> <br/> <b>jxl:effort=&lt;integer&gt;</b> <br/> <br/> <br/> Encoder effort. Higher values allow more computation, generally achieving smaller output at same quality. For lossy encoding, higher effort should achieve more accurate quality. Please refer to libjxl source code (or documentation) for 'JXL_ENC_FRAME_SETTING_EFFORT'.</p> <p> <br/> <br/> <b>jxl:decodingspeed=&lt;integer&gt;</b> <br/> <br/> <br/> Decoding speed. Higher values improve decode speed at the expense of quality or density. Please refer to libjxl source code (or documentation) for 'JXL_ENC_FRAME_SETTING_DECODING_SPEED'.</p> <p> <br/> <br/> <b>pcl:fit-to-page</b> <br/> <br/> <br/> If the pcl:fit-to-page flag is defined, then the printer is requested to scale the image to fit the page size (width and/or height). <br/> <br/> <b>png:chunk-malloc-max=&lt;value&gt;</b> <br/> <br/> <br/> png:chunk-malloc-max specifies the maximum chunk size that libpng will be allowed to read. Libpng's default is normally 8,000,000 bytes. Very rarely, a valid PNG file may be encountered where the error is reported &quot;chunk data is too large&quot;. In this case, the limit may be increased using this option. Take care when increasing this limit since an excessively large limit could allow untrusted files to use excessive memory.</p> <p> <br/> <br/> <b>mng:maximum-loops=&lt;value&gt;</b> <br/> <br/> <br/> mng:maximum-loops specifies the maximum number of loops allowed to be specified by a MNG LOOP chunk. Without an imposed limit, a MNG file could request up to 2147483647 loops, which could run for a very long time. The current default limit is 512 loops.</p> <p> <br/> <br/> <b>pdf:use-cropbox={true|false}</b> <br/> <br/> <br/> If the pdf:use-cropbox flag is set to <b>true</b>, then Ghostscript is requested to apply the PDF crop box.</p> <p> <br/> <br/> <b>pdf:stop-on-error={true|false}</b> <br/> <br/> <br/> If the pdf:stop-on-error flag is set to <b>true</b>, then Ghostscript is requested to stop processing the PDF when the first error is encountered. Otherwise it will attempt to process all requested pages.</p> <p> <br/> <br/> <b>ps:imagemask</b> <br/> <br/> <br/> If the ps:imagemask flag is defined, the PS3 and EPS3 coders will create Postscript files that render bilevel images with the Postscript imagemask operator instead of the image operator.</p> <p> <br/> <br/> <b>ptif:minimum-geometry=&lt;geometry&gt;</b> <br/> <br/> <br/> If the ptif:minimum-geometry key is defined, GraphicsMagick will use it to determine the minimum frame size to output when writing a pyramid TIFF file (a TIFF file containing a succession of reduced versions of the first frame). The default minimum geometry is 32x32.</p> <p> <br/> <br/> <b>tiff:alpha={unspecified|associated|unassociated}</b> <br/> <br/> <br/> Specify the TIFF alpha channel type when reading or writing TIFF files, overriding the normal value. The default alpha channel type for new files is unspecified alpha. Existing alpha settings are preserved when converting from one TIFF file to another. When a TIFF file uses associated alpha, the image pixels are pre-multiplied (i.e. altered) with the alpha channel. Files with &quot;associated&quot; alpha appear as if they were alpha composited on a black background when the matte channel is disabled. If the unassociated alpha type is selected, then the alpha channel is saved without altering the pixels. Photoshop recognizes associated alpha as transparency information, if the file is saved with unassociated alpha, the alpha information is loaded as an independent channel. Note that for many years, ImageMagick and GraphicsMagick marked TIFF files as using associated alpha, without properly pre-multiplying the pixels.</p> <p> <br/> <br/> <b>tiff:fill-order={msb2lsb|lsb2msb}</b> <br/> <br/> <br/> If the tiff:fill-order key is defined, GraphicsMagick will use it to determine the bit fill order used while writing TIFF files. The normal default is &quot;msb2lsb&quot;, which matches the native bit order of all modern CPUs. The only exception to this is when Group3 or Group4 FAX compression is requested since FAX machines send data in bit-reversed order and therefore RFC 2301 recommends using reverse order.</p> <p> <br/> <br/> <b>tiff:group-three-options=&lt;value&gt;</b> <br/> <br/> <br/> If the tiff:group-three-options key is defined, GraphicsMagick will use it to set the group3 options tag when writing group3-compressed TIFF. Please see the TIFF specification for the usage of this tag. The default value is 4.</p> <p> <br/> <br/> <b>tiff:ignore-tags=&lt;tags&gt;</b> <br/> <br/> <br/> If the tiff:ignore-tags key is defined, then it is used as a list of comma-delimited integer TIFF tag values to ignore while reading the TIFF file. This is useful in order to be able to read files which which otherwise fail to read due to problems with TIFF tags. Note that some TIFF tags are required in order to be able to read the image data at all.</p> <p> <br/> <br/> <b>tiff:lerc-maxzerror=&lt;value&gt;</b> <br/> <br/> <br/> When LERC compression is selected (via `-compress lerc`), specifies the maximum allowable floating point error for lossy compression (e.g. 0.5). The default compression value is 0 (lossless).</p> <p> <br/> <br/> <b>tiff:lerc-compression={1|deflate|zip|2|zstd}</b> <br/> <br/> <br/> After LERC compression has taken place, an optional second compression pass using Deflate or Zstd compression may be performed. Specify a value of 1, deflate, or zip, to use Deflate compression, or 2 or zstd, to use Zstd compression. The argument is case-insensitive.</p> <p> <br/> <br/> <b>tiff:lerc-zip-quality=&lt;value&gt;</b> <br/> <br/> <br/> When LERC compression is enabled, and a second-pass compression using Deflate has been selected, provide a value in the range of 1 to 12 to indicate the Deflate compression level (larger is more compression). The default level for Deflate compression is 6.</p> <p> <br/> <br/> <b>tiff:lerc-zstd-level=&lt;value&gt;</b> <br/> <br/> <br/> When LERC compression is enabled, and a second-pass compression using Zstd has been selected, provide a value in the range of 1 and 19 (or 22 using a lot more memory) to indicate the Zstd compression level (larger is more compression). The default level for Zstd compression is 3.</p> <p> <br/> <br/> <b>tiff:photometric={minisblack|miniswhite}</b> <br/> <br/> <br/> For grayscale and bilevel images, GraphicsMagick normally chooses the photometric based on bit depth and compression. If the tiff:photometric key is defined, GraphicsMagick will use it to determine the photometric used while writing grayscale and bilevel images. Normally bilevel images are miniswhite and grayscale images are minisblack.</p> <p> <br/> <br/> <b>tiff:report-warnings={false|true}</b> <br/> <br/> <br/> If the tiff:report-warnings key is defined and set to <b>true</b>, then TIFF warnings are reported as a warning exception rather than as a coder log message. Such warnings are reported after the image has been read or written. Most TIFF warnings are benign but sometimes they may help deduce problems with the TIFF file, or help detect that the TIFF file requires a special application to read successfully due to the use of proprietary or specialized extensions.</p> <p> <br/> <br/> <b>tiff:sample-format={unsigned|ieeefp}</b> <br/> <br/> <br/> If the tiff:sample-format key is defined, GraphicsMagick will use it to determine the sample format used while writing TIFF files. The default is &quot;unsigned&quot;. Specify &quot;ieeefp&quot; in order to write floating-point TIFF files with float (32-bit) or double (64-bit) values. Use the tiff:bits-per-sample define to determine the type of floating-point value to use.</p> <p> <br/> <br/> <b>tiff:max-sample-value=&lt;value&gt;</b> <br/> <br/> <br/> If the tiff:max-sample-value key is defined, GraphicsMagick will use the assigned value as the maximum floating point value while reading or writing IEEE floating point TIFFs. Otherwise the maximum value is 1.0 or the value obtained from the file's SMaxSampleValue tag (if present). The floating point data is currently not scanned in advance to determine a best maximum sample value so if the range is not 1.0, or the SMaxSampleValue tag is not present, it may be necessary to (intelligently) use this parameter to properly read a file.</p> <p> <br/> <br/> <b>tiff:min-sample-value=&lt;value&gt;</b> <br/> <br/> <br/> If the tiff:min-sample-value key is defined, GraphicsMagick will use the assigned value as the minimum floating point value while reading or writing IEEE floating point TIFFs. Otherwise the minimum value is 0.0 or the value obtained from the file's SMinSampleValue tag (if present).</p> <p> <br/> <br/> <b>tiff:bits-per-sample=&lt;value&gt;</b> <br/> <br/> <br/> If the tiff:bits-per-sample key is defined, GraphicsMagick will write images with the specified bits per sample, overriding any existing depth value. Value may be any in the range of 1 to 32, or 64 when the default ´unsigned' format is written, or 16/32/24/64 if IEEEFP format is written. Please note that the baseline TIFF 6.0 specification only requires readers to handle certain powers of two, and the values to be handled depend on the nature of the image (e.g. colormapped, grayscale, RGB, CMYK).</p> <p> <br/> <br/> <b>tiff:samples-per-pixel=&lt;value&gt;</b> <br/> <br/> <br/> If the tiff:samples-per-pixel key is defined to a value, the TIFF coder will write TIFF images with the defined samples per pixel, overriding any value stored in the image. This option should not normally be used.</p> <p> <br/> <br/> <b>tiff:rows-per-strip=&lt;value&gt;</b> <br/> <br/> <br/> Allows the user to specify the number of rows per TIFF strip. Rounded up to a multiple of 16 when using JPEG compression. Ignored when using tiles.</p> <p> <br/> <br/> <b>tiff:strip-per-page=true</b> <br/> <br/> <br/> Requests that the image is written in a single TIFF strip. This is normally the default when group3 or group4 compression is requested within reasonable limits. Requesting a single strip for large images may result in failure due to resource consumption in the writer or reader.</p> <p> <br/> <br/> <b>tiff:tile</b> <br/> <br/> <br/> Enable writing tiled TIFF (rather than stripped) using the default tile size. Tiled TIFF organizes the image as an array of smaller images (tiles) in order to enable random access.</p> <p> <br/> <br/> <b>tiff:tile-geometry=&lt;width&gt;x&lt;height&gt;</b> <br/> <br/> <br/> Specify the tile size to use while writing tiled TIFF. Width and height should be a multiple of 16. If the value is not a multiple of 16, then it will be rounded down. Enables tiled TIFF if it has not already been enabled. GraphicsMagick does not use tiled storage internally so tiles need to be converted back and forth from the internal scanline-oriented storage to tile-oriented storage. Testing with typical RGB images shows that useful square tile size values range from 128x128 to 1024x1024. Large images which require using a disk-based pixel cache benefit from large tile sizes while images which fit in memory work well with smaller tile sizes.</p> <p> <br/> <br/> <b>tiff:tile-width=&lt;width&gt;</b> <br/> <br/> <br/> Specify the tile width to use while writing tiled TIFF. The tile height is then defaulted to an appropriate size. Width should be a multiple of 16. If the value is not a multiple of 16, then it will be rounded down. Enables tiled TIFF if it has not already been enabled.</p> <p> <br/> <br/> <b>tiff:tile-height=&lt;height&gt;</b> <br/> <br/> <br/> Specify the tile height to use while writing tiled TIFF. The tile width is then defaulted to an appropriate size. Height should be a multiple of 16. If the value is not a multiple of 16, then it will be rounded down. Enables tiled TIFF if it has not already been enabled.</p> <p> <br/> <br/> <b>tiff:webp-lossless={TRUE|FALSE}</b> <br/> <br/> <br/> Specify a value of <b>TRUE</b> to enable lossless mode while writing WebP-compressed TIFF files. The WebP <b>webp:lossless</b> option may also be used. The quality factor set by the <b>-quality</b> option may be used to influence the level of effort expended while compressing.</p> <p> <br/> <br/> <b>tiff:zstd-compress-level=&lt;value&gt;</b> <br/> <br/> <br/> Specify the compression level to use while writing Zstd-compressed TIFF files. The valid range is 1 to 22. If this define is not specified, then the 'quality' value is used such that the default quality setting of 75 is translated to a compress level of 9 such that ´quality' has a useful range of 10-184 if used for this purpose.</p> <p> <br/> <br/> <b>webp:exact={true|false}</b> <br/> <br/> <br/> Preserve exact RGB values under transparent areas. Default false.</p> <p> <br/> <br/> <b>webp:lossless={true|false}</b> <br/> <br/> <br/> Enable lossless encoding. Also enables 'exact' mode.</p> <p> <br/> <br/> <b>webp:method={0-6}</b> <br/> <br/> <br/> Quality/speed trade-off.</p> <p> <br/> <br/> <b>webp:image-hint={default,graph,photo,picture}</b> <br/> <br/> <br/> Hint for image type.</p> <p> <br/> <br/> <b>webp:target-size=&lt;integer&gt;</b> <br/> <br/> <br/> Target size in bytes.</p> <p> <br/> <br/> <b>webp:target-psnr=&lt;float&gt;</b> <br/> <br/> <br/> Minimal distortion to try to achieve.</p> <p> <br/> <br/> <b>webp:segments={1-4}</b> <br/> <br/> <br/> Maximum number of segments to use.</p> <p> <br/> <br/> <b>webp:sns-strength={0-100}</b> <br/> <br/> <br/> Spatial Noise Shaping.</p> <p> <br/> <br/> <b>webp:filter-strength={0-100}</b> <br/> <br/> <br/> Filter strength.</p> <p> <br/> <br/> <b>webp:filter-sharpness={0-7}</b> <br/> <br/> <br/> Filter sharpness.</p> <p> <br/> <br/> <b>webp:filter-type={0,1}</b> <br/> <br/> <br/> Filtering type. 0 = simple, 1 = strong (only used if filter-strength &gt; 0 or autofilter is enabled).</p> <p> <br/> <br/> <b>webp:auto-filter={true|false}</b> <br/> <br/> <br/> Auto adjust filter's strength.</p> <p> <br/> <br/> <b>webp:alpha-compression=&lt;integer&gt;</b> <br/> <br/> <br/> Algorithm for encoding the alpha plane (0 = none, 1 = compressed with WebP lossless). Default is 1.</p> <p> <br/> <br/> <b>webp:alpha-filtering=&lt;integer&gt;</b> <br/> <br/> <br/> Predictive filtering method for alpha plane. 0: none, 1: fast, 2: best. Default is 1.</p> <p> <br/> <br/> <b>webp:alpha-quality={0-100}</b> <br/> <br/> <br/> Between 0 (smallest size) and 100 (lossless). Default is 100.</p> <p> <br/> <br/> <b>webp:pass=[1..10]</b> <br/> <br/> <br/> Number of entropy-analysis passes.</p> <p> <br/> <br/> <b>webp:show-compressed={true|false}</b> <br/> <br/> <br/> Export the compressed picture back. In-loop filtering is not applied.</p> <p> <br/> <br/> <b>webp:preprocessing=[0,1,2]</b> <br/> <br/> <br/> 0=none, 1=segment-smooth, 2=pseudo-random dithering</p> <p> <br/> <br/> <b>webp:partitions=[0-3]</b> <br/> <br/> <br/> log2(number of token partitions) in [0..3]. Default is 0 for easier progressive decoding.</p> <p> <br/> <br/> <b>webp:partition-limit={0-100}</b> <br/> <br/> <br/> Quality degradation allowed to fit the 512k limit on prediction modes coding (0: no degradation, 100: maximum possible degradation).</p> <p> <br/> <br/> <b>webp:emulate-jpeg-size={true|false}</b> <br/> <br/> <br/> If true, compression parameters will be remapped to better match the expected output size from JPEG compression. Generally, the output size will be similar but the degradation will be lower.</p> <p> <br/> <br/> <b>webp:thread-level=&lt;integer&gt;</b> <br/> <br/> <br/> If non-zero, try and use multi-threaded encoding.</p> <p> <br/> <br/> <b>webp:low-memory={true|false}</b> <br/> <br/> <br/> If set, reduce memory usage (but increase CPU use)</p> <p> <br/> <br/> <b>webp:use-sharp-yuv={true|false}</b> <br/> <br/> <br/> If set, if needed, use sharp (and slow) RGB-&gt;YUV conversion</p>    <p>For example, to create a postscript file that will render only the black pixels of a bilevel image, use:</p>  <pre>    gm convert bilevel.tif -define ps:imagemask eps3:stencil.ps</pre> </dd> 
<dt><b>-delay <i>&lt;1/100ths of a second&gt; </i></b></dt> 
<dd>display the next image after pausing <p>This option is useful for regulating the animation of image sequences <i>Delay/100</i> seconds must expire before the display of the next image. The default is no delay between each showing of the image sequence. The maximum delay is 65535.</p> <p>You can specify a delay range (e.g. <i>-delay 10-500</i>) which sets the minimum and maximum delay.</p> </dd> 
<dt><b>-density <i>&lt;width&gt;x&lt;height&gt; </i></b></dt> 
<dd>horizontal and vertical resolution in pixels of the image This option specifies the image resolution to store while encoding a raster image or the canvas resolution while rendering (reading) vector formats such as Postscript, PDF, WMF, and SVG into a raster image. Image resolution provides the unit of measure to apply when rendering to an output device or raster image. The default unit of measure is in dots per inch (DPI). The <b>-units</b> option may be used to select dots per centimeter instead. <br/> The default resolution is 72 dots per inch, which is equivalent to one point per pixel (Macintosh and Postscript standard). Computer screens are normally 72 or 96 dots per inch while printers typically support 150, 300, 600, or 1200 dots per inch. To determine the resolution of your display, use a ruler to measure the width of your screen in inches, and divide by the number of horizontal pixels (1024 on a 1024x768 display). If the file format supports it, this option may be used to update the stored image resolution. Note that Photoshop stores and obtains image resolution from a proprietary embedded profile. If this profile is not stripped from the image, then Photoshop will continue to treat the image using its former resolution, ignoring the image resolution specified in the standard file header. The density option is an attribute and does not alter the underlying raster image. It may be used to adjust the rendered size for desktop publishing purposes by adjusting the scale applied to the pixels. To resize the image so that it is the same size at a different resolution, use the <b>-resample</b> option.</dd> 
<dt><b>-depth <i>&lt;value&gt; </i></b></dt> 
<dd>depth of the image <p>This is the number of bits of color to preserve in the image. Any value between 1 and <b>QuantumDepth</b> (build option) may be specified, although 8 or 16 are the most common values. Use this option to specify the depth of raw images whose depth is unknown such as GRAY, RGB, or CMYK, or to change the depth of any image after it has been read.</p> <p>See the -operator option for a way (via '-operator All Depth N') to apply a depth limit to the pixels immediately rather than setting an image attribute.</p> </dd> 
<dt><b>-descend</b></dt> 
<dd>obtain image by descending window hierarchy</dd> 
<dt><b>-despeckle</b></dt> 
<dd>reduce the speckles within an image</dd> 
<dt><b>-displace <i>&lt;horizontal scale&gt;x&lt;vertical scale&gt; </i></b></dt> 
<dd>shift image pixels as defined by a displacement map <p>With this option, <i>composite image</i> is used as a displacement map. Black, within the displacement map, is a maximum positive displacement. White is a maximum negative displacement and middle gray is neutral. The displacement is scaled to determine the pixel shift. By default, the displacement applies in both the horizontal and vertical directions. However, if you specify <i>mask</i>, <i>composite image</i> is the horizontal X displacement and <i>mask</i> the vertical Y displacement.</p> </dd> 
<dt><b>-display <i>&lt;host:display[.screen]&gt; </i></b></dt> 
<dd>specifies the X server to contact <p>This option is used with convert for obtaining image or font from this X server. See <i>X(1)</i>.</p> </dd> 
<dt><b>-dispose <i>&lt;method&gt; </i></b></dt> 
<dd>GIF disposal method <p>The Disposal Method indicates the way in which the graphic is to be treated after being displayed.</p> <p>Here are the valid methods:</p>  <pre>    Undefined       No disposal specified.
    None            Do not dispose between frames.
    Background      Overwrite the image area with
                    the background color.
    Previous        Overwrite the image area with
                    what was there prior to rendering
                    the image.</pre> </dd> 
<dt><b>-dissolve <i>&lt;percent&gt; </i></b></dt> 
<dd>dissolve an image into another by the given percent <p>The opacity of the composite image is multiplied by the given percent, then it is composited over the main image.</p> </dd> 
<dt><b>-dither</b></dt> 
<dd>apply Floyd/Steinberg error diffusion to the image <p>The basic strategy of dithering is to trade intensity resolution for spatial resolution by averaging the intensities of several neighboring pixels. Images which suffer from severe contouring when reducing colors can be improved with this option.</p> <p>The <b>-colors</b> or <b>-monochrome</b> option is required for this option to take effect.</p> <p>Use <b>+dither</b> to turn off dithering and to render PostScript without text or graphic aliasing. Disabling dithering often (but not always) leads to decreased processing time.</p> </dd> 
<dt><b>-draw <i>&lt;string&gt; </i></b></dt> 
<dd>annotate an image with one or more graphic primitives <p>Use this option to annotate an image with one or more graphic primitives. The primitives include shapes, text, transformations, and pixel operations. The shape primitives are</p>  <pre>     point           x,y
     line            x0,y0 x1,y1
     rectangle       x0,y0 x1,y1
     roundRectangle  x0,y0 x1,y1 wc,hc
     arc             x0,y0 x1,y1 a0,a1
     ellipse         x0,y0 rx,ry a0,a1
     circle          x0,y0 x1,y1
     polyline        x0,y0  ...  xn,yn
     polygon         x0,y0  ...  xn,yn
     Bezier          x0,y0  ...  xn,yn
     path            path specification
     image           operator x0,y0 w,h filename</pre> <p>The text primitive is</p>  <pre>     text            x0,y0 string</pre> <p>The text gravity primitive is</p>  <pre>     gravity         NorthWest, North, NorthEast, West, Center,
                     East, SouthWest, South, or SouthEast</pre> <p>The text gravity primitive only affects the placement of text and does not interact with the other primitives. It is equivalent to using the <b>-gravity</b> commandline option, except that it is limited in scope to the <b>-draw</b> option in which it appears.</p> <p>The transformation primitives are</p>  <pre>     rotate          degrees
     translate       dx,dy
     scale           sx,sy
     skewX           degrees
     skewY           degrees</pre> <p>The pixel operation primitives are</p>  <pre>     color           x0,y0 method
     matte           x0,y0 method</pre> <p>The shape primitives are drawn in the color specified in the preceding <b>-stroke</b> option. Except for the <b>line</b> and <b>point</b> primitives, they are filled with the color specified in the preceding <b>-fill</b> option. For unfilled shapes, use -fill none.</p> <p><b>Point</b> requires a single coordinate.</p> <p><b>Line</b> requires a start and end coordinate.</p> <p><b>Rectangle</b> expects an upper left and lower right coordinate.</p> <p><b>RoundRectangle</b> has the upper left and lower right coordinates and the width and height of the corners.</p> <p><b>Circle</b> has a center coordinate and a coordinate for the outer edge.</p> <p>Use <b>Arc</b> to inscribe an elliptical arc within a rectangle. Arcs require a start and end point as well as the degree of rotation (e.g. 130,30 200,100 45,90).</p> <p>Use <b>Ellipse</b> to draw a partial ellipse centered at the given point with the x-axis and y-axis radius and start and end of arc in degrees (e.g. 100,100 100,150 0,360).</p> <p>Finally, <b>polyline</b> and <b>polygon</b> require three or more coordinates to define its boundaries. Coordinates are integers separated by an optional comma. For example, to define a circle centered at 100,100 that extends to 150,150 use:</p>  <pre>     -draw 'circle 100,100 150,150'</pre> <p><b>Paths</b> (See Paths) represent an outline of an object which is defined in terms of moveto (set a new current point), lineto (draw a straight line), curveto (draw a curve using a cubic Bezier), arc (elliptical or circular arc) and closepath (close the current shape by drawing a line to the last moveto) elements. Compound paths (i.e., a path with subpaths, each consisting of a single moveto followed by one or more line or curve operations) are possible to allow effects such as &quot;donut holes&quot; in objects.</p> <p>Use <b>image</b> to composite an image with another image. Follow the image keyword with the composite operator, image location, image size, and filename:</p>  <pre>     -draw 'image Over 100,100 225,225 image.jpg'</pre> <p>You can use 0,0 for the image size, which means to use the actual dimensions found in the image header. Otherwise, it will be scaled to the given dimensions. See <b>-compose</b> for a description of the composite operators.</p> <p>Use <b>text</b> to annotate an image with text. Follow the text coordinates with a string. If the string has embedded spaces, enclose it in single or double quotes. Optionally you can include the image filename, type, width, height, or other image attribute by embedding special format character. See <b>-comment</b> for details.</p> <p>For example,</p>   <pre>     -draw 'text 100,100 &quot;%m:%f %wx%h&quot;'
annotates the image with MIFF:bird.miff 512x480 for an image titled
bird.miff
and whose width is 512 and height is 480.
If the first character of <i>string</i> is <i>@</i>, the text is read
from a file titled by the remaining characters in the string.  Please
note that if the string comes from an untrusted source that it should
be sanitized before use (a security risk).
<b>Rotate</b> rotates subsequent shape primitives and text primitives about
the origin of the main image. If the <b>-region</b> option precedes the
<b>-draw</b> option, the origin for transformations is the upper left
corner of the region.
<b>Translate</b> translates them.
<b>Scale</b> scales them.
<b>SkewX</b> and <b>SkewY</b> skew them with respect to the origin of
the main image or the region.
The transformations modify the current affine matrix, which is initialized
from the initial affine matrix defined by the <b>-affine</b> option.
Transformations are cumulative within the <b>-draw</b> option.
The initial affine matrix is not affected; that matrix is only changed by the
appearance of another <b>-affine</b> option.  If another <b>-draw</b>
option appears, the current affine matrix is reinitialized from
the initial affine matrix.
Use <b>color</b> to change the color of a pixel to the fill color (see
<b>-fill</b>). Follow the pixel coordinate
with a method:

     point
     replace
     floodfill
     filltoborder
     reset</pre> <p>Consider the target pixel as that specified by your coordinate. The <b>point</b> method recolors the target pixel. The <b>replace</b> method recolors any pixel that matches the color of the target pixel. <b>Floodfill</b> recolors any pixel that matches the color of the target pixel and is a neighbor, whereas <b>filltoborder</b> recolors any neighbor pixel that is not the border color. Finally, <b>reset</b> recolors all pixels.</p> <p>Use <b>matte</b> to the change the pixel matte value to transparent. Follow the pixel coordinate with a method (see the <b>color</b> primitive for a description of methods). The <b>point</b> method changes the matte value of the target pixel. The <b>replace</b> method changes the matte value of any pixel that matches the color of the target pixel. <b>Floodfill</b> changes the matte value of any pixel that matches the color of the target pixel and is a neighbor, whereas <b>filltoborder</b> changes the matte value of any neighbor pixel that is not the border color (<b>-bordercolor</b>). Finally <b>reset</b> changes the matte value of all pixels.</p> <p>You can set the primitive color, font, and font bounding box color with <b>-fill</b>, <b>-font</b>, and <b>-box</b> respectively. Options are processed in command line order so be sure to use these options <i>before</i> the <b>-draw</b> option.</p> </dd> 
<dt><b>-edge <i>&lt;radius&gt; </i></b></dt> 
<dd>detect edges within an image</dd> 
<dt><b>-emboss <i>&lt;radius&gt; </i></b></dt> 
<dd>emboss an image</dd> 
<dt><b>-encoding <i>&lt;type&gt; </i></b></dt> 
<dd>specify the text encoding <p>Choose from <i>AdobeCustom, AdobeExpert, AdobeStandard, AppleRoman,</i> <i>BIG5, GB2312, Latin 2, None, SJIScode, Symbol, Unicode, Wansung.</i></p> </dd> 
<dt><b>-endian <i>&lt;type&gt; </i></b></dt> 
<dd>specify endianness (MSB, LSB, or Native) of image <p><i>MSB</i> indicates big-endian (e.g. SPARC, Motorola 68K) while <i>LSB</i> indicates little-endian (e.g. Intel 'x86, VAX) byte ordering. <i>Native</i> indicates to use the normal ordering for the current CPU. This option currently only influences the CMYK, DPX, GRAY, RGB, and TIFF, formats.</p> <p>Use <b>+endian</b> to revert to unspecified endianness.</p> </dd> 
<dt><b>-enhance</b></dt> 
<dd>apply a digital filter to enhance a noisy image</dd> 
<dt><b>-equalize</b></dt> 
<dd>perform histogram equalization to the image</dd> 
<dt><b>-extent <i>&lt;width&gt;x&lt;height&gt;{+-}&lt;x&gt;{+-}&lt;y&gt; </i></b></dt> 
<dd>composite image on background color canvas image <p>This option composites the image on a new background color (<b>-background</b>) canvas image of size &lt;width&gt;x&lt;height&gt;. The existing image content is composited at the position specified by geometry x and y offset and/or desired gravity (<b>-gravity</b>) using the current image compose (<b>-compose</b>) method. Image content which falls outside the bounds of the new image dimensions is discarded.</p> <p>For example, this command creates a thumbnail of an image, and centers it on a red color backdrop image, offsetting the canvas ten pixels to the left and five pixels up, with respect to the thumbnail:</p>  <pre>    gm convert infile.jpg -thumbnail 120x80 -background red -gravity center \
              -extent 140x100-10-5 outfile.jpg</pre> <p>This command reduces or expands a JPEG image to fit on an 800x600 display:</p>  <pre>    gm convert -size 800x600 input.jpg \
              -resize 800x600 -background black \
              -compose Copy -gravity center \
              -extent 800x600 \
              -quality 92 output.jpg</pre> <p>If the aspect ratio of the input image isn't exactly 4:3, then the image is centered on an 800x600 black canvas.</p> </dd> 
<dt><b>-file <i>&lt;filename&gt; </i></b></dt> 
<dd>write annotated difference image to file <p>If <b>-file</b> is specified, then an annotated difference image is generated and written to the specified file. Pixels which differ between the <b>reference</b> and <b>compare</b> images are modified from those in the <b>compare</b> image so that the changed pixels become more obvious. Some images may require use of an alternative highlight style (see <b>-highlight-style</b>) or highlight color (see <b>-highlight-color</b>) before the changes are obvious.</p> </dd> 
<dt><b>-fill <i>&lt;color&gt; </i></b></dt> 
<dd>color to use when filling a graphic primitive <br/> Numeric colors specifications in GraphicsMagick are similar to RGB and RGBA color values as used by SVG and CSS Color Module Level 3 (https://www.w3.org/TR/css-color-3/#numerical). Use &quot;gm convert -list color&quot; to list named colors:  <pre>    name                              (named color)
    #RGB                              (hex numbers, 4 bits each)
    #RRGGBB                           (8 bits each)
    #RRRGGGBBB                        (12 bits each)
    #RRRRGGGGBBBB                     (16 bits each)
    #RRRRRRRRGGGGGGGGBBBBBBBB         (32 bits each)
    #RGBA                             (4 bits each)
    #RRGGBBAA                         (8 bits each)
    #RRRRRRGGGGGGBBBBBB               (12 bits each)
    #RRRRRRRRGGGGGGGGBBBBBBBBAAAAAAAA (32 bits each)
    rgb(r,g,b)                        (r,g,b are decimal numbers, range 0 to QuantumDepth)
    rgb(r%,g%,b%)                     (r,g,b are decimal numbers, range 0 to 100%)
    rgba(r,g,b,a)                     (r,g,b,a are decimal numbers, range 0 to QuantumDepth)
    rgba(r%,g%,b%,a%)                 (r,g,b,a are decimal numbers, range 0 to 100%)</pre> <p>Enclose the color specification in quotation marks to prevent the &quot;#&quot; or the parentheses from being interpreted by your shell.</p> <p>For example,</p>  <pre>    gm convert -fill blue ...
    gm convert -fill &quot;#ddddff&quot; ...
    gm convert -fill &quot;rgb(65000,65000,65535)&quot; ...</pre> <p>The shorter forms are scaled up, if necessary by replication. For example, <br/> #3af, #33aaff, and #3333aaaaffff are all equivalent.</p> <p>See <b>-draw</b> for further details.</p> </dd> 
<dt><b>-filter <i>&lt;type&gt; </i></b></dt> 
<dd>use this type of filter when resizing an image <p>Use this option to affect the resizing operation of an image (see <b>-geometry</b>). Choose from these filters (ordered by approximate increasing CPU time):</p>  <pre>     Point
     Box
     Triangle
     Hermite
     Hanning
     Hamming
     Blackman
     Gaussian
     Quadratic
     Cubic
     Catrom
     Mitchell
     Lanczos
     Bessel
     Sinc</pre> <p>The default filter is automatically selected to provide the best quality while consuming a reasonable amount of time. The <b>Mitchell</b> filter is used if the image supports a palette, supports a matte channel, or is being enlarged, otherwise the <b>Lanczos</b> filter is used.</p> </dd> 
<dt><b>-flatten</b></dt> 
<dd>flatten a sequence of images <p>In some file formats (e.g. Photoshop's PSD) complex images may be represented by &quot;layers&quot; (independent images) which must be composited in order to obtain the final rendition. The <b>-flatten</b> option accomplishes this composition. The sequence of images is replaced by a single image created by compositing each image in turn, while respecting composition operators and page offsets. While <b>-flatten</b> is immediately useful for eliminating layers, it is also useful as a general-purpose composition tool.</p> <p>The sequence of images is terminated by the appearance of any option. If the <b>-flatten</b> option appears after all of the input images, all images are flattened. Also see <b>-mosaic</b> which is similar to <b>-flatten</b> except that it adds a suitably-sized canvas base image.</p> <p>For example, this composites an image on top of a 640x400 transparent black canvas image:</p>  <pre>    gm convert -size 640x300 xc:transparent \
              -compose over -page +0-100 \
              frame.png -flatten output.png</pre> <p>and this flattens a Photoshop PSD file:</p>  <pre>    gm convert input.psd -flatten output.png</pre> </dd> 
<dt><b>-flip</b></dt> 
<dd>create a &quot;mirror image&quot; <p>reflect the scanlines in the vertical direction.</p> </dd> 
<dt><b>-flop</b></dt> 
<dd>create a &quot;mirror image&quot; <p>reflect the scanlines in the horizontal direction.</p> </dd> 
<dt><b>-font <i>&lt;name&gt; </i></b></dt> 
<dd>use this font when annotating the image with text <p>You can tag a font to specify whether it is a PostScript, TrueType, or X11 font. For example, Arial.ttf is a TrueType font, ps:helvetica is PostScript, and x:fixed is X11.</p> </dd> 
<dt><b>-foreground <i>&lt;color&gt; </i></b></dt> 
<dd>define the foreground color <p>The color is specified using the format described under the <b>-fill</b> option.</p> </dd> 
<dt><b>-format <i>&lt;type&gt; </i></b></dt> 
<dd>the image format type <p>When used with the <b>mogrify</b> utility, this option will convert any image to the image format you specify. See <i>GraphicsMagick(1)</i> for a list of image format types supported by <b>GraphicsMagick</b>, or see the output of 'gm -list format'.</p> <p>By default the file is written to its original name. However, if the filename extension matches a supported format, the extension is replaced with the image format type specified with <b>-format</b>. For example, if you specify <i>tiff</i> as the format type and the input image filename is <i>image.gif</i>, the output image filename becomes <i>image.tiff</i>.</p> </dd> 
<dt><b>-format <i>&lt;string&gt; </i></b></dt> 
<dd>output formatted image characteristics <p>When used with the <b>identify</b> utility, or the <b>convert</b> utility with output written to the 'info:-' file specification, use this option to print information about the image in a format of your choosing. You can include the image filename, type, width, height, Exif data, or other image attributes by embedding special format characters:</p>  <pre>     %b   file size
     %c   comment
     %d   directory
     %e   filename extension
     %f   filename
     %g   page dimensions and offsets
     %h   height
     %i   input filename
     %k   number of unique colors
     %l   label
     %m   magick
     %n   number of scenes
     %o   output filename
     %p   page number
     %q   image bit depth
     %r   image type description
     %s   scene number
     %t   top of filename
     %u   unique temporary filename
     %w   width
     %x   horizontal resolution
     %y   vertical resolution
     %A   transparency supported
     %C   compression type
     %D   GIF disposal method
     %G   Original width and height
     %H   page height
     %M   original filename specification
     %O   page offset (x,y)
     %P   page dimensions (width,height)
     %Q   compression quality
     %T   time delay (in centi-seconds)
     %U   resolution units
     %W   page width
     %X   page horizontal offset (x)
     %Y   page vertical offset (y)
     %@   trim bounding box
     %#   signature
     \n   newline
     \r   carriage return
     %%   %</pre> <p>For example,</p>  <pre>     -format &quot;%m:%f %wx%h&quot;</pre> <p>displays <b>MIFF:bird.miff 512x480</b> for an image titled <b>bird.miff</b> and whose width is 512 and height is 480.</p> <p>If the first character of <i>string</i> is <b>@</b>, the format is read from a file titled by the remaining characters in the string. Please note that if the string comes from an untrusted source that it should be sanitized before use since this may be used to incorporate any readable file on the system (a security risk).</p> <p>The values of image type (<b>%r</b>) which may be returned include:</p>  <pre>     Bilevel
     Grayscale
     GrayscaleMatte
     Palette
     PaletteMatte
     TrueColor
     TrueColorMatte
     ColorSeparation
     ColorSeparationMatte
     Optimize</pre> <p>You can also use the following special formatting syntax to print Exif information contained in the file:</p>  <pre>     %[EXIF:&lt;tag&gt;]</pre> <p>Where &quot;&lt;tag&gt;&quot; may be one of the following:</p>  <pre>     *  (print all Exif tags, in keyword=data format)
     !  (print all Exif tags, in tag_number format)
     #hhhh (print data for Exif tag #hhhh)
     ImageWidth
     ImageLength
     BitsPerSample
     Compression
     PhotometricInterpretation
     FillOrder
     DocumentName
     ImageDescription
     Make
     Model
     StripOffsets
     Orientation
     SamplesPerPixel
     RowsPerStrip
     StripByteCounts
     XResolution
     YResolution
     PlanarConfiguration
     ResolutionUnit
     TransferFunction
     Software
     DateTime
     Artist
     WhitePoint
     PrimaryChromaticities
     TransferRange
     JPEGProc
     JPEGInterchangeFormat
     JPEGInterchangeFormatLength
     YCbCrCoefficients
     YCbCrSubSampling
     YCbCrPositioning
     ReferenceBlackWhite
     CFARepeatPatternDim
     CFAPattern
     BatteryLevel
     Copyright
     ExposureTime
     FNumber
     IPTC/NAA
     ExifOffset
     InterColorProfile
     ExposureProgram
     SpectralSensitivity
     GPSInfo
     ISOSpeedRatings
     OECF
     ExifVersion
     DateTimeOriginal
     DateTimeDigitized
     ComponentsConfiguration
     CompressedBitsPerPixel
     ShutterSpeedValue
     ApertureValue
     BrightnessValue
     ExposureBiasValue
     MaxApertureValue
     SubjectDistance
     MeteringMode
     LightSource
     Flash
     FocalLength
     MakerNote
     UserComment
     SubSecTime
     SubSecTimeOriginal
     SubSecTimeDigitized
     FlashPixVersion
     ColorSpace
     ExifImageWidth
     ExifImageLength
     InteroperabilityOffset
     FlashEnergy
     SpatialFrequencyResponse
     FocalPlaneXResolution
     FocalPlaneYResolution
     FocalPlaneResolutionUnit
     SubjectLocation
     ExposureIndex
     SensingMethod
     FileSource
     SceneType</pre> <p>JPEG specific information (from reading a JPEG file) may be obtained like this:</p>  <pre>     %[JPEG-&lt;tag&gt;]</pre> <p>Where &quot;&lt;tag&gt;&quot; may be one of the following:</p>  <pre>     *                 (all JPEG-related tags, in
                        keyword=data format)
     Quality           IJG JPEG &quot;quality&quot; estimate
     Colorspace        JPEG colorspace numeric ID
     Colorspace-Name   JPEG colorspace name
     Sampling-factors  JPEG sampling factors</pre> <p>Please note that JPEG has no notion of &quot;quality&quot; and that the quality metric used by, and estimated by the software is based on the quality metric established by IJG JPEG 6b. Other encoders (e.g. that used by Adobe Photoshop) use different encoding metrics.</p> <p>Surround the format specification with quotation marks to prevent your shell from misinterpreting any spaces and square brackets.</p> </dd> 
<dt><b>-frame <i>&lt;width&gt;x&lt;height&gt;+&lt;outer bevel width&gt;+&lt;inner bevel width&gt; </i></b></dt> 
<dd>surround the image with an ornamental border <p>See <b>-geometry</b> for details about the geometry specification. The <b>-frame</b> option is not affected by the <b>-gravity</b> option.</p> <p>The color of the border is specified with the <b>-mattecolor</b> command line option.</p> </dd> 
<dt><b>-frame</b></dt> 
<dd>include the X window frame in the imported image</dd> 
<dt><b>-fuzz <i>&lt;distance&gt;{%} </i></b></dt> 
<dd>colors within this Euclidean distance are considered equal <p>A number of algorithms search for a target color. By default the color must be exact. Use this option to match colors that are close (in Euclidean distance) to the target color in RGB 3D space. For example, if you want to automatically trim the edges of an image with <b>-trim</b> but the image was scanned and the target background color may differ by a small amount. This option can account for these differences.</p> <p>The <i>distance</i> can be in absolute intensity units or, by appending <i>&quot;%&quot;</i>, as a percentage of the maximum possible intensity (255, 65535, or 4294967295).</p> </dd> 
<dt><b>-gamma <i>&lt;value&gt; </i></b></dt> 
<dd>level of gamma correction <p>The same color image displayed on two different workstations may look different due to differences in the display monitor. Use gamma correction to adjust for this color difference. Reasonable values extend from <b>0.8</b> to <b>2.3</b>. Gamma less than 1.0 darkens the image and gamma greater than 1.0 lightens it. Large adjustments to image gamma may result in the loss of some image information if the pixel quantum size is only eight bits (quantum range 0 to 255).</p> <p>You can apply separate gamma values to the red, green, and blue channels of the image with a gamma value list delimited with slashes (e.g., <b>1.7</b>/<b>2.3</b>/<b>1.2</b>).</p> <p>Use <b>+gamma</b> <i>value</i> to set the image gamma level without actually adjusting the image pixels. This option is useful if the image is of a known gamma but not set as an image attribute (e.g. PNG images).</p> </dd> 
<dt><b>-gaussian <i>&lt;radius&gt;{x&lt;sigma&gt;} </i></b></dt> 
<dd>blur the image with a Gaussian operator <p>Use the given radius and standard deviation (sigma).</p> </dd> 
<dt><b>-geometry <i>&lt;width&gt;x&lt;height&gt;{+-}&lt;x&gt;{+-}&lt;y&gt;{%}{@}{!}{^}{&lt;}{&gt;} </i></b></dt> 
<dd>Specify dimension, offset, and resize options. <p>The <b>-geometry</b> option is used for a number of different purposes, depending on the utility it is used with.</p> <p>For the X11 commands ('animate', 'display', and 'import'), it specifies the preferred size and location of the Image window. By default, the window size is the image size and the location is chosen by you (or your window manager) when it is mapped. <br/> For the 'import', 'convert', 'mogrify' utility commands it may be used to specify the desired size when resizing an image. In this case, symbols representing resize options may be appended to the geometry string to influence how the resize request is treated.</p> <p>See later notes corresponding to usage by particular commands. The following notes apply to when <b>-geometry</b> is used to express a resize request, taking into account the current properties of the image.</p> <p>By default, the width and height are maximum values. That is, the image is expanded or contracted to fit the width and height value while maintaining the aspect ratio of the image.</p> <p>Append a ^ to the geometry so that the image aspect ratio is maintained when the image is resized, but the resulting width or height are treated as minimum values rather than maximum values.</p> <p>Append a ! (exclamation point) to the geometry to force the image size to exactly the size you specify. For example, if you specify 640x480! the image width is set to 640 pixels and height to 480, changing the image aspect ratio if necessary.</p> <p>If only the width is specified, without the trailing 'x', then height is set to width (e.g., -geometry 100 is the same as -geometry 100x100). If only the width is specified but with the trailing 'x', then width assumes the value and the height is chosen to maintain the aspect ratio of the image. Similarly, if only the height is specified prefixed by 'x' (e.g., -geometry x256), the width is chosen to maintain the aspect ratio.</p> <p>To specify a percentage width or height instead, append %. The image size is multiplied by the width and height percentages to obtain the final image dimensions. To increase the size of an image, use a value greater than 100 (e.g. 125%). To decrease an image's size, use a percentage less than 100.</p> <p>Use @ to specify the maximum area in pixels of an image.</p> <p>Use &gt; to change the dimensions of the image <i>only</i> if its width or height exceeds the geometry specification. &lt; resizes the image <i>only</i> if both of its dimensions are less than the geometry specification. For example, if you specify '640x480&gt;' and the image size is 256x256, the image size does not change. However, if the image is 512x512 or 1024x1024, it is resized to 480x480. Enclose the geometry specification in quotation marks to prevent the &lt; or &gt; from being interpreted by your shell as a file redirection.</p> <p>When used with <i>animate</i> and <i>display</i>, offsets are handled in the same manner as in <i>X(1)</i> and the <b>-gravity</b> option is not used. If the <i>x</i> is negative, the offset is measured leftward from the right edge of the screen to the right edge of the image being displayed. Similarly, negative <i>y</i> is measured between the bottom edges. The offsets are not affected by &quot;%&quot;; they are always measured in pixels.</p> <p>When used as a <i>composite</i> option, <b>-geometry</b> gives the dimensions of the image and its location with respect to the composite image. If the <b>-gravity</b> option is present with <i>NorthEast, East,</i> or <i>SouthEast</i> gravity, the <i>x</i> represents the distance from the right edge of the image to the right edge of the composite image. Similarly, if the <b>-gravity</b> option is present with <i>SouthWest, South,</i> or <i>SouthEast</i> gravity, <i>y</i> is measured between the bottom edges. Accordingly, a positive offset will never point in the direction outside of the image. The offsets are not affected by &quot;%&quot;; they are always measured in pixels. To specify the dimensions of the composite image, use the <b>-resize</b> option.</p> <p>When used as a <i>convert</i>, <i>import</i> or <i>mogrify</i> option, <b>-geometry</b> is synonymous with <b>-resize</b> and specifies the size of the output image. The offsets, if present, are ignored.</p> <p>When used as a <i>montage</i> option, <b>-geometry</b> specifies the image size and border size for each tile; default is 256x256+0+0. Negative offsets (border dimensions) are meaningless. The <b>-gravity</b> option affects the placement of the image within the tile; the default gravity for this purpose is <i>Center</i>. If the &quot;%&quot; sign appears in the geometry specification, the tile size is the specified percentage of the original dimensions of the first tile. To specify the dimensions of the montage, use the <b>-resize</b> option.</p> </dd> 
<dt><b>-gravity <i>&lt;type&gt; </i></b></dt> 
<dd>direction primitive gravitates to when annotating the image. <p>Choices are: NorthWest, North, NorthEast, West, Center, East, SouthWest, South, SouthEast.</p> <p>The direction you choose specifies where to position the text when annotating the image. For example <i>Center</i> gravity forces the text to be centered within the image. By default, the image gravity is <i>NorthWest</i>. See <b>-draw</b> for more details about graphic primitives. Only the text primitive is affected by the <b>-gravity</b> option.</p> <p>The <b>-gravity</b> option is also used in concert with the <b>-geometry</b> option and other options that take <b>&lt;geometry&gt;</b> as a parameter, such as the <b>-crop</b> option. See <b>-geometry</b> for details of how the <b>-gravity</b> option interacts with the <b>&lt;x&gt;</b> and <b>&lt;y&gt;</b> parameters of a geometry specification.</p> <p>When used as an option to <i>composite</i>, <b>-gravity</b> gives the direction that the image gravitates within the composite.</p> <p>When used as an option to <i>montage</i>, <b>-gravity</b> gives the direction that an image gravitates within a tile. The default gravity is <i>Center</i> for this purpose.</p> </dd> 
<dt><b>-green-primary <i>&lt;x&gt;,&lt;y&gt; </i></b></dt> 
<dd>green chromaticity primary point</dd> 
<dt><b>-hald-clut <i>&lt;clut&gt; </i></b></dt> 
<dd>apply a Hald CLUT to the image <p>A Hald CLUT (&quot;Color Look-Up Table&quot;) is a special square color image which contains a look-up table for red, green, and blue. The size of the Hald CLUT image is determined by its order. The width (and height) of a Hald CLUT is the cube of the order. For example, a Hald CLUT of order 8 is 512x512 pixels (262,144 colors) and of order 16 is 4096x4096 (16,777,216 colors). A special CLUT is the identity CLUT which which causes no change to the input image. In order to use the Hald CLUT, one takes an identity CLUT and adjusts its colors in some way. The modified CLUT can then be used to transform any number of images in an identical way.</p> <p>GraphicsMagick contains a built-in identity CLUT generator via the <b>IDENTITY</b> coder. For example reading from the file name <b>IDENTITY:8</b> returns an identity CLUT of order 8. Typical Hald CLUT identity images have an order of between 8 and 16. The default order for the <b>IDENTITY</b> CLUT generator is 8. Interpolation is used so it is not usually necessary for CLUT images to be very large. The PNG file format is ideal for storing Hald CLUT images because it compresses them very well.</p> </dd> 
<dt><b>-help</b></dt> 
<dd>print usage instructions</dd> 
<dt><b>-highlight-color <i>&lt;color&gt; </i></b></dt> 
<dd>pixel annotation color <p>Specifies the color to use when annotating difference pixels.</p> </dd> 
<dt><b>-highlight-style <i>&lt;style&gt; </i></b></dt> 
<dd>pixel annotation style <p>Specifies the pixel difference annotation style used to draw attention to changed pixels. May be one of <b>Assign</b>, <b>Threshold</b>, <b>Tint</b>, or <b>XOR</b>; where <b>Assign</b> replaces the pixel with the highlight color (see <b>-highlight-color</b>), <b>Threshold</b> replaces the pixel with black or white based on the difference in intensity, <b>Tint</b> alpha tints the pixel with the highlight color, and <b>XOR</b> does an XOR between the pixel and the highlight color.</p> </dd> 
<dt><b>-iconGeometry <i>&lt;geometry&gt; </i></b></dt> 
<dd>specify the icon geometry <p>Offsets, if present in the geometry specification, are handled in the same manner as the <b>-geometry</b> option, using X11 style to handle negative offsets.</p> </dd> 
<dt><b>-iconic</b></dt> 
<dd>iconic animation</dd> 
<dt><b>-immutable</b></dt> 
<dd>make image immutable</dd> 
<dt><b>-implode <i>&lt;factor&gt; </i></b></dt> 
<dd>implode image pixels about the center</dd> 
<dt><b>-intent <i>&lt;type&gt; </i></b></dt> 
<dd>use this type of rendering intent when managing the image color <p>Use this option to affect the the color management operation of an image (see <b>-profile</b>). Choose from these intents: <b>Absolute, Perceptual, Relative, Saturation</b>.</p> <p>The default intent is undefined.</p> </dd> 
<dt><b>-interlace <i>&lt;type&gt; </i></b></dt> 
<dd>the type of interlacing scheme <p>Choices are: <b>None, Line, Plane,</b> or <b>Partition</b>. The default is <b>None</b>.</p> <p>This option is used to specify the type of interlacing scheme for raw image formats such as <b>RGB</b> or <b>YUV</b>. <b>None</b> means do not interlace (RGBRGBRGBRGBRGBRGB...),</p> <p><b>Line</b> uses scanline interlacing (RRR...GGG...BBB...RRR...GGG...BBB...), and <b>Plane</b> uses plane interlacing (RRRRRR...GGGGGG...BBBBBB...).</p> <p><b>Partition</b> is like plane except the different planes are saved to individual files (e.g. image.R, image.G, and image.B).</p> <p>Use <b>Line</b> to create an <b>interlaced PNG</b> or <b> GIF</b> or <b>progressive JPEG</b> image.</p> </dd> 
<dt><b>-label <i>&lt;name&gt; </i></b></dt> 
<dd>assign a label to an image <p>Use this option to assign a specific label to the image, when writing to an image format that supports labels, such as TIFF, PNG, MIFF, or PostScript. You can include the the image filename, type, width, height, or other image attribute by embedding special format character. A label is not drawn on the image, but is embedded in the image datastream via a &quot;Label&quot; tag or similar mechanism. If you want the label to be visible on the image itself, use the <b>-draw</b> option. See <b>-comment</b> for details.</p> <p>For example,</p>  <pre>     -label &quot;%m:%f %wx%h&quot;</pre> <p>produces an image label of <b>MIFF:bird.miff 512x480</b> for an image titled <b>bird.miff</b> and whose width is 512 and height is 480.</p> <p>If the first character of <i>string</i> is <i>@</i>, the image label is read from a file titled by the remaining characters in the string. Please note that if the string comes from an untrusted source that it should be sanitized before use since otherwise the content of an arbitrary readable file might be incorporated into the image label (a security risk).</p> <p>If the -label option appears multiple times, only the last label is stored.</p> <p>In PNG images, the label is stored in a <b>tEXt</b> or <b>zTXt</b> chunk with the keyword &quot;label&quot;.</p> <p>When converting to <i>PostScript</i>, use this option to specify a header string to print above the image. Specify the label font with <b>-font</b>.</p> <p>When creating a montage, by default the label associated with an image is displayed with the corresponding tile in the montage. Use the <b>+label</b> option to suppress this behavior.</p>   </dd> 
<dt><b>-lat <i>&lt;width&gt;x&lt;height&gt;{+-}&lt;offset&gt;{%} </i></b></dt> 
<dd>perform local adaptive thresholding <p>Perform local adaptive thresholding using the specified width, height, and offset. The offset is a distance in sample space from the mean, as an absolute integer ranging from 0 to the maximum sample value or as a percentage. If the percent option is supplied, then the offset is computed as a percentage of the quantum range. It is strongly recommended to use the percent option so that results are not sensitive to pixel quantum depth.</p> <p>For example,</p>  <pre>     -colorspace gray -lat &quot;10x10-5%&quot;</pre> <p>will help clarify a scanned grayscale or color document, producing a bi-level equivalent.</p> </dd> 
<dt><b>-level <i>&lt;black_point&gt;{,&lt;gamma&gt;}{,&lt;white_point&gt;}{%} </i></b></dt> 
<dd>adjust the level of image contrast <p>Give one, two or three values delimited with commas: black-point, gamma, white-point (e.g. 10,1.0,250 or 2%,0.5,98%). The black and white points range from 0 to MaxRGB or from 0 to 100%; if the white point is omitted it is set to MaxRGB-black_point. If a &quot;%&quot; sign is present anywhere in the string, the black and white points are percentages of MaxRGB. Gamma is an exponent that ranges from 0.1 to 10.; if it is omitted, the default of 1.0 (no gamma correction) is assumed. This interface works similar to Photoshop's &quot;Image-&gt;Adjustments-&gt;Levels...&quot; &quot;Input Levels&quot; interface.</p> </dd> 
<dt><b>-limit <i>&lt;type&gt; &lt;value&gt; </i></b></dt> 
<dd>Disk, File, Images, Map, Memory, Pixels, Width, Height, Read, Threads, or Write resource limit <p>By default, resource limits are estimated based on the available resources and capabilities of the system. The resource limits are <b>Disk</b>, maximum total disk space consumed; <b>File</b>, maximum number of file descriptors allowed to be open at once; <b>Images</b>, maximum images allowed to be handled by the whole program at one time; <b>Map</b>, maximum total number of file bytes which may be memory mapped; <b>Memory</b>, maximum total number of bytes of heap memory used for image storage; <b>Pixels</b>, maximum absolute image size (per image); <b>Width</b>, maximum image pixels width; <b>Height</b>, maximum image pixels height; <b>Read</b>, maximum number of uncompressed bytes to read; <b>Write</b> maximum number of uncompressed bytes to write; and <b>Threads</b>, the maximum number of worker threads to use per OpenMP thread team.</p> <p>The <b>Disk</b> and <b>Map</b> resource limits are used to decide if (for a given image) the decoded image (&quot;pixel cache&quot;) should be stored in heap memory (RAM), in a memory-mapped disk file, or in a disk file accessed via read/write I/O.</p> <p>The number of total pixels in one image (<b>Pixels</b>), and/or the width/height (<b>Width</b>/<b>Height</b>), may be limited in order to force the reading, or creation of images larger than the limit (in pixels) to intentionally fail. The disk limit (<b>Disk</b>) establishes an overall limit since using the disk is the means of last resort. When the disk limit has been reached, no more images may be read.</p> <p>The amount of uncompressed data read when reading one image file may be limited by the <b>Read</b> limit. Reading the image fails when the limit is hit. This option is useful if the data is read from a stream (pipe) or from a compressed file such as a gzipped file. Some files are very compressible and so a small compressed file can decompress to a huge amount of data. This option also defends against files which produce seemingly endless loops while decoding by seeking backwards in the file.</p> <p>The amount of uncompressed data written when writing one image file may be limited by the <b>Write</b> limit. Writing the image fails (similar to disk full) when the limit is hit. If the output is to an ordinary file (rather than pipe) then any truncated output file is removed. This option may be used to assure that unexpectedly large files are not written. This option may also be used to simulate what will happen if the disk is full.</p> <p>The value argument is an absolute value, but may have standard binary suffix characters applied ('K', 'M', 'G', 'T', 'P', 'E') to apply a scaling to the value (based on a multiplier of 1024). Any additional characters are ignored. For example, '-limit Pixels 10MP' limits the maximum image size to 10 megapixels and '-limit memory 32MB -limit map 64MB' limits memory and memory mapped files to 32 megabytes and 64 megabytes respectively.</p> <p>Resource limits may also be set using environment variables. The environment variables <b>MAGICK_LIMIT_DISK</b>, <b>MAGICK_LIMIT_FILES</b>, <b>MAGICK_LIMIT_MAP</b>, <b>MAGICK_LIMIT_MEMORY</b>, <b>MAGICK_LIMIT_PIXELS</b>, <b>MAGICK_LIMIT_WIDTH</b>, <b>MAGICK_LIMIT_HEIGHT</b>. <b>MAGICK_LIMIT_READ</b>, <b>MAGICK_LIMIT_WRITE</b>, and <b>OMP_NUM_THREADS</b> may be used to set the limits for disk space, open files, memory mapped size, heap memory, per-image pixels, image width, image height, bytes read from a file, bytes written to a file, and OpenMP threads respectively.</p> <p>Use the option -list resource list the current limits.</p> </dd> 
<dt><b>-linewidth</b></dt> 
<dd>the line width for subsequent draw operations</dd> 
<dt><b>-list <i>&lt;type&gt; </i></b></dt> 
<dd>the type of list <p>Choices are: <b>Color</b>, <b>Delegate</b>, <b>Format</b>, <b>Magic</b>, <b>Module</b>, <b>Resource</b>, or <b>Type</b>. The <b>Module</b> option is only available if GraphicsMagick was built to support loadable modules.</p> <p>This option lists information about the GraphicsMagick configuration.</p> </dd> 
<dt><b>-log <i>&lt;string&gt; </i></b></dt> 
<dd>Specify format for debug log <p>This option specifies the format for the log printed when the <b>-debug</b> option is active.</p> <p>You can display the following components by embedding special format characters:</p>  <pre>     %d   domain
     %e   event
     %f   function
     %l   line
     %m   module
     %p   process ID
     %r   real CPU time
     %t   wall clock time
     %u   user CPU time
     %%   percent sign
     \n   newline
     \r   carriage return</pre> <p>For example:</p>  <pre>    gm convert -debug coders -log &quot;%u %m:%l %e&quot; in.gif out.png</pre> <p>The default behavior is to print all of the components.</p> </dd> 
<dt><b>-loop <i>&lt;iterations&gt; </i></b></dt> 
<dd>add Netscape loop extension to your GIF animation <p>A value other than zero forces the animation to repeat itself up to <i>iterations</i> times.</p> </dd> 
<dt><b>-magnify</b></dt> 
<dd>magnify the image <p>The image size is doubled using linear interpolation.</p> </dd> 
<dt><b>-magnify <i>&lt;factor&gt; </i></b></dt> 
<dd>magnify the image <p>The displayed image is magnified by <b>factor</b>.</p> </dd> 
<dt><b>-map <i>&lt;filename&gt; </i></b></dt> 
<dd>choose a particular set of colors from this image <p>[<i>convert</i> or <i>mogrify</i>]</p> <p>By default, color reduction chooses an optimal set of colors that best represent the original image. Alternatively, you can choose a particular set of colors from an image file with this option.</p> <p>Use <b>+map</b> to reduce all images in the image sequence that follows to a single optimal set of colors that best represent all the images. The sequence of images is terminated by the appearance of any option. If the <b>+map</b> option appears after all of the input images, all images are mapped.</p> </dd> 
<dt><b>-map <i>&lt;type&gt; </i></b></dt> 
<dd>display image using this type. <p>[<i>animate</i> or <i>display</i>]</p> <p>Choose from these <i>Standard Colormap</i> types:</p>  <pre>     best
     default
     gray
     red
     green
     blue</pre> <p>The <i>X server</i> must support the <i>Standard Colormap</i> you choose, otherwise an error occurs. Use <b>list</b> as the type and <b>display</b> searches the list of colormap types in <b>top-to-bottom</b> order until one is located. See <i><a href="/docs/linux/man/1-xstdcmap/">xstdcmap</a>(1)</i> for one way of creating Standard Colormaps.</p> </dd> 
<dt><b>-mask <i>&lt;filename&gt; </i></b></dt> 
<dd>Specify a clipping mask <p>The image read from the file is used as a clipping mask. It must have the same dimensions as the image being masked.</p> <p>If the mask image contains an opacity channel, the opacity of each pixel is used to define the mask. Otherwise, the intensity (gray level) of each pixel is used. Unmasked (black) pixels are modified while masked pixels (not black) are protected from alteration.</p> <p>Use <b>+mask</b> to remove the clipping mask.</p> <p>It is not necessary to use <b>-clip</b> to activate the mask; <b>-clip</b> is implied by <b>-mask</b>.</p> </dd> 
<dt><b>-matte</b></dt> 
<dd>store matte channel if the image has one <p>If the image does not have a matte channel, create an opaque one.</p> <p>Use <b>+matte</b> to ignore the matte channel (treats it as opaque) and to avoid writing a matte channel in the output file.</p> <p>For the compare command, <b>-matte</b> will add an opaque matte channel to images if they do not already have a matte channel, and matte will be enabled for both images. Likewise, if <b>+matte</b> is used, the matte channel is disabled for both images. This makes it easier to compare images regardless of if they already have a matte channel.</p> </dd> 
<dt><b>-mattecolor <i>&lt;color&gt; </i></b></dt> 
<dd>specify the color to be used with the <b>-frame</b> option <p>The color is specified using the format described under the <b>-fill</b> option.</p> </dd> 
<dt><b>-maximum-error <i>&lt;limit&gt; </i></b></dt> 
<dd>specifies the maximum amount of total image error <p>Specifies the maximum amount of total image error (based on comparison using a specified metric) before an error (&quot;image difference exceeds limit&quot;) is reported. The error is reported via a non-zero command execution return status.</p> </dd> 
<dt><b>-median <i>&lt;radius&gt; </i></b></dt> 
<dd>apply a median filter to the image</dd> 
<dt><b>-metric <i>&lt;metric&gt; </i></b></dt> 
<dd>comparison metric (MAE, MSE, PAE, PSNR, RMSE)</dd> 
<dt><b>-minify <i>&lt;factor&gt; </i></b></dt> 
<dd>minify the image <p>The image size is halved using linear interpolation.</p> </dd> 
<dt><b>-mode <i>&lt;value&gt; </i></b></dt> 
<dd>mode of operation <p>The available montage modes are <b>frame</b> to place the images in a rectangular grid while adding a decorative frame with dropshadow, <b>unframe</b> to place undecorated images in a rectangular grid, and <b>concatenate</b> to pack the images closely together without any well-defined grid or decoration.</p> </dd> 
<dt><b>-modulate <i>brightness[,saturation[,hue]] </i></b></dt> 
<dd>vary the brightness, saturation, and hue of an image <p>Specify the percent change in brightness, color saturation, and hue separated by commas. Default argument values are 100 percent, resulting in no change. For example, to increase the color brightness by 20% and decrease the color saturation by 10% and leave the hue unchanged, use: <b>-modulate 120,90</b>.</p> <p>Hue is the percentage of absolute rotation from the current position. For example 50 results in a counter-clockwise rotation of 90 degrees, 150 results in a clockwise rotation of 90 degrees, with 0 and 200 both resulting in a rotation of 180 degrees.</p> </dd> 
<dt><b>-monitor</b></dt> 
<dd>show progress indication <p>A simple command-line progress indication is shown while the command is running. The process indication shows the operation currently being performed and the percent completed. Commands using X11 may replace the command line progress indication with a graphical one once an image has been displayed.</p> </dd> 
<dt><b>-monochrome</b></dt> 
<dd>transform the image to black and white</dd> 
<dt><b>-morph <i>&lt;frames&gt; </i></b></dt> 
<dd>morphs an image sequence <p>Both the image pixels and size are linearly interpolated to give the appearance of a meta-morphosis from one image to the next.</p> <p>The sequence of images is terminated by the appearance of any option. If the <b>-morph</b> option appears after all of the input images, all images are morphed.</p> </dd> 
<dt><b>-mosaic</b></dt> 
<dd>create a mosaic from an image or an image sequence <p>The <b>-mosaic</b> option provides a flexible way to composite one or more images onto a solid-color canvas image. It works similar to <b>-flatten</b> except that a base canvas image is automatically created with a suitable size given the image size, page dimensions, and page offsets of images to be composited. The color of the base canvas image may be set via the <b>-background</b> option. The default canvas color is 'white', but 'black' or 'transparent' may be more suitable depending on the composition algorithm requested.</p> <p>The <b>-compose</b> option may be used to specify the composition algorithm to use when compositing the subsequent image on the base canvas.</p> <p>The <b>-page</b> option can be used to establish the dimensions of the mosaic and to position the subsequent image within the mosaic. If the <b>-page</b> argument does not specify width and height, then the canvas dimensions are evaluated based on the image sizes and offsets.</p> <p>The sequence of images is terminated by the appearance of any option. If the <b>-mosaic</b> option appears after all of the input images, all images are included in the mosaic.</p> <p>The following is an example of composing an image based on red, green, and blue layers extracted from a sequence of images and pasted on the canvas image at specified offsets:</p>  <pre>    gm convert -background black \
              -compose CopyRed   -page +0-100 red.png \
              -compose CopyGreen -page +0+40  green.png \
              -compose CopyBlue  -page +0+180 blue.png \
              -mosaic output.png</pre> </dd> 
<dt><b>-motion-blur <i>&lt;radius&gt;{x&lt;sigma&gt;}{+angle} </i></b></dt> 
<dd>Simulate motion blur <p>Simulate motion blur by convolving the image with a Gaussian operator of the given radius and standard deviation (sigma). For reasonable results, radius should be larger than sigma. If radius is zero, then a suitable radius is automatically selected based on sigma. The angle specifies the angle that the object is coming from (side which is blurred).</p> </dd> 
<dt><b>-name</b></dt> 
<dd>name an image</dd> 
<dt><b>-negate</b></dt> 
<dd>replace every pixel with its complementary color <p>The red, green, and blue intensities of an image are negated. White becomes black, yellow becomes blue, etc. Use <b>+negate</b> to only negate the grayscale pixels of the image.</p> </dd> 
<dt><b>-noise <i>&lt;radius|type&gt; </i></b></dt> 
<dd>add or reduce noise in an image <p>The principal function of noise peak elimination filter is to smooth the objects within an image without losing edge information and without creating undesired structures. The central idea of the algorithm is to replace a pixel with its next neighbor in value within a pixel window, if this pixel has been found to be noise. A pixel is defined as noise if and only if this pixel is a maximum or minimum within the pixel window.</p> <p>Use <b>radius</b> to specify the width of the neighborhood.</p> <p>Use <b>+noise</b> followed by a noise type to add noise to an image. The noise added modulates the existing image pixels. Choose from these noise types:</p>  <pre>     Uniform
     Gaussian
     Multiplicative
     Impulse
     Laplacian
     Poisson
     Random (uniform distribution)</pre> </dd> 
<dt><b>-noop</b></dt> 
<dd>NOOP (no option) <p>The <b>-noop</b> option can be used to terminate a group of images and reset all options to their default values, when no other option is desired.</p> </dd> 
<dt><b>-normalize</b></dt> 
<dd>transform image to span the full range of color values <p>This is a contrast enhancement technique based on the image histogram.</p> <p>When computing the contrast enhancement values, the histogram edges are truncated so that the majority of the image pixels are considered in the contrast enhancement, and outliers (e.g. random noise or minute details) are ignored. The default is that 0.1 percent of the histogram entries are ignored. The percentage of the histogram to ignore may be specified by using the <b>-set</b> option with the <b>histogram-threshold</b> parameter similar to <b>-set</b> <b>histogram-threshold 0.01</b> to specify 0.01 percent. Use 0 percent to use the entire histogram, with possibly diminished contrast enhancement.</p> </dd> 
<dt><b>-opaque <i>&lt;color&gt; </i></b></dt> 
<dd>change this color to the pen color within the image <p>The color is specified using the format described under the <b>-fill</b> option. The color is replaced if it is identical to the target color, or close enough to the target color in a 3D space as defined by the Euclidean distance specified by <b>-fuzz</b>.</p> <p>See <b>-fill</b> and <b>-fuzz</b> for more details.</p> </dd> 
<dt><b>-operator <i>channel operator rvalue[%] </i></b></dt> 
<dd>apply a mathematical, bitwise, or value operator to an image channel <p>Apply a low-level mathematical, bitwise, or value operator to a selected image channel or all image channels. Operations which result in negative results are reset to zero, and operations which overflow the available range are reset to the maximum possible value.</p> <p>Select a channel from: <b>Red</b>, <b>Green</b>, <b>Blue</b>, <b>Opacity</b>, <b>Matte</b>, <b>Cyan</b>, <b>Magenta</b>, <b>Yellow</b>, <b>Black</b>, <b>All</b>, or <b>Gray</b>. <b>All</b> only modifies the color channels and does not modify the <b>Opacity</b> channel. Except for the threshold operators, <b>All</b> operates on each channel independently so that operations are on a per-channel basis.</p> <p><b>Gray</b> treats the color channels as a grayscale intensity and performs the requested operation on the equivalent pixel intensity so the result is a gray image. Select an operator from <b>Add</b>, <b>And</b>, <b>Assign</b>, <b>Depth</b>, <b>Divide</b>, <b>Gamma</b>, <b>Negate</b>, <b>LShift</b>, <b>Log</b>, <b>Max</b>, <b>Min</b>, <b>Multiply</b>, <b>Or</b>, <b>Pow</b>, <b>RShift</b>, <b>Subtract</b>, <b>Threshold</b>, <b>Threshold-White</b>, <b>Threshold-White-Negate</b>, <b>Threshold-Black</b>, <b>Threshold-Black-Negate</b>, <b>Xor</b>, <b>Noise-Gaussian</b>, <b>Noise-Impulse</b>, <b>Noise-Laplacian</b>, <b>Noise-Multiplicative</b>, <b>Noise-Poisson</b>, <b>Noise-Random</b>, and <b>Noise-Uniform</b>.</p> <p>Rvalue may be any floating point or integer value. Normally rvalue will be in the range of 0 to MaxRGB, where MaxRGB is the largest quantum value supported by the GraphicsMagick build (255, 65535, or 4294967295) but values outside this range are useful for some arithmetic operations. Arguments to logical or bit-wise operations are rounded to a positive integral value prior to use. If a percent (<b>%</b>) symbol is appended to the argument, then the argument has a range of 0 to 100 percent.</p> <p>The following is a description of the operators:</p>  <p> <br/> <b>Add</b> <br/> <br/> <br/> Result is rvalue added to channel value.</p> <p> <br/> <br/> <b>And</b> <br/> <br/> <br/> Result is the logical AND of rvalue with channel value.</p> <p> <br/> <br/> <b>Assign</b> <br/> <br/> <br/> Result is rvalue.</p> <p> <br/> <br/> <b>Depth</b> <br/> <br/> <br/> Result is channel value adjusted so that it may be (approximately) stored in the specified number of bits without additional loss.</p> <p> <br/> <br/> <b>Divide</b> <br/> <br/> <br/> Result is channel value divided by rvalue.</p> <p> <br/> <br/> <b>Gamma</b> <br/> <br/> <br/> Result is channel value gamma adjusted by rvalue.</p> <p> <br/> <br/> <b>LShift</b> <br/> <br/> <br/> Result is channel value bitwise left shifted by rvalue bits.</p> <p> <br/> <br/> <b>Log</b> <br/> <br/> <br/> Result is computed as log(value*rvalue+1)/log(rvalue+1).</p> <p> <br/> <br/> <b>Max</b> <br/> <br/> <br/> Result is assigned to rvalue if rvalue is greater than value.</p> <p> <br/> <br/> <b>Min</b> <br/> <br/> <br/> Result is assigned to rvalue if rvalue is less than value.</p> <p> <br/> <br/> <b>Multiply</b> <br/> <br/> <br/> Result is channel value multiplied by rvalue.</p> <p> <br/> <br/> <b>Negate</b> <br/> <br/> <br/> Result is inverse of channel value (like a film negative). An rvalue must be supplied but is currently not used. Inverting the image twice results in the original image.</p> <p> <br/> <br/> <b>Or</b> <br/> <br/> <br/> Result is the logical OR of rvalue with channel value.</p> <p> <br/> <br/> <b>Pow</b> <br/> <br/> <br/> Result is computed as pow(value,rvalue). Similar to Gamma except that rvalue is not inverted.</p> <p> <br/> <br/> <b>RShift</b> <br/> <br/> <br/> Result is channel value bitwise right shifted by rvalue bits.</p> <p> <br/> <br/> <b>Subtract</b> <br/> <br/> <br/> Result is channel value minus rvalue.</p> <p> <br/> <br/> <b>Threshold</b> <br/> <br/> <br/> Result is maximum (white) if channel value is greater than rvalue, or minimum (black) if it is less than or equal to rvalue. If <b>all</b> channels are specified, then thresholding is done based on computed pixel intensity.</p> <p> <br/> <br/> <b>Threshold-white</b> <br/> <br/> <br/> Result is maximum (white) if channel value is greater than rvalue and is unchanged if it is less than or equal to rvalue. This can be used to remove apparent noise from the bright parts of an image. If <b>all</b> channels are specified, then thresholding is done based on computed pixel intensity.</p> <p> <br/> <br/> <b>Threshold-White-Negate</b> <br/> <br/> <br/> Result is set to black if channel value is greater than rvalue and is unchanged if it is less than or equal to rvalue. If <b>all</b> channels are specified, then thresholding is done based on computed pixel intensity.</p> <p> <br/> <br/> <b>Threshold-black</b> <br/> <br/> <br/> Result is minimum (black) if channel value is less than than rvalue and is unchanged if it is greater than or equal to rvalue. This can be used to remove apparent noise from the dark parts of an image. If <b>all</b> channels are specified, then thresholding is done based on computed pixel intensity.</p> <p> <br/> <br/> <b>Threshold-Black-Negate</b> <br/> <br/> <br/> Result is set to white if channel value is less than than rvalue and is unchanged if it is greater than or equal to rvalue. If <b>all</b> channels are specified, then thresholding is done based on computed pixel intensity.</p> <p> <br/> <br/> <b>Xor</b> <br/> <br/> <br/> Result is the logical XOR of rvalue with channel value. An interesting property of XOR is that performing the same operation twice results in the original value.</p> <p> <br/> <br/> <b>Noise-Gaussian</b> <br/> <br/> <br/> Result is the current channel value modulated with gaussian noise according to the intensity specified by rvalue.</p> <p> <br/> <br/> <b>Noise-Impulse</b> <br/> <br/> <br/> Result is the current channel value modulated with impulse noise according to the intensity specified by rvalue.</p> <p> <br/> <br/> <b>Noise-Laplacian</b> <br/> <br/> <br/> Result is the current channel value modulated with laplacian noise according to the intensity specified by rvalue.</p> <p> <br/> <br/> <b>Noise-Multiplicative</b> <br/> <br/> <br/> Result is the current channel value modulated with multiplicative gaussian noise according to the intensity specified by rvalue.</p> <p> <br/> <br/> <b>Noise-Poisson</b> <br/> <br/> <br/> Result is the current channel value modulated with poisson noise according to the intensity specified by rvalue.</p> <p> <br/> <br/> <b>Noise-Random</b> <br/> <br/> <br/> Result is the current channel value modulated with random (uniform distribution) noise according to the intensity specified by rvalue. The initial noise intensity (rvalue=1.0) is the range of one pixel quantum span.</p> <p> <br/> <br/> <b>Noise-Uniform</b> <br/> <br/> <br/> Result is the channel value with uniform noise applied according to the intensity specified by rvalue.</p>    <p>As an example, the <b>Assign</b> operator assigns a fixed value to a channel. For example, this command sets the red channel to the mid-range value:</p>  <pre>    gm convert in.bmp -operator red assign &quot;50%&quot; out.bmp</pre> <p>The following applies 50% thresholding to the image and returns a gray image:</p>  <pre>    gm convert in.bmp -operator gray threshold &quot;50%&quot; out.bmp</pre> </dd> 
<dt><b>-ordered-dither <i>&lt;channeltype&gt; &lt;NxN&gt; </i></b></dt> 
<dd>ordered dither the image <p>The channel or channels specified in the <b>channeltype</b> argument are reduced to binary, using an ordered dither method. The choices for <b>channeltype</b> are <b>All</b>, <b>Intensity</b>, <b>Red</b>, <b>Green</b>, <b>Blue</b>, <b>Cyan</b>, <b>Magenta</b>, <b>Yellow</b>, <b>Black</b>, and <b>Opacity</b></p> <p>When <b>channeltype</b> is &quot;All&quot;, the color samples are dithered into a gray level and then that gray level is stored in the three color channels. Separately, the opacity channel is dithered into a bilevel opacity value which is stored in the opacity channel.</p> <p>When <b>channeltype</b> is &quot;Intensity&quot;, only the color samples are dithered. When <b>channeltype</b> is &quot;opacity&quot; or &quot;matte&quot;, only the opacity channel is dithered. When a color channel is specified, only that channel is dithered.</p> <p>The choices for N are 2 through 7. The image is divided into NxN pixel tiles. In each tile, some or all pixels are turned to white depending on their intensity. For each N, (N**2)+1 levels of gray can be represented. For N == 2, 3, or 4, the pixels are turned to white in an order that maximizes dispersion (i.e., reduces granularity), while for N == 5, 6, and 7, they are turned to white in an order that creates a roughly circular black blob in the middle of each tile. An attractive &quot;half-tone&quot; looking image can be obtained by first rotating the image 45 degrees, performing a 5x5 ordered-dither operation, then rotating it back to the original orientation and cropping to the original image dimensions. If the original image is gamma-encoded, it is advisable to convert it to linear intensity first, e.g., with the &quot;-gamma 0.45455&quot; option.</p> </dd> 
<dt><b>-output-directory <i>&lt;directory&gt; </i></b></dt> 
<dd>output files to directory <p>Use -output-directory to specify a directory under which to write the output files. Normally mogrify overwrites the input files, but with this option the output files may be written to a different directory tree so that the input files are preserved. The algorithm used preserves all of the input path specification in the output path so that the user-specified input path (including any sub-directory part) is appended to the output path. If the input file lacks an extension, then a suitable extension is automatically added to the output file. The user is responsible for creating the output directory specified as an argument, but subdirectories will be created as needed if the <b>-create-directories</b> option is supplied. This option may be used to apply transformations on files from one directory and write the transformed files to a different directory. In conjunction with <b>-create-directories</b>, this option is designed to support transforming whole directory trees of files provided that the relative path of the input file is included as part the list of filenames.</p> </dd> 
<dt><b>-orient <i>&lt;orientation&gt; </i></b></dt> 
<dd>Set the image orientation attribute <p>Sets the image orientation attribute. The image orientation attribute is compatible with the TIFF orientation tag (and the EXIF orientation tag). Accepted values are <b>undefined</b>, <b>TopLeft</b>, <b>TopRight</b>, <b>BottomRight</b>, <b>BottomLeft</b>, <b>LeftTop</b>, <b>RightTop</b>, <b>RightBottom</b>, <b>LeftBottom</b>, and hyphenated versions thereof (e.g. <b>left-bottom</b>). Please note that GraphicsMagick does not include an EXIF editor so if an EXIF profile is written to the output image, the value in the EXIF profile might not match the image. It is possible for an image file to indicate its orientation in several different ways simultaneously.</p> </dd> 
<dt><b>-page <i>&lt;width&gt;x&lt;height&gt;{+-}&lt;x&gt;{+-}&lt;y&gt;{%}{!}{&lt;}{&gt;} </i></b></dt> 
<dd>size and location of an image canvas <p>Use this option to specify the dimensions of the <i>PostScript</i> page in dots per inch or a TEXT page in pixels. The choices for a PostScript page are:</p>  <pre>     11x17         792  1224
     Ledger       1224   792
     Legal         612  1008
     Letter        612   792
     LetterSmall   612   792
     ArchE        2592  3456
     ArchD        1728  2592
     ArchC        1296  1728
     ArchB         864  1296
     ArchA         648   864
     A0           2380  3368
     A1           1684  2380
     A2           1190  1684
     A3            842  1190
     A4            595   842
     A4Small       595   842
     A5            421   595
     A6            297   421
     A7            210   297
     A8            148   210
     A9            105   148
     A10            74   105
     B0           2836  4008
     B1           2004  2836
     B2           1418  2004
     B3           1002  1418
     B4            709  1002
     B5            501   709
     C0           2600  3677
     C1           1837  2600
     C2           1298  1837
     C3            918  1298
     C4            649   918
     C5            459   649
     C6            323   459
     Flsa          612   936
     Flse          612   936
     HalfLetter    396   612</pre> <p>For convenience you can specify the page size by media (e.g. A4, Ledger, etc.). Otherwise, <b>-page</b> behaves much like <b>-geometry</b> (e.g. -page letter+43+43&gt;).</p> <p>This option is also used to place subimages when writing to a multi-image format that supports offsets, such as GIF89 and MNG. When used for this purpose the offsets are always measured from the top left corner of the canvas and are not affected by the <b>-gravity</b> option. To position a GIF or MNG image, use <b>-page</b><i>{+-}&lt;x&gt;{+-}&lt;y&gt;</i> (e.g. -page +100+200). When writing to a MNG file, a <b>-page</b> option appearing ahead of the first image in the sequence with nonzero width and height defines the width and height values that are written in the <b>MHDR</b> chunk. Otherwise, the MNG width and height are computed from the bounding box that contains all images in the sequence. When writing a GIF89 file, only the bounding box method is used to determine its dimensions.</p> <p>For a PostScript page, the image is sized as in <b>-geometry</b> and positioned relative to the lower left hand corner of the page by {+-}&lt;<b>x</b><i>offset</i>&gt;{+-}&lt;<b>y</b> <i>offset&gt;</i>. Use -page 612x792&gt;, for example, to center the image within the page. If the image size exceeds the PostScript page, it is reduced to fit the page. The default gravity for the <b>-page</b> option is <i>NorthWest</i>, i.e., positive <b>x</b> and <b>y</b> <i>offset</i> are measured rightward and downward from the top left corner of the page, unless the <b>-gravity</b> option is present with a value other than <i>NorthWest</i>.</p> <p>The default page dimensions for a TEXT image is 612x792.</p> <p>This option is used in concert with <b>-density</b>.</p> <p>Use <b>+page</b> to remove the page settings for an image.</p> </dd> 
<dt><b>-paint <i>&lt;radius&gt; </i></b></dt> 
<dd>simulate an oil painting <p>Each pixel is replaced by the most frequent color in a circular neighborhood whose width is specified with <i>radius</i>.</p> </dd> 
<dt><b>-pause <i>&lt;seconds&gt; </i></b></dt> 
<dd>pause between animation loops [animate] <p>Pause for the specified number of seconds before repeating the animation.</p> </dd> 
<dt><b>-pause <i>&lt;seconds&gt; </i></b></dt> 
<dd>pause between snapshots [import] <p>Pause for the specified number of seconds before taking the next snapshot.</p> </dd> 
<dt><b>-pen <i>&lt;color&gt; </i></b></dt> 
<dd>(This option has been replaced by the -fill option)</dd> 
<dt><b>-ping</b></dt> 
<dd>efficiently determine image characteristics <p>Use this option to disable reading the image pixels so that image characteristics such as the image dimensions may be obtained very quickly. For identify, use +ping to force reading the image pixels so that the pixel read rate may be included in the displayed information.</p> </dd> 
<dt><b>-pointsize <i>&lt;value&gt; </i></b></dt> 
<dd>pointsize of the PostScript, X11, or TrueType font</dd> 
<dt><b>-preview <i>&lt;type&gt; </i></b></dt> 
<dd>image preview type <p>Use this option to affect the preview operation of an image (e.g. convert file.png -preview Gamma Preview:gamma.png). Choose from these previews:</p>  <pre>     Rotate
     Shear
     Roll
     Hue
     Saturation
     Brightness
     Gamma
     Spiff
     Dull
     Grayscale
     Quantize
     Despeckle
     ReduceNoise
     AddNoise
     Sharpen
     Blur
     Threshold
     EdgeDetect
     Spread
     Shade
     Raise
     Segment
     Solarize
     Swirl
     Implode
     Wave
     OilPaint
     CharcoalDrawing
     JPEG</pre> <p>The default preview is <b>JPEG</b>.</p> </dd> 
<dt><b>-process <i>&lt;command&gt; </i></b></dt> 
<dd>process a sequence of images using a process module <p>The command argument has the form <b>module=arg1,arg2,arg3,...,argN</b> where <b>module</b> is the name of the module to invoke (e.g. &quot;Analyze&quot;) and arg1,arg2,arg3,...,argN are an arbitrary number of arguments to pass to the process module. The sequence of images is terminated by the appearance of any option.</p> <p>If the <b>-process</b> option appears after all of the input images, all images are processed.</p> <p>For example:</p>  <pre>     gm convert logo: -process Analyze= \
       -format &quot;%[BrightnessMean],%[BrightnessStddev]&quot; info:-
     51952,23294
    </pre> </dd> 
<dt><b>-profile <i>&lt;filename&gt; </i></b></dt> 
<dd> <pre>add ICM, IPTC, or generic profile  to image
-profile filename adds an ICM (ICC color management), IPTC
(newswire information), or a generic (including Exif) profile to the image
Use +profile icm, +profile iptc, or
+profile profile_name to remove the respective profile.
Multiple profiles may be listed, separated by commas. Profiles may be
excluded from subsequent listed matches by preceding their name with
an exclamation point.  For example, +profile '!icm,*' strips
all profiles except for the ICM profile.  Use identify
-verbose to find out what profiles are in the image file.  Use
+profile &quot;*&quot; to remove all profiles.
Writing the image to a format that does not support profiles will
of course also cause all profiles to be removed.  The JPEG and PNG
formats will store any profiles that have been read and not removed.
In JPEG they are stored in APP1 markers, and in PNG they are stored
as hex-coded binary in compressed zTXt chunks, except for the iCC
chunk which is stored in the iCCP chunk.
To extract a profile, the <b>-profile</b> option is not used.  Instead,
simply write the file to an image
format such as <i>APP1, 8BIM, ICM,</i> or <i>IPTC</i>.
For example, to extract the Exif data (which is stored in JPEG files
in the <i>APP1</i> profile), use

    gm convert cockatoo.jpg exifdata.app1</pre> Note that GraphicsMagick does not attempt to update any profile to reflect changes made to the image, e.g., rotation from portrait to landscape orientation, so it is possible that the preserved profile may contain invalid data.</dd> 
<dt><b>-preserve-timestamp</b></dt> 
<dd>preserve the original timestamps of the file <p>Use this option to preserve the original modification and access timestamps of the file, even if it has been modified.</p> </dd> 
<dt><b>+progress</b></dt> 
<dd>disable progress monitor and busy cursor <p>By default, when an image is displayed, a progress monitor bar is shown in the top left corner of an existing image display window, and the current cursor is replaced with an hourglass cursor. Use <b>+progress</b> to disable the progress monitor and busy cursor during display operations. While the progress monitor is disabled for all operations, the busy cursor continues to be enabled for non-display operations such as image processing. This option is useful for non-interactive display operations, or when a &quot;clean&quot; look is desired.</p> </dd> 
<dt><b>-quality <i>&lt;value&gt; </i></b></dt> 
<dd>JPEG/MIFF/PNG/TIFF compression level <br/> For the JPEG and MPEG image formats, quality is 0 (lowest image quality and highest compression) to 100 (best quality but least effective compression). The default quality is 75. Use the <b>-sampling-factor</b> option to specify the factors for chroma downsampling. To use the same quality value as that found by the JPEG decoder, use the -define jpeg:preserve-settings flag. <p>For the MIFF image format, and the TIFF format while using ZIP compression, quality/10 is the zlib compression level, which is 0 (worst but fastest compression) to 9 (best but slowest). It has no effect on the image appearance, since the compression is always lossless.</p> <p>For the JPEG-2000 image format, quality is mapped using a non-linear equation to the compression ratio required by the Jasper library. This non-linear equation is intended to loosely approximate the quality provided by the JPEG v1 format. The default quality value 75 results in a request for 16:1 compression. The quality value 100 results in a request for non-lossy compression.</p> <p>For the MNG and PNG image formats, the quality value sets the zlib compression level (quality / 10) and filter-type (quality % 10). Compression levels range from 0 (fastest compression) to 100 (best but slowest). For compression level 0, the Huffman-only strategy is used, which is fastest but not necessarily the worst compression.</p> <p>If filter-type is 4 or less, the specified filter-type is used for all scanlines:</p>  <pre>     0: none
     1: sub
     2: up
     3: average
     4: Paeth</pre> <p>If filter-type is 5, adaptive filtering is used when quality is greater than 50 and the image does not have a color map, otherwise no filtering is used.</p> <p>If filter-type is 6, adaptive filtering with <i>minimum-sum-of-absolute-values</i> is used.</p> <p>Only if the output is MNG, if filter-type is 7, the LOCO color transformation and adaptive filtering with <i>minimum-sum-of-absolute-values</i> are used.</p> <p>The default is quality is 75, which means nearly the best compression with adaptive filtering. The quality setting has no effect on the appearance of PNG and MNG images, since the compression is always lossless.</p> <p>For further information, see the PNG specification.</p> <p>When writing a JNG image with transparency, two quality values are required, one for the main image and one for the grayscale image that conveys the opacity channel. These are written as a single integer equal to the main image quality plus 1000 times the opacity quality. For example, if you want to use quality 75 for the main image and quality 90 to compress the opacity data, use -quality 90075.</p> <p>For the PNM family of formats (PNM, PGM, and PPM) specify a quality factor of zero in order to obtain the ASCII variant of the format. Note that -compress <i>none</i> used to be used to trigger ASCII output but provided the opposite result of what was expected as compared with other formats.</p> <p>For the TIFF format, the JPEG, WebP, Zip, and Zstd compression algorithms are influenced by the quality value. JPEG and WebP provide lossy compression so higher quality produces a larger file with less degradation. The Zip and Zstd compression algorithms (and WebP in lossless mode) are lossless and for these algorithms a higher ´quality' means to work harder to produce a smaller file, but with no difference in image quality.</p> </dd> 
<dt><b>-raise <i>&lt;width&gt;x&lt;height&gt; </i></b></dt> 
<dd>lighten or darken image edges <p>This will create a 3-D effect. See <b>-geometry</b> for details details about the geometry specification. Offsets are not used.</p> <p>Use <b>-raise</b> to create a raised effect, otherwise use <b>+raise</b>.</p> </dd> 
<dt><b>-random-threshold <i>&lt;channeltype&gt; &lt;LOWxHIGH&gt; </i></b></dt> 
<dd>random threshold the image <p>The channel or channels specified in the &lt;channeltype&gt; argument are reduced to binary, using an random-threshold method. The choices for <b>channeltype</b> are <b>All</b>, <b>Intensity</b>, <b>Red</b>, <b>Green</b>, <b>Blue</b>, <b>Cyan</b>, <b>Magenta</b>, <b>Yellow</b>, <b>Black</b>, and <b>Opacity</b></p> <p>When <b>channeltype</b> is &quot;All&quot;, the color samples are thresholded into a graylevel and then that gray level is stored in the three color channels. Separately, the opacity channel is thresholded into a bilevel opacity value which is stored in the opacity channel. For each pixel, a new random number is used to establish the threshold to be used. The threshold never exceeds the specified maximum (HIGH) and is never less than the specified minimum (LOW).</p> <p>When <b>channeltype</b> is &quot;intensity&quot;, only the color samples are thresholded. When <b>channeltype</b> is &quot;opacity&quot; or &quot;matte&quot;, only the opacity channel is thresholded. The other named channels only threshold the associated channel.</p> </dd> 
<dt><b>-recolor <i>&lt;matrix&gt; </i></b></dt> 
<dd>apply a color translation matrix to image channels <p>A user supplied color translation matrix (expressed as a text string) is used to translate/blend the image channels based on weightings in a supplied matrix which may be of order 3 (color channels only), 4 (color channels plus opacity), or 5 (color channels plus opacity and offset). Values in the columns of the matrix (red, green, blue, opacity) are used as multipliers with the existing channel values and added together according to the rows of the matrix. Matrix values are floating point and may be negative. The offset column (column 5) is purely additive and is scaled such that 0.0 to 1.0 represents the maximum quantum range (but values are not limited to this range). The math for the color translation matrix is similar to that used by Adobe Flash except that the offset is scaled to 1.0 (divide Flash offset by 255 for use with GraphicsMagick) so that the results are independent of quantum depth.</p> <p>An <b>identity</b> matrix exists for each matrix order which results in no change to the image. The translation matrix should be based on an alteration of the identity matrix.</p> <p>Identity matrix of order 3</p>  <pre>  1 0 0
  0 1 0
  0 0 1</pre> <p>which may be formatted into a convenient matrix argument similar to (comma is treated as white space):</p>  <pre>  -recolor &quot;1 0 0, 0 1 0, 0 0 1&quot;</pre> <p>Identity matrix of order 4</p>  <pre>  1 0 0 0
  0 1 0 0
  0 0 1 0
  0 0 0 1</pre> <p>Identity matrix of order 5. The last row is required to exist for the purpose of parsing, but is otherwise not used.</p>  <pre>  1 0 0 0 0
  0 1 0 0 0
  0 0 1 0 0
  0 0 0 1 0
  0 0 0 0 1</pre> <p>As an example, an image wrongly in BGR channel order may be converted to RGB using this matrix (blue-&gt;red, red-&gt;blue):</p>  <pre>  0 0 1
  0 1 0
  1 0 0</pre> <p>and an RGB image using standard Rec.709 primaries may be converted to grayscale using this matrix of standard weighting factors:</p>  <pre>  0.2126 0.7152 0.0722
  0.2126 0.7152 0.0722
  0.2126 0.7152 0.0722</pre> <p>and contrast may be reduced by scaling down by 80% and adding a 10% offset:</p>  <pre>  0.8 0.0 0.0 0.0 0.1
  0.0 0.8 0.0 0.0 0.1
  0.0 0.0 0.8 0.0 0.1
  0.0 0.0 0.0 0.8 0.1
  0.0 0.0 0.0 0.0 1.0</pre> </dd> 
<dt><b>-map <i>&lt;filename&gt; </i></b></dt> 
<dd>choose a particular set of colors from this image <p>[<i>convert</i> or <i>mogrify</i>]</p> <p>By default, color reduction chooses an optimal set of colors that best represent the original image. Alternatively, you can choose a particular set of colors from an image file with this option.</p> <p>Use <b>+map</b> to reduce all images in the image sequence that follows to a single optimal set of colors that best represent all the images. The sequence of images is terminated by the appearance of any option. If the <b>+map</b> option appears after all of the input images, all images are mapped.</p> </dd> 
<dt><b>-red-primary <i>&lt;x&gt;,&lt;y&gt; </i></b></dt> 
<dd>red chromaticity primary point</dd> 
<dt><b>-region <i>&lt;width&gt;x&lt;height&gt;{+-}&lt;x&gt;{+-}&lt;y&gt; </i></b></dt> 
<dd>apply options to a portion of the image <p>The <i>x</i> and <i>y</i> offsets are treated in the same manner as in <b>-crop</b>.</p> </dd> 
<dt><b>-remote</b></dt> 
<dd>perform a X11 remote operation <p>The <b>-remote</b> command sends a command to a &quot;gm display&quot; or &quot;gm animate&quot; which is already running. The only command recognized at this time is the name of an image file to load. This capability is very useful to load new images without needing to restart GraphicsMagick (e.g. for a slide-show or to use GraphicsMagick as the display engine for a different GUI). Also see the <b>+progress</b> option for a way to disable progress indication for a clean look while loading new images.</p> </dd> 
<dt><b>-render</b></dt> 
<dd>render vector operations <p>Use <b>+render</b> to turn off rendering vector operations. This is useful when saving the result to vector formats such as MVG or SVG.</p> </dd> 
<dt><b>-repage <i> &lt;width&gt;x&lt;height&gt;+xoff+yoff[!] </i></b></dt> 
<dd>Adjust image page offsets <p>Adjust the current image page canvas and position based on a relative page specification. This option may be used to change the location of a subframe (e.g. part of an animation) prior to composition. If the geometry specification is absolute (includes a '!'), then the offset adjustment is absolute and there is no adjustment to page width and height, otherwise the page width and height values are also adjusted based on the current image dimensions. Use <b>+repage</b> to set the image page offsets to default.</p> </dd> 
<dt><b>-resample <i>&lt;horizontal&gt;x&lt;vertical&gt; </i></b></dt> 
<dd>Resample image to specified horizontal and vertical resolution <p>Resize the image so that its rendered size remains the same as the original at the specified target resolution. Either the current image resolution units or the previously set with <b>-units</b> are used to interpret the argument. For example, if a 300 DPI image renders at 3 inches by 2 inches on a 300 DPI device, when the image has been resampled to 72 DPI, it will render at 3 inches by 2 inches on a 72 DPI device. Note that only a small number of image formats (e.g. JPEG, PNG, and TIFF) are capable of storing the image resolution. For formats which do not support an image resolution, the original resolution of the image must be specified via <b>-density</b> on the command line prior to specifying the resample resolution.</p> <p>Note that Photoshop stores and obtains image resolution from a proprietary embedded profile. If this profile exists in the image, then Photoshop will continue to treat the image using its former resolution, ignoring the image resolution specified in the standard file header.</p> <p>Some image formats (e.g. PNG) require use of metric or english units so even if the original image used a particular unit system, if it is saved to a different format prior to resampling, then it may be necessary to specify the desired resolution units using <b>-units</b> since the original units may have been lost. In other words, do not assume that the resolution units are restored if the image has been saved to a file.</p> </dd> 
<dt><b>-resize <i>&lt;width&gt;x&lt;height&gt;{%}{@}{!}{&lt;}{&gt;} </i></b></dt> 
<dd>resize an image <p>This is an alias for the <b>-geometry</b> option and it behaves in the same manner. If the <b>-filter</b> option precedes the <b>-resize</b> option, the specified filter is used.</p> <p>There are some exceptions:</p> <p>When used as a <i>composite</i> option, <b>-resize</b> conveys the preferred size of the output image, while <b>-geometry</b> conveys the size and placement of the <i>composite image</i> within the main image.</p> <p>When used as a <i>montage</i> option, <b>-resize</b> conveys the preferred size of the montage, while <b>-geometry</b> conveys information about the tiles.</p> </dd> 
<dt><b>-roll <i>{+-}&lt;x&gt;{+-}&lt;y&gt; </i></b></dt> 
<dd>roll an image vertically or horizontally <p>See <b>-geometry</b> for details the geometry specification. The <i>x</i> and <i>y</i> offsets are not affected by the <b>-gravity</b> option.</p> <p>A negative <i>x</i> offset rolls the image left-to-right. A negative <i>y</i> offset rolls the image top-to-bottom.</p> </dd> 
<dt><b>-rotate <i>&lt;degrees&gt;{&lt;}{&gt;} </i></b></dt> 
<dd>rotate the image <p>Positive angles rotate the image in a clockwise direction while negative angles rotate counter-clockwise.</p> <p>Use &gt; to rotate the image only if its width exceeds the height. &lt; rotates the image <i>only</i> if its width is less than the height. For example, if you specify -rotate &quot;-90&gt;&quot; and the image size is 480x640, the image is not rotated. However, if the image is 640x480, it is rotated by -90 degrees. If you use &gt; or &lt;, enclose it in quotation marks to prevent it from being misinterpreted as a file redirection.</p> <p>Empty triangles left over from rotating the image are filled with the color defined as <b>background</b> (class <b>backgroundColor</b>). The color is specified using the format described under the <b>-fill</b> option.</p> </dd> 
<dt><b>-sample <i>&lt;geometry&gt; </i></b></dt> 
<dd>scale image using pixel sampling <p>See <b>-geometry</b> for details about the geometry specification. <b>-sample</b> ignores the <b>-filter</b> selection if the <b>-filter</b> option is present. Offsets, if present in the geometry string, are ignored, and the <b>-gravity</b> option has no effect.</p> </dd> 
<dt><b>-sampling-factor <i>&lt;horizontal_factor&gt;x&lt;vertical_factor&gt; </i></b></dt> 
<dd>chroma subsampling factors <p>This option specifies the sampling factors to be used by the DPX, JPEG, MPEG, or YUV encoders for chroma downsampling. The sampling factor must be specified while reading the raw YUV format since it is not preserved in the file header. Industry-standard video subsampling notation such as &quot;4:2:2&quot; may also be used to specify the sampling factors. &quot;4:2:2&quot; is equivalent to a specification of &quot;2x1&quot;</p> <p>The JPEG decoder obtains the original sampling factors (and quality settings) when a JPEG file is read. To re-use the original sampling factors (and quality setting) when JPEG is output, use the -define jpeg:preserve-settings flag.</p> </dd> 
<dt><b>-scale <i>&lt;geometry&gt; </i></b></dt> 
<dd>scale the image. <p>See <b>-geometry</b> for details about the geometry specification. <b>-scale</b> uses a simpler, faster algorithm, and it ignores the <b>-filter</b> selection if the <b>-filter</b> option is present. Offsets, if present in the geometry string, are ignored, and the <b>-gravity</b> option has no effect.</p> </dd> 
<dt><b>-scene <i>&lt;value&gt; </i></b></dt> 
<dd>set scene number <p>This option sets the scene number of an image or the first image in an image sequence.</p> </dd> 
<dt><b>-scenes <i>&lt;value-value&gt; </i></b></dt> 
<dd>range of image scene numbers to read <p>Each image in the range is read with the filename followed by a period (<b>.</b>) and the decimal scene number. You can change this behavior by embedding a <b>%d, %0Nd, %o, %0No, %x, or %0Nx</b> <b>printf</b> format specification in the file name. For example,</p>  <pre>    gm montage -scenes 5-7 image.miff montage.miff</pre> <p>makes a montage of files image.miff.5, image.miff.6, and image.miff.7, and</p>  <pre>    gm animate -scenes 0-12 image%02d.miff</pre> <p>animates files image00.miff, image01.miff, through image12.miff.</p> </dd> 
<dt><b>-screen</b></dt> 
<dd>specify the screen to capture <p>This option indicates that the GetImage request used to obtain the image should be done on the root window, rather than directly on the specified window. In this way, you can obtain pieces of other windows that overlap the specified window, and more importantly, you can capture menus or other popups that are independent windows but appear over the specified window.</p> </dd> 
<dt><b>-set <i>&lt;attribute&gt; &lt;value&gt; </i></b></dt> 
<dd>set an image attribute <p>Set a named image attribute. The attribute is set on the current (previously specified on command line) image.</p> </dd> 
<dt><b>+set <i>&lt;attribute&gt; </i></b></dt> 
<dd>unset an image attribute <p>Unset a named image attribute. The attribute is removed from the current (previously specified on command line) image.</p> </dd> 
<dt><b>-segment <i>&lt;cluster threshold&gt;x&lt;smoothing threshold&gt; </i></b></dt> 
<dd>segment an image <p>Segment an image by analyzing the histograms of the color components and identifying units that are homogeneous with the fuzzy c-means technique.</p> <p>Segmentation is a very useful fast and and approximate color quantization algorithm for scanned printed pages or scanned cartoons. It may also be used as a special effect. Specify <i>cluster threshold</i> as the minimum percentage of total pixels in a cluster before it is considered valid. For huge images containing small detail, this may need to be a tiny fraction of a percent (e.g. 0.015) so that important detail is not lost. <i>Smoothing threshold</i> eliminates noise in the second derivative of the histogram. As the value is increased, you can expect a smoother second derivative. The default is 1.5. Add the <i>-verbose</i> option to see a dump of cluster statistics given the parameters used. The statistics may be used as a guide to help fine tune the options.</p> </dd> 
<dt><b>-shade <i>&lt;azimuth&gt;x&lt;elevation&gt; </i></b></dt> 
<dd>shade the image using a distant light source <p>Specify <i>azimuth</i> and <i>elevation</i> as the position of the light source. Use <b>+shade</b> to return the shading results as a grayscale image.</p> </dd> 
<dt><b>-shadow <i>&lt;radius&gt;{x&lt;sigma&gt;} </i></b></dt> 
<dd>shadow the montage</dd> 
<dt><b>-shared-memory</b></dt> 
<dd>use shared memory <p>This option specifies whether the utility should attempt to use shared memory for pixmaps. GraphicsMagick must be compiled with shared memory support, and the display must support the <i>MIT-SHM</i> extension. Otherwise, this option is ignored. The default is <b>True</b>.</p> </dd> 
<dt><b>-sharpen <i>&lt;radius&gt;{x&lt;sigma&gt;} </i></b></dt> 
<dd>sharpen the image <p>Use a Gaussian operator of the given radius and standard deviation (sigma).</p> </dd> 
<dt><b>-shave <i>&lt;width&gt;x&lt;height&gt;{%} </i></b></dt> 
<dd>shave pixels from the image edges <p>Specify the width of the region to be removed from both sides of the image and the height of the regions to be removed from top and bottom.</p> </dd> 
<dt><b>-shear <i>&lt;x degrees&gt;x&lt;y degrees&gt; </i></b></dt> 
<dd>shear the image along the X or Y axis <p>Use the specified positive or negative shear angle.</p> <p>Shearing slides one edge of an image along the X or Y axis, creating a parallelogram. An X direction shear slides an edge along the X axis, while a Y direction shear slides an edge along the Y axis. The amount of the shear is controlled by a shear angle. For X direction shears, <i>x degrees</i> is measured relative to the Y axis, and similarly, for Y direction shears <i>y degrees</i> is measured relative to the X axis.</p> <p>Empty triangles left over from shearing the image are filled with the color defined as <b>background</b> (class <b>backgroundColor</b>). The color is specified using the format described under the <b>-fill</b> option.</p> </dd> 
<dt><b>-silent</b></dt> 
<dd>operate silently</dd> 
<dt><b>-size <i>&lt;width&gt;x&lt;height&gt;{+offset} </i></b></dt> 
<dd>width and height of the image <p>Use this option to specify the width and height of raw images whose dimensions are unknown such as <b>GRAY</b>, <b>RGB</b>, or <b>CMYK</b>. In addition to width and height, use <b>-size</b> with an offset to skip any header information in the image or tell the number of colors in a <b>MAP</b> image file, (e.g. -size 640x512+256).</p> <p>For Photo CD images, choose from these sizes:</p>  <pre>     192x128
     384x256
     768x512
     1536x1024
     3072x2048</pre> <p>Finally, use this option to choose a particular resolution layer of a JBIG or JPEG image (e.g. -size 1024x768).</p> </dd> 
<dt><b>-snaps <i>&lt;value&gt; </i></b></dt> 
<dd>number of screen snapshots <p>Use this option to grab more than one image from the X server screen, to create an animation sequence.</p> </dd> 
<dt><b>-solarize <i>&lt;factor&gt; </i></b></dt> 
<dd>negate all pixels above the threshold level <p>Specify <i>factor</i> as the percent threshold of the intensity (0 - 99.9%).</p> <p>This option produces a <i>solarization</i> effect seen when exposing a photographic film to light during the development process.</p> </dd> 
<dt><b>-spread <i>&lt;amount&gt; </i></b></dt> 
<dd>displace image pixels by a random amount <p><i>Amount</i> defines the size of the neighborhood around each pixel to choose a candidate pixel to swap.</p> </dd> 
<dt><b>-stegano <i>&lt;offset&gt; </i></b></dt> 
<dd>hide watermark within an image <p>Use an offset to start the image hiding some number of pixels from the beginning of the image. Note this offset and the image size. You will need this information to recover the steganographic image (e.g. display -size 320x256+35 stegano:image.png).</p> </dd> 
<dt><b>-stereo</b></dt> 
<dd>composite two images to create a stereo anaglyph <p>The left side of the stereo pair is saved as the red channel of the output image. The right side is saved as the green channel. Red-green stereo glasses are required to properly view the stereo image.</p> </dd> 
<dt><b>-strip</b></dt> 
<dd>remove all profiles and text attributes from the image <p>All embedded profiles and text attributes are stripped from the image. This is useful for images used for the web, or when output files need to be as small as possible</p> <p>Be careful not to use this option to remove author, copyright, and license information that you are required to retain when redistributing an image.</p> </dd> 
<dt><b>-stroke <i>&lt;color&gt; </i></b></dt> 
<dd>color to use when stroking a graphic primitive <p>The color is specified using the format described under the <b>-fill</b> option.</p> <p>See <b>-draw</b> for further details.</p> </dd> 
<dt><b>-strokewidth <i>&lt;value&gt; </i></b></dt> 
<dd>set the stroke width <p>See <b>-draw</b> for further details.</p> </dd> 
<dt><b>-swirl <i>&lt;degrees&gt; </i></b></dt> 
<dd>swirl image pixels about the center <p><i>Degrees</i> defines the tightness of the swirl.</p> </dd> 
<dt><b>-text-font <i>&lt;name&gt; </i></b></dt> 
<dd>font for writing fixed-width text <p>Specifies the name of the preferred font to use in fixed (typewriter style) formatted text. The default is 14 point <i>Courier</i>.</p> <p>You can tag a font to specify whether it is a PostScript, TrueType, or X11 font. For example, Courier.ttf is a TrueType font and x:fixed is X11.</p> </dd> 
<dt><b>-texture <i>&lt;filename&gt; </i></b></dt> 
<dd>name of texture to tile onto the image background</dd> 
<dt><b>-threshold <i>&lt;value&gt;{%} </i></b></dt> 
<dd>threshold the image <p>Modify the image such that any pixel sample with an intensity value greater than the threshold is assigned the maximum intensity (white), or otherwise is assigned the minimum intensity (black). If a percent prefix is applied, then the threshold is a percentage of the available range.</p> <p>To efficiently create a black and white image from a color image, use</p>  <pre>    gm convert -threshold 50% in.png out.png</pre> <p>The optimum threshold value depends on the nature of the image. In order to threshold individual channels, use the <b>-operator</b> subcommand with it's <b>Threshold</b>, <b>Threshold-White</b>, or <b>Threshold-Black</b> options.</p> </dd> 
<dt><b>-thumbnail <i>&lt;width&gt;x&lt;height&gt;{%}{@}{!}{&lt;}{&gt;} </i></b></dt> 
<dd>resize an image (quickly) <p>The <b>-thumbnail</b> command resizes the image as quickly as possible, with more concern for speed than resulting image quality. Regardless, resulting image quality should be acceptable for many uses. It is primarily intended to be used to generate smaller versions of the image, but may also be used to enlarge the image. The <b>-thumbnail</b> <b>geometry</b> argument observes the same syntax and rules as it does for <b>-resize</b>.</p> </dd> 
<dt><b>-tile <i>&lt;filename&gt; </i></b></dt> 
<dd>tile image when filling a graphic primitive</dd> 
<dt><b>-tile <i>&lt;geometry&gt; </i></b></dt> 
<dd>layout of images [<i>montage</i>]</dd> 
<dt><b>-title <i>&lt;string&gt; </i></b></dt> 
<dd>assign title to displayed image [<i>animate, display, montage</i>] <p>Use this option to assign a specific title to the image. This is assigned to the image window and is typically displayed in the window title bar. Optionally you can include the image filename, type, width, height, Exif data, or other image attribute by embedding special format characters described under the <b>-format</b> option.</p> <p>For example,</p>  <pre>     -title &quot;%m:%f %wx%h&quot;</pre> <p>produces an image title of MIFF:bird.miff 512x480 for an image titled bird.miff and whose width is 512 and height is 480.</p> </dd> 
<dt><b>-transform</b></dt> 
<dd>transform the image <p>This option applies the transformation matrix from a previous <b>-affine</b> option.</p>  <pre>    gm convert -affine 2,2,-2,2,0,0 -transform bird.ppm bird.jpg</pre> </dd> 
<dt><b>-transparent <i>&lt;color&gt; </i></b></dt> 
<dd>make this color transparent within the image <p>The color is specified using the format described under the <b>-fill</b> option.</p> </dd> 
<dt><b>-treedepth <i>&lt;value&gt; </i></b></dt> 
<dd>tree depth for the color reduction algorithm <p>Normally, this integer value is zero or one. A value of zero or one causes the use of an optimal tree depth for the color reduction algorithm</p> <p>An optimal depth generally allows the best representation of the source image with the fastest computational speed and the least amount of memory. However, the default depth is inappropriate for some images. To assure the best representation, try values between 2 and 8 for this parameter. Refer to quantize for more details.</p> <p>The <b>-colors</b> or <b>-monochrome</b> option, or writing to an image format which requires color reduction, is required for this option to take effect.</p> </dd> 
<dt><b>-trim</b></dt> 
<dd>trim an image <p>This option removes any edges that are exactly the same color as the corner pixels. Use <b>-fuzz</b> to make <b>-trim</b> remove edges that are nearly the same color as the corner pixels.</p> </dd> 
<dt><b>-type <i>&lt;type&gt; </i></b></dt> 
<dd>the image type <p>Choose from: <b>Bilevel</b>, <b>Grayscale</b>, <b>Palette</b>, <b>PaletteMatte</b>, <b>TrueColor</b>, <b>TrueColorMatte</b>, <b>ColorSeparation</b>, <b>ColorSeparationMatte</b>, or <b>Optimize</b>.</p> <p>Normally, when a format supports different subformats such as bilevel, grayscale, palette, truecolor, and truecolor+alpha, the encoder will try to choose a suitable subformat based on the nature of the image. The <b>-type</b> option may be used to tailor the output subformat. By default the output subformat is based on readily available image information and is usually similar to the input format.</p> <p>Specify -type Optimize in order to enable inspecting all pixels (if necessary) in order to find the most efficient subformat. Inspecting all of the pixels may be slow for very large images, particularly if they are stored in a disk cache. If an RGB image contains only gray pixels, then every pixel in the image must be inspected in order to decide that the image is actually grayscale!</p> <p>Sometimes a specific subformat is desired. For example, to force a JPEG image to be written in TrueColor RGB format even though only gray pixels are present, use</p>  <pre>    gm convert bird.pgm -type TrueColor bird.jpg</pre> <p>Similarly, using -type TrueColorMatte will force the encoder to write an alpha channel even though the image is opaque, if the output format supports transparency.</p> <p>Some pseudo-formats (e.g. the XC format) will respect the requested type if it occurs previously on the command line. For example, to obtain a DirectClass solid color canvas image rather than PsuedoClass, use</p>  <pre>    gm convert -size 640x480 -type TrueColor xc:red red.miff</pre> <p>Likewise, specify <b>-type</b> <b>Bilevel</b>, <b>Grayscale</b>, <b>TrueColor</b>, or <b>TrueColorMatte</b> prior to reading a Postscript (or PDF file) in order to influence the type of image that Ghostcript returns. Reading performance will be dramatically improved for black/white Postscript if <b>Bilevel</b> is specified, and will be considerably faster if <b>Grayscale</b> is specified.</p> </dd> 
<dt><b>-update <i>&lt;seconds&gt; </i></b></dt> 
<dd> detect when image file is modified and redisplay. <p>Suppose that while you are displaying an image the file that is currently displayed is over-written. <b>display</b> will automatically detect that the input file has been changed and update the displayed image accordingly.</p> </dd> 
<dt><b>-units <i>&lt;type&gt; </i></b></dt> 
<dd>the units of image resolution <p>Choose from: <b>Undefined</b>, <b>PixelsPerInch</b>, or <b>PixelsPerCentimeter</b>. This option is normally used in conjunction with the <b>-density</b> option.</p> </dd> 
<dt><b>-unsharp <i>&lt;radius&gt;{x&lt;sigma&gt;}{+&lt;amount&gt;}{+&lt;threshold&gt;} </i></b></dt> 
<dd>sharpen the image with an unsharp mask operator <p>The <b>-unsharp</b> option sharpens an image. The image is convolved with a Gaussian operator of the given radius and standard deviation (sigma). For reasonable results, radius should be larger than sigma. Use a radius of 0 to have the method select a suitable radius.</p> <p>The parameters are:</p>  <p> <br/> <b>radius</b> <br/> <br/></p> <p>The radius of the Gaussian, in pixels, not counting the center pixel (default 0).</p> <p> <br/> <br/> <b>sigma</b> <br/> <br/></p> <p>The standard deviation of the Gaussian, in pixels (default 1.0).</p> <p> <br/> <br/> <b>amount</b> <br/> <br/></p> <p>The percentage of the difference between the original and the blur image that is added back into the original (default 1.0).</p> <p> <br/> <br/> <b>threshold</b> <br/> <br/></p> <p>The threshold, as a fraction of MaxRGB, needed to apply the difference amount (default 0.05).</p>    </dd> 
<dt><b>-use-pixmap</b></dt> 
<dd>use the pixmap</dd> 
<dt><b>-verbose</b></dt> 
<dd>print detailed information about the image <p>This information is printed: image scene number; image name; image size; the image class (<i>DirectClass</i> or <i>PseudoClass</i>); the total number of unique colors; and the number of seconds to read and transform the image. If the image is <i>DirectClass</i>, the total number of unique colors is not displayed unless <b>-verbose</b> is specified twice since it may take quite a long time to compute, particularly for deep images. If the image is <i>PseudoClass</i> then its pixels are defined by indexes into a colormap. If the image is <i>DirectClass</i> then each pixel includes a complete and independent color specification.</p> <p>If <b>-colors</b> is also specified, the total unique colors in the image and color reduction error values are printed. Refer to quantize for a description of these values.</p> </dd> 
<dt><b>-version</b></dt> 
<dd>print detailed GraphicsMagick version/build information <p>Reports the release version, maximum sample-depth, web-site URL, copyright notice, feature support, and the options used while building the software. This is the same output as produced by the 'version' sub-command.</p> </dd> 
<dt><b>-version</b></dt> 
<dd>print compact GNU-style GraphicsMagick version information <p>Reports the release version, maximum sample-depth, web-site URL, and copyright notice.</p> </dd> 
<dt><b>-view <i>&lt;string&gt; </i></b></dt> 
<dd>FlashPix viewing parameters</dd> 
<dt><b>-virtual-pixel <i>&lt;method&gt; </i></b></dt> 
<dd>specify contents of &quot;virtual pixels&quot; <p>This option defines &quot;virtual pixels&quot; for use in operations that can access pixels outside the boundaries of an image.</p> <p>Choose from these methods:</p>  <p> <br/> <b>Constant</b> <br/> <br/></p> <p>Use the image background color.</p> <p> <br/> <br/> <b>Edge</b> <br/> <br/></p> <p>Extend the edge pixel toward infinity (default).</p> <p> <br/> <br/> <b>Mirror</b> <br/> <br/></p> <p>Mirror the image.</p> <p> <br/> <br/> <b>Tile</b> <br/> <br/></p> <p>Tile the image.</p>    <p>This option affects operations that use virtual pixels such as <b>-blur</b>, <b>-sharpen</b>, <b>-wave</b>, etc.</p> </dd> 
<dt><b>-visual <i>&lt;type&gt; </i></b></dt> 
<dd>animate images using this X visual type <p>Choose from these visual classes:</p>  <pre>     StaticGray
     GrayScale
     StaticColor
     PseudoColor
     TrueColor
     DirectColor
     default
     visual id</pre> <p>The X server must support the visual you choose, otherwise an error occurs. If a visual is not specified, the visual class that can display the most simultaneous colors on the default screen is chosen.</p> </dd> 
<dt><b>-watermark <i>&lt;brightness&gt;x&lt;saturation&gt; </i></b></dt> 
<dd>percent brightness and saturation of a watermark</dd> 
<dt><b>-wave <i>&lt;amplitude&gt;x&lt;wavelength&gt; </i></b></dt> 
<dd>alter an image along a sine wave <p>Specify <i>amplitude</i> and <i>wavelength</i> of the wave.</p> </dd> 
<dt><b>-white-point <i>&lt;x&gt;,&lt;y&gt; </i></b></dt> 
<dd>chromaticity white point</dd> 
<dt><b>-white-threshold <i>red[,green][,blue][,opacity] </i></b></dt> 
<dd>pixels above the threshold become white <p>Use <b>-white-threshold</b> to set pixels with values above the specified threshold to maximum value (white). If only one value is supplied, or the red, green, and blue values are identical, then intensity thresholding is used. If the color threshold values are not identical then channel-based thresholding is used, and color distortion will occur. Specify a negative value (e.g. -1) if you want a channel to be ignored but you do want to threshold a channel later in the list. If a percent (%) symbol is appended, then the values are treated as a percentage of maximum range.</p> </dd> 
<dt><b>-window <i>&lt;id&gt; </i></b></dt> 
<dd>make image the background of a window <p><i>id</i> can be a window id or name. Specify <b>root</b> to select X's root window as the target window.</p> <p>By default the image is tiled onto the background of the target window. If <b>backdrop</b> or <b>-geometry</b> are specified, the image is surrounded by the background color. Refer to <b>X RESOURCES</b> for details.</p> <p>The image will not display on the root window if the image has more unique colors than the target window colormap allows. Use <b>-colors</b> to reduce the number of colors.</p> </dd> 
<dt><b>-window-group</b></dt> 
<dd>specify the window group</dd> 
<dt><b>-write <i>&lt;filename&gt; </i></b></dt> 
<dd>write an intermediate image [<i>convert, composite</i>] <p>The current image is written to the specified filename and then processing continues using that image. The following is an example of how several sizes of an image may be generated in one command (repeat as often as needed):</p>  <pre>    gm convert input.jpg -resize 50% -write input50.jpg \
              -resize 25% input25.jpg</pre> </dd> 
<dt><b>-write <i>&lt;filename&gt; </i></b></dt> 
<dd>write the image to a file [<i>display</i>] <p>If <i>filename</i> already exists, you will be prompted as to whether it should be overwritten.</p> <p>By default, the image is written in the format that it was read in as. To specify a particular image format, prefix <i>filename</i> with the image type and a colon (e.g., ps:image) or specify the image type as the filename suffix (e.g., image.ps). Specify file as - for standard output. If file has the extension <b>.Z</b> or <b>.gz</b>, the file size is <b>compressed</b> using compress or <b>gzip</b> respectively. Precede the image file name with | to pipe to a system command.</p> <p>Use <b>-compress</b> to specify the type of image compression.</p> <p>The equivalent X resource for this option is <b>writeFilename</b> (class <b>WriteFilename</b>). See &quot;X Resources&quot;, below, for details.</p> </dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>COLUMNS</b></dt> 
<dd>Output screen width. Used when formatting text for the screen. Many Unix systems keep this shell variable up to date, but it may need to be explicitly exported in order for GraphicsMagick to see it.</dd> 
<dt><b>DISPLAY</b></dt> 
<dd>X11 display ID (host, display number, and screen in the form hostname:display.screen).</dd> 
<dt><b>HOME</b></dt> 
<dd>Location of user's home directory. For security reasons, now only observed by &quot;uninstalled&quot; builds of GraphicsMagick which do not have their location hard-coded or set by an installer. When supported, GraphicsMagick searches for configuration files in $HOME/.magick if the directory exists. See <b>MAGICK_CODER_MODULE_PATH</b>, <b>MAGICK_CONFIGURE_PATH</b>, and <b>MAGICK_FILTER_MODULE_PATH</b> if more flexibility is needed.</dd> 
<dt><b>MAGICK_ACCESS_MONITOR</b></dt> 
<dd>When set to <b>TRUE</b>, command line monitor mode (enabled by <b>-monitor</b>) will also show files accessed (including temporary files) and any external commands which are executed. This is useful for debugging, but also illustrates arguments made available to an access handler registered by the <b>MagickSetConfirmAccessHandler()</b> C library function.</dd> 
<dt><b>MAGICK_CODER_STABILITY</b></dt> 
<dd>The minimum coder stability level before it will be used. The available levels are <b>PRIMARY</b>, <b>STABLE</b>, <b>UNSTABLE</b>, and <b>BROKEN</b>. The default minimum level is <b>UNSTABLE</b>, which means that all available working coders will be used. The purpose of this option is to reduce the security exposure (or apparent complexity) due to the huge number of formats supported. Coders at the <b>PRIMARY</b> level are commonly used formats with very well maintained implementations. Coders at the <b>STABLE</b> level are reasonably well maintained but represent less used formats. Coders at the <b>UNSTABLE</b> level either have weak implementations, the file format itself is weak, or the probability the coder will be needed is vanishingly small. Coders at the <b>BROKEN</b> level are known to often not work properly or might not be useful in their current state at all.</dd> 
<dt><b>MAGICK_CODER_MODULE_PATH</b></dt> 
<dd>Search path to use when searching for image format coder modules. This path allows the user to arbitrarily extend the image formats supported by GraphicsMagick by adding loadable modules to an arbitrary location rather than copying them into the GraphicsMagick installation directory. The formatting of the search path is similar to operating system search paths (i.e. colon delimited for Unix, and semi-colon delimited for Microsoft Windows). This user specified search path is used before trying the default search path.</dd> 
<dt><b>MAGICK_CONFIGURE_PATH</b></dt> 
<dd>Search path to use when searching for configuration (.mgk) files. The formatting of the search path is similar to operating system search paths (i.e. colon delimited for Unix, and semi-colon delimited for Microsoft Windows). This user specified search path is used before trying the default search path.</dd> 
<dt><b>MAGICK_DEBUG</b></dt> 
<dd>Debug options (see <b>-debug</b> for details). Setting the configure debug option via an environment variable (e.g. <b>MAGICK_DEBUG=configure</b>) is necessary to see the complete initialization process, which includes searching for configuration files.</dd> 
<dt><b>MAGICK_FILTER_MODULE_PATH</b></dt> 
<dd>Search path to use when searching for filter process modules (invoked via <b>-process</b>). This path allows the user to arbitrarily extend GraphicsMagick's image processing functionality by adding loadable modules to an arbitrary location rather than copying them into the GraphicsMagick installation directory. The formatting of the search path is similar to operating system search paths (i.e. colon delimited for Unix, and semi-colon delimited for Microsoft Windows). This user specified search path is used before trying the default search path.</dd> 
<dt><b>MAGICK_GHOSTSCRIPT_PATH</b></dt> 
<dd>For Microsoft Windows, specify the path to the Ghostscript installation rather than searching for it via the Windows registry. This helps in case Ghostscript is not installed via the Ghostscript Windows installer or the user wants more control over the Ghostscript used.</dd> 
<dt><b>MAGICK_HOME</b></dt> 
<dd>Path to top of GraphicsMagick installation directory. Only observed by &quot;uninstalled&quot; builds of GraphicsMagick which do not have their location hard-coded or set by an installer.</dd> 
<dt><b>MAGICK_MMAP_READ</b></dt> 
<dd>If <b>MAGICK_MMAP_READ</b> is set to <b>TRUE</b>, GraphicsMagick will attempt to memory-map the input file for reading. This usually substantially improves repeated read performance since the file is already in memory after the first time it has been read. However, testing shows that performance may be reduced for files accessed for the first time since data is accessed via page-faults (upon first access) and many operating systems fail to do sequential read-ahead of memory mapped files, and particularly if those files are accessed over a network. If many large input files are read, then enabling this option may harm performance by overloading the operating system's VM system as it then needs to free unmapped pages and map new ones.</dd> 
<dt><b>MAGICK_IO_FSYNC</b></dt> 
<dd>If <b>MAGICK_IO_FSYNC</b> is set to <b>TRUE</b>, then GraphicsMagick will request that the output file is fully flushed and synchronized to disk when it is closed. This incurs a performance penalty, but has the benefit that if the power fails or the system crashes, the file should be valid on disk. If image files are referenced from a database, then this option helps assure that the files referenced by the database are valid.</dd> 
<dt><b>MAGICK_IOBUF_SIZE</b></dt> 
<dd>The amount of I/O buffering (in bytes) to use when reading and writing encoded files. The default is 16384, which is observed to work well for many cases. The best value for a local filesystem is usually the the native filesystem block size (e.g. 4096, 8192, or even 131,072 for ZFS) in order to minimize the number of physical disk I/O operations. I/O performance to files accessed over a network may benefit significantly by tuning this option. Larger values are not necessarily better (they may be slower!), and there is rarely any benefit from using values larger than 32768. Use convert's <b>-verbose</b> option in order to evaluate read and write rates in pixels per second while keeping in mind that the operating system will try to cache files in RAM.</dd> 
<dt><b>MAGICK_LIMIT_DISK</b></dt> 
<dd>Maximum amount of disk space allowed for use by the pixel cache.</dd> 
<dt><b>MAGICK_LIMIT_FILES</b></dt> 
<dd>Maximum number of open files.</dd> 
<dt><b>MAGICK_LIMIT_MAP</b></dt> 
<dd>Maximum size of a memory mapped file allocation. A memory mapped file consumes memory when the file is accessed, although the system may reclaim such memory when needed.</dd> 
<dt><b>MAGICK_LIMIT_MEMORY</b></dt> 
<dd>Maximum amount of memory to allocate from the heap.</dd> 
<dt><b>MAGICK_LIMIT_PIXELS</b></dt> 
<dd>Maximum number of total pixels (image rows times image columns) to allow for any image which is requested to be created or read. This is useful to place a limit on how large an image may be. If the input image file has image dimensions larger than the pixel limit, then the image memory allocation is denied and an error is returned immediately. This is a per-image limit and does not limit the total number of pixels due to multiple image frames/pages (e.g. multi-page document or an animation).</dd> 
<dt><b>MAGICK_LIMIT_READ</b></dt> 
<dd>Maximum number of uncompressed bytes which may be read while decoding an image. Each read by the software from the input file is counted against the total, even if it has been read before. Decoding fails when the limit is reached. This limit helps defend against highly compressed files (e.g. via gzip), or files which use complex looping structures, or when data is being read from a stream (pipe).</dd> 
<dt><b>MAGICK_LIMIT_WIDTH</b></dt> 
<dd>Maximum pixel width of an image read, or created.</dd> 
<dt><b>MAGICK_LIMIT_HEIGHT</b></dt> 
<dd>Maximum pixel height of an image read, or created.</dd> 
<dt><b>MAGICK_TMPDIR</b></dt> 
<dd>Path to directory where GraphicsMagick should write temporary files. The default is to use the system default, or the location set by <b>TMPDIR</b>.</dd> 
<dt><b>TMPDIR</b></dt> 
<dd>For POSIX-compatible systems (Unix-compatible), the path to the directory where all applications should write temporary files. Overridden by <b>MAGICK_TMPDIR</b> if it is set.</dd> 
<dt><b>TMP <i>or TEMP </i></b></dt> 
<dd>For Microsoft Windows, the path to the directory where applications should write temporary files. Overridden by <b>MAGICK_TMPDIR</b> if it is set.</dd> 
<dt><b>OMP_NUM_THREADS</b></dt> 
<dd>As per the OpenMP standard, this specifies the number of threads to use in parallel regions. Some compilers default the number of threads to use to the number of processor cores available while others default to just one thread. See the OpenMP specification for other standard adjustments and your compiler's manual for vendor-specific settings.</dd>
</dl> <h2>CONFIGURATION FILES</h2>
<p>GraphicsMagick uses a number of XML format configuration files:</p>
<dl> 
<dt><b>colors.mgk</b></dt> 
<dd>colors configuration file  <pre>  &lt;?xml version=&quot;1.0&quot;?&gt;
  &lt;colormap&gt;
    &lt;color name=&quot;AliceBlue&quot; red=&quot;240&quot; green=&quot;248&quot; blue=&quot;255&quot;
           compliance=&quot;SVG, X11, XPM&quot; /&gt;
  &lt;/colormap&gt;</pre> </dd> 
<dt><b>delegates.mgk</b></dt> 
<dd>delegates configuration file</dd> 
<dt><b>log.mgk</b></dt> 
<dd>logging configuration file  <pre>  &lt;?xml version=&quot;1.0&quot;?&gt;
  &lt;magicklog&gt;
    &lt;log events=&quot;None&quot; /&gt;
    &lt;log output=&quot;stdout&quot; /&gt;
    &lt;log filename=&quot;Magick-%d.log&quot; /&gt;
    &lt;log generations=&quot;3&quot; /&gt;
    &lt;log limit=&quot;2000&quot; /&gt;
    &lt;log format=&quot;%t %r %u %p %m/%f/%l/%d:\n  %e&quot;  /&gt;
  &lt;/magicklog&gt;</pre> </dd> 
<dt><b>modules.mgk</b></dt> 
<dd>loadable modules configuration file  <pre>  &lt;?xml version=&quot;1.0&quot;?&gt;
  &lt;modulemap&gt;
    &lt;module magick=&quot;8BIM&quot; name=&quot;META&quot; /&gt;
  &lt;/modulemap&gt;</pre> </dd> 
<dt><b>type.mgk</b></dt> 
<dd>master type (fonts) configuration file  <pre>  &lt;?xml version=&quot;1.0&quot;?&gt;
  &lt;typemap&gt;
    &lt;<b></b>include file=&quot;type-windows.mgk&quot; /&gt;
    &lt;type
      name=&quot;AvantGarde-Book&quot;
      fullname=&quot;AvantGarde Book&quot;
      family=&quot;AvantGarde&quot;
      foundry=&quot;URW&quot;
      weight=&quot;400&quot;
      style=&quot;normal&quot;
      stretch=&quot;normal&quot;
      format=&quot;type1&quot;
      metrics=&quot;/usr/local/share/ghostscript/fonts/a010013l.afm&quot;
      glyphs=&quot;/usr/local/share/ghostscript/fonts/a010013l.pfb&quot;
    /&gt;
  &lt;/typemap&gt;</pre> </dd>
</dl> <h2>GM ANIMATE</h2>
<p><b>Animate</b> displays a sequence of images on any workstation display running an X server. <b>animate</b> first determines the hardware capabilities of the workstation. If the number of unique colors in an image is less than or equal to the number the workstation can support, the image is displayed in an X window. Otherwise the number of colors in the image is first reduced to match the color resolution of the workstation before it is displayed.</p>
<p>This means that a continuous-tone 24 bits-per-pixel image can display on a 8 bit pseudo-color device or monochrome device. In most instances the reduced color image closely resembles the original. Alternatively, a monochrome or pseudo-color image sequence can display on a continuous-tone 24 bits-per-pixel device.</p>
<p>To help prevent color flashing on X server visuals that have colormaps, <b>animate</b> creates a single colormap from the image sequence. This can be rather time consuming. You can speed this operation up by reducing the colors in the image before you &quot;animate&quot; them. Use <b>mogrify</b> to color reduce the images to a single colormap. See <b><a href="/docs/linux/man/1-mogrify/">mogrify</a>(1)</b> for details. Alternatively, you can use a Standard Colormap; or a static, direct, or true color visual. You can define a Standard Colormap with <i>xstdcmap</i>. See <b><a href="/docs/linux/man/1-xstdcmap/">xstdcmap</a>(1)</b> for details. This method is recommended for colormapped X server because it eliminates the need to compute a global colormap.</p> <h2>EXAMPLES</h2>
<p>To animate a set of images of a cockatoo, use:</p>

<pre>    gm animate cockatoo.*</pre>
<p>To animate a cockatoo image sequence while using the Standard Colormap <i>best</i>, use:</p>

<pre>    xstdcmap -best
    gm animate -map best cockatoo.*</pre>
<p>To animate an image of a cockatoo without a border centered on a backdrop, use:</p>

<pre>    gm animate +borderwidth -backdrop cockatoo.*</pre> <h2>OPTIONS</h2>
<p>For a more detailed description of each option, see Options, above.</p>

<dl> 
<dt><b>-authenticate <i>&lt;string&gt; </i></b></dt> 
<dd>decrypt image with this password</dd> 
<dt><b>-backdrop</b></dt> 
<dd>display the image centered on a backdrop.</dd> 
<dt><b>-background <i>&lt;color&gt; </i></b></dt> 
<dd>the background color</dd> 
<dt><b>-bordercolor <i>&lt;color&gt; </i></b></dt> 
<dd>the border color</dd> 
<dt><b>-borderwidth <i>&lt;geometry&gt; </i></b></dt> 
<dd>the border width</dd> 
<dt><b>-chop <i>&lt;width&gt;x&lt;height&gt;{+-}&lt;x&gt;{+-}&lt;y&gt;{%} </i></b></dt> 
<dd>remove pixels from the interior of an image</dd> 
<dt><b>-colormap <i>&lt;type&gt; </i></b></dt> 
<dd>define the colormap type</dd> 
<dt><b>-colors <i>&lt;value&gt; </i></b></dt> 
<dd>preferred number of colors in the image</dd> 
<dt><b>-colorspace <i>&lt;value&gt; </i></b></dt> 
<dd>the type of colorspace</dd> 
<dt><b>-crop <i>&lt;width&gt;x&lt;height&gt;{+-}&lt;x&gt;{+-}&lt;y&gt;{%} </i></b></dt> 
<dd>preferred size and location of the cropped image</dd> 
<dt><b>-debug <i>&lt;events&gt; </i></b></dt> 
<dd>enable debug printout</dd> 
<dt><b>-define <i>&lt;key&gt;{=&lt;value&gt;},... </i></b></dt> 
<dd>add coder/decoder specific options</dd> 
<dt><b>-delay <i>&lt;1/100ths of a second&gt; </i></b></dt> 
<dd>display the next image after pausing</dd> 
<dt><b>-density <i>&lt;width&gt;x&lt;height&gt; </i></b></dt> 
<dd>horizontal and vertical resolution in pixels of the image</dd> 
<dt><b>-depth <i>&lt;value&gt; </i></b></dt> 
<dd>depth of the image</dd> 
<dt><b>-display <i>&lt;host:display[.screen]&gt; </i></b></dt> 
<dd>specifies the X server to contact</dd> 
<dt><b>-dispose <i>&lt;method&gt; </i></b></dt> 
<dd>GIF disposal method</dd> 
<dt><b>-dither</b></dt> 
<dd>apply Floyd/Steinberg error diffusion to the image</dd> 
<dt><b>-font <i>&lt;name&gt; </i></b></dt> 
<dd>use this font when annotating the image with text</dd> 
<dt><b>-foreground <i>&lt;color&gt; </i></b></dt> 
<dd>define the foreground color</dd> 
<dt><b>-gamma <i>&lt;value&gt; </i></b></dt> 
<dd>level of gamma correction</dd> 
<dt><b>-geometry <i>&lt;width&gt;x&lt;height&gt;{+-}&lt;x&gt;{+-}&lt;y&gt;{%}{@}{!}{^}{&lt;}{&gt;} </i></b></dt> 
<dd>Specify dimension, offset, and resize options.</dd> 
<dt><b>-help</b></dt> 
<dd>print usage instructions</dd> 
<dt><b>-iconGeometry <i>&lt;geometry&gt; </i></b></dt> 
<dd>specify the icon geometry</dd> 
<dt><b>-iconic</b></dt> 
<dd>iconic animation</dd> 
<dt><b>-interlace <i>&lt;type&gt; </i></b></dt> 
<dd>the type of interlacing scheme</dd> 
<dt><b>-limit <i>&lt;type&gt; &lt;value&gt; </i></b></dt> 
<dd>Disk, File, Images, Map, Memory, Pixels, Width, Height, Read, Threads, or Write resource limit</dd> 
<dt><b>-log <i>&lt;string&gt; </i></b></dt> 
<dd>Specify format for debug log</dd> 
<dt><b>-map <i>&lt;type&gt; </i></b></dt> 
<dd>display image using this type.</dd> 
<dt><b>-matte</b></dt> 
<dd>store matte channel if the image has one</dd> 
<dt><b>-mattecolor <i>&lt;color&gt; </i></b></dt> 
<dd>specify the color to be used with the <b>-frame</b> option</dd> 
<dt><b>-monitor</b></dt> 
<dd>show progress indication</dd> 
<dt><b>-monochrome</b></dt> 
<dd>transform the image to black and white</dd> 
<dt><b>-name</b></dt> 
<dd>name an image</dd> 
<dt><b>-noop</b></dt> 
<dd>NOOP (no option)</dd> 
<dt><b>-pause <i>&lt;seconds&gt; </i></b></dt> 
<dd>pause between animation loops [animate]</dd> 
<dt><b>-remote</b></dt> 
<dd>perform a X11 remote operation</dd> 
<dt><b>-rotate <i>&lt;degrees&gt;{&lt;}{&gt;} </i></b></dt> 
<dd>rotate the image</dd> 
<dt><b>-sampling-factor <i>&lt;horizontal_factor&gt;x&lt;vertical_factor&gt; </i></b></dt> 
<dd>chroma subsampling factors</dd> 
<dt><b>-scenes <i>&lt;value-value&gt; </i></b></dt> 
<dd>range of image scene numbers to read</dd> 
<dt><b>-shared-memory</b></dt> 
<dd>use shared memory</dd> 
<dt><b>-size <i>&lt;width&gt;x&lt;height&gt;{+offset} </i></b></dt> 
<dd>width and height of the image</dd> 
<dt><b>-text-font <i>&lt;name&gt; </i></b></dt> 
<dd>font for writing fixed-width text</dd> 
<dt><b>-title <i>&lt;string&gt; </i></b></dt> 
<dd>assign title to displayed image [<i>animate, display, montage</i>]</dd> 
<dt><b>-treedepth <i>&lt;value&gt; </i></b></dt> 
<dd>tree depth for the color reduction algorithm</dd> 
<dt><b>-trim</b></dt> 
<dd>trim an image</dd> 
<dt><b>-type <i>&lt;type&gt; </i></b></dt> 
<dd>the image type</dd> 
<dt><b>-verbose</b></dt> 
<dd>print detailed information about the image</dd> 
<dt><b>-version</b></dt> 
<dd>print detailed GraphicsMagick version/build information</dd> 
<dt><b>-version</b></dt> 
<dd>print compact GNU-style GraphicsMagick version information</dd> 
<dt><b>-visual <i>&lt;type&gt; </i></b></dt> 
<dd>animate images using this X visual type</dd> 
<dt><b>-window <i>&lt;id&gt; </i></b></dt> 
<dd>make image the background of a window <p>For a more detailed description of each option, see Options, above.</p>  <p>Any option you specify on the command line remains in effect for the group of images following it, until the group is terminated by the appearance of any option or <b>-noop</b>. For example, to animate three images, the first with 32 colors, the second with an unlimited number of colors, and the third with only 16 colors, use:</p>   <pre>    gm animate -colors 32 cockatoo.1 -noop cockatoo.2
             -colors 16 cockatoo.3</pre> <p><b>Animate</b> options can appear on the command line or in your X resources file. See <i>X(1)</i>. Options on the command line supersede values specified in your X resources file. Image filenames may appear in any order on the command line if the image format is <i>MIFF</i> (refer to <b>miff(5)</b> and the <b>scene</b> keyword is specified in the image. Otherwise the images will display in the order they appear on the command line.</p> </dd>
</dl> <h2>MOUSE BUTTONS</h2>
<p>Press any button to map or unmap the Command widget. See the next section for more information about the Command widget.</p> <h2>COMMAND WIDGET</h2>
<p>The Command widget lists a number of sub-menus and commands. They are</p>
<p> <br/> <b>Animate</b></p>
<p> <br/> Open <br/> Play <br/> Step <br/> Repeat <br/> Auto Reverse</p>
<p> <br/> <b>Speed</b></p>
<p> <br/> Faster <br/> Slower</p>
<p> <br/> <b>Direction</b></p>
<p> <br/> Forward <br/> Reverse</p>
<p> <br/> <b>Image Info</b> <br/> <b>Help</b> <br/> <b>Quit</b></p>

<p>Menu items with a indented triangle have a sub-menu. They are represented above as the indented items. To access a sub-menu item, move the pointer to the appropriate menu and press a button and drag. When you find the desired sub-menu item, release the button and the command is executed. Move the pointer away from the sub-menu if you decide not to execute a particular command.</p> <h2>KEYBOARD ACCELERATORS</h2><p> <br/> <b><b>Ctl+O</b></b> <br/> <br/> <br/> Press to load an image from a file. <br/> <br/> <b><b>space</b></b> <br/> <br/> <br/> Press to display the next image in the sequence. <br/> <br/> <b><b>&lt;</b></b> <br/> <br/> <br/> Press to speed-up the display of the images. Refer to <b>-delay</b> for more information. <br/> <br/> <b><b>&gt;</b></b> <br/> <br/> <br/> Press to slow the display of the images. Refer to <b>-delay</b> for more information. <br/> <br/> <b><b>?</b></b> <br/> <br/> <br/> Press to display information about the image. Press any key or button to erase the information. <br/> <br/> This information is printed: image name; image size; and the total number of unique colors in the image. <br/> <br/> <b><b>F1</b></b> <br/> <br/> <br/> Press to display helpful information about <b><a href="/docs/linux/man/1-animate/">animate</a>(1)</b>. <br/> <br/> <b><b>Ctl-q</b></b> <br/> <br/> <br/> Press to discard all images and exit program. <br/>
</p>
 <h2>X RESOURCES</h2>
<p><b>Animate</b> options can appear on the command line or in your X resource file. Options on the command line supersede values specified in your X resource file. See <b>X(1)</b> for more information on X resources.</p>
<p>All <b>animate</b> options have a corresponding X resource. In addition, the <b>animate</b> program uses the following X resources: <br/>
</p>
<p> <br/> <b><b>background</b> <b>(</b><i>class</i> <b>Background)</b></b> <br/> <br/> <br/>
</p>
<p>Specifies the preferred color to use for the Image window background. The default is #ccc. <br/> <br/> <b><b>borderColor</b> <b>(</b><i>class</i> <b>BorderColor)</b></b> <br/> <br/> <br/>
</p>
<p>Specifies the preferred color to use for the Image window border. The default is #ccc. <br/> <br/> <b><b>borderWidth</b> <b>(</b><i>class</i> <b>BorderWidth)</b></b> <br/> <br/> <br/>
</p>
<p>Specifies the width in pixels of the Image window border. The default is 2. <br/> <br/> <b><b>font</b> <b>(</b><i>class</i> <b>Font</b> <b>or</b> <b>FontList)</b></b> <br/> <br/> <br/>
</p>
<p>Specifies the name of the preferred font to use in normal formatted text. The default is 14 point <i>Helvetica</i>. <br/> <br/> <b><b>foreground</b> <b>(</b><i>class</i> <b>Foreground)</b></b> <br/> <br/> <br/>
</p>
<p>Specifies the preferred color to use for text within the Image window. The default is black. <br/> <br/> <b><b>geometry</b> <b>(</b><i>class</i> <b>geometry)</b></b> <br/> <br/> <br/>
</p>
<p>Specifies the preferred size and position of the image window. It is not necessarily obeyed by all window managers. Offsets, if present, are handled in <i>X(1)</i> style. A negative x offset is measured from the right edge of the screen to the right edge of the icon, and a negative y offset is measured from the bottom edge of the screen to the bottom edge of the icon. <br/> <br/> <b><b>iconGeometry</b> <b>(</b><i>class</i> <b>IconGeometry)</b></b> <br/> <br/> <br/>
</p>
<p>Specifies the preferred size and position of the application when iconified. It is not necessarily obeyed by all window managers. Offsets, if present, are handled in the same manner as in class Geometry. <br/> <br/> <b><b>iconic</b> <b>(</b><i>class</i> <b>Iconic)</b></b> <br/> <br/> <br/>
</p>
<p>This resource indicates that you would prefer that the application's windows initially not be visible as if the windows had be immediately iconified by you. Window managers may choose not to honor the application's request. <br/> <br/> <b><b>matteColor</b> <b>(</b><i>class</i> <b>MatteColor)</b></b> <br/> <br/> <br/>
</p>
<p>Specify the color of windows. It is used for the backgrounds of windows, menus, and notices. A 3D effect is achieved by using highlight and shadow colors derived from this color. Default value: #ddd. <br/> <br/> <b><b>name</b> <b>(</b><i>class</i> <b>Name)</b></b> <br/> <br/> <br/>
</p>
<p>This resource specifies the name under which resources for the application should be found. This resource is useful in shell aliases to distinguish between invocations of an application, without resorting to creating links to alter the executable file name. The default is the application name. <br/> <br/> <b><b>sharedMemory</b> <b>(</b><i>class</i> <b>SharedMemory)</b></b> <br/> <br/> <br/>
</p>
<p>This resource specifies whether animate should attempt use shared memory for pixmaps. ImageMagick must be compiled with shared memory support, and the display must support the MIT-SHM extension. Otherwise, this resource is ignored. The default is True. <br/> <br/> <b><b>text_font</b> <b>(</b><i>class</i> <b>textFont)</b></b> <br/> <br/> <br/>
</p>
<p>Specifies the name of the preferred font to use in fixed (typewriter style) formatted text. The default is 14 point <i>Courier</i>. <br/> <br/> <b><b>title</b> <b>(</b><i>class</i> <b>Title)</b></b> <br/> <br/> <br/>
</p>
<p>This resource specifies the title to be used for the Image window. This information is sometimes used by a window manager to provide some sort of header identifying the window. The default is the image file name. <br/>
</p>
  <h2>DESCRIPTION</h2>
<p><b>batch</b> executes an arbitrary number of the utility commands (e.g. <b>convert</b>) in the form of a simple linear batch script in order to improve execution efficiency, and/or to allow use as a subordinate co-process under the control of an arbitrary script or program.</p> <h2>EXAMPLES</h2><p> To drive <b>'gm batch'</b> using a shell script (or a program written in any language), have the script/program send commands to 'gm batch' via its standard input. Specify that standard input should be used by using <b>'-'</b> as the file name. The following example converts all files matching '*.jpg' to TIFF format while rotating each file by 90 degrees and stripping all embedded profiles. The shell script syntax is standard Unix shell:</p>

<pre>  for file in *.jpg
  do
    outfile=`basename $file .jpg`.tiff
    echo convert -verbose &quot;'$file'&quot; -rotate 90 \
    +profile &quot;'*'&quot; &quot;'$outfile'&quot;
  done | gm batch -echo on -feedback on -</pre>
<p>We can accomplish the same as the previous example by putting all the commands in a text file and then specifying the name of the text file as the script to execute:</p>

<pre>  for file in *.jpg
  do
    outfile=`basename $file .jpg`.tiff
    echo convert -verbose &quot;'$file'&quot; -rotate 90 \
    +profile &quot;'*'&quot; &quot;'$outfile'&quot;
  done &gt; script.txt
  gm batch -echo on -feedback on script.txt</pre> <h2>OPTIONS</h2>
<p>Options are processed from left to right and must appear before any filename argument.</p>
<dl> 
<dt><b>-echo <i>on|off </i></b></dt> 
<dd>command echo on or off <p>Specify <b>on</b> to enable echoing commands to standard output as they are read or <b>off</b> to disable. The default is <b>off</b>.</p> </dd> 
<dt><b>-escape <i>unix|windows </i></b></dt> 
<dd>Parse using unix or windows syntax <p>Commands must be parsed from the input stream and escaping needs to be used to protect spaces or quoting characters in the input. Specify <b>unix</b> to use unix-style command line parsing or <b>windows</b> for Microsoft Windows command shell style parsing. The default depends on if the software is compiled for Microsoft Windows or for a Unix-type system (including Cygwin on Microsoft Windows). It is recommended to use unix syntax because it is more powerful and more portable.</p> </dd> 
<dt><b>-fail <i>text </i></b></dt> 
<dd>text to print if a command fails <p>When feedback is enabled, this specifies the text to print when the command fails. The default text is <b>FAIL</b>.</p> </dd> 
<dt><b>-feedback <i>on|off </i></b></dt> 
<dd>enable error feedback <p>Print text (see -pass and -fail options) feedback after each command to indicate the result, the default is <b>off</b>.</p> </dd> 
<dt><b>-help</b></dt> 
<dd> <p>Prints batch command help.</p> </dd> 
<dt><b>-pass <i>text </i></b></dt> 
<dd>text to print if a command passes <p>When feedback is enabled, this specifies the text to print when the command passes. The default text is <b>PASS</b>.</p> </dd> 
<dt><b>-prompt <i>text </i></b></dt> 
<dd>Prompt text to use for command line <p>If no filename argument was specified, a simple command prompt appears where you may enter GraphicsMagick commands. The default prompt is <b>GM&gt;</b>. Use this option to change the prompt to something else.</p> </dd> 
<dt><b>-stop-on-error <i>on|off </i></b></dt> 
<dd>Specify if command processing stops on error <p>Normally command processing continues if a command encounters an error. Specify <b>-stop-on-error on</b> to cause processing to quit immediately on error.</p> </dd>
</dl>  <h2>DESCRIPTION</h2>
<p><b>benchmark</b> executes an arbitrary <b>gm</b> utility command (e.g. <b>convert</b>) for one or more loops, and/or a specified execution time, and reports many execution metrics. For builds using OpenMP, a mode is provided to execute the benchmark with an increasing number of threads and provide a report of speedup and multi-thread execution efficiency. If <b>benchmark</b> is used to execute a command without any additional benchmark options, then the command is run once.</p> <h2>EXAMPLES</h2>
<p>To obtain benchmark information for a single execution of a command:</p>

<pre>    gm benchmark convert input.ppm -gaussian 0x1 output.ppm</pre><p>To obtain benchmark information from 100 iterations of the command:</p>
<pre>    gm benchmark -iterations 100 convert input.ppm \
      -gaussian 0x1 output.ppm</pre><p>To obtain benchmark information by iterating the command until a specified amount of time (in seconds) has been consumed:</p>
<pre>    gm benchmark -duration 30 convert input.ppm \
      -gaussian 0x1 output.ppm</pre><p>To obtain a full performance report with an increasing number of threads (1-32 threads, stepping the number of threads by four each time):</p>
<pre>    gm benchmark -duration 3 -stepthreads 4 convert \
      input.ppm -gaussian 0x2 output.ppm</pre><p>Here is the interpretation of the output:</p><p> <br/> <b>threads</b> - number of threads used. <br/> <b>iter</b> - number of command iterations executed. <br/> <b>user</b> - total user time consumed. <br/> <b>total</b> - total elapsed time consumed. <br/> <b>iter/s</b> - number of command iterations per second. <br/> <b>iter/cpu</b> - amount of CPU time consumed per iteration. <br/> <b>speedup</b> - speedup compared with one thread. <br/> <b>karp-flatt</b> - Karp-Flatt measure of speedup efficiency.</p>
<p><i>Please note that the reported &quot;speedup&quot; is based on the</i> <i>execution time of just one thread. A preliminary warm-up pass is used</i> <i>before timing the first loop in order to ensure that the CPU is</i> <i>brought out of power-saving modes and that system caches are warmed</i> <i>up. Most modern CPUs provide a &quot;turbo&quot; mode where the CPU clock speed</i> <i>is increased (e.g. by a factor of two) when only one or two cores are</i> <i>active. If the CPU grows excessively hot (due to insufficient</i> <i>cooling), then it may dial back its clock rates as a form of thermal</i> <i>management. These factors result in an under-reporting of speedup</i> <i>compared to if &quot;turbo&quot; mode was disabled and the CPU does not need to</i> <i>worry about thermal management. The </i><b>powertop</b><i> utility available</i> <i>under Linux and Solaris provides a way to observe CPU core clock rates</i> <i>while a benchmark is running.</i><b></b></p> <h2>OPTIONS</h2><p> Options are processed from left to right and must appear before any argument.</p>
<dl> 
<dt><b>-duration <i>duration </i></b></dt> 
<dd>duration to run benchmark Specify the number of seconds to run the benchmark. The command is executed repeatedly until the specified amount of time has elapsed.</dd> 
<dt><b>-help</b></dt> 
<dd> <p>Prints benchmark command help.</p> </dd> 
<dt><b>-iterations <i>loops </i></b></dt> 
<dd>number of command iterations Specify the number of iterations to run the benchmark. The command is executed repeatedly until the specified number of iterations has been reached.</dd> 
<dt><b>-rawcsv</b></dt> 
<dd>Print results in CSV format Print results in a comma-separated value (CSV) format which is easy to parse for plotting or importing into a spreadsheet or database. The values reported are <b>threads</b>, <b>iterations</b>, <b>user_time</b>, and <b>elapsed_time</b>.</dd> 
<dt><b>-stepthreads <i>step </i></b></dt> 
<dd>execute a per-thread benchmark ramp <br/> Execute a per-thread benchmark ramp, incrementing the number of threads at each step by the specified value. The maximum number of threads is taken from the standard OMP_NUM_THREADS environment variable.</dd>
</dl> <h2>GM COMPARE</h2>
<p><b>compare</b> compares two similar images using a specified statistical method (see <b>-metric</b>) and/or by writing a difference image (<b>-file</b>), with the altered pixels annotated using a specified method (see <b>-highlight-style</b>) and color (see <b>-highlight-color</b>). <i>Reference-image</i> is the original image and <i>compare-image</i> is the (possibly) altered version, which should have the same dimensions as <i>reference-image</i>.</p> <h2>EXAMPLES</h2>
<p>To compare two images using Mean Square Error (MSE) statistical analysis use:</p>

<pre>    gm compare -metric mse original.miff compare.miff</pre>
<p>To create an annotated difference image use:</p>

<pre>    gm compare -highlight-style assign -highlight-color purple \
      -file diff.miff original.miff compare.miff</pre> <h2>OPTIONS</h2>
<p>Options are processed in command line order. Any option you specify on the command line remains in effect only for the image that follows. All options are reset to their default values after each image is read.</p>
<p>For a more detailed description of each option, see Options, above.</p>

<dl> 
<dt><b>-authenticate <i>&lt;string&gt; </i></b></dt> 
<dd>decrypt image with this password</dd> 
<dt><b>-auto-orient</b></dt> 
<dd>orient (rotate) image so it is upright</dd> 
<dt><b>-colorspace <i>&lt;value&gt; </i></b></dt> 
<dd>the type of colorspace</dd> 
<dt><b>-compress <i>&lt;type&gt; </i></b></dt> 
<dd>the type of image compression</dd> 
<dt><b>-debug <i>&lt;events&gt; </i></b></dt> 
<dd>enable debug printout</dd> 
<dt><b>-define <i>&lt;key&gt;{=&lt;value&gt;},... </i></b></dt> 
<dd>add coder/decoder specific options</dd> 
<dt><b>-density <i>&lt;width&gt;x&lt;height&gt; </i></b></dt> 
<dd>horizontal and vertical resolution in pixels of the image</dd> 
<dt><b>-depth <i>&lt;value&gt; </i></b></dt> 
<dd>depth of the image</dd> 
<dt><b>-display <i>&lt;host:display[.screen]&gt; </i></b></dt> 
<dd>specifies the X server to contact</dd> 
<dt><b>-endian <i>&lt;type&gt; </i></b></dt> 
<dd>specify endianness (MSB, LSB, or Native) of image</dd> 
<dt><b>-file <i>&lt;filename&gt; </i></b></dt> 
<dd>write annotated difference image to file</dd> 
<dt><b>-help</b></dt> 
<dd>print usage instructions</dd> 
<dt><b>-highlight-color <i>&lt;color&gt; </i></b></dt> 
<dd>pixel annotation color</dd> 
<dt><b>-highlight-style <i>&lt;style&gt; </i></b></dt> 
<dd>pixel annotation style</dd> 
<dt><b>-interlace <i>&lt;type&gt; </i></b></dt> 
<dd>the type of interlacing scheme</dd> 
<dt><b>-limit <i>&lt;type&gt; &lt;value&gt; </i></b></dt> 
<dd>Disk, File, Images, Map, Memory, Pixels, Width, Height, Read, Threads, or Write resource limit</dd> 
<dt><b>-log <i>&lt;string&gt; </i></b></dt> 
<dd>Specify format for debug log</dd> 
<dt><b>-matte</b></dt> 
<dd>store matte channel if the image has one</dd> 
<dt><b>-maximum-error <i>&lt;limit&gt; </i></b></dt> 
<dd>specifies the maximum amount of total image error</dd> 
<dt><b>-metric <i>&lt;metric&gt; </i></b></dt> 
<dd>comparison metric (MAE, MSE, PAE, PSNR, RMSE)</dd> 
<dt><b>-monitor</b></dt> 
<dd>show progress indication</dd> 
<dt><b>-sampling-factor <i>&lt;horizontal_factor&gt;x&lt;vertical_factor&gt; </i></b></dt> 
<dd>chroma subsampling factors</dd> 
<dt><b>-size <i>&lt;width&gt;x&lt;height&gt;{+offset} </i></b></dt> 
<dd>width and height of the image</dd> 
<dt><b>-type <i>&lt;type&gt; </i></b></dt> 
<dd>the image type</dd> 
<dt><b>-verbose</b></dt> 
<dd>print detailed information about the image</dd> 
<dt><b>-version</b></dt> 
<dd>print detailed GraphicsMagick version/build information</dd> 
<dt><b>-version</b></dt> 
<dd>print compact GNU-style GraphicsMagick version information <p>For a more detailed description of each option, see Options, above.</p>  </dd>
</dl> <h2>GM COMPOSITE</h2>
<p><b>composite</b> composites (combines) images to create new images. <i>base-image</i> is the base image and <i>change-image</i> contains the changes. <i>ouput-image</i> is the result, and normally has the same dimensions as <i>base-image</i>.</p>

<p>The optional <i>mask-image</i> can be used to provide opacity information for <i>change-image</i> when it has none or if you want a different mask. A mask image is typically grayscale and the same size as <b>base-image</b>. If <i>mask-image</i> is not grayscale, it is converted to grayscale and the resulting intensities are used as opacity information.</p> <h2>EXAMPLES</h2>
<p>To composite an image of a cockatoo with a perch, use:</p>

<pre>    gm composite cockatoo.miff perch.ras composite.miff</pre>
<p>To compute the difference between images in a series, use:</p>

<pre>    gm composite -compose difference series.2 series.1
              difference.miff</pre>
<p>To composite an image of a cockatoo with a perch starting at location (100,150), use:</p>

<pre>    gm composite -geometry +100+150 cockatoo.miff
              perch.ras composite.miff</pre>
<p>To tile a logo across your image of a cockatoo, use</p>

<pre>    gm convert +shade 30x60 cockatoo.miff mask.miff
    gm composite -compose bumpmap -tile logo.png
              cockatoo.miff mask.miff composite.miff</pre>
<p>To composite a red, green, and blue color plane into a single composite image, try</p>

<pre>    gm composite -compose CopyGreen green.png red.png
              red-green.png
    gm composite -compose CopyBlue blue.png red-green.png 
              gm composite.png</pre> <h2>OPTIONS</h2>
<p>Options are processed in command line order. Any option you specify on the command line remains in effect only for the image that follows. All options are reset to their default values after each image is read.</p>
<p>For a more detailed description of each option, see Options, above.</p>

<dl> 
<dt><b>-authenticate <i>&lt;string&gt; </i></b></dt> 
<dd>decrypt image with this password</dd> 
<dt><b>-background <i>&lt;color&gt; </i></b></dt> 
<dd>the background color</dd> 
<dt><b>-blue-primary <i>&lt;x&gt;,&lt;y&gt; </i></b></dt> 
<dd>blue chromaticity primary point</dd> 
<dt><b>-colors <i>&lt;value&gt; </i></b></dt> 
<dd>preferred number of colors in the image</dd> 
<dt><b>-colorspace <i>&lt;value&gt; </i></b></dt> 
<dd>the type of colorspace</dd> 
<dt><b>-comment <i>&lt;string&gt; </i></b></dt> 
<dd>annotate an image with a comment</dd> 
<dt><b>-compose <i>&lt;operator&gt; </i></b></dt> 
<dd>the type of image composition</dd> 
<dt><b>-compress <i>&lt;type&gt; </i></b></dt> 
<dd>the type of image compression</dd> 
<dt><b>-debug <i>&lt;events&gt; </i></b></dt> 
<dd>enable debug printout</dd> 
<dt><b>-define <i>&lt;key&gt;{=&lt;value&gt;},... </i></b></dt> 
<dd>add coder/decoder specific options</dd> 
<dt><b>-density <i>&lt;width&gt;x&lt;height&gt; </i></b></dt> 
<dd>horizontal and vertical resolution in pixels of the image</dd> 
<dt><b>-depth <i>&lt;value&gt; </i></b></dt> 
<dd>depth of the image</dd> 
<dt><b>-displace <i>&lt;horizontal scale&gt;x&lt;vertical scale&gt; </i></b></dt> 
<dd>shift image pixels as defined by a displacement map</dd> 
<dt><b>-display <i>&lt;host:display[.screen]&gt; </i></b></dt> 
<dd>specifies the X server to contact</dd> 
<dt><b>-dispose <i>&lt;method&gt; </i></b></dt> 
<dd>GIF disposal method</dd> 
<dt><b>-dissolve <i>&lt;percent&gt; </i></b></dt> 
<dd>dissolve an image into another by the given percent</dd> 
<dt><b>-dither</b></dt> 
<dd>apply Floyd/Steinberg error diffusion to the image</dd> 
<dt><b>-encoding <i>&lt;type&gt; </i></b></dt> 
<dd>specify the text encoding</dd> 
<dt><b>-endian <i>&lt;type&gt; </i></b></dt> 
<dd>specify endianness (MSB, LSB, or Native) of image</dd> 
<dt><b>-filter <i>&lt;type&gt; </i></b></dt> 
<dd>use this type of filter when resizing an image</dd> 
<dt><b>-font <i>&lt;name&gt; </i></b></dt> 
<dd>use this font when annotating the image with text</dd> 
<dt><b>-geometry <i>&lt;width&gt;x&lt;height&gt;{+-}&lt;x&gt;{+-}&lt;y&gt;{%}{@}{!}{^}{&lt;}{&gt;} </i></b></dt> 
<dd>Specify dimension, offset, and resize options.</dd> 
<dt><b>-gravity <i>&lt;type&gt; </i></b></dt> 
<dd>direction primitive gravitates to when annotating the image.</dd> 
<dt><b>-green-primary <i>&lt;x&gt;,&lt;y&gt; </i></b></dt> 
<dd>green chromaticity primary point</dd> 
<dt><b>-help</b></dt> 
<dd>print usage instructions</dd> 
<dt><b>-interlace <i>&lt;type&gt; </i></b></dt> 
<dd>the type of interlacing scheme</dd> 
<dt><b>-label <i>&lt;name&gt; </i></b></dt> 
<dd>assign a label to an image</dd> 
<dt><b>-limit <i>&lt;type&gt; &lt;value&gt; </i></b></dt> 
<dd>Disk, File, Images, Map, Memory, Pixels, Width, Height, Read, Threads, or Write resource limit</dd> 
<dt><b>-log <i>&lt;string&gt; </i></b></dt> 
<dd>Specify format for debug log</dd> 
<dt><b>-matte</b></dt> 
<dd>store matte channel if the image has one</dd> 
<dt><b>-monitor</b></dt> 
<dd>show progress indication</dd> 
<dt><b>-monochrome</b></dt> 
<dd>transform the image to black and white</dd> 
<dt><b>-negate</b></dt> 
<dd>replace every pixel with its complementary color</dd> 
<dt><b>-page <i>&lt;width&gt;x&lt;height&gt;{+-}&lt;x&gt;{+-}&lt;y&gt;{%}{!}{&lt;}{&gt;} </i></b></dt> 
<dd>size and location of an image canvas</dd> 
<dt><b>-profile <i>&lt;filename&gt; </i></b></dt> 
<dd>add ICM, IPTC, or generic profile to image</dd> 
<dt><b>-quality <i>&lt;value&gt; </i></b></dt> 
<dd>JPEG/MIFF/PNG/TIFF compression level</dd> 
<dt><b>-recolor <i>&lt;matrix&gt; </i></b></dt> 
<dd>apply a color translation matrix to image channels</dd> 
<dt><b>-red-primary <i>&lt;x&gt;,&lt;y&gt; </i></b></dt> 
<dd>red chromaticity primary point</dd> 
<dt><b>-render</b></dt> 
<dd>render vector operations</dd> 
<dt><b>-repage <i> &lt;width&gt;x&lt;height&gt;+xoff+yoff[!] </i></b></dt> 
<dd>Adjust image page offsets</dd> 
<dt><b>-resize <i>&lt;width&gt;x&lt;height&gt;{%}{@}{!}{&lt;}{&gt;} </i></b></dt> 
<dd>resize an image</dd> 
<dt><b>-rotate <i>&lt;degrees&gt;{&lt;}{&gt;} </i></b></dt> 
<dd>rotate the image</dd> 
<dt><b>-sampling-factor <i>&lt;horizontal_factor&gt;x&lt;vertical_factor&gt; </i></b></dt> 
<dd>chroma subsampling factors</dd> 
<dt><b>-scene <i>&lt;value&gt; </i></b></dt> 
<dd>set scene number</dd> 
<dt><b>-set <i>&lt;attribute&gt; &lt;value&gt; </i></b></dt> 
<dd>set an image attribute</dd> 
<dt><b>+set <i>&lt;attribute&gt; </i></b></dt> 
<dd>unset an image attribute</dd> 
<dt><b>-sharpen <i>&lt;radius&gt;{x&lt;sigma&gt;} </i></b></dt> 
<dd>sharpen the image</dd> 
<dt><b>-size <i>&lt;width&gt;x&lt;height&gt;{+offset} </i></b></dt> 
<dd>width and height of the image</dd> 
<dt><b>-stegano <i>&lt;offset&gt; </i></b></dt> 
<dd>hide watermark within an image</dd> 
<dt><b>-stereo</b></dt> 
<dd>composite two images to create a stereo anaglyph</dd> 
<dt><b>-strip</b></dt> 
<dd>remove all profiles and text attributes from the image</dd> 
<dt><b>-thumbnail <i>&lt;width&gt;x&lt;height&gt;{%}{@}{!}{&lt;}{&gt;} </i></b></dt> 
<dd>resize an image (quickly)</dd> 
<dt><b>-treedepth <i>&lt;value&gt; </i></b></dt> 
<dd>tree depth for the color reduction algorithm</dd> 
<dt><b>-trim</b></dt> 
<dd>trim an image</dd> 
<dt><b>-type <i>&lt;type&gt; </i></b></dt> 
<dd>the image type</dd> 
<dt><b>-units <i>&lt;type&gt; </i></b></dt> 
<dd>the units of image resolution</dd> 
<dt><b>-unsharp <i>&lt;radius&gt;{x&lt;sigma&gt;}{+&lt;amount&gt;}{+&lt;threshold&gt;} </i></b></dt> 
<dd>sharpen the image with an unsharp mask operator</dd> 
<dt><b>-verbose</b></dt> 
<dd>print detailed information about the image</dd> 
<dt><b>-version</b></dt> 
<dd>print detailed GraphicsMagick version/build information</dd> 
<dt><b>-version</b></dt> 
<dd>print compact GNU-style GraphicsMagick version information</dd> 
<dt><b>-watermark <i>&lt;brightness&gt;x&lt;saturation&gt; </i></b></dt> 
<dd>percent brightness and saturation of a watermark</dd> 
<dt><b>-white-point <i>&lt;x&gt;,&lt;y&gt; </i></b></dt> 
<dd>chromaticity white point</dd> 
<dt><b>-write <i>&lt;filename&gt; </i></b></dt> 
<dd>write an intermediate image [<i>convert, composite</i>] <p>For a more detailed description of each option, see Options, above.</p>  </dd>
</dl> <h2>GM CONJURE</h2>
<p>The Magick scripting language (MSL) will primarily benefit those that want to accomplish custom image processing tasks but do not wish to program, or those that do not have access to a Perl interpreter or a compiler. The interpreter is called conjure and here is an example script:</p>

<pre>    &lt;?xml version=&quot;1.0&quot; encoding=&quot;UTF-8&quot;?&gt;
    &lt;image size=&quot;400x400&quot; &gt;
      &lt;read filename=&quot;image.gif&quot; /&gt;
      &lt;get width=&quot;base-width&quot; height=&quot;base-height&quot; /&gt;
      &lt;resize geometry=&quot;%[dimensions]&quot; /&gt;
      &lt;get width=&quot;width&quot; height=&quot;height&quot; /&gt;
      &lt;print output=
        &quot;Image sized from %[base-width]x%[base-height]
         to %[width]x%[height].\n&quot; /&gt;
      &lt;write filename=&quot;image.png&quot; /&gt;
    &lt;/image&gt;</pre>
<p>invoked with</p>

<pre>    gm conjure -dimensions 400x400 incantation.msl</pre>
<p>All operations will closely follow the key/value pairs defined in PerlMagick, unless otherwise noted.</p> <h2>OPTIONS</h2>
<p>Options are processed in command line order. Any option you specify on the command line remains in effect until it is explicitly changed by specifying the option again with a different effect, or if it is changed by a statement in the scripting language.</p>
<p>You can define your own keyword/value pairs on the command line. The script can then use this information when setting values by including %[keyword] in the string. For example, if you included &quot;-dimensions 400x400&quot; on the command line, as illustrated above, then any string containing &quot;%[dimensions]&quot; would have 400x400 substituted. The &quot;%[string]&quot; can be used either an entire string, such as geometry=&quot;%[dimensions]&quot; or as a part of a string such as filename=&quot;%[basename].png&quot;.</p>
<p>The keyword can be any string except for the following reserved strings (in any upper, lower, or mixed case variant): <b>debug</b>, <b>help</b>, and <b>verbose</b>, whose usage is described below.</p>
<p>The value can be any string. If either the keyword or the value contains white space or any symbols that have special meanings to your shell such as &quot;#&quot;, &quot;|&quot;, or &quot;%&quot;, enclose the string in quotation marks or use &quot;\&quot; to escape the white space and special symbols.</p>
<p>Keywords and values are case dependent. &quot;Key&quot;, &quot;key&quot;, and &quot;KEY&quot; would be three different keywords.</p>
<p>For a more detailed description of each option, see Options, above.</p>

<dl> 
<dt><b>-debug <i>&lt;events&gt; </i></b></dt> 
<dd>enable debug printout</dd> 
<dt><b>-define <i>&lt;key&gt;{=&lt;value&gt;},... </i></b></dt> 
<dd>add coder/decoder specific options</dd> 
<dt><b>-help</b></dt> 
<dd>print usage instructions</dd> 
<dt><b>-log <i>&lt;string&gt; </i></b></dt> 
<dd>Specify format for debug log</dd> 
<dt><b>-verbose</b></dt> 
<dd>print detailed information about the image</dd> 
<dt><b>-version</b></dt> 
<dd>print detailed GraphicsMagick version/build information</dd> 
<dt><b>-version</b></dt> 
<dd>print compact GNU-style GraphicsMagick version information</dd>
</dl> <h2>MAGICK SCRIPTING LANGUAGE</h2>
<p>The Magick Scripting Language (MSL) presently defines the following elements and their attributes: <br/>
</p>
<p> <br/> <b>&lt;image&gt;</b> <br/> <br/> <br/> background, color, id, size <br/> <br/>
</p>
<p>Define a new image object. <b>&lt;/image&gt;</b> destroys it. Because of this, if you wish to reference multiple &quot;subimages&quot; (aka pages or layers), you can embed one <b>image</b> element inside of another. For example:</p>

<pre>    &lt;image&gt;
    &lt;read filename=&quot;input.png&quot; /&gt;
    &lt;get width=&quot;base-width&quot; height=&quot;base-height&quot; /&gt;
    &lt;image height=&quot;base-height&quot; width=&quot;base-width&quot;&gt;
    &lt;image /&gt;
    &lt;write filename=&quot;output.mng&quot; /&gt;
    &lt;/image&gt;</pre>

<pre>    &lt;image size=&quot;400x400&quot; /&gt;</pre>
<p> <br/> <br/> <b>&lt;group&gt;</b> <br/> <br/> <br/>
</p>
<p>Define a new group of image objects. By default, images are only valid for the life of their <b>&lt;image&gt;</b>element.</p>

<pre>    &lt;image&gt;   -- creates the image
    .....     -- do stuff with it
    &lt;/image&gt;  -- dispose of the image</pre>

<p>However, in a group, all images in that group will stay around for the life of the group:</p>

<pre>    &lt;group&gt;                           -- start a group
        &lt;image&gt;                       -- create an image
        ....                          -- do stuff
        &lt;/image&gt;                      -- NOOP
        &lt;image&gt;                       -- create another image
        ....                          -- do more stuff
        &lt;/image&gt;                      -- NOOP
        &lt;write filename=&quot;image.mng&quot; /&gt;  -- output
    &lt;/group&gt;                          -- dispose of both images</pre>
<p> <br/> <br/> <b>&lt;read&gt;</b> <br/> <br/> <br/> <br/> filename <br/> <br/>
</p>
<p>Read a new image from a disk file.</p>

<pre>    &lt;read filename=&quot;image.gif&quot; /&gt;</pre>

<p>To read two images use</p>

<pre>    &lt;read filename=&quot;image.gif&quot; /&gt;
    &lt;read filename=&quot;image.png /&gt;</pre>
<p> <br/> <br/> <b>&lt;write&gt;</b> <br/> <br/> <br/> <br/> filename <br/> <br/> Write the image(s) to disk, either as a single multiple-image file or multiple ones if necessary.</p>

<pre>     &lt;write filename=image.tiff&quot; /&gt;</pre><p><br/>
<b>&lt;get&gt;</b>
<br/>
<br/> <br/>
Get any attribute recognized by PerlMagick's GetAttribute() and stores it as an image attribute for later use. Currently only <i>width</i> and <i>height</i> are supported.
<br/>
</p>

<pre>    &lt;get width=&quot;base-width&quot; height=&quot;base-height&quot; /&gt;
    &lt;print output=&quot;Image size is %[base-width]x%[base-height].\n&quot; /&gt;</pre>
<p> <br/> <br/> <b>&lt;set&gt;</b> <br/> <br/> <br/> background, bordercolor, clip-mask, colorspace, density, magick, mattecolor, opacity. Set an attribute recognized by PerlMagick's GetAttribute(). <br/> <br/> <b>&lt;profile&gt;</b> <br/> <br/> <br/> <br/> [profilename] <br/> <br/>
</p>
<p>Read one or more IPTC, ICC or generic profiles from file and assign to image</p>

<pre>    &lt;profile iptc=&quot;profile.iptc&quot; generic=&quot;generic.dat&quot; /&gt;</pre>

<p>To remove a specified profile use &quot;!&quot; as the filename eg</p>

<pre>    &lt;profile icm=&quot;!&quot; iptc=&quot;profile.iptc&quot; /&gt;</pre>
<p> <br/> <br/> <b>&lt;border&gt;</b> <br/> <br/> <br/> <br/> fill, geometry, height, width <br/> <br/> <b>&lt;blur&gt;</b> <br/> <br/> <br/> <br/> radius, sigma <br/> <br/> <b>&lt;charcoal&gt;</b> <br/> <br/> <br/> <br/> radius, sigma <br/> <br/> <b>&lt;chop&gt;</b> <br/> <br/> <br/> <br/> geometry, height, width, x, y <br/> <br/> <b>&lt;crop&gt;</b> <br/> <br/> <br/> <br/> geometry, height, width, x, y <br/> <br/> <b>&lt;composite&gt;</b> <br/> <br/> <br/> <br/> compose, geometry, gravity, image, x, y <br/> <br/>
</p>

<pre>    &lt;?xml version=&quot;1.0&quot; encoding=&quot;UTF-8&quot;?&gt;
    &lt;group&gt;
        &lt;image id=&quot;image_01&quot;&gt;
            &lt;read filename=&quot;cloud3.gif&quot;/&gt;
            &lt;resize geometry=&quot;250x90&quot;/&gt;
        &lt;/image&gt;
        &lt;image id=&quot;image_02&quot;&gt;
            &lt;read filename=&quot;cloud4.gif&quot;/&gt;
            &lt;resize geometry=&quot;190x100&quot;/&gt;
        &lt;/image&gt;
        &lt;image&gt;
            &lt;read filename=&quot;background.jpg&quot;/&gt;
            &lt;composite image=&quot;image_01&quot; geometry=&quot;+740+470&quot;/&gt;
            &lt;composite image=&quot;image_02&quot; geometry=&quot;+390+415&quot;/&gt;
        &lt;/image&gt;
        &lt;write filename=&quot;result.png&quot;/&gt;
    &lt;/group&gt;</pre>
<p> <br/> <br/> <b>&lt;despeckle&gt;</b> <br/> <br/> <br/> <b>&lt;emboss&gt;</b> <br/> <br/> <br/> <br/> radius, sigma <br/> <br/> <b>&lt;enhance&gt;</b> <br/> <br/> <br/> <b>&lt;equalize&gt;</b> <br/> <br/> <br/> <b>&lt;edge&gt;</b> <br/> <br/> <br/> <br/> radius <br/> <br/> <b>&lt;flip&gt;</b> <br/> <br/> <br/> <b>&lt;flop&gt;</b> <br/> <br/> <br/> <b>&lt;frame&gt;</b> <br/> <br/> <br/> <br/> fill, geometry, height, width, x, y, inner, outer <br/> <br/> <b>&lt;flatten&gt;</b> <br/> <br/> <br/> <b>&lt;get&gt;</b> <br/> <br/> <br/> <br/> height, width <br/> <br/> <b>&lt;gamma&gt;</b> <br/> <br/> <br/> <br/> red, green, blue <br/> <br/> <b>&lt;image&gt;</b> <br/> <br/> <br/> <br/> background, color, id, size <br/> <br/> <b>&lt;implode&gt;</b> <br/> <br/> <br/> <br/> amount <br/> <br/> <b>&lt;magnify&gt;</b> <br/> <br/> <br/> <b>&lt;minify&gt;</b> <br/> <br/> <br/> <b>&lt;medianfilter&gt;</b> <br/> <br/> <br/> <br/> radius <br/> <br/> <b>&lt;normalize&gt;</b> <br/> <br/> <br/> <b>&lt;oilpaint&gt;</b> <br/> <br/> <br/> <br/> radius <br/> <br/> <b>&lt;print&gt;</b> <br/> <br/> <br/> <br/> output <br/> <br/> <b>&lt;profile&gt;</b> <br/> <br/> <br/> <br/> [profilename] <br/> <br/> <b>&lt;read&gt;</b> <br/> <br/> <br/> <b>&lt;resize&gt;</b> <br/> <br/> <br/> <br/> blur, filter, geometry, height, width <br/> <br/> <b>&lt;roll&gt;</b> <br/> <br/> <br/> <br/> geometry, x, y <br/> <br/> <b>&lt;rotate&gt;</b> <br/> <br/> <br/> <br/> degrees <br/> <br/> <b>&lt;reducenoise&gt;</b> <br/> <br/> <br/> <br/> radius <br/> <br/> <b>&lt;sample&gt;</b> <br/> <br/> <br/> <br/> geometry, height, width <br/> <br/> <b>&lt;scale&gt;</b> <br/> <br/> <br/> <br/> geometry, height, width <br/> <br/> <b>&lt;sharpen&gt;</b> <br/> <br/> <br/> <br/> radius, sigma <br/> <br/> <b>&lt;shave&gt;</b> <br/> <br/> <br/> <br/> geometry, height, width <br/> <br/> <b>&lt;shear&gt;</b> <br/> <br/> <br/> <br/> x, y <br/> <br/> <b>&lt;solarize&gt;</b> <br/> <br/> <br/> <br/> threshold <br/> <br/> <b>&lt;spread&gt;</b> <br/> <br/> <br/> <br/> radius <br/> <br/> <b>&lt;stegano&gt;</b> <br/> <br/> <br/> <br/> image <br/> <br/> <b>&lt;stereo&gt;</b> <br/> <br/> <br/> <br/> image <br/> <br/> <b>&lt;swirl&gt;</b> <br/> <br/> <br/> <br/> degrees <br/> <br/> <b>&lt;texture&gt;</b> <br/> <br/> <br/> <br/> image <br/> <br/> <b>&lt;threshold&gt;</b> <br/> <br/> <br/> <br/> threshold <br/> <br/> <b>&lt;transparent&gt;</b> <br/> <br/> <br/> <br/> color <br/> <br/> <b>&lt;trim&gt;</b> <br/></p>
 <h2>GM CONVERT</h2>
<p><b>Convert</b> converts an input file using one image format to an output file with a differing image format. In addition, various types of image processing can be performed on the converted image during the conversion process. <b>Convert</b> recognizes the image formats listed in <i>GraphicsMagick(1)</i>.</p>
 <h2>EXAMPLES</h2>
<p>To make a thumbnail of a JPEG image, use:</p>

<pre>    gm convert -size 120x120 cockatoo.jpg -resize 120x120
            +profile &quot;*&quot; thumbnail.jpg</pre>
<p>In this example, '-size 120x120' gives a hint to the JPEG decoder that the image is going to be downscaled to 120x120, allowing it to run faster by avoiding returning full-resolution images to GraphicsMagick for the subsequent resizing operation. The ´-resize 120x120' specifies the desired dimensions of the output image. It will be scaled so its largest dimension is 120 pixels. The ´+profile &quot;*&quot;' removes any ICM, EXIF, IPTC, or other profiles that might be present in the input and aren't needed in the thumbnail.</p>
<p>To convert a <i>MIFF</i> image of a cockatoo to a SUN raster image, use:</p>

<pre>    gm convert cockatoo.miff sun:cockatoo.ras</pre>
<p>To convert a multi-page <i>PostScript</i> document to individual FAX pages, use:</p>

<pre>    gm convert -monochrome document.ps fax:page</pre>
<p>To convert a TIFF image to a <i>PostScript</i> A4 page with the image in the lower left-hand corner, use:</p>

<pre>    gm convert -page A4+0+0 image.tiff document.ps</pre>
<p>To convert a raw Gray image with a 128 byte header to a portable graymap, use:</p>

<pre>    gm convert -depth 8 -size 768x512+128 gray:raw
            image.pgm</pre>
<p>In this example, &quot;raw&quot; is the input file. Its format is &quot;gray&quot; and it has the dimensions and number of header bytes specified by the -size option and the sample depth specified by the -depth option. The output file is &quot;image.pgm&quot;. The suffix &quot;.pgm&quot; specifies its format.</p>
<p>To convert a Photo CD image to a TIFF image, use:</p>

<pre>    gm convert -size 1536x1024 img0009.pcd image.tiff
    gm convert img0009.pcd[4] image.tiff</pre>
<p>To create a visual image directory of all your JPEG images, use:</p>

<pre>    gm convert 'vid:*.jpg' directory.miff</pre>
<p>To annotate an image with blue text using font 12x24 at position (100,100), use:</p>

<pre>    gm convert -font helvetica -fill blue
            -draw &quot;text 100,100 Cockatoo&quot;
            bird.jpg bird.miff</pre>
<p>To tile a 640x480 image with a JPEG texture with bumps use:</p>

<pre>    gm convert -size 640x480 tile:bumps.jpg tiled.png</pre>
<p>To surround an icon with an ornamental border to use with Mosaic(1), use:</p>

<pre>    gm convert -mattecolor &quot;#697B8F&quot; -frame 6x6 bird.jpg
            icon.png</pre>
<p>To create a MNG animation from a DNA molecule sequence, use:</p>

<pre>    gm convert -delay 20 dna.* dna.mng</pre> <h2>OPTIONS</h2>
<p>Options are processed in command line order. Any option you specify on the command line remains in effect for the set of images that follows, until the set is terminated by the appearance of any option or <b>-noop</b>. Some options only affect the decoding of images and others only the encoding. The latter can appear after the final group of input images.</p>
<p>For a more detailed description of each option, see Options, above.</p>

<dl> 
<dt><b>-adjoin</b></dt> 
<dd>join images into a single multi-image file</dd> 
<dt><b>-affine <i>&lt;matrix&gt; </i></b></dt> 
<dd>drawing transform matrix</dd> 
<dt><b>-antialias</b></dt> 
<dd>remove pixel aliasing</dd> 
<dt><b>-append</b></dt> 
<dd>append a set of images</dd> 
<dt><b>-asc-cdl <i>&lt;spec&gt; </i></b></dt> 
<dd>apply ASC CDL color transform</dd> 
<dt><b>-authenticate <i>&lt;string&gt; </i></b></dt> 
<dd>decrypt image with this password</dd> 
<dt><b>-auto-orient</b></dt> 
<dd>orient (rotate) image so it is upright</dd> 
<dt><b>-average</b></dt> 
<dd>average a set of images</dd> 
<dt><b>-background <i>&lt;color&gt; </i></b></dt> 
<dd>the background color</dd> 
<dt><b>-black-threshold <i>red[,green][,blue][,opacity] </i></b></dt> 
<dd>pixels below the threshold become black</dd> 
<dt><b>-blue-primary <i>&lt;x&gt;,&lt;y&gt; </i></b></dt> 
<dd>blue chromaticity primary point</dd> 
<dt><b>-blur <i>&lt;radius&gt;{x&lt;sigma&gt;} </i></b></dt> 
<dd>blur the image with a Gaussian operator</dd> 
<dt><b>-border <i>&lt;width&gt;x&lt;height&gt; </i></b></dt> 
<dd>surround the image with a border of color</dd> 
<dt><b>-bordercolor <i>&lt;color&gt; </i></b></dt> 
<dd>the border color</dd> 
<dt><b>-box <i>&lt;color&gt; </i></b></dt> 
<dd>set the color of the annotation bounding box</dd> 
<dt><b>-channel <i>&lt;type&gt; </i></b></dt> 
<dd>the type of channel</dd> 
<dt><b>-charcoal <i>&lt;factor&gt; </i></b></dt> 
<dd>simulate a charcoal drawing</dd> 
<dt><b>-chop <i>&lt;width&gt;x&lt;height&gt;{+-}&lt;x&gt;{+-}&lt;y&gt;{%} </i></b></dt> 
<dd>remove pixels from the interior of an image</dd> 
<dt><b>-clip</b></dt> 
<dd>apply the clipping path, if one is present</dd> 
<dt><b>-coalesce</b></dt> 
<dd>merge a sequence of images</dd> 
<dt><b>-colorize <i>&lt;value&gt; </i></b></dt> 
<dd>colorize the image with the pen color</dd> 
<dt><b>-colors <i>&lt;value&gt; </i></b></dt> 
<dd>preferred number of colors in the image</dd> 
<dt><b>-colorspace <i>&lt;value&gt; </i></b></dt> 
<dd>the type of colorspace</dd> 
<dt><b>-comment <i>&lt;string&gt; </i></b></dt> 
<dd>annotate an image with a comment</dd> 
<dt><b>-compose <i>&lt;operator&gt; </i></b></dt> 
<dd>the type of image composition</dd> 
<dt><b>-compress <i>&lt;type&gt; </i></b></dt> 
<dd>the type of image compression</dd> 
<dt><b>-contrast</b></dt> 
<dd>enhance or reduce the image contrast</dd> 
<dt><b>-convolve <i>&lt;kernel&gt; </i></b></dt> 
<dd>convolve image with the specified convolution kernel</dd> 
<dt><b>-crop <i>&lt;width&gt;x&lt;height&gt;{+-}&lt;x&gt;{+-}&lt;y&gt;{%} </i></b></dt> 
<dd>preferred size and location of the cropped image</dd> 
<dt><b>-cycle <i>&lt;amount&gt; </i></b></dt> 
<dd>displace image colormap by amount</dd> 
<dt><b>-debug <i>&lt;events&gt; </i></b></dt> 
<dd>enable debug printout</dd> 
<dt><b>-deconstruct</b></dt> 
<dd>break down an image sequence into constituent parts</dd> 
<dt><b>-define <i>&lt;key&gt;{=&lt;value&gt;},... </i></b></dt> 
<dd>add coder/decoder specific options</dd> 
<dt><b>-delay <i>&lt;1/100ths of a second&gt; </i></b></dt> 
<dd>display the next image after pausing</dd> 
<dt><b>-density <i>&lt;width&gt;x&lt;height&gt; </i></b></dt> 
<dd>horizontal and vertical resolution in pixels of the image</dd> 
<dt><b>-depth <i>&lt;value&gt; </i></b></dt> 
<dd>depth of the image</dd> 
<dt><b>-despeckle</b></dt> 
<dd>reduce the speckles within an image</dd> 
<dt><b>-display <i>&lt;host:display[.screen]&gt; </i></b></dt> 
<dd>specifies the X server to contact</dd> 
<dt><b>-dispose <i>&lt;method&gt; </i></b></dt> 
<dd>GIF disposal method</dd> 
<dt><b>-dither</b></dt> 
<dd>apply Floyd/Steinberg error diffusion to the image</dd> 
<dt><b>-draw <i>&lt;string&gt; </i></b></dt> 
<dd>annotate an image with one or more graphic primitives</dd> 
<dt><b>-edge <i>&lt;radius&gt; </i></b></dt> 
<dd>detect edges within an image</dd> 
<dt><b>-emboss <i>&lt;radius&gt; </i></b></dt> 
<dd>emboss an image</dd> 
<dt><b>-encoding <i>&lt;type&gt; </i></b></dt> 
<dd>specify the text encoding</dd> 
<dt><b>-endian <i>&lt;type&gt; </i></b></dt> 
<dd>specify endianness (MSB, LSB, or Native) of image</dd> 
<dt><b>-enhance</b></dt> 
<dd>apply a digital filter to enhance a noisy image</dd> 
<dt><b>-equalize</b></dt> 
<dd>perform histogram equalization to the image</dd> 
<dt><b>-extent <i>&lt;width&gt;x&lt;height&gt;{+-}&lt;x&gt;{+-}&lt;y&gt; </i></b></dt> 
<dd>composite image on background color canvas image</dd> 
<dt><b>-fill <i>&lt;color&gt; </i></b></dt> 
<dd>color to use when filling a graphic primitive</dd> 
<dt><b>-filter <i>&lt;type&gt; </i></b></dt> 
<dd>use this type of filter when resizing an image</dd> 
<dt><b>-flatten</b></dt> 
<dd>flatten a sequence of images</dd> 
<dt><b>-flip</b></dt> 
<dd>create a &quot;mirror image&quot;</dd> 
<dt><b>-flop</b></dt> 
<dd>create a &quot;mirror image&quot;</dd> 
<dt><b>-font <i>&lt;name&gt; </i></b></dt> 
<dd>use this font when annotating the image with text</dd> 
<dt><b>-format <i>&lt;string&gt; </i></b></dt> 
<dd>output formatted image characteristics</dd> 
<dt><b>-frame <i>&lt;width&gt;x&lt;height&gt;+&lt;outer bevel width&gt;+&lt;inner bevel width&gt; </i></b></dt> 
<dd>surround the image with an ornamental border</dd> 
<dt><b>-fuzz <i>&lt;distance&gt;{%} </i></b></dt> 
<dd>colors within this Euclidean distance are considered equal</dd> 
<dt><b>-gamma <i>&lt;value&gt; </i></b></dt> 
<dd>level of gamma correction</dd> 
<dt><b>-gaussian <i>&lt;radius&gt;{x&lt;sigma&gt;} </i></b></dt> 
<dd>blur the image with a Gaussian operator</dd> 
<dt><b>-geometry <i>&lt;width&gt;x&lt;height&gt;{+-}&lt;x&gt;{+-}&lt;y&gt;{%}{@}{!}{^}{&lt;}{&gt;} </i></b></dt> 
<dd>Specify dimension, offset, and resize options.</dd> 
<dt><b>-gravity <i>&lt;type&gt; </i></b></dt> 
<dd>direction primitive gravitates to when annotating the image.</dd> 
<dt><b>-green-primary <i>&lt;x&gt;,&lt;y&gt; </i></b></dt> 
<dd>green chromaticity primary point</dd> 
<dt><b>-hald-clut <i>&lt;clut&gt; </i></b></dt> 
<dd>apply a Hald CLUT to the image</dd> 
<dt><b>-help</b></dt> 
<dd>print usage instructions</dd> 
<dt><b>-implode <i>&lt;factor&gt; </i></b></dt> 
<dd>implode image pixels about the center</dd> 
<dt><b>-intent <i>&lt;type&gt; </i></b></dt> 
<dd>use this type of rendering intent when managing the image color</dd> 
<dt><b>-interlace <i>&lt;type&gt; </i></b></dt> 
<dd>the type of interlacing scheme</dd> 
<dt><b>-label <i>&lt;name&gt; </i></b></dt> 
<dd>assign a label to an image</dd> 
<dt><b>-lat <i>&lt;width&gt;x&lt;height&gt;{+-}&lt;offset&gt;{%} </i></b></dt> 
<dd>perform local adaptive thresholding</dd> 
<dt><b>-level <i>&lt;black_point&gt;{,&lt;gamma&gt;}{,&lt;white_point&gt;}{%} </i></b></dt> 
<dd>adjust the level of image contrast</dd> 
<dt><b>-limit <i>&lt;type&gt; &lt;value&gt; </i></b></dt> 
<dd>Disk, File, Images, Map, Memory, Pixels, Width, Height, Read, Threads, or Write resource limit</dd> 
<dt><b>-list <i>&lt;type&gt; </i></b></dt> 
<dd>the type of list</dd> 
<dt><b>-log <i>&lt;string&gt; </i></b></dt> 
<dd>Specify format for debug log</dd> 
<dt><b>-loop <i>&lt;iterations&gt; </i></b></dt> 
<dd>add Netscape loop extension to your GIF animation</dd> 
<dt><b>-magnify</b></dt> 
<dd>magnify the image</dd> 
<dt><b>-map <i>&lt;filename&gt; </i></b></dt> 
<dd>choose a particular set of colors from this image</dd> 
<dt><b>-mask <i>&lt;filename&gt; </i></b></dt> 
<dd>Specify a clipping mask</dd> 
<dt><b>-matte</b></dt> 
<dd>store matte channel if the image has one</dd> 
<dt><b>-mattecolor <i>&lt;color&gt; </i></b></dt> 
<dd>specify the color to be used with the <b>-frame</b> option</dd> 
<dt><b>-median <i>&lt;radius&gt; </i></b></dt> 
<dd>apply a median filter to the image</dd> 
<dt><b>-minify <i>&lt;factor&gt; </i></b></dt> 
<dd>minify the image</dd> 
<dt><b>-modulate <i>brightness[,saturation[,hue]] </i></b></dt> 
<dd>vary the brightness, saturation, and hue of an image</dd> 
<dt><b>-monitor</b></dt> 
<dd>show progress indication</dd> 
<dt><b>-monochrome</b></dt> 
<dd>transform the image to black and white</dd> 
<dt><b>-morph <i>&lt;frames&gt; </i></b></dt> 
<dd>morphs an image sequence</dd> 
<dt><b>-mosaic</b></dt> 
<dd>create a mosaic from an image or an image sequence</dd> 
<dt><b>-motion-blur <i>&lt;radius&gt;{x&lt;sigma&gt;}{+angle} </i></b></dt> 
<dd>Simulate motion blur</dd> 
<dt><b>-negate</b></dt> 
<dd>replace every pixel with its complementary color</dd> 
<dt><b>-noise <i>&lt;radius|type&gt; </i></b></dt> 
<dd>add or reduce noise in an image</dd> 
<dt><b>-noop</b></dt> 
<dd>NOOP (no option)</dd> 
<dt><b>-normalize</b></dt> 
<dd>transform image to span the full range of color values</dd> 
<dt><b>-opaque <i>&lt;color&gt; </i></b></dt> 
<dd>change this color to the pen color within the image</dd> 
<dt><b>-operator <i>channel operator rvalue[%] </i></b></dt> 
<dd>apply a mathematical, bitwise, or value operator to an image channel</dd> 
<dt><b>-ordered-dither <i>&lt;channeltype&gt; &lt;NxN&gt; </i></b></dt> 
<dd>ordered dither the image</dd> 
<dt><b>-orient <i>&lt;orientation&gt; </i></b></dt> 
<dd>Set the image orientation attribute</dd> 
<dt><b>-page <i>&lt;width&gt;x&lt;height&gt;{+-}&lt;x&gt;{+-}&lt;y&gt;{%}{!}{&lt;}{&gt;} </i></b></dt> 
<dd>size and location of an image canvas</dd> 
<dt><b>-paint <i>&lt;radius&gt; </i></b></dt> 
<dd>simulate an oil painting</dd> 
<dt><b>-pen <i>&lt;color&gt; </i></b></dt> 
<dd>(This option has been replaced by the -fill option)</dd> 
<dt><b>-ping</b></dt> 
<dd>efficiently determine image characteristics</dd> 
<dt><b>-pointsize <i>&lt;value&gt; </i></b></dt> 
<dd>pointsize of the PostScript, X11, or TrueType font</dd> 
<dt><b>-preview <i>&lt;type&gt; </i></b></dt> 
<dd>image preview type</dd> 
<dt><b>-process <i>&lt;command&gt; </i></b></dt> 
<dd>process a sequence of images using a process module</dd> 
<dt><b>-profile <i>&lt;filename&gt; </i></b></dt> 
<dd>add ICM, IPTC, or generic profile to image</dd> 
<dt><b>-quality <i>&lt;value&gt; </i></b></dt> 
<dd>JPEG/MIFF/PNG/TIFF compression level</dd> 
<dt><b>-raise <i>&lt;width&gt;x&lt;height&gt; </i></b></dt> 
<dd>lighten or darken image edges</dd> 
<dt><b>-random-threshold <i>&lt;channeltype&gt; &lt;LOWxHIGH&gt; </i></b></dt> 
<dd>random threshold the image</dd> 
<dt><b>-recolor <i>&lt;matrix&gt; </i></b></dt> 
<dd>apply a color translation matrix to image channels</dd> 
<dt><b>-map <i>&lt;filename&gt; </i></b></dt> 
<dd>choose a particular set of colors from this image</dd> 
<dt><b>-red-primary <i>&lt;x&gt;,&lt;y&gt; </i></b></dt> 
<dd>red chromaticity primary point</dd> 
<dt><b>-region <i>&lt;width&gt;x&lt;height&gt;{+-}&lt;x&gt;{+-}&lt;y&gt; </i></b></dt> 
<dd>apply options to a portion of the image</dd> 
<dt><b>-render</b></dt> 
<dd>render vector operations</dd> 
<dt><b>-repage <i> &lt;width&gt;x&lt;height&gt;+xoff+yoff[!] </i></b></dt> 
<dd>Adjust image page offsets</dd> 
<dt><b>-resample <i>&lt;horizontal&gt;x&lt;vertical&gt; </i></b></dt> 
<dd>Resample image to specified horizontal and vertical resolution</dd> 
<dt><b>-resize <i>&lt;width&gt;x&lt;height&gt;{%}{@}{!}{&lt;}{&gt;} </i></b></dt> 
<dd>resize an image</dd> 
<dt><b>-roll <i>{+-}&lt;x&gt;{+-}&lt;y&gt; </i></b></dt> 
<dd>roll an image vertically or horizontally</dd> 
<dt><b>-rotate <i>&lt;degrees&gt;{&lt;}{&gt;} </i></b></dt> 
<dd>rotate the image</dd> 
<dt><b>-sample <i>&lt;geometry&gt; </i></b></dt> 
<dd>scale image using pixel sampling</dd> 
<dt><b>-sampling-factor <i>&lt;horizontal_factor&gt;x&lt;vertical_factor&gt; </i></b></dt> 
<dd>chroma subsampling factors</dd> 
<dt><b>-scale <i>&lt;geometry&gt; </i></b></dt> 
<dd>scale the image.</dd> 
<dt><b>-scene <i>&lt;value&gt; </i></b></dt> 
<dd>set scene number</dd> 
<dt><b>-set <i>&lt;attribute&gt; &lt;value&gt; </i></b></dt> 
<dd>set an image attribute</dd> 
<dt><b>+set <i>&lt;attribute&gt; </i></b></dt> 
<dd>unset an image attribute</dd> 
<dt><b>-segment <i>&lt;cluster threshold&gt;x&lt;smoothing threshold&gt; </i></b></dt> 
<dd>segment an image</dd> 
<dt><b>-shade <i>&lt;azimuth&gt;x&lt;elevation&gt; </i></b></dt> 
<dd>shade the image using a distant light source</dd> 
<dt><b>-sharpen <i>&lt;radius&gt;{x&lt;sigma&gt;} </i></b></dt> 
<dd>sharpen the image</dd> 
<dt><b>-shave <i>&lt;width&gt;x&lt;height&gt;{%} </i></b></dt> 
<dd>shave pixels from the image edges</dd> 
<dt><b>-shear <i>&lt;x degrees&gt;x&lt;y degrees&gt; </i></b></dt> 
<dd>shear the image along the X or Y axis</dd> 
<dt><b>-size <i>&lt;width&gt;x&lt;height&gt;{+offset} </i></b></dt> 
<dd>width and height of the image</dd> 
<dt><b>-solarize <i>&lt;factor&gt; </i></b></dt> 
<dd>negate all pixels above the threshold level</dd> 
<dt><b>-spread <i>&lt;amount&gt; </i></b></dt> 
<dd>displace image pixels by a random amount</dd> 
<dt><b>-strip</b></dt> 
<dd>remove all profiles and text attributes from the image</dd> 
<dt><b>-stroke <i>&lt;color&gt; </i></b></dt> 
<dd>color to use when stroking a graphic primitive</dd> 
<dt><b>-strokewidth <i>&lt;value&gt; </i></b></dt> 
<dd>set the stroke width</dd> 
<dt><b>-swirl <i>&lt;degrees&gt; </i></b></dt> 
<dd>swirl image pixels about the center</dd> 
<dt><b>-texture <i>&lt;filename&gt; </i></b></dt> 
<dd>name of texture to tile onto the image background</dd> 
<dt><b>-threshold <i>&lt;value&gt;{%} </i></b></dt> 
<dd>threshold the image</dd> 
<dt><b>-thumbnail <i>&lt;width&gt;x&lt;height&gt;{%}{@}{!}{&lt;}{&gt;} </i></b></dt> 
<dd>resize an image (quickly)</dd> 
<dt><b>-tile <i>&lt;filename&gt; </i></b></dt> 
<dd>tile image when filling a graphic primitive</dd> 
<dt><b>-transform</b></dt> 
<dd>transform the image</dd> 
<dt><b>-transparent <i>&lt;color&gt; </i></b></dt> 
<dd>make this color transparent within the image</dd> 
<dt><b>-treedepth <i>&lt;value&gt; </i></b></dt> 
<dd>tree depth for the color reduction algorithm</dd> 
<dt><b>-trim</b></dt> 
<dd>trim an image</dd> 
<dt><b>-type <i>&lt;type&gt; </i></b></dt> 
<dd>the image type</dd> 
<dt><b>-units <i>&lt;type&gt; </i></b></dt> 
<dd>the units of image resolution</dd> 
<dt><b>-unsharp <i>&lt;radius&gt;{x&lt;sigma&gt;}{+&lt;amount&gt;}{+&lt;threshold&gt;} </i></b></dt> 
<dd>sharpen the image with an unsharp mask operator</dd> 
<dt><b>-use-pixmap</b></dt> 
<dd>use the pixmap</dd> 
<dt><b>-verbose</b></dt> 
<dd>print detailed information about the image</dd> 
<dt><b>-version</b></dt> 
<dd>print detailed GraphicsMagick version/build information</dd> 
<dt><b>-version</b></dt> 
<dd>print compact GNU-style GraphicsMagick version information</dd> 
<dt><b>-view <i>&lt;string&gt; </i></b></dt> 
<dd>FlashPix viewing parameters</dd> 
<dt><b>-virtual-pixel <i>&lt;method&gt; </i></b></dt> 
<dd>specify contents of &quot;virtual pixels&quot;</dd> 
<dt><b>-wave <i>&lt;amplitude&gt;x&lt;wavelength&gt; </i></b></dt> 
<dd>alter an image along a sine wave</dd> 
<dt><b>-white-point <i>&lt;x&gt;,&lt;y&gt; </i></b></dt> 
<dd>chromaticity white point</dd> 
<dt><b>-white-threshold <i>red[,green][,blue][,opacity] </i></b></dt> 
<dd>pixels above the threshold become white</dd> 
<dt><b>-write <i>&lt;filename&gt; </i></b></dt> 
<dd>write an intermediate image [<i>convert, composite</i>] <p>For a more detailed description of each option, see Options, above.</p> </dd>
</dl> <h2>GM DISPLAY</h2>
<p>Display is a machine architecture independent image processing and display program. It can display an image on any workstation screen running an X server. <b>Display</b> can read and write <b>many</b> of the more popular image formats (e.g. <b>JPEG</b>, <b>TIFF</b>, <b>PNM</b>, <b>Photo</b> <b>CD</b>, etc.).</p>
<p>With <b>display</b>, you can perform these functions on an image: <br/>
</p>
<p> <br/> o load an image from a file <br/> o display the next image <br/> o display the former image <br/> o display a sequence of images as a slide show <br/> o write the image to a file <br/> o print the image to a <i>PostScript</i> printer <br/> o delete the image file <br/> o create a Visual Image Directory <br/> o select the image to display by its thumbnail rather than name <br/> o undo last image transformation <br/> o copy a region of the image <br/> o paste a region to the image <br/> o restore the image to its original size <br/> o refresh the image <br/> o half the image size <br/> o double the image size <br/> o resize the image <br/> o crop the image <br/> o cut the image <br/> o flop image in the horizontal direction <br/> o flip image in the vertical direction <br/> o rotate the image 90 degrees clockwise <br/> o rotate the image 90 degrees counter-clockwise <br/> o rotate the image <br/> o shear the image <br/> o roll the image <br/> o trim the image edges <br/> o invert the colors of the image <br/> o vary the color brightness <br/> o vary the color saturation <br/> o vary the image hue <br/> o gamma correct the image <br/> o sharpen the image contrast <br/> o dull the image contrast <br/> o perform histogram equalization on the image <br/> o perform histogram normalization on the image <br/> o negate the image colors <br/> o convert the image to grayscale <br/> o set the maximum number of unique colors in the image <br/> o reduce the speckles within an image <br/> o eliminate peak noise from an image <br/> o detect edges within the image <br/> o emboss an image <br/> o segment the image by color <br/> o simulate an oil painting <br/> o simulate a charcoal drawing <br/> o annotate the image with text <br/> o draw on the image <br/> o edit an image pixel color <br/> o edit the image matte information <br/> o composite an image with another <br/> o add a border to the image <br/> o surround image with an ornamental border <br/> o apply image processing techniques to a region of interest <br/> o display information about the image <br/> o zoom a portion of the image <br/> o show a histogram of the image <br/> o display image to background of a window <br/> o set user preferences <br/> o display information about this program <br/> o discard all images and exit program <br/> o change the level of magnification <br/> o display images specified by a World Wide Web (WWW) uniform resource locator (URL)</p>
 <h2>EXAMPLES</h2>
<p>To scale an image of a cockatoo to exactly 640 pixels in width and 480 pixels in height and position the window at location (200,200), use:</p>

<pre>    gm display -geometry 640x480+200+200! cockatoo.miff</pre>
<p>To display an image of a cockatoo without a border centered on a backdrop, use:</p>

<pre>    gm display +borderwidth -backdrop cockatoo.miff</pre>
<p>To tile a slate texture onto the root window, use:</p>

<pre>    gm display -size 1280x1024 -window root slate.png</pre>
<p>To display a visual image directory of all your JPEG images, use:</p>

<pre>    gm display 'vid:*.jpg'</pre>
<p>To display a MAP image that is 640 pixels in width and 480 pixels in height with 256 colors, use:</p>

<pre>    gm display -size 640x480+256 cockatoo.map</pre>
<p>To display an image of a cockatoo specified with a <b>World Wide Web (WWW)</b> uniform resource locator <b>(URL)</b>, use:</p>

<pre>    gm display ftp://wizards.dupont.com/images/cockatoo.jpg</pre>
<p>To display histogram of an image, use:</p>

<pre>    gm gm convert file.jpg HISTOGRAM:- | gm display -</pre> <h2>OPTIONS</h2>
<p>Options are processed in command line order. Any option you specify on the command line remains in effect until it is explicitly changed by specifying the option again with a different effect. For example to display three images, the first with 32 colors, the second with an unlimited number of colors, and the third with only 16 colors, use:</p>

<pre>    gm display -colors 32 cockatoo.miff -noop duck.miff
                 -colors 16 macaw.miff</pre>
<p><b>Display</b> options can appear on the command line or in your X resources file. See <i>X(1)</i>. Options on the command line supersede values specified in your X resources file.</p>
<p>For a more detailed description of each option, see Options, above.</p>

<dl> 
<dt><b>-authenticate <i>&lt;string&gt; </i></b></dt> 
<dd>decrypt image with this password</dd> 
<dt><b>-backdrop</b></dt> 
<dd>display the image centered on a backdrop.</dd> 
<dt><b>-background <i>&lt;color&gt; </i></b></dt> 
<dd>the background color</dd> 
<dt><b>-border <i>&lt;width&gt;x&lt;height&gt; </i></b></dt> 
<dd>surround the image with a border of color</dd> 
<dt><b>-bordercolor <i>&lt;color&gt; </i></b></dt> 
<dd>the border color</dd> 
<dt><b>-borderwidth <i>&lt;geometry&gt; </i></b></dt> 
<dd>the border width</dd> 
<dt><b>-colormap <i>&lt;type&gt; </i></b></dt> 
<dd>define the colormap type</dd> 
<dt><b>-colors <i>&lt;value&gt; </i></b></dt> 
<dd>preferred number of colors in the image</dd> 
<dt><b>-colorspace <i>&lt;value&gt; </i></b></dt> 
<dd>the type of colorspace</dd> 
<dt><b>-comment <i>&lt;string&gt; </i></b></dt> 
<dd>annotate an image with a comment</dd> 
<dt><b>-compress <i>&lt;type&gt; </i></b></dt> 
<dd>the type of image compression</dd> 
<dt><b>-contrast</b></dt> 
<dd>enhance or reduce the image contrast</dd> 
<dt><b>-crop <i>&lt;width&gt;x&lt;height&gt;{+-}&lt;x&gt;{+-}&lt;y&gt;{%} </i></b></dt> 
<dd>preferred size and location of the cropped image</dd> 
<dt><b>-debug <i>&lt;events&gt; </i></b></dt> 
<dd>enable debug printout</dd> 
<dt><b>-define <i>&lt;key&gt;{=&lt;value&gt;},... </i></b></dt> 
<dd>add coder/decoder specific options</dd> 
<dt><b>-delay <i>&lt;1/100ths of a second&gt; </i></b></dt> 
<dd>display the next image after pausing</dd> 
<dt><b>-density <i>&lt;width&gt;x&lt;height&gt; </i></b></dt> 
<dd>horizontal and vertical resolution in pixels of the image</dd> 
<dt><b>-depth <i>&lt;value&gt; </i></b></dt> 
<dd>depth of the image</dd> 
<dt><b>-despeckle</b></dt> 
<dd>reduce the speckles within an image</dd> 
<dt><b>-display <i>&lt;host:display[.screen]&gt; </i></b></dt> 
<dd>specifies the X server to contact</dd> 
<dt><b>-dispose <i>&lt;method&gt; </i></b></dt> 
<dd>GIF disposal method</dd> 
<dt><b>-dither</b></dt> 
<dd>apply Floyd/Steinberg error diffusion to the image</dd> 
<dt><b>-edge <i>&lt;radius&gt; </i></b></dt> 
<dd>detect edges within an image</dd> 
<dt><b>-endian <i>&lt;type&gt; </i></b></dt> 
<dd>specify endianness (MSB, LSB, or Native) of image</dd> 
<dt><b>-enhance</b></dt> 
<dd>apply a digital filter to enhance a noisy image</dd> 
<dt><b>-filter <i>&lt;type&gt; </i></b></dt> 
<dd>use this type of filter when resizing an image</dd> 
<dt><b>-flip</b></dt> 
<dd>create a &quot;mirror image&quot;</dd> 
<dt><b>-flop</b></dt> 
<dd>create a &quot;mirror image&quot;</dd> 
<dt><b>-font <i>&lt;name&gt; </i></b></dt> 
<dd>use this font when annotating the image with text</dd> 
<dt><b>-foreground <i>&lt;color&gt; </i></b></dt> 
<dd>define the foreground color</dd> 
<dt><b>-frame <i>&lt;width&gt;x&lt;height&gt;+&lt;outer bevel width&gt;+&lt;inner bevel width&gt; </i></b></dt> 
<dd>surround the image with an ornamental border</dd> 
<dt><b>-gamma <i>&lt;value&gt; </i></b></dt> 
<dd>level of gamma correction</dd> 
<dt><b>-geometry <i>&lt;width&gt;x&lt;height&gt;{+-}&lt;x&gt;{+-}&lt;y&gt;{%}{@}{!}{^}{&lt;}{&gt;} </i></b></dt> 
<dd>Specify dimension, offset, and resize options.</dd> 
<dt><b>-help</b></dt> 
<dd>print usage instructions</dd> 
<dt><b>-iconGeometry <i>&lt;geometry&gt; </i></b></dt> 
<dd>specify the icon geometry</dd> 
<dt><b>-iconic</b></dt> 
<dd>iconic animation</dd> 
<dt><b>-immutable</b></dt> 
<dd>make image immutable</dd> 
<dt><b>-interlace <i>&lt;type&gt; </i></b></dt> 
<dd>the type of interlacing scheme</dd> 
<dt><b>-label <i>&lt;name&gt; </i></b></dt> 
<dd>assign a label to an image</dd> 
<dt><b>-limit <i>&lt;type&gt; &lt;value&gt; </i></b></dt> 
<dd>Disk, File, Images, Map, Memory, Pixels, Width, Height, Read, Threads, or Write resource limit</dd> 
<dt><b>-log <i>&lt;string&gt; </i></b></dt> 
<dd>Specify format for debug log</dd> 
<dt><b>-magnify <i>&lt;factor&gt; </i></b></dt> 
<dd>magnify the image</dd> 
<dt><b>-map <i>&lt;type&gt; </i></b></dt> 
<dd>display image using this type.</dd> 
<dt><b>-matte</b></dt> 
<dd>store matte channel if the image has one</dd> 
<dt><b>-mattecolor <i>&lt;color&gt; </i></b></dt> 
<dd>specify the color to be used with the <b>-frame</b> option</dd> 
<dt><b>-monitor</b></dt> 
<dd>show progress indication</dd> 
<dt><b>-monochrome</b></dt> 
<dd>transform the image to black and white</dd> 
<dt><b>-name</b></dt> 
<dd>name an image</dd> 
<dt><b>-negate</b></dt> 
<dd>replace every pixel with its complementary color</dd> 
<dt><b>-noop</b></dt> 
<dd>NOOP (no option)</dd> 
<dt><b>-page <i>&lt;width&gt;x&lt;height&gt;{+-}&lt;x&gt;{+-}&lt;y&gt;{%}{!}{&lt;}{&gt;} </i></b></dt> 
<dd>size and location of an image canvas</dd> 
<dt><b>+progress</b></dt> 
<dd>disable progress monitor and busy cursor</dd> 
<dt><b>-quality <i>&lt;value&gt; </i></b></dt> 
<dd>JPEG/MIFF/PNG/TIFF compression level</dd> 
<dt><b>-raise <i>&lt;width&gt;x&lt;height&gt; </i></b></dt> 
<dd>lighten or darken image edges</dd> 
<dt><b>-remote</b></dt> 
<dd>perform a X11 remote operation</dd> 
<dt><b>-roll <i>{+-}&lt;x&gt;{+-}&lt;y&gt; </i></b></dt> 
<dd>roll an image vertically or horizontally</dd> 
<dt><b>-rotate <i>&lt;degrees&gt;{&lt;}{&gt;} </i></b></dt> 
<dd>rotate the image</dd> 
<dt><b>-sample <i>&lt;geometry&gt; </i></b></dt> 
<dd>scale image using pixel sampling</dd> 
<dt><b>-sampling-factor <i>&lt;horizontal_factor&gt;x&lt;vertical_factor&gt; </i></b></dt> 
<dd>chroma subsampling factors</dd> 
<dt><b>-scenes <i>&lt;value-value&gt; </i></b></dt> 
<dd>range of image scene numbers to read</dd> 
<dt><b>-set <i>&lt;attribute&gt; &lt;value&gt; </i></b></dt> 
<dd>set an image attribute</dd> 
<dt><b>+set <i>&lt;attribute&gt; </i></b></dt> 
<dd>unset an image attribute</dd> 
<dt><b>-segment <i>&lt;cluster threshold&gt;x&lt;smoothing threshold&gt; </i></b></dt> 
<dd>segment an image</dd> 
<dt><b>-shared-memory</b></dt> 
<dd>use shared memory</dd> 
<dt><b>-sharpen <i>&lt;radius&gt;{x&lt;sigma&gt;} </i></b></dt> 
<dd>sharpen the image</dd> 
<dt><b>-size <i>&lt;width&gt;x&lt;height&gt;{+offset} </i></b></dt> 
<dd>width and height of the image</dd> 
<dt><b>-text-font <i>&lt;name&gt; </i></b></dt> 
<dd>font for writing fixed-width text</dd> 
<dt><b>-texture <i>&lt;filename&gt; </i></b></dt> 
<dd>name of texture to tile onto the image background</dd> 
<dt><b>-title <i>&lt;string&gt; </i></b></dt> 
<dd>assign title to displayed image [<i>animate, display, montage</i>]</dd> 
<dt><b>-treedepth <i>&lt;value&gt; </i></b></dt> 
<dd>tree depth for the color reduction algorithm</dd> 
<dt><b>-trim</b></dt> 
<dd>trim an image</dd> 
<dt><b>-type <i>&lt;type&gt; </i></b></dt> 
<dd>the image type</dd> 
<dt><b>-update <i>&lt;seconds&gt; </i></b></dt> 
<dd> detect when image file is modified and redisplay.</dd> 
<dt><b>-use-pixmap</b></dt> 
<dd>use the pixmap</dd> 
<dt><b>-verbose</b></dt> 
<dd>print detailed information about the image</dd> 
<dt><b>-version</b></dt> 
<dd>print detailed GraphicsMagick version/build information</dd> 
<dt><b>-version</b></dt> 
<dd>print compact GNU-style GraphicsMagick version information</dd> 
<dt><b>-visual <i>&lt;type&gt; </i></b></dt> 
<dd>animate images using this X visual type</dd> 
<dt><b>-window <i>&lt;id&gt; </i></b></dt> 
<dd>make image the background of a window</dd> 
<dt><b>-window-group</b></dt> 
<dd>specify the window group</dd> 
<dt><b>-write <i>&lt;filename&gt; </i></b></dt> 
<dd>write the image to a file [<i>display</i>] <p>For a more detailed description of each option, see Options, above.</p>  </dd>
</dl> <h2>MOUSE BUTTONS</h2>
<p>The effects of each button press is described below. Three buttons are required. If you have a two button mouse, button 1 and 3 are returned. Press <b>ALT</b> and button 3 to simulate button 2.</p>
<dl> 
<dt><b>1</b></dt> 
<dd> Press this button to map or unmap the Command widget . See the next section for more information about the Command widget.</dd> 
<dt><b>2</b></dt> 
<dd> Press and drag to define a region of the image to magnify.</dd> 
<dt><b>3</b></dt> 
<dd> Press and drag to choose from a select set of <b><a href="/docs/linux/man/1-display/">display</a>(1)</b> commands. This button behaves differently if the image being displayed is a visual image directory. Choose a particular tile of the directory and press this button and drag to select a command from a pop-up menu. Choose from these menu items: <p> <br/> Open <br/> Next <br/> Former <br/> Delete <br/> Update</p>  <p>If you choose <b>Open</b>, the image represented by the tile is displayed. To return to the visual image directory, choose <b>Next</b> from the Command widget (refer to Command Widget). <b>Next</b> and <b>Former</b> moves to the next or former image respectively. Choose <b>Delete</b> to delete a particular image tile. Finally, choose <b>Update</b> to synchronize all the image tiles with their respective images. See montage and miff for more details.</p> </dd>
</dl> <h2>COMMAND WIDGET</h2>
<p>The Command widget lists a number of sub-menus and commands. They are</p>
<p> <br/> <b>File</b></p>
<p> <br/> Open... <br/> Next <br/> Former <br/> Select... <br/> Save... <br/> Print... <br/> Delete... <br/> Canvas... <br/> Visual Directory... <br/> Quit</p>

<p> <br/> <b>Edit</b></p>
<p> <br/> Undo <br/> Redo <br/> Cut <br/> Copy <br/> Paste</p>

<p> <br/> <b>View</b></p>
<p> <br/> Half Size <br/> Original Size <br/> Double Size <br/> Resize... <br/> Apply <br/> Refresh <br/> Restore</p>

<p> <br/> <b>Transform</b></p>
<p> <br/> Crop <br/> Chop <br/> Flop <br/> Flip <br/> Rotate Right <br/> Rotate Left <br/> Rotate... <br/> Shear... <br/> Roll... <br/> Trim Edges</p>

<p> <br/> <b>Enhance</b></p>
<p> <br/> Hue... <br/> Saturation... <br/> Brightness... <br/> Gamma... <br/> Spiff... <br/> Dull <br/> Equalize <br/> Normalize <br/> Negate <br/> GRAYscale <br/> Quantize...</p>

<p> <br/> <b>Effects</b></p>
<p> <br/> Despeckle <br/> Emboss <br/> Reduce Noise <br/> Add Noise <br/> Sharpen... <br/> Blur... <br/> Threshold... <br/> Edge Detect... <br/> Spread... <br/> Shade... <br/> Raise... <br/> Segment...</p>

<p> <br/> <b>F/X</b></p>
<p> <br/> Solarize... <br/> Swirl... <br/> Implode... <br/> Wave... <br/> Oil Paint... <br/> Charcoal Draw...</p>

<p> <br/> <b>Image Edit</b></p>
<p> <br/> Annotate... <br/> Draw... <br/> Color... <br/> Matte... <br/> Composite... <br/> Add Border... <br/> Add Frame... <br/> Comment... <br/> Launch... <br/> Region of Interest...</p>

<p> <br/> <b>Miscellany</b></p>
<p> <br/> Image Info <br/> Zoom Image <br/> Show Preview... <br/> Show Histogram <br/> Show Matte <br/> Background... <br/> Slide Show <br/> Preferences...</p>

<p> <br/> <b>Help</b></p>
<p> <br/> Overview <br/> Browse Documentation <br/> About Display</p>

<p>Menu items with a indented triangle have a sub-menu. They are represented above as the indented items. To access a sub-menu item, move the pointer to the appropriate menu and press button 1 and drag. When you find the desired sub-menu item, release the button and the command is executed. Move the pointer away from the sub-menu if you decide not to execute a particular command.</p> <h2>KEYBOARD ACCELERATORS</h2>
<p>Accelerators are one or two key presses that effect a particular command. The keyboard accelerators that <b>display</b> understands is:</p>

<pre>    Ctl+O     Press to load an image from a file.
    space     Press to display the next image.</pre>
<p>If the image is a multi-paged document such as a <i>PostScript</i> document, you can skip ahead several pages by preceding this command with a number. For example to display the fourth page beyond the current page, press 4space.</p>

<pre>    backspace Press to display the former image.</pre>
<p>If the image is a multi-paged document such as a <i>PostScript</i> document, you can skip behind several pages by preceding this command with a number. For example to display the fourth page preceding the current page, press 4n.</p>

<pre>    Ctl-S    Press to save the image to a file.
    Ctl-P    Press to print the image to a
             <i>PostScript</i> printer.
    Ctl-D    Press to delete an image file.
    Ctl-N    Press to create a blank canvas.
    Ctl-Q    Press to discard all images and exit program.
    Ctl+Z    Press to undo last image transformation.
    Ctl+R    Press to redo last image transformation.
    Ctl-X    Press to cut a region of
             the image.
    Ctl-C    Press to copy a region of
             the image.
    Ctl-V    Press to paste a region to
             the image.
    &lt;        Press to halve the image size.
    .        Press to return to the original image size.
    &gt;        Press to double the image size.
    %        Press to resize the image to a width and height
             you specify.
    Cmd-A    Press to make any image transformations
             permanent.
             By default, any image size transformations are
             applied to the original image to create the
             image displayed on the X server.  However, the
             transformations are not permanent (i.e. the
             original image does not change size only the
             X image does). For example, if you press &quot;&gt;&quot;
             the X image will appear to double in size, but
             the original image will in fact remain the same
             size.  To force the original image to double in
             size, press &quot;&gt;&quot; followed by &quot;Cmd-A&quot;.
    @        Press to refresh the image window.
    C        Press to crop the image.
    [        Press to chop the image.
    H        Press to flop image in the horizontal direction.
    V        Press to flip image in the vertical direction.
    /        Press to rotate the image 90 degrees clockwise.
    \        Press to rotate the image 90 degrees
             counter-clockwise.
    *        Press to rotate the image
             the number of degrees you specify.
    S        Press to shear the image the number of degrees
             you specify.
    R        Press to roll the image.
    T        Press to trim the image edges.
    Shft-H   Press to vary the color hue.
    Shft-S   Press to vary the color saturation.
    Shft-L   Press to vary the image brightness.
    Shft-G   Press to gamma correct the image.
    Shft-C   Press to spiff up the image contrast.
    Shft-Z   Press to dull the image contrast.
    =        Press to perform histogram equalization on
             the image.
    Shft-N   Press to perform histogram normalization on
             the image.
    Shft-~   Press to negate the colors of the image.
    .        Press to convert the image colors to gray.
    Shft-#   Press to set the maximum number of unique
             colors in the image.
    F2       Press to reduce the speckles in an image.
    F2       Press to emboss an image.
    F4       Press to eliminate peak noise from an image.
    F5       Press to add noise to an image.
    F6       Press to sharpen an image.
    F7       Press to blur image an image.
    F8       Press to threshold the image.
    F9       Press to detect edges within an image.
    F10      Press to displace pixels by a random amount.
    F11      Press to shade the image using a distant light
             source.
    F12      Press to lighten or darken image edges to
             create a 3-D effect.
    F13      Press to segment the image by color.
    Meta-S   Press to swirl image pixels about the center.
    Meta-I   Press to implode image pixels about the center.
    Meta-W   Press to alter an image along a sine wave.
    Meta-P   Press to simulate an oil painting.
    Meta-C   Press to simulate a charcoal drawing.
    Alt-X    Press to composite the image
             with another.
    Alt-A    Press to annotate the image with text.
    Alt-D    Press to draw a line on the image.
    Alt-P    Press to edit an image pixel color.
    Alt-M    Press to edit the image matte information.
    Alt-X    Press to composite the image with another.
    Alt-A    Press to add a border to the image.
    Alt-F    Press to add a ornamental frame to the image.
    Alt-Shft-!   Press to add an image comment.
    Ctl-A    Press to apply image processing techniques to a
             region of interest.
    Shft-?   Press to display information about the image.
    Shft-+   Press to map the zoom image window.
    Shft-P   Press to preview an image enhancement, effect,
             or f/x.
    F1       Press to display helpful information about
             the &quot;display&quot; utility.
    Find     Press to browse documentation about
             GraphicsMagick.
    1-9      Press to change the level of magnification.</pre>
<p>Use the arrow keys to move the image one pixel up, down, left, or right within the magnify window. Be sure to first map the magnify window by pressing button 2.</p>
<p>Press ALT and one of the arrow keys to trim off one pixel from any side of the image.</p> <h2>X RESOURCES</h2>
<p><b>Display</b> options can appear on the command line or in your X resource file. Options on the command line supersede values specified in your X resource file. See <i>X(1)</i> for more information on X resources.</p>
<p>Most <b>display</b> options have a corresponding X resource. In addition, <b>display</b> uses the following X resources:</p>
<dl> 
<dt><b>background <i>(class Background) </i></b></dt> 
<dd> Specifies the preferred color to use for the Image window background. The default is #ccc.</dd> 
<dt><b>borderColor <i>(class BorderColor) </i></b></dt> 
<dd> Specifies the preferred color to use for the Image window border. The default is #ccc.</dd> 
<dt><b>borderWidth <i>(class BorderWidth) </i></b></dt> 
<dd> Specifies the width in pixels of the image window border. The default is 2.</dd> 
<dt><b>browseCommand <i>(class browseCommand) </i></b></dt> 
<dd> Specifies the name of the preferred browser when displaying GraphicsMagick documentation. The default is netscape %s.</dd> 
<dt><b>confirmExit <i>(class ConfirmExit) </i></b></dt> 
<dd> <b>Display</b> pops up a dialog box to confirm exiting the program when exiting the program. Set this resource to False to exit without a confirmation.</dd> 
<dt><b>displayGamma <i>(class DisplayGamma) </i></b></dt> 
<dd> Specifies the gamma of the X server. You can apply separate gamma values to the red, green, and blue channels of the image with a gamma value list delineated with slashes (i.e. 1.7/2.3/1.2). The default is 2.2.</dd> 
<dt><b>displayWarnings <i>(class DisplayWarnings) </i></b></dt> 
<dd> <b>Display</b> pops up a dialog box whenever a warning message occurs. Set this resource to False to ignore warning messages.</dd> 
<dt><b>font <i>(class FontList) </i></b></dt> 
<dd> Specifies the name of the preferred font to use in normal formatted text. The default is 14 point Helvetica.</dd> 
<dt><b>font[1-9] <i>(class Font[1-9]) </i></b></dt> 
<dd> Specifies the name of the preferred font to use when annotating the image window with text. The default fonts are fixed, variable, 5x8, 6x10, 7x13bold, 8x13bold, 9x15bold, 10x20, and 12x24.</dd> 
<dt><b>foreground <i>(class Foreground) </i></b></dt> 
<dd> Specifies the preferred color to use for text within the image window. The default is black.</dd> 
<dt><b>gammaCorrect <i>(class gammaCorrect) </i></b></dt> 
<dd> This resource, if true, will lighten or darken an image of known gamma to match the gamma of the display (see resource <b>displayGamma</b>). The default is True.</dd> 
<dt><b>geometry <i>(class Geometry) </i></b></dt> 
<dd> Specifies the preferred size and position of the image window. It is not necessarily obeyed by all window managers. <p>Offsets, if present, are handled in <i>X(1)</i> style. A negative x offset is measured from the right edge of the screen to the right edge of the icon, and a negative y offset is measured from the bottom edge of the screen to the bottom edge of the icon.</p> </dd> 
<dt><b>iconGeometry <i>(class IconGeometry) </i></b></dt> 
<dd> Specifies the preferred size and position of the application when iconified. It is not necessarily obeyed by all window managers. <p>Offsets, if present, are handled in the same manner as in class Geometry.</p> </dd> 
<dt><b>iconic <i>(class Iconic) </i></b></dt> 
<dd> This resource indicates that you would prefer that the application's windows initially not be visible as if the windows had be immediately iconified by you. Window managers may choose not to honor the application's request.</dd> 
<dt><b>magnify <i>(class Magnify) </i></b></dt> 
<dd> specifies an integral factor by which the image should be enlarged. The default is 3. This value only affects the magnification window which is invoked with button number 3 after the image is displayed.</dd> 
<dt><b>matteColor <i>(class MatteColor) </i></b></dt> 
<dd> Specify the color of windows. It is used for the backgrounds of windows, menus, and notices. A 3D effect is achieved by using highlight and shadow colors derived from this color. Default value: #697B8F.</dd> 
<dt><b>name <i>(class Name) </i></b></dt> 
<dd> This resource specifies the name under which resources for the application should be found. This resource is useful in shell aliases to distinguish between invocations of an application, without resorting to creating links to alter the executable file name. The default is the application name.</dd> 
<dt><b>pen[1-9] <i>(class Pen[1-9]) </i></b></dt> 
<dd> Specifies the color of the preferred font to use when annotating the image window with text. The default colors are black, blue, green, cyan, gray, red, magenta, yellow, and white.</dd> 
<dt><b>printCommand <i>(class PrintCommand) </i></b></dt> 
<dd> This command is executed whenever Print is issued. In general, it is the command to print <i>PostScript</i> to your printer. Default value: lp -c -s %i.</dd> 
<dt><b>sharedMemory <i>(class SharedMemory) </i></b></dt> 
<dd> This resource specifies whether display should attempt use shared memory for pixmaps. GraphicsMagick must be compiled with shared memory support, and the display must support the MIT-SHM extension. Otherwise, this resource is ignored. The default is True.</dd> 
<dt><b>textFont <i>(class textFont) </i></b></dt> 
<dd> Specifies the name of the preferred font to use in fixed (typewriter style) formatted text. The default is 14 point Courier.</dd> 
<dt><b>title <i>(class Title) </i></b></dt> 
<dd> This resource specifies the title to be used for the image window. This information is sometimes used by a window manager to provide a header identifying the window. The default is the image file name.</dd> 
<dt><b>undoCache <i>(class UndoCache) </i></b></dt> 
<dd> Specifies, in mega-bytes, the amount of memory in the undo edit cache. Each time you modify the image it is saved in the undo edit cache as long as memory is available. You can subsequently <i>undo</i> one or more of these transformations. The default is 16 Megabytes.</dd> 
<dt><b>usePixmap <i>(class UsePixmap) </i></b></dt> 
<dd> Images are maintained as a XImage by default. Set this resource to True to utilize a server Pixmap instead. This option is useful if your image exceeds the dimensions of your server screen and you intend to pan the image. Panning is much faster with Pixmaps than with a XImage. Pixmaps are considered a precious resource, use them with discretion. <p>To set the geometry of the Magnify or Pan or window, use the geometry resource. For example, to set the Pan window geometry to 256x256, use:</p>  <pre>    gm display.pan.geometry: 256x256</pre> </dd>
</dl> <h2>IMAGE LOADING</h2>
<p>To select an image to display, choose <b>Open</b> of the <b>File</b> sub-menu from the Command widget. A file browser is displayed. To choose a particular image file, move the pointer to the filename and press any button. The filename is copied to the text window. Next, press <b>Open</b> or press the <b>RETURN</b> key. Alternatively, you can type the image file name directly into the text window. To descend directories, choose a directory name and press the button twice quickly. A scrollbar allows a large list of filenames to be moved through the viewing area if it exceeds the size of the list area.</p>
<p>You can trim the list of file names by using shell globbing characters. For example, type *.jpg to list only files that end with .jpg.</p>
<p>To select your image from the X server screen instead of from a file, Choose <b>Grab</b> of the <b>Open</b> widget.</p> <h2>VISUAL IMAGE DIRECTORY</h2>
<p>To create a Visual Image Directory, choose Visual Directory of the <b>File</b> sub-menu from the Command widget . A file browser is displayed. To create a Visual Image Directory from all the images in the current directory, press <b>Directory</b> or press the <b>RETURN key</b>. Alternatively, you can select a set of image names by using shell globbing characters. For example, type *.jpg to include only files that end with .jpg. To descend directories, choose a directory name and press the button twice quickly. A scrollbar allows a large list of filenames to be moved through the viewing area if it exceeds the size of the list area.</p>
<p>After you select a set of files, they are turned into thumbnails and tiled onto a single image. Now move the pointer to a particular thumbnail and press <b>button 3</b> and drag. Finally, select Open. The image represented by the thumbnail is displayed at its full size. Choose <b>Next</b> from the <b>File</b> sub-menu of the Command widget to return to the Visual Image Directory.</p> <h2>IMAGE CUTTING</h2>
<p>Note that cut information for image window is not retained for colormapped X server visuals (e.g. <i>StaticColor</i>, <i>StaticColor</i>, <i>GRAYScale</i>, <i>PseudoColor</i>). Correct cutting behavior may require a <i>TrueColor</i> or <i>DirectColor</i> visual or a <i>Standard Colormap</i>.</p>
<p>To begin, press choose <b>Cut</b> of the <b>Edit</b> sub-menu from the Command widget. Alternatively, press <b>F3</b> in the image window.</p>
<p>A small window appears showing the location of the cursor in the image window. You are now in cut mode. In cut mode, the Command widget has these options:</p>
<p> <br/> <b>Help</b> <br/> <b>Dismiss</b></p>

<p>To define a cut region, press button 1 and drag. The cut region is defined by a highlighted rectangle that expands or contracts as it follows the pointer. Once you are satisfied with the cut region, release the button. You are now in rectify mode. In rectify mode, the Command widget has these options:</p>
<p> <br/> <b>Cut</b> <br/> <b>Help</b> <br/> <b>Dismiss</b></p>

<p>You can make adjustments by moving the pointer to one of the cut rectangle corners, pressing a button, and dragging. Finally, press Cut to commit your copy region. To exit without cutting the image, press Dismiss.</p> <h2>IMAGE COPYING</h2>
<p>To begin, press choose <b>Copy</b> of the <b>Edit</b> sub-menu from the Command widget. Alternatively, press <b>F4</b> in the image window.</p>
<p>A small window appears showing the location of the cursor in the image window. You are now in copy mode. In copy mode, the Command widget has these options:</p>
<p> <br/> Help <br/> Dismiss</p>

<p>To define a copy region, press button 1 and drag. The copy region is defined by a highlighted rectangle that expands or contracts as it follows the pointer. Once you are satisfied with the copy region, release the button. You are now in rectify mode. In rectify mode, the Command widget has these options:</p>
<p> <br/> Copy <br/> Help <br/> Dismiss</p>

<p>You can make adjustments by moving the pointer to one of the copy rectangle corners, pressing a button, and dragging. Finally, press Copy to commit your copy region. To exit without copying the image, press Dismiss.</p> <h2>IMAGE PASTING</h2>
<p>To begin, press choose <b>Paste</b> of the <b>Edit</b> sub-menu from the Command widget. Alternatively, press <b>F5</b> in the image window.</p>
<p>A small window appears showing the location of the cursor in the image window. You are now in Paste mode. To exit immediately, press Dismiss. In Paste mode, the Command widget has these options:</p>
<p> <br/> <b>Operators</b></p>
<p> <br/> over <br/> in <br/> out <br/> atop <br/> xor <br/> plus <br/> minus <br/> add <br/> subtract <br/> difference <br/> multiply <br/> bumpmap <br/> replace</p>
<p> <br/> <b>Help</b> <br/> <b>Dismiss</b></p>

<p>Choose a composite operation from the <b>Operators</b> sub-menu of the Command widget. How each operator behaves is described below. <i>image window</i> is the image currently displayed on your X server and <i>image</i> is the image obtained with the File Browser widget.</p>
<dl> 
<dt><b>over</b></dt> 
<dd> The result is the union of the two image shapes, with <i>image</i> obscuring <i>image</i> <i>window</i> in the region of overlap.</dd> 
<dt><b>in</b></dt> 
<dd> The result is simply <i>image</i> cut by the shape of <i>image window</i>. None of the image data of image window is in the result.</dd> 
<dt><b>out</b></dt> 
<dd> The resulting image is <i>image</i> with the shape of <i>image window</i> cut out.</dd> 
<dt><b>atop</b></dt> 
<dd> The result is the same shape as <i>image window</i>, with <i>image</i> obscuring <i>image window</i> where the image shapes overlap. Note this differs from over because the portion of image outside <i>image window</i>'s shape does not appear in the result.</dd> 
<dt><b>xor</b></dt> 
<dd> The result is the image data from both <i>image</i> and <i>image window</i> that is outside the overlap region. The overlap region is blank.</dd> 
<dt><b>plus</b></dt> 
<dd> The result is just the sum of the image data. Output values are cropped to the maximum value (no overflow). This operation is independent of the matte channels.</dd> 
<dt><b>minus</b></dt> 
<dd> The result of <i>image</i> - <i>image window</i>, with underflow cropped to zero. The matte channel is ignored (set to opaque, full coverage).</dd> 
<dt><b>add</b></dt> 
<dd> The result of <i>image</i> + <i>image window</i>, with overflow wrapping around (mod MaxRGB+1).</dd> 
<dt><b>subtract</b></dt> 
<dd> The result of <i>image</i> - <i>image window</i>, with underflow wrapping around (mod MaxRGB+1). The add and subtract operators can be used to perform reversible transformations.</dd> 
<dt><b>difference</b></dt> 
<dd> The result of abs(<i>image</i> - <i>image window</i>). This is useful for comparing two very similar images.</dd> 
<dt><b>multiply</b></dt> 
<dd> The result of <i>image</i> * <i>image window</i>. This is useful for the creation of drop-shadows.</dd> 
<dt><b>bumpmap</b></dt> 
<dd> The result of <i>image window</i> shaded by <i>window</i>.</dd> 
<dt><b>replace</b></dt> 
<dd>The resulting image is <i>image window</i> replaced with <i>image</i>. Here the matte information is ignored. <p>The image compositor requires a matte, or alpha channel in the image for some operations. This extra channel usually defines a mask which represents a sort of a cookie-cutter for the image. This is the case when matte is 255 (full coverage) for pixels inside the shape, zero outside, and between zero and 255 on the boundary. If image does not have a matte channel, it is initialized with 0 for any pixel matching in color to pixel location (0,0), otherwise 255. See Matte Editing for a method of defining a matte channel.</p> <p>Note that matte information for image window is not retained for colormapped X server visuals (e.g. <i>StaticColor, StaticColor, GrayScale, PseudoColor</i>). Correct compositing behavior may require a <i>TrueColor</i> or <i>DirectColor</i> visual or a <i>Standard Colormap</i>.</p> <p>Choosing a composite operator is optional. The default operator is replace. However, you must choose a location to composite your image and press button 1. Press and hold the button before releasing and an outline of the image will appear to help you identify your location.</p> <p>The actual colors of the pasted image is saved. However, the color that appears in image window may be different. For example, on a monochrome screen image window will appear black or white even though your pasted image may have many colors. If the image is saved to a file it is written with the correct colors. To assure the correct colors are saved in the final image, any <i>PseudoClass</i> image is promoted to <i>DirectClass</i>. To force a <i>PseudoClass</i> image to remain <i>PseudoClass</i>, use <b>-colors</b>.</p> </dd>
</dl> <h2>IMAGE CROPPING</h2>
<p>To begin, press choose <b>Crop</b> of the <b>Transform</b> submenu from the Command widget. Alternatively, press C in the image window.</p>
<p>A small window appears showing the location of the cursor in the image window. You are now in crop mode. In crop mode, the Command widget has these options:</p>
<p> <br/> <b>Help</b> <br/> <b>Dismiss</b></p>

<p>To define a cropping region, press button 1 and drag. The cropping region is defined by a highlighted rectangle that expands or contracts as it follows the pointer. Once you are satisfied with the cropping region, release the button. You are now in rectify mode. In rectify mode, the Command widget has these options:</p>
<p> <br/> <b>Crop</b> <br/> <b>Help</b> <br/> <b>Dismiss</b></p>

<p>You can make adjustments by moving the pointer to one of the cropping rectangle corners, pressing a button, and dragging. Finally, press Crop to commit your cropping region. To exit without cropping the image, press Dismiss.</p> <h2>IMAGE CHOPPING</h2>
<p>An image is chopped interactively. There is no command line argument to chop an image. To begin, choose <b>Chop</b> of the <b>Transform</b> sub-menu from the Command widget. Alternatively, press [ in the Image window.</p>
<p>You are now in <b>Chop</b> mode. To exit immediately, press <b>Dismiss</b>. In Chop mode, the Command widget has these options:</p>
<p> <br/> <b>Direction</b></p>
<p> <br/> horizontal <br/> vertical</p>
<p> <br/> <b>Help</b> <br/> <b>Dismiss</b></p>

<p>If the you choose the horizontal direction (this is the default), the area of the image between the two horizontal endpoints of the chop line is removed. Otherwise, the area of the image between the two vertical endpoints of the chop line is removed.</p>
<p>Select a location within the image window to begin your chop, press and hold any button. Next, move the pointer to another location in the image. As you move a line will connect the initial location and the pointer. When you release the button, the area within the image to chop is determined by which direction you choose from the Command widget.</p>
<p>To cancel the image chopping, move the pointer back to the starting point of the line and release the button.</p> <h2>IMAGE ROTATION</h2>
<p>Press the / key to rotate the image 90 degrees or \ to rotate -90 degrees. To interactively choose the degree of rotation, choose <b>Rotate...</b> of the <b>Transform</b> submenu from the Command Widget. Alternatively, press * in the image window.</p>
<p>A small horizontal line is drawn next to the pointer. You are now in rotate mode. To exit immediately, press Dismiss. In rotate mode, the Command widget has these options:</p>
<p> <br/> <b>Pixel Color</b></p>
<p> <br/> black <br/> blue <br/> cyan <br/> green <br/> gray <br/> red <br/> magenta <br/> yellow <br/> white <br/> Browser...</p>
<p> <br/> <b>Direction</b></p>
<p> <br/> horizontal <br/> vertical</p>
<p> <br/> <b>Help</b> <br/> <b>Dismiss</b></p>

<p>Choose a background color from the Pixel Color sub-menu. Additional background colors can be specified with the color browser. You can change the menu colors by setting the X resources pen1 through pen9.</p>
<p>If you choose the color browser and press <b>Grab</b>, you can select the background color by moving the pointer to the desired color on the screen and press any button.</p>
<p>Choose a point in the image window and press this button and hold. Next, move the pointer to another location in the image. As you move a line connects the initial location and the pointer. When you release the button, the degree of image rotation is determined by the slope of the line you just drew. The slope is relative to the direction you choose from the Direction sub-menu of the Command widget.</p>
<p>To cancel the image rotation, move the pointer back to the starting point of the line and release the button.</p> <h2>IMAGE ANNOTATION</h2>
<p>An image is annotated interactively. There is no command line argument to annotate an image. To begin, choose <b>Annotate</b> of the <b>Image</b> <b>Edit</b> sub-menu from the Command widget. Alternatively, press a in the image window.</p>
<p>A small window appears showing the location of the cursor in the image window. You are now in annotate mode. To exit immediately, press Dismiss. In annotate mode, the Command widget has these options:</p>

<p><b>Font Name</b></p>

<p>fixed</p>
<p>variable</p>
<p>5x8</p>
<p>6x10</p>
<p>7x13bold</p>
<p>8x13bold</p>
<p>9x15bold</p>
<p>10x20</p>
<p>12x24</p>
<p>Browser...</p>

<p><b>Font Color</b></p>

<p>black</p>
<p>blue</p>
<p>cyan</p>
<p>green</p>
<p>gray</p>
<p>red</p>
<p>magenta</p>
<p>yellow</p>
<p>white</p>
<p>transparent</p>
<p>Browser...</p>

<p><b>Box Color</b></p>

<p>black</p>
<p>blue</p>
<p>cyan</p>
<p>green</p>
<p>gray</p>
<p>red</p>
<p>magenta</p>
<p>yellow</p>
<p>white</p>
<p>transparent</p>
<p>Browser...</p>

<p><b>Rotate Text</b></p>

<p>-90</p>
<p>-45</p>
<p>-30</p>
<p>0</p>
<p>30</p>
<p>45</p>
<p>90</p>
<p>180</p>
<p>Dialog...</p>

<p><b>Help</b></p>
<p><b>Dismiss</b></p>

<p>Choose a font name from the <b>Font Name</b> sub-menu. Additional font names can be specified with the font browser. You can change the menu names by setting the X resources font1 through font9.</p>
<p>Choose a font color from the <b>Font Color</b> sub-menu. Additional font colors can be specified with the color browser. You can change the menu colors by setting the X resources pen1 through pen9.</p>
<p>If you select the color browser and press <b>Grab</b>, you can choose the font color by moving the pointer to the desired color on the screen and press any button.</p>
<p>If you choose to rotate the text, choose <b>Rotate Text</b> from the menu and select an angle. Typically you will only want to rotate one line of text at a time. Depending on the angle you choose, subsequent lines may end up overwriting each other.</p>
<p>Choosing a font and its color is optional. The default font is fixed and the default color is black. However, you must choose a location to begin entering text and press a button. An underscore character will appear at the location of the pointer. The cursor changes to a pencil to indicate you are in text mode. To exit immediately, press Dismiss.</p>
<p>In text mode, any key presses will display the character at the location of the underscore and advance the underscore cursor. Enter your text and once completed press Apply to finish your image annotation. To correct errors press <b>BACK SPACE</b>. To delete an entire line of text, press <b>DELETE</b>. Any text that exceeds the boundaries of the image window is automatically continued onto the next line.</p>
<p>The actual color you request for the font is saved in the image. However, the color that appears in your Image window may be different. For example, on a monochrome screen the text will appear black or white even if you choose the color red as the font color. However, the image saved to a file with <b>-write</b> is written with red lettering. To assure the correct color text in the final image, any <i>PseudoClass</i> image is promoted to <i>DirectClass</i> (see miff(5)). To force a <i>PseudoClass</i> image to remain <i>PseudoClass</i>, use <b>-colors</b>.</p> <h2>IMAGE COMPOSITING</h2>
<p>An image composite is created interactively. <b>There is no command line</b> <b>argument to composite an image</b>. To begin, choose <b>Composite</b> of the <b>Image Edit</b> from the Command widget. Alternatively, press x in the Image window.</p>
<p>First a popup window is displayed requesting you to enter an image name. Press <b>Composite</b>, <b>Grab</b> or type a file name. Press <b>Cancel</b> if you choose not to create a composite image. When you choose <b>Grab</b>, move the pointer to the desired window and press any button.</p>
<p>If the <b>Composite</b> image does not have any matte information, you are informed and the file browser is displayed again. Enter the name of a mask image. The image is typically grayscale and the same size as the composite image. If the image is not grayscale, it is converted to grayscale and the resulting intensities are used as matte information.</p>
<p>A small window appears showing the location of the cursor in the image window. You are now in composite mode. To exit immediately, press Dismiss. In composite mode, the Command widget has these options:</p>

<p><b>Operators</b></p>

<p>over</p>
<p>in</p>
<p>out</p>
<p>atop</p>
<p>xor</p>
<p>plus</p>
<p>minus</p>
<p>add</p>
<p>subtract</p>
<p>difference</p>
<p>bumpmap</p>
<p>replace</p>

<p><b>Blend</b></p>
<p><b>Displace</b></p>
<p><b>Help</b></p>
<p><b>Dismiss</b></p>

<p>Choose a composite operation from the Operators sub-menu of the Command widget. How each operator behaves is described below. image window is the image currently displayed on your X server and image is the image obtained</p>
<dl> 
<dt><b>over</b></dt> 
<dd> The result is the union of the two image shapes, with <i>image</i> obscuring <i>image</i> <i>window</i> in the region of overlap.</dd> 
<dt><b>in</b></dt> 
<dd> The result is simply <i>image</i> cut by the shape of <i>image window</i>. None of the image data of image window is in the result.</dd> 
<dt><b>out</b></dt> 
<dd> The resulting image is <i>image</i> with the shape of <i>image window</i> cut out.</dd> 
<dt><b>atop</b></dt> 
<dd> The result is the same shape as <i>image window</i>, with <i>image</i> obscuring <i>image window</i> where the image shapes overlap. Note this differs from over because the portion of image outside <i>image window</i>'s shape does not appear in the result.</dd> 
<dt><b>xor</b></dt> 
<dd> The result is the image data from both <i>image</i> and <i>image window</i> that is outside the overlap region. The overlap region is blank.</dd> 
<dt><b>plus</b></dt> 
<dd> The result is just the sum of the image data. Output values are cropped to 255 (no overflow). This operation is independent of the matte channels.</dd> 
<dt><b>minus</b></dt> 
<dd> The result of <i>image</i> - <i>image window</i>, with underflow cropped to zero. The matte channel is ignored (set to 255, full coverage).</dd> 
<dt><b>add</b></dt> 
<dd> The result of <i>image</i> + <i>image window</i>, with overflow wrapping around (mod 256).</dd> 
<dt><b>subtract</b></dt> 
<dd> The result of <i>image</i> - <i>image window</i>, with underflow wrapping around (mod 256). The add and subtract operators can be used to perform reversible transformations.</dd> 
<dt><b>difference</b></dt> 
<dd> The result of abs(<i>image</i> - <i>image window</i>). This is useful for comparing two very similar images.</dd> 
<dt><b>bumpmap</b></dt> 
<dd> The result of <i>image window</i> shaded by <i>window</i>.</dd> 
<dt><b>replace</b></dt> 
<dd> The resulting image is <i>image window</i> replaced with <i>image</i>. Here the matte information is ignored. <p>The image compositor requires a matte, or alpha channel in the image for some operations. This extra channel usually defines a mask which represents a sort of a cookie-cutter for the image. This is the case when matte is 255 (full coverage) for pixels inside the shape, zero outside, and between zero and 255 on the boundary. If image does not have a matte channel, it is initialized with 0 for any pixel matching in color to pixel location (0,0), otherwise 255. See Matte Editing for a method of defining a matte channel.</p> <p>If you choose <b>blend</b>, the composite operator becomes <b>over</b>. The image matte channel percent transparency is initialized to factor. The image window is initialized to (100-factor). Where factor is the value you specify in the Dialog widget.</p> <p><b>Displace</b> shifts the image pixels as defined by a displacement map. With this option, <i>image</i> is used as a displacement map. Black, within the displacement map, is a maximum positive displacement. White is a maximum negative displacement and middle gray is neutral. The displacement is scaled to determine the pixel shift. By default, the displacement applies in both the horizontal and vertical directions. However, if you specify <i>mask</i>, <i>image</i> is the horizontal X displacement and <i>mask</i> the vertical Y displacement.</p> <p>Note that matte information for image window is not retained for colormapped X server visuals (e.g. <i>StaticColor, StaticColor, GrayScale, PseudoColor</i>). Correct compositing behavior may require a <i>TrueColor</i> or <i>DirectColor</i> visual or a <i>Standard Colormap</i>.</p> <p>Choosing a composite operator is optional. The default operator is replace. However, you must choose a location to composite your image and press button 1. Press and hold the button before releasing and an outline of the image will appear to help you identify your location.</p> <p>The actual colors of the composite image is saved. However, the color that appears in image window may be different. For example, on a monochrome screen Image window will appear black or white even though your composited image may have many colors. If the image is saved to a file it is written with the correct colors. To assure the correct colors are saved in the final image, any PseudoClass image is promoted to <i>DirectClass</i> (see miff). To force a <i>PseudoClass</i> image to remain <i>PseudoClass</i>, use <b>-colors</b>.</p> </dd>
</dl> <h2>COLOR EDITING</h2>
<p>Changing the the color of a set of pixels is performed interactively. There is no command line argument to edit a pixel. To begin, choose <b>Color</b> from the <b>Image Edit</b> submenu of the Command widget. Alternatively, press c in the image window.</p>
<p>A small window appears showing the location of the cursor in the image window. You are now in color edit mode. To exit immediately, press <b>Dismiss</b>. In color edit mode, the <b>Command widget</b> has these options:</p>

<p><b>Method</b></p>

<p>point</p>
<p>replace</p>
<p>floodfill</p>
<p>reset</p>

<p><b>Pixel Color</b></p>

<p>black</p>
<p>blue</p>
<p>cyan</p>
<p>green</p>
<p>gray</p>
<p>red</p>
<p>magenta</p>
<p>yellow</p>
<p>white</p>
<p>Browser...</p>

<p><b>Border Color</b></p>

<p>black</p>
<p>blue</p>
<p>cyan</p>
<p>green</p>
<p>gray</p>
<p>red</p>
<p>magenta</p>
<p>yellow</p>
<p>white</p>
<p>Browser...</p>

<p><b>Fuzz</b></p>

<p>0</p>
<p>2</p>
<p>4</p>
<p>8</p>
<p>16 <br/> Dialog...</p>

<p><b>Undo</b></p>
<p><b>Help</b></p>
<p><b>Dismiss</b></p>

<p>Choose a color editing method from the <b>Method</b> sub-menu of the Command widget. The <b>point method</b> recolors any pixel selected with the pointer unless the button is released. The <b>replace method</b> recolors any pixel that matches the color of the pixel you select with a button press. <b>Floodfill</b> recolors any pixel that matches the color of the pixel you select with a button press and is a neighbor. Whereas <b>filltoborder</b> changes the matte value of any neighbor pixel that is not the border color. Finally <b>reset</b> changes the entire image to the designated color.</p>
<p>Next, choose a pixel color from the <b>Pixel Color</b> sub-menu. Additional pixel colors can be specified with the color browser. You can change the menu colors by setting the X resources pen1 through pen9.</p>
<p>Now press button 1 to select a pixel within the Image window to change its color. Additional pixels may be recolored as prescribed by the method you choose. additional pixels by increasing the Delta value.</p>
<p>If the <b>Magnify widget</b> is mapped, it can be helpful in positioning your pointer within the image (refer to button 2). Alternatively you can select a pixel to recolor from within the <b>Magnify widget</b>. Move the pointer to the <b>Magnify widget</b> and position the pixel with the cursor control keys. Finally, press a button to recolor the selected pixel (or pixels).</p>
<p>The actual color you request for the pixels is saved in the image. However, the color that appears in your Image window may be different. For example, on a monochrome screen the pixel will appear black or white even if you choose the color red as the pixel color. However, the image saved to a file with -write is written with red pixels. To assure the correct color text in the final image, any <i>PseudoClass</i> image is promoted to <i>DirectClass</i> To force a <i>PseudoClass</i> image to remain <i>PseudoClass</i>, use <b>-colors</b>.</p> <h2>MATTE EDITING</h2>
<p>Matte information within an image is useful for some operations such as image compositing. This extra channel usually defines a mask which represents a sort of a cookie-cutter for the image. This is the case when matte is 255 (full coverage) for pixels inside the shape, zero outside, and between zero and 255 on the boundary.</p>
<p>Setting the matte information in an image is done interactively. There is no command line argument to edit a pixel. To begin, and choose <b>Matte</b> of the <b>Image Edit</b> sub-menu from the Command widget.</p>
<p>Alternatively, press m in the image window.</p>
<p>A small window appears showing the location of the cursor in the image window. You are now in matte edit mode. To exit immediately, press Dismiss. In matte edit mode, the Command widget has these options:</p>

<p><b>Method</b></p>

<p>point</p>
<p>replace</p>
<p>floodfill</p>
<p>reset</p>

<p><b>Border Color</b></p>

<p>black</p>
<p>blue</p>
<p>cyan</p>
<p>green</p>
<p>gray</p>
<p>red</p>
<p>magenta</p>
<p>yellow</p>
<p>white</p>
<p>Browser...</p>

<p><b>Fuzz</b></p>

<p>0</p>
<p>2</p>
<p>4</p>
<p>8</p>
<p>16 <br/> Dialog...</p>

<p><b>Matte</b></p>
<p><b>Undo</b></p>
<p><b>Help</b></p>
<p><b>Dismiss</b></p>
<p>Choose a matte editing method from the <b>Method</b> sub-menu of the Command widget. The <b>point method</b> changes the matte value of the any pixel selected with the pointer until the button is released. The <b>replace</b> <b>method</b> changes the matte value of any pixel that matches the color of the pixel you select with a button press. <b>Floodfill</b> changes the matte value of any pixel that matches the color of the pixel you select with a button press and is a neighbor. Whereas <b>filltoborder</b> recolors any neighbor pixel that is not the border color. Finally <b>reset</b> changes the entire image to the designated matte value. Choose <b>Matte Value</b> and a dialog appears requesting a matte value. Enter a value between <b>0 and 255</b>. This value is assigned as the matte value of the selected pixel or pixels. Now, press any button to select a pixel within the Image window to change its matte value. You can change the matte value of additional pixels by increasing the Delta value. The Delta value is first added then subtracted from the red, green, and blue of the target color. Any pixels within the range also have their matte value updated. If the <b>Magnify widget</b> is mapped, it can be helpful in positioning your pointer within the image (refer to button 2). Alternatively you can select a pixel to change the matte value from within the <b>Magnify widget</b>. Move the pointer to the <b>Magnify widget</b> and position the pixel with the cursor control keys. Finally, press a button to change the matte value of the selected pixel (or pixels). Matte information is only valid in a <i>DirectClass image</i>. Therefore, any <i>PseudoClass</i> image is promoted to <i>DirectClass</i>. Note that matte information for <i>PseudoClass</i> is not retained for colormapped X server visuals (e.g. <i>StaticColor, StaticColor, GrayScale, PseudoColor</i>) unless you immediately save your image to a file (refer to Write). Correct matte editing behavior may require a <i>TrueColor</i> or <i>DirectColor</i> visual or a <i>Standard Colormap</i>.</p> <h2>IMAGE DRAWING</h2>
<p>An image is drawn upon interactively. <b>There is no command line argument</b> <b>to draw on an image</b>. To begin, choose <b>Draw</b> of the Image <b>Edit</b> sub-menu from the Command widget. Alternatively, press d in the image window.</p>
<p>The cursor changes to a crosshair to indicate you are in draw mode. To exit immediately, press Dismiss. In draw mode, the Command widget has these options:</p>

<p><b>Primitive</b></p>

<p>point</p>
<p>line</p>
<p>rectangle</p>
<p>fill rectangle</p>
<p>circle</p>
<p>fill circle</p>
<p>ellipse</p>
<p>fill ellipse</p>
<p>polygon</p>
<p>fill polygon</p>

<p><b>Color</b></p>

<p>black</p>
<p>blue</p>
<p>cyan</p>
<p>green</p>
<p>gray</p>
<p>red</p>
<p>magenta</p>
<p>yellow</p>
<p>white</p>
<p>transparent</p>
<p>Browser...</p>

<p><b>Stipple</b></p>

<p>Brick</p>
<p>Diagonal</p>
<p>Scales</p>
<p>Vertical</p>
<p>Wavy</p>
<p>Translucent</p>
<p>Opaque</p>
<p>Open...</p>

<p><b>Width</b></p>

<p>1</p>
<p>2</p>
<p>4</p>
<p>8</p>
<p>16 <br/> Dialog...</p>

<p><b>Undo</b></p>
<p><b>Help</b></p>
<p><b>Dismiss</b></p>
<p>Choose a drawing primitive from the <b>Primitive</b> sub-menu.</p>
<p>Next, choose a color from the <b>Color</b> sub-menu. Additional colors can be specified with the color browser. You can change the menu colors by setting the X resources pen1 through pen9. The transparent color updates the image matte channel and is useful for image compositing.</p>
<p>If you choose the color browser and press <b>Grab</b>, you can select the primitive color by moving the pointer to the desired color on the screen and press any button. The transparent color updates the image matte channel and is useful for image compositing.</p>
<p>Choose a stipple, if appropriate, from the <b>Stipple</b> sub-menu. Additional stipples can be specified with the file browser. Stipples obtained from the file browser must be on disk in the X11 bitmap format.</p>
<p>Choose a line width, if appropriate, from the <b>Width</b> sub-menu. To choose a specific width select the <b>Dialog</b> widget.</p>
<p>Choose a point in the image window and press button 1 and hold. Next, move the pointer to another location in the image. As you move, a line connects the initial location and the pointer. When you release the button, the image is updated with the primitive you just drew. For polygons, the image is updated when you press and release the button without moving the pointer.</p>
<p>To cancel image drawing, move the pointer back to the starting point of the line and release the button.</p> <h2>REGION OF INTEREST</h2>
<p>To begin, press choose Region of Interest of the Pixel Transform sub-menu from the Command widget. Alternatively, press R in the image window.</p>
<p>A small window appears showing the location of the cursor in the image window. You are now in region of interest mode. In region of interest mode, the Command widget has these options:</p>

<p><b>Help</b></p>
<p><b>Dismiss</b></p>

<p>To define a region of interest, press button 1 and drag. The region of interest is defined by a highlighted rectangle that expands or contracts as it follows the pointer. Once you are satisfied with the region of interest, release the button. You are now in apply mode. In apply mode the Command widget has these options:</p>

<p><b>File</b></p>

<p>Save...</p>
<p>Print...</p>

<p><b>Edit</b></p>

<p>Undo</p>
<p>Redo</p>

<p><b>Transform</b></p>

<p>Flip</p>
<p>Flop</p>
<p>Rotate Right</p>
<p>Rotate Left</p>

<p><b>Enhance</b></p>

<p>Hue...</p>
<p>Saturation...</p>
<p>Brightness...</p>
<p>Gamma...</p>
<p>Spiff</p>
<p>Dull</p>
<p>Equalize</p>
<p>Normalize</p>
<p>Negate</p>
<p>GRAYscale</p>
<p>Quantize...</p>

<p><b>Effects</b></p>

<p>Despeckle</p>
<p>Emboss</p>
<p>Reduce Noise</p>
<p>Add Noise</p>
<p>Sharpen...</p>
<p>Blur...</p>
<p>Threshold...</p>
<p>Edge Detect...</p>
<p>Spread...</p>
<p>Shade...</p>
<p>Raise...</p>
<p>Segment...</p>

<p><b>F/X</b></p>

<p>Solarize...</p>
<p>Swirl...</p>
<p>Implode...</p>
<p>Wave...</p>
<p>Oil Paint</p>
<p>Charcoal Draw...</p>

<p><b>Miscellany</b></p>

<p>Image Info</p>
<p>Zoom Image</p>
<p>Show Preview...</p>
<p>Show Histogram</p>
<p>Show Matte</p>

<p><b>Help</b></p>
<p><b>Dismiss</b></p>

<p>You can make adjustments to the region of interest by moving the pointer to one of the rectangle corners, pressing a button, and dragging. Finally, choose an image processing technique from the Command widget. You can choose more than one image processing technique to apply to an area. Alternatively, you can move the region of interest before applying another image processing technique. To exit, press Dismiss.</p> <h2>IMAGE PANNING</h2>
<p>When an image exceeds the width or height of the X server screen, display maps a small panning icon. The rectangle within the panning icon shows the area that is currently displayed in the the image window. To pan about the image, press any button and drag the pointer within the panning icon. The pan rectangle moves with the pointer and the image window is updated to reflect the location of the rectangle within the panning icon. When you have selected the area of the image you wish to view, release the button.</p>
<p>Use the arrow keys to pan the image one pixel up, down, left, or right within the image window.</p>
<p>The panning icon is withdrawn if the image becomes smaller than the dimensions of the X server screen.</p> <h2>USER PREFERENCES</h2>
<p>Preferences affect the default behavior of <b><a href="/docs/linux/man/1-display/">display</a>(1)</b>. The preferences are either true or false and are stored in your home directory as .displayrc: <br/>
</p>
<p> <br/> <b> </b><b>display image centered on a backdrop</b>&quot; <br/> <br/> <br/>
</p>
<p>This backdrop covers the entire workstation screen and is useful for hiding other X window activity while viewing the image. The color of the backdrop is specified as the background color. Refer to X Resources for details. <br/> <br/> <b> </b><b>confirm on program exit</b>&quot; <br/> <br/> <br/>
</p>
<p>Ask for a confirmation before exiting the <b><a href="/docs/linux/man/1-display/">display</a>(1)</b> program. <br/> <br/> <b> </b><b>correct image for display gamma</b>&quot; <br/> <br/> <br/>
</p>
<p>If the image has a known gamma, the gamma is corrected to match that of the X server (see the X Resource<b> displayGamma</b>). <br/> <br/> <b> </b><b>display warning messages</b>&quot; <br/> <br/> <br/>
</p>
<p>Display any warning messages. <br/> <br/> <b> </b><b>apply Floyd/Steinberg error diffusion to image</b>&quot; <br/> <br/> <br/>
</p>
<p>The basic strategy of dithering is to trade intensity resolution for spatial resolution by averaging the intensities of several neighboring pixels. Images which suffer from severe contouring when reducing colors can be improved with this preference. <br/> <br/> <b> </b><b>use a shared colormap for colormapped X visuals</b>&quot; <br/> <br/> <br/>
</p>
<p>This option only applies when the default X server visual is <i>PseudoColor</i> or <i>GRAYScale</i>. Refer to <b>-visual</b> for more details. By default, a shared colormap is allocated. The image shares colors with other X clients. Some image colors could be approximated, therefore your image may look very different than intended. Otherwise the image colors appear exactly as they are defined. However, other clients may go technicolor when the image colormap is installed. <br/> <br/> <b> </b><b>display images as an X server pixmap</b>&quot; <br/> <br/> <br/>
</p>
<p>Images are maintained as a XImage by default. Set this resource to True to utilize a server Pixmap instead. This option is useful if your image exceeds the dimensions of your server screen and you intend to pan the image. Panning is much faster with Pixmaps than with a XImage. Pixmaps are considered a precious resource, use them with discretion. <br/>
</p>
 <h2>GM IDENTIFY</h2>
<p><b>Identify</b> describes the format and characteristics of one or more image files as internally supported by the software. It will also report if an image is incomplete or corrupt. The information displayed includes the scene number, the file name, the width and height of the image, whether the image is colormapped or not, the number of colors in the image, the number of bytes in the image, the format of the image (JPEG, PNM, etc.), and finally the number of seconds in both user time and elapsed time it took to read and process the image. If -verbose or +ping are provided as an option, the pixel read rate is also displayed. An example line output from <b>identify</b> follows:</p>

<pre>    images/aquarium.miff 640x480 PseudoClass 256c
           308135b MIFF 0.000u 0:01</pre>
<p>If -verbose is set, expect additional output including any image comment:</p>

<pre>    Image: images/aquarium.miff
    class: PseudoClass
    colors: 256
    signature: eb5dca81dd93ae7e6ffae99a527eb5dca8...
    matte: False
    geometry: 640x480
       depth: 8
    bytes: 308135
    format: MIFF
    comments:
    Imported from MTV raster image: aquarium.mtv</pre>
<p>For some formats, additional format-specific information about the file will be written if the -debug coder or -debug all option is used.</p> <h2>IDENTIFY OPTIONS</h2>
<p>Options are processed in command line order. Any option you specify on the command line remains in effect for the set of images immediately following, until the set is terminated by the appearance of any option or <b>-noop</b>.</p>
<p>For a more detailed description of each option, see Options, above.</p>

<dl> 
<dt><b>-authenticate <i>&lt;string&gt; </i></b></dt> 
<dd>decrypt image with this password</dd> 
<dt><b>-debug <i>&lt;events&gt; </i></b></dt> 
<dd>enable debug printout</dd> 
<dt><b>-define <i>&lt;key&gt;{=&lt;value&gt;},... </i></b></dt> 
<dd>add coder/decoder specific options</dd> 
<dt><b>-density <i>&lt;width&gt;x&lt;height&gt; </i></b></dt> 
<dd>horizontal and vertical resolution in pixels of the image</dd> 
<dt><b>-depth <i>&lt;value&gt; </i></b></dt> 
<dd>depth of the image</dd> 
<dt><b>-format <i>&lt;string&gt; </i></b></dt> 
<dd>output formatted image characteristics</dd> 
<dt><b>-help</b></dt> 
<dd>print usage instructions</dd> 
<dt><b>-interlace <i>&lt;type&gt; </i></b></dt> 
<dd>the type of interlacing scheme</dd> 
<dt><b>-limit <i>&lt;type&gt; &lt;value&gt; </i></b></dt> 
<dd>Disk, File, Images, Map, Memory, Pixels, Width, Height, Read, Threads, or Write resource limit</dd> 
<dt><b>-log <i>&lt;string&gt; </i></b></dt> 
<dd>Specify format for debug log</dd> 
<dt><b>-ping</b></dt> 
<dd>efficiently determine image characteristics</dd> 
<dt><b>-sampling-factor <i>&lt;horizontal_factor&gt;x&lt;vertical_factor&gt; </i></b></dt> 
<dd>chroma subsampling factors</dd> 
<dt><b>-size <i>&lt;width&gt;x&lt;height&gt;{+offset} </i></b></dt> 
<dd>width and height of the image</dd> 
<dt><b>-verbose</b></dt> 
<dd>print detailed information about the image</dd> 
<dt><b>-version</b></dt> 
<dd>print detailed GraphicsMagick version/build information</dd> 
<dt><b>-version</b></dt> 
<dd>print compact GNU-style GraphicsMagick version information <p>For a more detailed description of each option, see Options, above.</p>  </dd>
</dl> <h2>GM IMPORT</h2>
<p><b>Import</b> reads an image from any visible window on an X server and outputs it as an image file. You can capture a single window, the entire screen, or any rectangular portion of the screen. Use <i>display</i> for redisplay, printing, editing, formatting, archiving, image processing, etc. of the captured image.</p>
<p>The target window can be specified by id, name, or may be selected by clicking the mouse in the desired window. If you press a button and then drag, a rectangle will form which expands and contracts as the mouse moves. To save the portion of the screen defined by the rectangle, just release the button. The keyboard bell is rung once at the beginning of the screen capture and twice when it completes.</p> <h2>EXAMPLES</h2>
<p>To select an X window or an area of the screen with the mouse and save it in the MIFF image format to a file entitled window.miff, use:</p>

<pre>    gm import window.miff</pre>
<p>To select an X window or an area of the screen with the mouse and save it in the Encapsulated PostScript format to include in another document, use:</p>

<pre>    gm import figure.eps</pre>
<p>To capture the entire X server screen in the JPEG image format in a file entitled root.jpeg, without using the mouse, use:</p>

<pre>    gm import -window root root.jpeg</pre>
<p>To capture the 512x256 area at the upper right corner of the X server screen in the PNG image format in a well-compressed file entitled corner.png, without using the mouse, use:</p>

<pre>    gm import -window root -crop 512x256-0+0 -quality 90
           corner.png</pre> <h2>OPTIONS</h2>
<p>Options are processed in command line order. Any option you specify on the command line remains in effect until it is explicitly changed by specifying the option again with a different effect.</p>
<p><b>Import</b> options can appear on the command line or in your X resources file. See <i>X(1)</i>. Options on the command line supersede values specified in your X resources file.</p>
<p>For a more detailed description of each option, see Options, above.</p>

<dl> 
<dt><b>-bordercolor <i>&lt;color&gt; </i></b></dt> 
<dd>the border color</dd> 
<dt><b>-colors <i>&lt;value&gt; </i></b></dt> 
<dd>preferred number of colors in the image</dd> 
<dt><b>-colorspace <i>&lt;value&gt; </i></b></dt> 
<dd>the type of colorspace</dd> 
<dt><b>-comment <i>&lt;string&gt; </i></b></dt> 
<dd>annotate an image with a comment</dd> 
<dt><b>-crop <i>&lt;width&gt;x&lt;height&gt;{+-}&lt;x&gt;{+-}&lt;y&gt;{%} </i></b></dt> 
<dd>preferred size and location of the cropped image</dd> 
<dt><b>-debug <i>&lt;events&gt; </i></b></dt> 
<dd>enable debug printout</dd> 
<dt><b>-define <i>&lt;key&gt;{=&lt;value&gt;},... </i></b></dt> 
<dd>add coder/decoder specific options</dd> 
<dt><b>-delay <i>&lt;1/100ths of a second&gt; </i></b></dt> 
<dd>display the next image after pausing</dd> 
<dt><b>-density <i>&lt;width&gt;x&lt;height&gt; </i></b></dt> 
<dd>horizontal and vertical resolution in pixels of the image</dd> 
<dt><b>-depth <i>&lt;value&gt; </i></b></dt> 
<dd>depth of the image</dd> 
<dt><b>-descend</b></dt> 
<dd>obtain image by descending window hierarchy</dd> 
<dt><b>-display <i>&lt;host:display[.screen]&gt; </i></b></dt> 
<dd>specifies the X server to contact</dd> 
<dt><b>-dispose <i>&lt;method&gt; </i></b></dt> 
<dd>GIF disposal method</dd> 
<dt><b>-dither</b></dt> 
<dd>apply Floyd/Steinberg error diffusion to the image</dd> 
<dt><b>-encoding <i>&lt;type&gt; </i></b></dt> 
<dd>specify the text encoding</dd> 
<dt><b>-endian <i>&lt;type&gt; </i></b></dt> 
<dd>specify endianness (MSB, LSB, or Native) of image</dd> 
<dt><b>-frame</b></dt> 
<dd>include the X window frame in the imported image</dd> 
<dt><b>-geometry <i>&lt;width&gt;x&lt;height&gt;{+-}&lt;x&gt;{+-}&lt;y&gt;{%}{@}{!}{^}{&lt;}{&gt;} </i></b></dt> 
<dd>Specify dimension, offset, and resize options.</dd> 
<dt><b>-help</b></dt> 
<dd>print usage instructions</dd> 
<dt><b>-interlace <i>&lt;type&gt; </i></b></dt> 
<dd>the type of interlacing scheme</dd> 
<dt><b>-label <i>&lt;name&gt; </i></b></dt> 
<dd>assign a label to an image</dd> 
<dt><b>-limit <i>&lt;type&gt; &lt;value&gt; </i></b></dt> 
<dd>Disk, File, Images, Map, Memory, Pixels, Width, Height, Read, Threads, or Write resource limit</dd> 
<dt><b>-log <i>&lt;string&gt; </i></b></dt> 
<dd>Specify format for debug log</dd> 
<dt><b>-monitor</b></dt> 
<dd>show progress indication</dd> 
<dt><b>-monochrome</b></dt> 
<dd>transform the image to black and white</dd> 
<dt><b>-negate</b></dt> 
<dd>replace every pixel with its complementary color</dd> 
<dt><b>-page <i>&lt;width&gt;x&lt;height&gt;{+-}&lt;x&gt;{+-}&lt;y&gt;{%}{!}{&lt;}{&gt;} </i></b></dt> 
<dd>size and location of an image canvas</dd> 
<dt><b>-pause <i>&lt;seconds&gt; </i></b></dt> 
<dd>pause between snapshots [import]</dd> 
<dt><b>-ping</b></dt> 
<dd>efficiently determine image characteristics</dd> 
<dt><b>-pointsize <i>&lt;value&gt; </i></b></dt> 
<dd>pointsize of the PostScript, X11, or TrueType font</dd> 
<dt><b>-quality <i>&lt;value&gt; </i></b></dt> 
<dd>JPEG/MIFF/PNG/TIFF compression level</dd> 
<dt><b>-resize <i>&lt;width&gt;x&lt;height&gt;{%}{@}{!}{&lt;}{&gt;} </i></b></dt> 
<dd>resize an image</dd> 
<dt><b>-rotate <i>&lt;degrees&gt;{&lt;}{&gt;} </i></b></dt> 
<dd>rotate the image</dd> 
<dt><b>-sampling-factor <i>&lt;horizontal_factor&gt;x&lt;vertical_factor&gt; </i></b></dt> 
<dd>chroma subsampling factors</dd> 
<dt><b>-scene <i>&lt;value&gt; </i></b></dt> 
<dd>set scene number</dd> 
<dt><b>-screen</b></dt> 
<dd>specify the screen to capture</dd> 
<dt><b>-set <i>&lt;attribute&gt; &lt;value&gt; </i></b></dt> 
<dd>set an image attribute</dd> 
<dt><b>+set <i>&lt;attribute&gt; </i></b></dt> 
<dd>unset an image attribute</dd> 
<dt><b>-silent</b></dt> 
<dd>operate silently</dd> 
<dt><b>-snaps <i>&lt;value&gt; </i></b></dt> 
<dd>number of screen snapshots</dd> 
<dt><b>-thumbnail <i>&lt;width&gt;x&lt;height&gt;{%}{@}{!}{&lt;}{&gt;} </i></b></dt> 
<dd>resize an image (quickly)</dd> 
<dt><b>-transparent <i>&lt;color&gt; </i></b></dt> 
<dd>make this color transparent within the image</dd> 
<dt><b>-trim</b></dt> 
<dd>trim an image</dd> 
<dt><b>-verbose</b></dt> 
<dd>print detailed information about the image</dd> 
<dt><b>-version</b></dt> 
<dd>print detailed GraphicsMagick version/build information</dd> 
<dt><b>-version</b></dt> 
<dd>print compact GNU-style GraphicsMagick version information <p>For a more detailed description of each option, see Options, above.</p>  </dd>
</dl> <h2>GM MOGRIFY</h2>
<p><b>Mogrify</b> transforms an image or a sequence of images. These transforms include image scaling, image rotation, color reduction, and others. Each transmogrified image overwrites the corresponding original image, unless an option such as <b>-format</b> causes the output filename to be different from the input filename.</p>
<p>The graphics formats supported by <b>mogrify</b> are listed in <i>GraphicsMagick(1)</i>.</p> <h2>EXAMPLES</h2>
<p>To convert all the TIFF files in a particular directory to JPEG, use:</p>

<pre>    gm mogrify -format jpeg *.tiff</pre>
<p>To convert a directory full of JPEG images to thumbnails, use:</p>

<pre>    gm mogrify -size 120x120 *.jpg -resize 120x120 +profile &quot;*&quot;</pre>
<p>In this example, '-size 120x120' gives a hint to the JPEG decoder that the images are going to be downscaled to 120x120, allowing it to run faster by avoiding returning full-resolution images to GraphicsMagick for the subsequent resizing operation. The ´-resize 120x120' specifies the desired dimensions of the output images. It will be scaled so its largest dimension is 120 pixels. The ´+profile &quot;*&quot;' removes any ICM, EXIF, IPTC, or other profiles that might be present in the input and aren't needed in the thumbnails.</p>
<p>To scale an image of a cockatoo to exactly 640 pixels in width and 480 pixels in height, use:</p>

<pre>    gm mogrify -resize 640x480! cockatoo.miff</pre> <h2>OPTIONS</h2>
<p>Options are processed in command line order. Any option you specify on the command line remains in effect for the set of images that follows, until the set is terminated by the appearance of any option or <b>-noop</b>.</p>
<p>For a more detailed description of each option, see Options, above.</p>

<dl> 
<dt><b>-affine <i>&lt;matrix&gt; </i></b></dt> 
<dd>drawing transform matrix</dd> 
<dt><b>-antialias</b></dt> 
<dd>remove pixel aliasing</dd> 
<dt><b>-asc-cdl <i>&lt;spec&gt; </i></b></dt> 
<dd>apply ASC CDL color transform</dd> 
<dt><b>-authenticate <i>&lt;string&gt; </i></b></dt> 
<dd>decrypt image with this password</dd> 
<dt><b>-auto-orient</b></dt> 
<dd>orient (rotate) image so it is upright</dd> 
<dt><b>-background <i>&lt;color&gt; </i></b></dt> 
<dd>the background color</dd> 
<dt><b>-black-threshold <i>red[,green][,blue][,opacity] </i></b></dt> 
<dd>pixels below the threshold become black</dd> 
<dt><b>-blue-primary <i>&lt;x&gt;,&lt;y&gt; </i></b></dt> 
<dd>blue chromaticity primary point</dd> 
<dt><b>-blur <i>&lt;radius&gt;{x&lt;sigma&gt;} </i></b></dt> 
<dd>blur the image with a Gaussian operator</dd> 
<dt><b>-border <i>&lt;width&gt;x&lt;height&gt; </i></b></dt> 
<dd>surround the image with a border of color</dd> 
<dt><b>-bordercolor <i>&lt;color&gt; </i></b></dt> 
<dd>the border color</dd> 
<dt><b>-channel <i>&lt;type&gt; </i></b></dt> 
<dd>the type of channel</dd> 
<dt><b>-charcoal <i>&lt;factor&gt; </i></b></dt> 
<dd>simulate a charcoal drawing</dd> 
<dt><b>-colorize <i>&lt;value&gt; </i></b></dt> 
<dd>colorize the image with the pen color</dd> 
<dt><b>-colors <i>&lt;value&gt; </i></b></dt> 
<dd>preferred number of colors in the image</dd> 
<dt><b>-colorspace <i>&lt;value&gt; </i></b></dt> 
<dd>the type of colorspace</dd> 
<dt><b>-comment <i>&lt;string&gt; </i></b></dt> 
<dd>annotate an image with a comment</dd> 
<dt><b>-compose <i>&lt;operator&gt; </i></b></dt> 
<dd>the type of image composition</dd> 
<dt><b>-compress <i>&lt;type&gt; </i></b></dt> 
<dd>the type of image compression</dd> 
<dt><b>-contrast</b></dt> 
<dd>enhance or reduce the image contrast</dd> 
<dt><b>-convolve <i>&lt;kernel&gt; </i></b></dt> 
<dd>convolve image with the specified convolution kernel</dd> 
<dt><b>-create-directories</b></dt> 
<dd>create output directory if required</dd> 
<dt><b>-crop <i>&lt;width&gt;x&lt;height&gt;{+-}&lt;x&gt;{+-}&lt;y&gt;{%} </i></b></dt> 
<dd>preferred size and location of the cropped image</dd> 
<dt><b>-cycle <i>&lt;amount&gt; </i></b></dt> 
<dd>displace image colormap by amount</dd> 
<dt><b>-debug <i>&lt;events&gt; </i></b></dt> 
<dd>enable debug printout</dd> 
<dt><b>-define <i>&lt;key&gt;{=&lt;value&gt;},... </i></b></dt> 
<dd>add coder/decoder specific options</dd> 
<dt><b>-delay <i>&lt;1/100ths of a second&gt; </i></b></dt> 
<dd>display the next image after pausing</dd> 
<dt><b>-density <i>&lt;width&gt;x&lt;height&gt; </i></b></dt> 
<dd>horizontal and vertical resolution in pixels of the image</dd> 
<dt><b>-depth <i>&lt;value&gt; </i></b></dt> 
<dd>depth of the image</dd> 
<dt><b>-despeckle</b></dt> 
<dd>reduce the speckles within an image</dd> 
<dt><b>-display <i>&lt;host:display[.screen]&gt; </i></b></dt> 
<dd>specifies the X server to contact</dd> 
<dt><b>-dispose <i>&lt;method&gt; </i></b></dt> 
<dd>GIF disposal method</dd> 
<dt><b>-dither</b></dt> 
<dd>apply Floyd/Steinberg error diffusion to the image</dd> 
<dt><b>-draw <i>&lt;string&gt; </i></b></dt> 
<dd>annotate an image with one or more graphic primitives</dd> 
<dt><b>-edge <i>&lt;radius&gt; </i></b></dt> 
<dd>detect edges within an image</dd> 
<dt><b>-emboss <i>&lt;radius&gt; </i></b></dt> 
<dd>emboss an image</dd> 
<dt><b>-encoding <i>&lt;type&gt; </i></b></dt> 
<dd>specify the text encoding</dd> 
<dt><b>-endian <i>&lt;type&gt; </i></b></dt> 
<dd>specify endianness (MSB, LSB, or Native) of image</dd> 
<dt><b>-enhance</b></dt> 
<dd>apply a digital filter to enhance a noisy image</dd> 
<dt><b>-equalize</b></dt> 
<dd>perform histogram equalization to the image</dd> 
<dt><b>-extent <i>&lt;width&gt;x&lt;height&gt;{+-}&lt;x&gt;{+-}&lt;y&gt; </i></b></dt> 
<dd>composite image on background color canvas image</dd> 
<dt><b>-fill <i>&lt;color&gt; </i></b></dt> 
<dd>color to use when filling a graphic primitive</dd> 
<dt><b>-filter <i>&lt;type&gt; </i></b></dt> 
<dd>use this type of filter when resizing an image</dd> 
<dt><b>-flip</b></dt> 
<dd>create a &quot;mirror image&quot;</dd> 
<dt><b>-flop</b></dt> 
<dd>create a &quot;mirror image&quot;</dd> 
<dt><b>-font <i>&lt;name&gt; </i></b></dt> 
<dd>use this font when annotating the image with text</dd> 
<dt><b>-format <i>&lt;type&gt; </i></b></dt> 
<dd>the image format type</dd> 
<dt><b>-frame <i>&lt;width&gt;x&lt;height&gt;+&lt;outer bevel width&gt;+&lt;inner bevel width&gt; </i></b></dt> 
<dd>surround the image with an ornamental border</dd> 
<dt><b>-fuzz <i>&lt;distance&gt;{%} </i></b></dt> 
<dd>colors within this Euclidean distance are considered equal</dd> 
<dt><b>-gamma <i>&lt;value&gt; </i></b></dt> 
<dd>level of gamma correction</dd> 
<dt><b>-gaussian <i>&lt;radius&gt;{x&lt;sigma&gt;} </i></b></dt> 
<dd>blur the image with a Gaussian operator</dd> 
<dt><b>-geometry <i>&lt;width&gt;x&lt;height&gt;{+-}&lt;x&gt;{+-}&lt;y&gt;{%}{@}{!}{^}{&lt;}{&gt;} </i></b></dt> 
<dd>Specify dimension, offset, and resize options.</dd> 
<dt><b>-gravity <i>&lt;type&gt; </i></b></dt> 
<dd>direction primitive gravitates to when annotating the image.</dd> 
<dt><b>-green-primary <i>&lt;x&gt;,&lt;y&gt; </i></b></dt> 
<dd>green chromaticity primary point</dd> 
<dt><b>-hald-clut <i>&lt;clut&gt; </i></b></dt> 
<dd>apply a Hald CLUT to the image</dd> 
<dt><b>-help</b></dt> 
<dd>print usage instructions</dd> 
<dt><b>-implode <i>&lt;factor&gt; </i></b></dt> 
<dd>implode image pixels about the center</dd> 
<dt><b>-interlace <i>&lt;type&gt; </i></b></dt> 
<dd>the type of interlacing scheme</dd> 
<dt><b>-label <i>&lt;name&gt; </i></b></dt> 
<dd>assign a label to an image</dd> 
<dt><b>-lat <i>&lt;width&gt;x&lt;height&gt;{+-}&lt;offset&gt;{%} </i></b></dt> 
<dd>perform local adaptive thresholding</dd> 
<dt><b>-level <i>&lt;black_point&gt;{,&lt;gamma&gt;}{,&lt;white_point&gt;}{%} </i></b></dt> 
<dd>adjust the level of image contrast</dd> 
<dt><b>-limit <i>&lt;type&gt; &lt;value&gt; </i></b></dt> 
<dd>Disk, File, Images, Map, Memory, Pixels, Width, Height, Read, Threads, or Write resource limit</dd> 
<dt><b>-linewidth</b></dt> 
<dd>the line width for subsequent draw operations</dd> 
<dt><b>-list <i>&lt;type&gt; </i></b></dt> 
<dd>the type of list</dd> 
<dt><b>-log <i>&lt;string&gt; </i></b></dt> 
<dd>Specify format for debug log</dd> 
<dt><b>-loop <i>&lt;iterations&gt; </i></b></dt> 
<dd>add Netscape loop extension to your GIF animation</dd> 
<dt><b>-magnify</b></dt> 
<dd>magnify the image</dd> 
<dt><b>-map <i>&lt;filename&gt; </i></b></dt> 
<dd>choose a particular set of colors from this image</dd> 
<dt><b>-mask <i>&lt;filename&gt; </i></b></dt> 
<dd>Specify a clipping mask</dd> 
<dt><b>-matte</b></dt> 
<dd>store matte channel if the image has one</dd> 
<dt><b>-mattecolor <i>&lt;color&gt; </i></b></dt> 
<dd>specify the color to be used with the <b>-frame</b> option</dd> 
<dt><b>-median <i>&lt;radius&gt; </i></b></dt> 
<dd>apply a median filter to the image</dd> 
<dt><b>-minify <i>&lt;factor&gt; </i></b></dt> 
<dd>minify the image</dd> 
<dt><b>-modulate <i>brightness[,saturation[,hue]] </i></b></dt> 
<dd>vary the brightness, saturation, and hue of an image</dd> 
<dt><b>-monitor</b></dt> 
<dd>show progress indication</dd> 
<dt><b>-monochrome</b></dt> 
<dd>transform the image to black and white</dd> 
<dt><b>-motion-blur <i>&lt;radius&gt;{x&lt;sigma&gt;}{+angle} </i></b></dt> 
<dd>Simulate motion blur</dd> 
<dt><b>-negate</b></dt> 
<dd>replace every pixel with its complementary color</dd> 
<dt><b>-noise <i>&lt;radius|type&gt; </i></b></dt> 
<dd>add or reduce noise in an image</dd> 
<dt><b>-noop</b></dt> 
<dd>NOOP (no option)</dd> 
<dt><b>-normalize</b></dt> 
<dd>transform image to span the full range of color values</dd> 
<dt><b>-opaque <i>&lt;color&gt; </i></b></dt> 
<dd>change this color to the pen color within the image</dd> 
<dt><b>-operator <i>channel operator rvalue[%] </i></b></dt> 
<dd>apply a mathematical, bitwise, or value operator to an image channel</dd> 
<dt><b>-ordered-dither <i>&lt;channeltype&gt; &lt;NxN&gt; </i></b></dt> 
<dd>ordered dither the image</dd> 
<dt><b>-output-directory <i>&lt;directory&gt; </i></b></dt> 
<dd>output files to directory</dd> 
<dt><b>-orient <i>&lt;orientation&gt; </i></b></dt> 
<dd>Set the image orientation attribute</dd> 
<dt><b>-page <i>&lt;width&gt;x&lt;height&gt;{+-}&lt;x&gt;{+-}&lt;y&gt;{%}{!}{&lt;}{&gt;} </i></b></dt> 
<dd>size and location of an image canvas</dd> 
<dt><b>-paint <i>&lt;radius&gt; </i></b></dt> 
<dd>simulate an oil painting</dd> 
<dt><b>-pen <i>&lt;color&gt; </i></b></dt> 
<dd>(This option has been replaced by the -fill option)</dd> 
<dt><b>-pointsize <i>&lt;value&gt; </i></b></dt> 
<dd>pointsize of the PostScript, X11, or TrueType font</dd> 
<dt><b>-profile <i>&lt;filename&gt; </i></b></dt> 
<dd>add ICM, IPTC, or generic profile to image</dd> 
<dt><b>-preserve-timestamp</b></dt> 
<dd>preserve the original timestamps of the file</dd> 
<dt><b>-quality <i>&lt;value&gt; </i></b></dt> 
<dd>JPEG/MIFF/PNG/TIFF compression level</dd> 
<dt><b>-raise <i>&lt;width&gt;x&lt;height&gt; </i></b></dt> 
<dd>lighten or darken image edges</dd> 
<dt><b>-random-threshold <i>&lt;channeltype&gt; &lt;LOWxHIGH&gt; </i></b></dt> 
<dd>random threshold the image</dd> 
<dt><b>-recolor <i>&lt;matrix&gt; </i></b></dt> 
<dd>apply a color translation matrix to image channels</dd> 
<dt><b>-map <i>&lt;filename&gt; </i></b></dt> 
<dd>choose a particular set of colors from this image</dd> 
<dt><b>-red-primary <i>&lt;x&gt;,&lt;y&gt; </i></b></dt> 
<dd>red chromaticity primary point</dd> 
<dt><b>-region <i>&lt;width&gt;x&lt;height&gt;{+-}&lt;x&gt;{+-}&lt;y&gt; </i></b></dt> 
<dd>apply options to a portion of the image</dd> 
<dt><b>-render</b></dt> 
<dd>render vector operations</dd> 
<dt><b>-repage <i> &lt;width&gt;x&lt;height&gt;+xoff+yoff[!] </i></b></dt> 
<dd>Adjust image page offsets</dd> 
<dt><b>-resample <i>&lt;horizontal&gt;x&lt;vertical&gt; </i></b></dt> 
<dd>Resample image to specified horizontal and vertical resolution</dd> 
<dt><b>-resize <i>&lt;width&gt;x&lt;height&gt;{%}{@}{!}{&lt;}{&gt;} </i></b></dt> 
<dd>resize an image</dd> 
<dt><b>-roll <i>{+-}&lt;x&gt;{+-}&lt;y&gt; </i></b></dt> 
<dd>roll an image vertically or horizontally</dd> 
<dt><b>-rotate <i>&lt;degrees&gt;{&lt;}{&gt;} </i></b></dt> 
<dd>rotate the image</dd> 
<dt><b>-sample <i>&lt;geometry&gt; </i></b></dt> 
<dd>scale image using pixel sampling</dd> 
<dt><b>-sampling-factor <i>&lt;horizontal_factor&gt;x&lt;vertical_factor&gt; </i></b></dt> 
<dd>chroma subsampling factors</dd> 
<dt><b>-scale <i>&lt;geometry&gt; </i></b></dt> 
<dd>scale the image.</dd> 
<dt><b>-scene <i>&lt;value&gt; </i></b></dt> 
<dd>set scene number</dd> 
<dt><b>-set <i>&lt;attribute&gt; &lt;value&gt; </i></b></dt> 
<dd>set an image attribute</dd> 
<dt><b>+set <i>&lt;attribute&gt; </i></b></dt> 
<dd>unset an image attribute</dd> 
<dt><b>-segment <i>&lt;cluster threshold&gt;x&lt;smoothing threshold&gt; </i></b></dt> 
<dd>segment an image</dd> 
<dt><b>-shade <i>&lt;azimuth&gt;x&lt;elevation&gt; </i></b></dt> 
<dd>shade the image using a distant light source</dd> 
<dt><b>-sharpen <i>&lt;radius&gt;{x&lt;sigma&gt;} </i></b></dt> 
<dd>sharpen the image</dd> 
<dt><b>-shave <i>&lt;width&gt;x&lt;height&gt;{%} </i></b></dt> 
<dd>shave pixels from the image edges</dd> 
<dt><b>-shear <i>&lt;x degrees&gt;x&lt;y degrees&gt; </i></b></dt> 
<dd>shear the image along the X or Y axis</dd> 
<dt><b>-size <i>&lt;width&gt;x&lt;height&gt;{+offset} </i></b></dt> 
<dd>width and height of the image</dd> 
<dt><b>-solarize <i>&lt;factor&gt; </i></b></dt> 
<dd>negate all pixels above the threshold level</dd> 
<dt><b>-spread <i>&lt;amount&gt; </i></b></dt> 
<dd>displace image pixels by a random amount</dd> 
<dt><b>-strip</b></dt> 
<dd>remove all profiles and text attributes from the image</dd> 
<dt><b>-stroke <i>&lt;color&gt; </i></b></dt> 
<dd>color to use when stroking a graphic primitive</dd> 
<dt><b>-strokewidth <i>&lt;value&gt; </i></b></dt> 
<dd>set the stroke width</dd> 
<dt><b>-swirl <i>&lt;degrees&gt; </i></b></dt> 
<dd>swirl image pixels about the center</dd> 
<dt><b>-texture <i>&lt;filename&gt; </i></b></dt> 
<dd>name of texture to tile onto the image background</dd> 
<dt><b>-threshold <i>&lt;value&gt;{%} </i></b></dt> 
<dd>threshold the image</dd> 
<dt><b>-thumbnail <i>&lt;width&gt;x&lt;height&gt;{%}{@}{!}{&lt;}{&gt;} </i></b></dt> 
<dd>resize an image (quickly)</dd> 
<dt><b>-tile <i>&lt;filename&gt; </i></b></dt> 
<dd>tile image when filling a graphic primitive</dd> 
<dt><b>-transform</b></dt> 
<dd>transform the image</dd> 
<dt><b>-transparent <i>&lt;color&gt; </i></b></dt> 
<dd>make this color transparent within the image</dd> 
<dt><b>-treedepth <i>&lt;value&gt; </i></b></dt> 
<dd>tree depth for the color reduction algorithm</dd> 
<dt><b>-trim</b></dt> 
<dd>trim an image</dd> 
<dt><b>-type <i>&lt;type&gt; </i></b></dt> 
<dd>the image type</dd> 
<dt><b>-units <i>&lt;type&gt; </i></b></dt> 
<dd>the units of image resolution</dd> 
<dt><b>-unsharp <i>&lt;radius&gt;{x&lt;sigma&gt;}{+&lt;amount&gt;}{+&lt;threshold&gt;} </i></b></dt> 
<dd>sharpen the image with an unsharp mask operator</dd> 
<dt><b>-verbose</b></dt> 
<dd>print detailed information about the image</dd> 
<dt><b>-version</b></dt> 
<dd>print detailed GraphicsMagick version/build information</dd> 
<dt><b>-version</b></dt> 
<dd>print compact GNU-style GraphicsMagick version information</dd> 
<dt><b>-view <i>&lt;string&gt; </i></b></dt> 
<dd>FlashPix viewing parameters</dd> 
<dt><b>-virtual-pixel <i>&lt;method&gt; </i></b></dt> 
<dd>specify contents of &quot;virtual pixels&quot;</dd> 
<dt><b>-wave <i>&lt;amplitude&gt;x&lt;wavelength&gt; </i></b></dt> 
<dd>alter an image along a sine wave</dd> 
<dt><b>-white-point <i>&lt;x&gt;,&lt;y&gt; </i></b></dt> 
<dd>chromaticity white point</dd> 
<dt><b>-white-threshold <i>red[,green][,blue][,opacity] </i></b></dt> 
<dd>pixels above the threshold become white <p>For a more detailed description of each option, see Options, above.</p>  </dd>
</dl> <h2>GM MONTAGE</h2>
<p><b>montage</b> creates a composite image by combining several separate images. The images are tiled on the composite image with the name of the image optionally appearing just below the individual tile.</p>
<p>The composite image is constructed in the following manner. First, each image specified on the command line, except for the last, is scaled to fit the maximum tile size. The maximum tile size by default is 120x120. It can be modified with the <b>-geometry</b> command line argument or X resource. See <b>Options</b> for more information on command line arguments. See <b>X(1)</b> for more information on X resources. Note that the maximum tile size need not be a square.</p>
<p>Next the composite image is initialized with the color specified by the <b>-background</b> command line argument or X resource. The width and height of the composite image is determined by the title specified, the maximum tile size, the number of tiles per row, the tile border width and height, the image border width, and the label height. The number of tiles per row specifies how many images are to appear in each row of the composite image. The default is to have 5 tiles in each row and 4 tiles in each column of the composite. A specific value is specified with <b>-tile</b>. The tile border width and height, and the image border width defaults to the value of the X resource <b>-borderwidth</b>. It can be changed with the <b>-borderwidth</b> or <b>-geometry</b> command line argument or X resource. The label height is determined by the font you specify with the <b>-font</b> command line argument or X resource. If you do not specify a font, a font is chosen that allows the name of the image to fit the maximum width of a tiled area. The label colors is determined by the <b>-background</b> and <b>-fill</b> command line argument or X resource. Note, that if the background and pen colors are the same, labels will not appear.</p>
<p>Initially, the composite image title is placed at the top if one is specified (refer to <b>-fill</b>). Next, each image is set onto the composite image, surrounded by its border color, with its name centered just below it. The individual images are left-justified within the width of the tiled area. The order of the images is the same as they appear on the command line unless the images have a scene keyword. If a scene number is specified in each image, then the images are tiled onto the composite in the order of their scene number. Finally, the last argument on the command line is the name assigned to the composite image. By default, the image is written in the <b>MIFF</b> format and can be viewed or printed with <i><a href="/docs/linux/man/1-display/">display</a>(1)</i>.</p>

<p>Note, that if the number of tiles exceeds the default number of 20 (5 per row, 4 per column), more than one composite image is created. To ensure a single image is produced, use <b>-tile</b> to increase the number of tiles to meet or exceed the number of input images.</p>
<p>Finally, to create one or more empty spaces in the sequence of tiles, use the <b>&quot;NULL:&quot;</b> image format.</p>
<p>Note, a composite MIFF image displayed to an X server with <b>display</b> behaves differently than other images. You can think of the composite as a visual image directory. Choose a particular tile of the composite and press a button to display it. See <b><a href="/docs/linux/man/1-display/">display</a>(1)</b> and <b>miff(5)</b></p> <h2>EXAMPLES</h2>
<p>To create a montage of a cockatoo, a parrot, and a hummingbird and write it to a file called birds, use:</p>

<pre>    gm montage cockatoo.miff parrot.miff hummingbird.miff
            birds.miff</pre>
<p>To tile several bird images so that they are at most 256 pixels in width and 192 pixels in height, surrounded by a red border, and separated by 10 pixels of background color, use:</p>

<pre>    gm montage -geometry 256x192+10+10 -bordercolor red
            birds.* montage.miff</pre>
<p>To create an unlabeled parrot image, 640 by 480 pixels, and surrounded by a border of black, use:</p>

<pre>    gm montage -geometry 640x480 -bordercolor black
            -label &quot;&quot; parrot.miff bird.miff</pre>
<p>To create an image of an eagle with a textured background, use:</p>

<pre>    gm montage -texture bumps.jpg eagle.jpg eagle.png</pre>
<p>To join several GIF images together without any extraneous graphics (e.g. no label, no shadowing, no surrounding tile frame), use:</p>

<pre>    gm montage +frame +shadow +label -tile 5x1
            -geometry 50x50+0+0 *.png joined.png</pre> <h2>OPTIONS</h2>
<p>Any option you specify on the command line remains in effect for the group of images following it, until the group is terminated by the appearance of any option or <b>-noop</b>. For example, to make a montage of three images, the first with 32 colors, the second with an unlimited number of colors, and the third with only 16 colors, use:</p>

<pre>    gm montage -colors 32 cockatoo.1 -noop cockatoo.2
             -colors 16 cockatoo.3 cockatoos.miff</pre>
<p>For a more detailed description of each option, see Options, above.</p>

<dl> 
<dt><b>-adjoin</b></dt> 
<dd>join images into a single multi-image file</dd> 
<dt><b>-affine <i>&lt;matrix&gt; </i></b></dt> 
<dd>drawing transform matrix</dd> 
<dt><b>-authenticate <i>&lt;string&gt; </i></b></dt> 
<dd>decrypt image with this password</dd> 
<dt><b>-background <i>&lt;color&gt; </i></b></dt> 
<dd>the background color</dd> 
<dt><b>-blue-primary <i>&lt;x&gt;,&lt;y&gt; </i></b></dt> 
<dd>blue chromaticity primary point</dd> 
<dt><b>-blur <i>&lt;radius&gt;{x&lt;sigma&gt;} </i></b></dt> 
<dd>blur the image with a Gaussian operator</dd> 
<dt><b>-bordercolor <i>&lt;color&gt; </i></b></dt> 
<dd>the border color</dd> 
<dt><b>-borderwidth <i>&lt;geometry&gt; </i></b></dt> 
<dd>the border width</dd> 
<dt><b>-chop <i>&lt;width&gt;x&lt;height&gt;{+-}&lt;x&gt;{+-}&lt;y&gt;{%} </i></b></dt> 
<dd>remove pixels from the interior of an image</dd> 
<dt><b>-colors <i>&lt;value&gt; </i></b></dt> 
<dd>preferred number of colors in the image</dd> 
<dt><b>-colorspace <i>&lt;value&gt; </i></b></dt> 
<dd>the type of colorspace</dd> 
<dt><b>-comment <i>&lt;string&gt; </i></b></dt> 
<dd>annotate an image with a comment</dd> 
<dt><b>-compose <i>&lt;operator&gt; </i></b></dt> 
<dd>the type of image composition</dd> 
<dt><b>-compress <i>&lt;type&gt; </i></b></dt> 
<dd>the type of image compression</dd> 
<dt><b>-crop <i>&lt;width&gt;x&lt;height&gt;{+-}&lt;x&gt;{+-}&lt;y&gt;{%} </i></b></dt> 
<dd>preferred size and location of the cropped image</dd> 
<dt><b>-debug <i>&lt;events&gt; </i></b></dt> 
<dd>enable debug printout</dd> 
<dt><b>-define <i>&lt;key&gt;{=&lt;value&gt;},... </i></b></dt> 
<dd>add coder/decoder specific options</dd> 
<dt><b>-density <i>&lt;width&gt;x&lt;height&gt; </i></b></dt> 
<dd>horizontal and vertical resolution in pixels of the image</dd> 
<dt><b>-depth <i>&lt;value&gt; </i></b></dt> 
<dd>depth of the image</dd> 
<dt><b>-display <i>&lt;host:display[.screen]&gt; </i></b></dt> 
<dd>specifies the X server to contact</dd> 
<dt><b>-dispose <i>&lt;method&gt; </i></b></dt> 
<dd>GIF disposal method</dd> 
<dt><b>-dither</b></dt> 
<dd>apply Floyd/Steinberg error diffusion to the image</dd> 
<dt><b>-draw <i>&lt;string&gt; </i></b></dt> 
<dd>annotate an image with one or more graphic primitives</dd> 
<dt><b>-encoding <i>&lt;type&gt; </i></b></dt> 
<dd>specify the text encoding</dd> 
<dt><b>-endian <i>&lt;type&gt; </i></b></dt> 
<dd>specify endianness (MSB, LSB, or Native) of image</dd> 
<dt><b>-fill <i>&lt;color&gt; </i></b></dt> 
<dd>color to use when filling a graphic primitive</dd> 
<dt><b>-filter <i>&lt;type&gt; </i></b></dt> 
<dd>use this type of filter when resizing an image</dd> 
<dt><b>-font <i>&lt;name&gt; </i></b></dt> 
<dd>use this font when annotating the image with text</dd> 
<dt><b>-frame <i>&lt;width&gt;x&lt;height&gt;+&lt;outer bevel width&gt;+&lt;inner bevel width&gt; </i></b></dt> 
<dd>surround the image with an ornamental border</dd> 
<dt><b>-gamma <i>&lt;value&gt; </i></b></dt> 
<dd>level of gamma correction</dd> 
<dt><b>-geometry <i>&lt;width&gt;x&lt;height&gt;{+-}&lt;x&gt;{+-}&lt;y&gt;{%}{@}{!}{^}{&lt;}{&gt;} </i></b></dt> 
<dd>Specify dimension, offset, and resize options.</dd> 
<dt><b>-gravity <i>&lt;type&gt; </i></b></dt> 
<dd>direction primitive gravitates to when annotating the image.</dd> 
<dt><b>-green-primary <i>&lt;x&gt;,&lt;y&gt; </i></b></dt> 
<dd>green chromaticity primary point</dd> 
<dt><b>-help</b></dt> 
<dd>print usage instructions</dd> 
<dt><b>-interlace <i>&lt;type&gt; </i></b></dt> 
<dd>the type of interlacing scheme</dd> 
<dt><b>-label <i>&lt;name&gt; </i></b></dt> 
<dd>assign a label to an image</dd> 
<dt><b>-limit <i>&lt;type&gt; &lt;value&gt; </i></b></dt> 
<dd>Disk, File, Images, Map, Memory, Pixels, Width, Height, Read, Threads, or Write resource limit</dd> 
<dt><b>-log <i>&lt;string&gt; </i></b></dt> 
<dd>Specify format for debug log</dd> 
<dt><b>-matte</b></dt> 
<dd>store matte channel if the image has one</dd> 
<dt><b>-mattecolor <i>&lt;color&gt; </i></b></dt> 
<dd>specify the color to be used with the <b>-frame</b> option</dd> 
<dt><b>-mode <i>&lt;value&gt; </i></b></dt> 
<dd>mode of operation</dd> 
<dt><b>-monitor</b></dt> 
<dd>show progress indication</dd> 
<dt><b>-monochrome</b></dt> 
<dd>transform the image to black and white</dd> 
<dt><b>-noop</b></dt> 
<dd>NOOP (no option)</dd> 
<dt><b>-page <i>&lt;width&gt;x&lt;height&gt;{+-}&lt;x&gt;{+-}&lt;y&gt;{%}{!}{&lt;}{&gt;} </i></b></dt> 
<dd>size and location of an image canvas</dd> 
<dt><b>-pen <i>&lt;color&gt; </i></b></dt> 
<dd>(This option has been replaced by the -fill option)</dd> 
<dt><b>-pointsize <i>&lt;value&gt; </i></b></dt> 
<dd>pointsize of the PostScript, X11, or TrueType font</dd> 
<dt><b>-quality <i>&lt;value&gt; </i></b></dt> 
<dd>JPEG/MIFF/PNG/TIFF compression level</dd> 
<dt><b>-red-primary <i>&lt;x&gt;,&lt;y&gt; </i></b></dt> 
<dd>red chromaticity primary point</dd> 
<dt><b>-render</b></dt> 
<dd>render vector operations</dd> 
<dt><b>-repage <i> &lt;width&gt;x&lt;height&gt;+xoff+yoff[!] </i></b></dt> 
<dd>Adjust image page offsets</dd> 
<dt><b>-resize <i>&lt;width&gt;x&lt;height&gt;{%}{@}{!}{&lt;}{&gt;} </i></b></dt> 
<dd>resize an image</dd> 
<dt><b>-rotate <i>&lt;degrees&gt;{&lt;}{&gt;} </i></b></dt> 
<dd>rotate the image</dd> 
<dt><b>-sampling-factor <i>&lt;horizontal_factor&gt;x&lt;vertical_factor&gt; </i></b></dt> 
<dd>chroma subsampling factors</dd> 
<dt><b>-scenes <i>&lt;value-value&gt; </i></b></dt> 
<dd>range of image scene numbers to read</dd> 
<dt><b>-shadow <i>&lt;radius&gt;{x&lt;sigma&gt;} </i></b></dt> 
<dd>shadow the montage</dd> 
<dt><b>-sharpen <i>&lt;radius&gt;{x&lt;sigma&gt;} </i></b></dt> 
<dd>sharpen the image</dd> 
<dt><b>-size <i>&lt;width&gt;x&lt;height&gt;{+offset} </i></b></dt> 
<dd>width and height of the image</dd> 
<dt><b>-strip</b></dt> 
<dd>remove all profiles and text attributes from the image</dd> 
<dt><b>-stroke <i>&lt;color&gt; </i></b></dt> 
<dd>color to use when stroking a graphic primitive</dd> 
<dt><b>-strokewidth <i>&lt;value&gt; </i></b></dt> 
<dd>set the stroke width</dd> 
<dt><b>-texture <i>&lt;filename&gt; </i></b></dt> 
<dd>name of texture to tile onto the image background</dd> 
<dt><b>-thumbnail <i>&lt;width&gt;x&lt;height&gt;{%}{@}{!}{&lt;}{&gt;} </i></b></dt> 
<dd>resize an image (quickly)</dd> 
<dt><b>-tile <i>&lt;geometry&gt; </i></b></dt> 
<dd>layout of images [<i>montage</i>]</dd> 
<dt><b>-title <i>&lt;string&gt; </i></b></dt> 
<dd>assign title to displayed image [<i>animate, display, montage</i>]</dd> 
<dt><b>-transform</b></dt> 
<dd>transform the image</dd> 
<dt><b>-transparent <i>&lt;color&gt; </i></b></dt> 
<dd>make this color transparent within the image</dd> 
<dt><b>-treedepth <i>&lt;value&gt; </i></b></dt> 
<dd>tree depth for the color reduction algorithm</dd> 
<dt><b>-trim</b></dt> 
<dd>trim an image</dd> 
<dt><b>-type <i>&lt;type&gt; </i></b></dt> 
<dd>the image type</dd> 
<dt><b>-verbose</b></dt> 
<dd>print detailed information about the image</dd> 
<dt><b>-version</b></dt> 
<dd>print detailed GraphicsMagick version/build information</dd> 
<dt><b>-version</b></dt> 
<dd>print compact GNU-style GraphicsMagick version information</dd> 
<dt><b>-white-point <i>&lt;x&gt;,&lt;y&gt; </i></b></dt> 
<dd>chromaticity white point <p>For a more detailed description of each option, see Options, above.</p>  </dd>
</dl> <h2>X RESOURCES</h2>
<p><b>Montage</b> options can appear on the command line or in your X resource file. Options on the command line supersede values specified in your X resource file. See <b>X(1)</b> for more information on X resources.</p>
<p>All <b>montage</b> options have a corresponding X resource. In addition, <b>montage</b> uses the following X resources:</p>
<dl> 
<dt><b>background <i>(class Background) </i></b></dt> 
<dd>background color <p>Specifies the preferred color to use for the composite image background. The default is #ccc.</p> </dd> 
<dt><b>borderColor <i>(class BorderColor) </i></b></dt> 
<dd>border color <p>Specifies the preferred color to use for the composite image border. The default is #ccc.</p> </dd> 
<dt><b>borderWidth <i>(class BorderWidth) </i></b></dt> 
<dd>border width <p>Specifies the width in pixels of the composite image border. The default is 2.</p> </dd> 
<dt><b>font <i>(class Font) </i></b></dt> 
<dd>font to use <p>Specifies the name of the preferred font to use when displaying text within the composite image. The default is 9x15, fixed, or 5x8 determined by the composite image size.</p> </dd> 
<dt><b>matteColor <i>(class MatteColor) </i></b></dt> 
<dd>color of the frame <p>Specify the color of an image frame. A 3D effect is achieved by using highlight and shadow colors derived from this color. The default value is #697B8F.</p> </dd> 
<dt><b>pen <i>(class Pen) </i></b></dt> 
<dd>text color <p>Specifies the preferred color to use for text within the composite image. The default is black.</p> </dd> 
<dt><b>title <i>(class Title) </i></b></dt> 
<dd>composite image title <p>This resource specifies the title to be placed at the top of the composite image. The default is not to place a title at the top of the composite image.</p> </dd>
</dl>  <h2>DESCRIPTION</h2>
<p><b>time</b> executes an arbitrary <b>gm</b> utility command (e.g. <b>convert</b>) and reports the user and elapsed time. This provides way to measure command execution times similar to the Unix ´time' command but in a portable and consistent way.</p> <h2>EXAMPLES</h2>
<p>To obtain time information for the execution of a command:</p>

<pre>% gm time convert input.ppm -gaussian 0x2 output.ppm
convert input.ppm -gaussian 0x2 output.ppm    22.60s user 0.00s system 2354% cpu 0.960 total</pre><p>Here is the interpretation of the above output:</p><p> <br/> <b>user</b> - the total user time consumed. <br/> <b>system</b> - the total system time consumed. <br/> <b>total</b> - the total elapsed time consumed.</p>
 <h2>OPTIONS</h2>
<p>The time command reqires no options other than the gm command to execute.</p>  <h2>DESCRIPTION</h2>
<p><b>version</b> displays the software release version, build quantum (pixel sample) depth, web site URL, copyright notice, enabled features support, configuration parameters, and final build options used to build the software. The available information depends on how the software was configured and the host system.</p> <h2>EXAMPLES</h2>
<p>To display the version information:</p>

<pre>  GraphicsMagick 1.3.37 2021-12-12 Q16 http://www.GraphicsMagick.org/
  Copyright (C) 2002-2021 GraphicsMagick Group.
  Additional copyrights and licenses apply to this software.
  See http://www.GraphicsMagick.org/www/Copyright.html for details.
  Feature Support:
    Native Thread Safe         yes
    Large Files (&gt; 32 bit)     yes
    Large Memory (&gt; 32 bit)    yes
    BZIP                       yes
    FlashPix                   no
    FreeType                   yes
    Ghostscript (Library)      no
    JBIG                       yes
    JPEG-2000                  yes
    JPEG                       yes
    Little CMS                 yes
    Loadable Modules           no
    Solaris mtmalloc           no
    Google perftools tcmalloc  no
    OpenMP                     yes (201511 &quot;4.5&quot;)
    PNG                        yes
    TIFF                       yes
    TRIO                       no
    Solaris umem               no
    WebP                       yes
    WMF                        yes
    X11                        yes
    XML                        yes
    ZLIB                       yes
  Host type: x86_64-unknown-linux-gnu
  Configured using the command:
    ./configure  ...
  Final Build Parameters:
    CC       = ...
    CFLAGS   = ...
    CPPFLAGS = ...
    CXX      = ...
    CXXFLAGS = ...
    LDFLAGS  = ...
    LIBS     = ...</pre> <h2>OPTIONS</h2>
<p>The version command does not currently support any options.</p>
