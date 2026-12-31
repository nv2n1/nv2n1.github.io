---

title: "epstool(1)"
name: "epstool"
section: "1"
letter: "e"
url: "/docs/linux/man/1-epstool/"
description: "epstool – Edit preview images and fix bounding boxes in EPS files."
---

<p>epstool – Edit preview images and fix bounding boxes in EPS files.</p>
 <h2>SYNOPSIS</h2>
<pre><code>epstool command [ options ] inputfile outputfile</code></pre><h2>DESCRIPTION</h2>
<p><b>epstool</b> is a utility to create or extract preview images in EPS files. It can also calculate optimal bounding boxes.</p>
 <h3>EPS (Encapsulated PostScript Format)</h3>
<p>EPS is a specialised form of a PostScript file that complies with the Document Structuring Conventions (DSC) and is intended to be embedded inside another PostScript file. An EPS file must contain a special first line that identifies it as an EPS file (e.g. <b>%!PS-Adobe-3.0 EPSF-3.0</b>) and it must contain a <b>%%BoundingBox:</b> line. The EPS file only draws within the rectangle defined by the bounding box. The PostScript code must avoid using PostScript operators that would interfere with the embedding. These include operators with global effects such as changing the page size and changing the half tone screen.</p>
 <h3>PREVIEWS</h3>
<p>EPS files may contain a preview to be used by programs that can't interpret the PostScript code. There are three ways to add a preview to an EPS file.</p>

<dl> 
<dt>Interchange</dt> 
<dd>This preview is included within PostScript comments in a section marked %%BeginPreview: / %%EndPreview. The actual image data is stored in hexadecimal format. This format is most commonly used on Unix.  </dd> 
<dt>DOS EPS</dt> 
<dd>The preview is a TIFF or Windows Metafile. A DOS EPS file has a 30 byte binary header which gives offsets and lengths for the PostScript, TIFF and Windows Metafile sections. You can't send a DOS EPS file directly to a printer - you have to remove the binary header and preview first. This format is most commonly used on MS-Windows.  </dd> 
<dt>PICT</dt> 
<dd>The preview is in PICT format stored in the resource fork of the file. This format is most commonly used on the Macinstosh. Epstool provides limited support for this format.  </dd>
</dl> <h2>COMMANDS (one only):</h2>
<dl> 
<dt><b>-t4, --add-tiff4-preview</b></dt> 
<dd>Add a TIFF 4 preview. The preview is monochrome and is intended for use with old programs that won't read TIFF6, such as Word Perfect 5.1 for DOS.  </dd> 
<dt><b>-t6u, --add-tiff6u-preview</b></dt> 
<dd>Add a TIFF 6 uncompressed preview. See <b>--add-tiff6p-preview</b> for how to add a greyscale or monochrome preview.  </dd> 
<dt><b>-t6p, --add-tiff6p-preview</b></dt> 
<dd>Add a TIFF 6 preview compressed with packbits (simple run length encoding). The preview will normally be full colour, but you can make it greyscale by adding the option <b>--device bmpgray</b> or <b>--device pgmraw,</b> or monochrome using <b>--device bmpmono</b> or <b>--device pbmraw.</b>  </dd> 
<dt><b>-tg, --add-tiff-preview</b></dt> 
<dd>Add a TIFF preview using ghostscript to generate the TIFF file. You must specify a suitable TIFF device using <b>--device. If you want a compressed monochrome image, you might use</b> <b>--device tiffg3.</b>  </dd> 
<dt><b>-i, --add-interchange-preview</b></dt> 
<dd>Add a monochrome interchange preview.  </dd> 
<dt><b>-w, --add-metafile-preview</b></dt> 
<dd>Add a Windows Metafile (WMF) preview. The metafile will contain a bitmap, not vector information. The preview will normally be full colour. See <b>--add-tiff6p-preview</b> for how to add a greyscale or monochrome preview.  </dd> 
<dt><b>--add-pict-preview</b></dt> 
<dd>Add a Mac PICT preview. EPSF files with PICT previews can generally be used only on Mac computers. The preview will be full colour. The AppleSingle and MacBinary formats will contain the EPSF and the preview. The AppleDouble or Resource format will contain the preview only and needs to accompany the original EPSF file. To specify the file format use <b>--mac-single</b>, <b>--mac-double</b>, <b>--mac-binary</b> or <b>--mac-rsrc</b>.  </dd> 
<dt><b>--add-user-preview <i> filename</i></b></dt> 
<dd>Add a user supplied image as a preview. The image can be a Windows bitmap, a PBMPLUS file, a TIFF image or a Windows Metafile. Window bitmaps and PBMPLUS files will be converted to TIFF6 compressed with packbits. TIFF and Windows Metafile images will be added unchanged.  </dd> 
<dt><b>--bitmap</b></dt> 
<dd>Create a bitmap of the area within the EPS bounding box. The bitmap type must be specified with <b>--device</b>. If processing a DCS 2.0 file, the separation can be specified with <b>--page-number</b>.  </dd> 
<dt><b>--copy</b></dt> 
<dd>Copy the EPS file. This is generally used with the <b>--bbox</b> option to update the bounding box.  </dd> 
<dt><b>--dcs2-multi</b></dt> 
<dd>Convert DCS 2.0 separations to multiple files. See DCS 2.0. If the output name is out.eps, then the separations would be named out.eps.Cyan etc.  </dd> 
<dt><b>--dcs2-single</b></dt> 
<dd>Convert DCS 2.0 separations to a single file. See DCS 2.0.  </dd> 
<dt><b>--dcs2-report</b></dt> 
<dd>Write the separation names, lengths and CMYK values to standard output. This can be used to identify if a DCS 2.0 file is missing the composite page or preview.  </dd> 
<dt><b>--dump</b></dt> 
<dd>Display some information about the file type and DSC comments.  </dd> 
<dt><b>-p, --extract-postscript</b></dt> 
<dd>Extract the PostScript section from a DOS EPS file.  </dd> 
<dt><b>-v, --extract-preview</b></dt> 
<dd>Extract the preview section from a DOS EPS file.  </dd> 
<dt><b>-h, --help</b></dt> 
<dd>Display a summary of the epstool commands and options.  </dd> 
<dt><b>--test-eps</b></dt> 
<dd>Partially test if a file complies with the EPSF specification.  </dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-b, --bbox</b></dt> 
<dd>Calculate the bounding box using the ghostscript bbox device and update in the EPS file.  </dd> 
<dt><b>--combine-separations <i> filename</i></b></dt> 
<dd>Combine the separations of the input DCS 2.0 file with those of this file. It is an error if the bounding boxes do not match or they contain separations with the same name. This option must be used with <b>--dcs2-multi</b> or <b>--dcs2-single</b>. The composite page may later need to be updated with <b>--replace-composite</b>.  </dd> 
<dt><b>--combine-tolerance <i> pts</i></b></dt> 
<dd>When using <b>--combine-separations</b>, allow the bounding boxes to vary by up to <i>pts</i> points. The default is 0 so the bounding boxes must match exactly.  </dd> 
<dt><b>--custom-colours <i> filename</i></b></dt> 
<dd>When using <b>--replace-composite</b> on a DCS 2.0 file, use the colours specified in this file in preference to those specified in the composite page.  </dd> 
<dt><b>-d, --debug</b></dt> 
<dd>Be more verbose about progress. Do not remove temporary files.  </dd> 
<dt><b>--device<i> name</i></b></dt> 
<dd>Specify a ghostscript device to be used when creating the preview or bitmap. For <b>--add-tiff-preview</b> this must be one of the ghostscript tiff devices (e.g. tiffg3, tiff24nc). For any other preview, it must be one of the bmp or pbmplus devices (e.g. bmpgray, bmp16m, pgmraw, ppmraw). For bitmap output (<b>--bitmap</b>) it can be any ghostscript bitmap device.  </dd> 
<dt><b>--doseps-reverse</b></dt> 
<dd>When writing a DOS EPS file (TIFF or WMF preview), the default is to write the PostScript before the preview. Using <b>--doseps-reverse</b> puts the preview before the PostScript section, which is required by some buggy programs. Either order is correct.  </dd> 
<dt><b>--dpi<i> resolution</i></b></dt> 
<dd>Set the resolution of the preview or bitmap. The default is 72 dpi.  </dd> 
<dt><b>--dpi-render<i> resolution</i></b></dt> 
<dd>Render at a higher resolution set by <b>--dpi-render</b> , then downsample to the resolution set by <b>--dpi. This works when adding a preview image or using</b> <b>--replace-composite</b> , but not when using <b>--bitmap.</b> This improves the preview quality when the original contains a pre-rendered image and <b>--dpi-render</b> is set to match the original target printer.  </dd> 
<dt><b>--ignore-information</b></dt> 
<dd>Ignore information messages from the DSC parser. Use at your own risk. These messages usually indicate that something is wrong with an EPS file, but that most EPS handlers probably won't care. An example is a line with more than 255 characters.  </dd> 
<dt><b>--ignore-warnings</b></dt> 
<dd>Ignore warnings from the DSC parser. Use at your own risk. These messages are usually about faults in the DSC comments that are recoverable by <b>epstool</b>, but may confuse other EPS handlers. An example is a bounding box that incorrectly uses floating point numbers instead of integer.  </dd> 
<dt><b>--ignore-errors</b></dt> 
<dd>Ignore warnings from the DSC parser. Use at your own risk. You really should fix the EPS file first.  </dd> 
<dt><b>--gs command</b></dt> 
<dd>Specify the name the ghostscript program. On Unix the default is gs. On Windows, <b>epstool</b> will check the registry for installed versions of ghostscript and use the latest, otherwise it will use gswin32c.exe.  </dd> 
<dt><b>--gs-args<i> arguments</i></b></dt> 
<dd>Specify additional Ghostscript arguments. This might be used to select anti-aliasing with &quot;-dTextAlphaBits=4 -dGraphicsAlphaBits=4&quot;  </dd> 
<dt><b>--output<i> filename</i></b></dt> 
<dd>Specify the output file (instead of using the second file parameter). Using the filename <b>-</b> causes epstool to write to standard output, which requires the use of <b>--quiet</b>.  </dd> 
<dt><b>--mac-binary</b></dt> 
<dd>When adding a PICT preview, use the MacBinary I format. for the Mac  </dd> 
<dt><b>--mac-double</b></dt> 
<dd>When adding a PICT preview, use the AppleDouble format for the Mac.  </dd> 
<dt><b>--mac-rsrc</b></dt> 
<dd>When adding a PICT preview, use the Resource format for the Mac.  </dd> 
<dt><b>--mac-single</b></dt> 
<dd>When adding a PICT preview, use the AppleSingle format for the Mac.  </dd> 
<dt><b>--missing-separations</b></dt> 
<dd>When writing a DCS 2.0 file, epstool will normally fail if a separation is missing. When this option is used, it will remove references to missing separations when writing the file.  </dd> 
<dt><b>--page-number<i> page</i></b></dt> 
<dd>When creating a bitmap with <b>--device</b> from a DCS 2.0 file, <i>page</i> specifies the separation to be used. Page 1 is the composite and page 2 is the first separation. Use <b>--dcs2-report</b> to get the list of separations.  </dd> 
<dt><b>--quiet</b></dt> 
<dd>Try to run without writing to standard output.  </dd> 
<dt><b>--rename-separation<i> oldname newname</i></b></dt> 
<dd>When copying a DCS 2.0 file with <b>--dcs2-multi</b> or <b>--dcs2-single</b>, rename separation with <i>oldname</i> to <i>newname</i>. This option implies <b>--missing-separations</b>. It is assumed that the new name is just an alias for the same colour and that the CMYK or RGB values for the separation are not changed. This option may be used multiple times. This must be used if the input file incorrectly has two separations of the same name.  </dd> 
<dt><b>--replace-composite</b></dt> 
<dd>Some DCS 2.0 files do not have an image in the composite page. This option replaces the composite page with a CMYK image derived from the separations. This option must be used with <b>--dcs2-multi</b> or <b>--dcs2-single. See also the options</b> <b>--dpi</b> and <b>--custom-colours.</b>   </dd>
</dl> <h2>MACINTOSH</h2>
<p>The Macintosh does not use a flat file system. Each file can have a data fork and a resource fork. EPSF files have the PostScript in the data fork, and optionally have a preview in the resource fork as a PICT image. In addition, file type is obtained from the finder info rather than a file extension. File types use a four character code such as &quot;EPSF&quot; or &quot;PICT&quot;. When Macintosh files are copied to a foreign file system, the resource fork may be left behind. Alternatives to retain the resource fork are to package the finder data, data fork and resource fork in a single MacBinary or AppleSingle file, or to put the data fork in a flat file and the finder info and resource fork in an AppleDouble file. The Mac OSX finder will handle AppleDouble files automatically when copying files to and from a foreign file system. When copying <i>test.eps</i> to a foreign file system, the data fork would be written as <i>test.eps</i> and the finder info and resource fork to the AppleDouble file <i>._test.eps</i> or <i>.AppleDouble/test.eps</i>.</p>
<p>Epstool can read MacBinary and AppleSingle files. It can write MacBinary I, AppleSingle, AppleDouble or Resource files. Files written by epstool will have type <i>EPSF</i> and creator <i>MSWD</i>. When adding a preview to <i>test.eps</i>, it is suggested that you create the MacBinary file <i>test.eps.bin</i>. On a Macintosh computer you then need to extract it with StuffIt Expander. Another alternative is to write the AppleDouble file to <i>._test.eps</i> then copy <b>both files</b> to a file system accessible to a Mac computer.</p>
<p>If the output file name starts with <i>.</i> then AppleDouble will be assumed, otherwise if it ends with <i>.as</i> then AppleSingle will be assumed, otherwise if it ends with <i>.rsrc</i> or <i>/rsrc</i> then Resource will be assumed, otherwise MacBinary will be assumed. When writing a MacBinary file, it is recommended that you end the filename in <i>.bin</i>. To force the file type, use <b>--mac-single</b>, <b>--mac-double</b>, <b>--mac-binary</b> or <b>--mac-rsrc</b>.</p>
<p>On Mac OS X you can access a file's resource fork from command line tools by appending <i>/rsrc</i> to the original file name. The easiest way to add a preview to the file <i>test.eps</i> on Mac OS X is to let epstool write in <b>--mac-rsrc</b> format to <i>test.eps/rsrc</i> (see <b>Examples</b>).</p>
 <h2>DESKTOP COLOR SEPARATIONS (DCS 2.0)</h2>
<p>The Desktop Color Separation (DCS) image file format contains a low resolution preview, a main file with the full resolution composite image, and colour separations with full resolution separated plates. The separations will typically contain Cyan, Magenta, Yellow, Black and possibly spot colours. There are two versions of DCS 2.0.</p>

<dl> 
<dt>Multiple File</dt> 
<dd>The main file contains <i>%%PlateFile: (name) EPS Local filename</i> comments which give the filenames of the separation plates. The main file may contain a low resolution DOS EPS preview. The separation files do not contain previews.  </dd> 
<dt>Single File</dt> 
<dd>This is an abuse of the EPS specification. The single file contains the main file and the separations concatenated together, which makes the DSC comments incorrect. The main file specifies the byte offsets to the separations using <i>%%PlateFile: (name) EPS #offset size</i>. The single file may then be placed inside a DOS EPS file with a low resolution preview. By default, epstool writes single file DCS 2.0.  </dd>
</dl>
<p>Epstool can add previews to single and multiple file DCS 2.0. It can split single file DCS 2.0 into multiple files and vice versa. This allows a single file DCS 2.0 to be split, the composite image replaced, a new preview created, and then be recombined into a single file.</p>
<p>Some DCS 2.0 files do not have an image in the composite page. To determine if the composite page does not contain an image, use <b>--dcs2-report</b> and look to see if the composite section is very short. Using <b>--dcs2-single --replace-composite</b> replaces the composite page with the headers of the original composite page and a body containing a CMYK image derived from the separations. Set the resolution of the CMYK image using <b>--dpi</b>.</p>
<p>When replacing the composite page with a CMYK image using <b>--replace-composite</b>, the <b>--custom-colours</b> option is useful for dealing with DCS 2.0 files that have incorrect CMYK colours, for example specifying that the varnish layer is grey. Each line of the CMYK colours file is formatted like a DSC <i>%%CMYKCustomColor:</i> or <i>%%RGBCustomColor:</i> line, as shown in the example below.</p>

<p>%%CMYKCustomColor: 0.00 0.00 0.00 0.00 Varnish</p>
<p>%%CMYKCustomColor: 1.00 0.68 0.00 0.12 (Dark Blue)</p>
<p>%%RGBCustomColor: 0.5 0.0 0.0 (Dark Red)</p>
<p>DCS2 files should not have two separations with the same name. Epstool will not allow a DCS2 output file to have duplicate separation names. Use <b>--rename-separation</b> to resolve this.</p>
 <h2>EXAMPLES</h2>
<dl> 
<dt>Add colour preview (24bit/pixel) to EPS file</dt> 
<dd>epstool -t6p tiger.eps output.eps  </dd> 
<dt>Add TIFF (G3 Fax) preview to tiger.eps.</dt> 
<dd>epstool --add-tiff-preview --device tiffg3 tiger.eps output.eps</dd>
</dl>
<p>Any GS TIFF device can be used, e.g. tiffg4, tiffpack</p>

<dl> 
<dt>Extract TIFF preview from tiger.eps</dt> 
<dd>epstool -v tiger.eps tiger.tif  </dd> 
<dt>Fix incorrect %%BoundingBox then add TIFF4 preview.</dt> 
<dd>epstool --bbox -t4 golfer.eps output.eps  </dd> 
<dt>Adjust the BoundingBox of an existing EPS file, but don't add a preview:</dt> 
<dd>epstool --copy --bbox input.eps output.eps  </dd> 
<dt>Add user supplied Windows Metafile to EPS file.</dt> 
<dd>epstool --add-user-preview logo.wmf logo.eps output.eps</dd>
</dl>
<p>Typically used when an application can export EPS and WMF separately but can't export EPS with WMF preview.</p>

<dl> 
<dt>Add a PICT preview and write an AppleDouble file.</dt> 
<dd>epstool --add-pict-preview --mac-double tiger.eps ._tiger.eps</dd>
</dl>
<p>To be used by a Mac, both <i>tiger.eps</i> and <i>._tiger.eps</i> need to be on a foreign file system accessible to the Mac.</p>

<dl> 
<dt>Add a PICT preview, overwriting the existing resources.</dt> 
<dd>epstool --add-pict-preview --mac-rsrc tiger.eps tiger.eps/rsrc</dd>
</dl>
<p>On Mac OS X you can access a file's resource fork from command line tools by appending &quot;/rsrc&quot; to the file's original name.</p>
 <h2>NOTES</h2>
<p>When adding a WMF preview to an EPS file using <b>-add-user-preview filename</b>, the placeable metafile header is removed from the metafile as it is put into the EPS file. When extracting a WMF preview from an EPS file, a placeable metafile header is created from the EPS BoundingBox information. This placeable metafile header assumes that the WMF has its origin at (0,0), which might not be correct.</p>
<p>When epstool is creating a TIFF or WMF preview, it will convert palette colour images into 24-bit/pixel.</p>
<p>The environment variable TEMP should point to a writeable directory for temporary files. If not defined, /tmp will be used for Unix and the current directory will be used for other platforms.</p>

 <h2>AUTHOR</h2>
<p><b>epstool</b> was written by Russell Lang &lt;gsview@ghostgum.com.au&gt;</p>
<p>This man page was contributed by Martin Pitt &lt;martin@piware.de&gt; for the Debian GNU/Linux system (but may be used by others).</p>
