---
title: "export(3)"
name: "export"
section: "3"
letter: "e"
url: "/docs/linux/man/3-export/"
description: "export – functionality for writing images into files libAfterImage/export.h"
---

<p><b>export</b> - functionality for writing images into files libAfterImage/export.h</p> <h2>NAMEexport</h2>
<p>- Image output into different file formats.</p>
 <h2>SEE ALSO</h2><p>Structures : <br/> ASXpmExportParams <br/> ASPngExportParams <br/> ASJpegExportParams <br/> ASGifExportParams <br/> ASImageExportParams</p>
<p>Functions : <br/> ASImage2file()</p>
<p>Other libAfterImage modules : <br/> ascmap.h asfont.h asimage.h asvisual.h blender.h export.h <br/> import.h transform.h ximage.h <br/>
</p>
 <h2>AUTHOR</h2><p>Sasha Vasko &lt;sasha at aftercode dot net&gt; <br/> libAfterImage/ExportFlags</p> <h2>NAMEEXPORT_GRAYSCALE</h2>
<p>- save image as grayscale. EXPORT_ALPHA - save alpha channel if format permits EXPORT_APPEND - if format allows multiple images - image will be appended</p>
 <h2>FUNCTION</h2><p>Some common flags that could be used while writing images into different file formats. <br/>
</p>
 <h2>SOURCE</h2><p> <br/> #define EXPORT_GRAYSCALE (0x01&lt;&lt;0) #define EXPORT_ALPHA (0x01&lt;&lt;1) #define EXPORT_APPEND (0x01&lt;&lt;3) /* adds subimage */ #define EXPORT_ANIMATION_REPEATS (0x01&lt;&lt;4) /* number of loops to repeat GIF animation */ /*****/ <br/>
</p>
<p> <br/> libAfterImage/ASPngExportParams</p> <h2>NAMEASPngExportParams</h2>
<p>- parameters for export into PNG file.</p>
 <h2>SOURCE</h2><p> <br/> typedef struct { <br/> ASImageFileTypes type; <br/> ASFlagType flags ; <br/> int compression ; }ASPngExportParams ; <br/>
</p>
<p> <br/> libAfterImage/ASJpegExportParams</p> <h2>NAMEASJpegExportParams</h2>
<p>- parameters for export into JPEG file.</p>
 <h2>SOURCE</h2><p> <br/> typedef struct { <br/> ASImageFileTypes type; <br/> ASFlagType flags ; <br/> int quality ; }ASJpegExportParams ; <br/>
</p>
<p> <br/> libAfterImage/ASGifExportParams</p> <h2>NAMEASGifExportParams</h2>
<p>- parameters for export into GIF file.</p>
 <h2>SOURCE</h2><p> <br/> typedef struct { <br/> ASImageFileTypes type; <br/> ASFlagType flags ; <br/> int dither ; <br/> int opaque_threshold ; <br/> unsigned short animate_delay ; <br/> unsigned short animate_repeats ; }ASGifExportParams ; <br/>
</p>
<p> <br/> libAfterImage/ASTiffExportParams</p> <h2>NAMEASTiffExportParams</h2>
<p>- parameters for export into TIFF file.</p>
 <h2>SOURCE</h2><p> <br/> typedef struct { <br/> ASImageFileTypes type; <br/> ASFlagType flags ; <br/> CARD32 rows_per_strip ;</p>
<p>/* these are suitable compressions : */ #define TIFF_COMPRESSION_NONE 1 #define TIFF_COMPRESSION_OJPEG 6 /* !6.0 JPEG */ #define TIFF_COMPRESSION_JPEG 7 #define TIFF_COMPRESSION_PACKBITS 32773 /* Macintosh RLE */ #define TIFF_COMPRESSION_DEFLATE 32946 /* Deflate compression */ <br/> /* you should be able to use other values from tiff.h as well */ <br/> CARD32 compression_type ; <br/> int jpeg_quality ;</p>
<p> <br/> int opaque_threshold ; }ASTiffExportParams ; <br/>
</p>
<p> <br/> libAfterImage/ASImageExportParams</p> <h2>NAMEASImageExportParams</h2>
<p>- union of structures holding parameters for export into different file formats.</p>
 <h2>DESCRIPTION</h2><p>Treatment of this union depends on what type of export was requested. <br/>
</p>
 <h2>SEE ALSO</h2><p>ASImageFileTypes <br/>
</p>
 <h2>SOURCE</h2><p> <br/> typedef union ASImageExportParams { <br/> ASImageFileTypes type; <br/> ASXpmExportParams xpm; <br/> ASPngExportParams png; <br/> ASJpegExportParams jpeg; <br/> ASGifExportParams gif; <br/> ASTiffExportParams tiff; }ASImageExportParams; <br/>
</p>
<p> <br/> libAfterImage/export/ASImage2file()</p>  <h2>SYNOPSIS</h2>
<pre><code>Bool ASImage2file( ASImage *im, const char *dir, const char *file,
ASImageFileTypes type, ASImageExportParams *params );</code></pre><h2>INPUTS</h2>
<dl> 
<dt>im</dt> 
<dd>- Image to write out.</dd> 
<dt>dir</dt> 
<dd>- directory name to write file into (optional, could be NULL)</dd> 
<dt>file</dt> 
<dd>- file name with or without directory name.</dd> 
<dt>type</dt> 
<dd>- output file format. ( see ASImageFileTypes )</dd> 
<dt>params</dt> 
<dd>- pointer to ASImageExportParams union's member for the above type, with additional export parameters, such as quality, compression, etc. If NULL then all defaults will be used.  </dd>
</dl> <h2>RETURN VALUE</h2><p>True on success. False - failure. <br/>
</p>
 <h2>DESCRIPTION</h2><p>ASImage2file will construct filename out of dir and file components and then will call specific filter to write out file in requested format. <br/>
</p>
 <h2>NOTES</h2><p>Some formats support compression, others support lossy compression, yet others allows you to limit number of colors and colordepth. Each specific filter will try to interpret those parameters in its own way. <br/>
</p>
 <h2>EXAMPLE</h2><p>asmerge.c: ASMerge.3 <br/>
</p>
