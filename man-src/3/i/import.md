---
title: "import(3)"
name: "import"
section: "3"
letter: "i"
url: "/docs/linux/man/3-import/"
description: "import – functionality for reading images from files libAfterImage/import.h"
---

<p><b>import</b> - functionality for reading images from files libAfterImage/import.h</p> <h2>NAMEimport</h2>
<p>- Image file format autodetection, reading and decoding routines.</p>
 <h2>SEE ALSO</h2><p>Functions : <br/> file2ASImage(), get_asimage(), file2pixmap()</p>
<p>Other libAfterImage modules : <br/> ascmap.h asfont.h asimage.h asvisual.h blender.h export.h <br/> import.h transform.h ximage.h <br/>
</p>
 <h2>AUTHOR</h2><p>Sasha Vasko &lt;sasha at aftercode dot net&gt; <br/> libAfterImage/gamma</p> <h2>NAMESCREEN_GAMMA</h2>
<p>- Defines default value for screen gamma correction.</p>
 <h2>SOURCE</h2><p> <br/> #define SCREEN_GAMMA 2.2 #define DEFAULT_PNG_IMAGE_GAMMA 0.45455 <br/>
</p>
<p> <br/> libAfterImage/ASImageFileTypes</p> <h2>NAMEASImageFileTypes</h2>
<p>- List of known image file formats.</p>
 <h2>SOURCE</h2><p> <br/> typedef enum { <br/> ASIT_Xpm = 0, <br/> ASIT_ZCompressedXpm, <br/> ASIT_GZCompressedXpm, <br/> ASIT_Png, <br/> ASIT_Jpeg, <br/> ASIT_Xcf, <br/> ASIT_Ppm, <br/> ASIT_Pnm, <br/> ASIT_Bmp, <br/> ASIT_Ico, <br/> ASIT_Cur, <br/> ASIT_Gif, <br/> ASIT_Tiff, <br/> ASIT_XMLScript, <br/> ASIT_SVG, <br/> /* reserved for future implementation : */ <br/> ASIT_Xbm, <br/> ASIT_Targa, <br/> ASIT_Supported = ASIT_Targa, <br/> ASIT_Pcx, <br/> ASIT_HTML, <br/> ASIT_XML, <br/> ASIT_Unknown }ASImageFileTypes; <br/>
</p>
<p> <br/> libAfterImage/ASImageListEntry</p> <h2>NAMEASImageListEntry</h2>
<p>- entry in linked list of images loaded from single directory.</p>
 <h2>SOURCE</h2><p> <br/> typedef struct ASImageListEntryBuffer { #define ASILEB_Dirty (0x01&lt;&lt;0) #define ASILEB_Binary (0x01&lt;&lt;1)</p>
<p> <br/> ASFlagType flags ;</p>
<p> <br/> size_t size ; <br/> char *data ;</p>
<p>}ASImageListEntryBuffer;</p>
<p>typedef struct ASImageListEntry { #define MAGIC_ASIMAGE_LIST_ENTRY 0xA3A311E4 #define IS_ASIMAGE_LIST_ENTRY(e) (((e)!=NULL)&amp;&amp;((e)-&gt;magic==MAGIC_ASIMAGE_LIST_ENTRY)&amp;&amp;((e)-&gt;ref_count&gt;0))</p>
<p> <br/> unsigned long magic ; <br/> struct ASImageListEntry *prev, *next ; <br/> char *name ; <br/> char *fullfilename ;</p>
<p> <br/> ASImageFileTypes type; <br/> ASImage *preview;</p>
<p>#ifndef _WIN32 <br/> mode_t d_mode; #endif <br/> time_t d_mtime; <br/> off_t d_size; /* total size, in bytes */</p>
<p> <br/> ASImageListEntryBuffer *buffer ;</p>
<p> <br/> int ref_count; }ASImageListEntry; <br/>
</p>
<p> <br/> libAfterImage/import/file2ASImage()</p> <h2>NAMEfile2ASImage()</h2>
<p>- load ASImage from file.</p>
 <h2>SYNOPSIS</h2>
<pre><code>ASImage *file2ASImage( const char *file, ASFlagType what,
double gamma,
unsigned int compression, ... );</code></pre><h2>INPUTS</h2>
<dl> 
<dt>file</dt> 
<dd>- file name with or without directory name</dd> 
<dt>what</dt> 
<dd>- reserved for future use</dd> 
<dt>gamma</dt> 
<dd>- gamma value to be used to correct image</dd> 
<dt>compression</dt> 
<dd>- compression level of the resulting ASImage</dd> 
<dt>...</dt> 
<dd>- NULL terminated list of strings, representing arbitrary number of directories to be searched each.  </dd>
</dl> <h2>RETURN VALUE</h2><p>Pointer to ASImage structure holding image data on success. NULL on failure <br/>
</p>
 <h2>DESCRIPTION</h2><p>file2ASImage will attempt to interpret filename in the following way: 1)It will try to find file using unmodified filename in all the provided search paths. 2)It will attempt to append .gz and then .Z to the filename and find such file in all the provided search paths. 3)If filename ends with extension consisting of digits only - it will attempt to find file with this extension stripped off. On success this extension will be used to load subimage from the file with that number. Subimages are supported only for XCF, GIF, BMP, ICO and CUR files. After the file is found file2ASImage() attempts to detect file format, and if it is known it will load it into new ASImage structure. <br/>
</p>
 <h2>EXAMPLE</h2><p>asview.c: ASView.2 <br/> libAfterImage/import/get_asimage()</p> <h2>NAMEget_asimage()</h2>
<p>- increment reference counter if file is already loaded, or load image from file.</p>
 <h2>SYNOPSIS</h2><p>ASImage *get_asimage( ASImageManager* imageman, const char *file, <br/> ASFlagType what, unsigned int compression ); <br/>
</p>
 <h2>INPUTS</h2>
<dl> 
<dt>imageman</dt> 
<dd>- pointer to valid ASVisual structure.</dd> 
<dt>file</dt> 
<dd>- root window ID for the destination screen.</dd> 
<dt>what</dt> 
<dd>- full image file's name with path.</dd> 
<dt>compression</dt> 
<dd>-  </dd>
</dl> <h2>RETURN VALUE</h2><p>Pointer to ASImage structure holding image data on success. NULL on failure <br/>
</p>
 <h2>DESCRIPTION</h2><p>get_asimage will attempt check with the ASImageManager's list of load images, and if image with requested filename already exists - it will increment its reference count and return its pointer. Otherwise it will call file2ASImage() to load image from file. It will use PATH and gamma values from the ASImageManager to pass to file2ASImage(). If image is successfully loaded - it will be added to the ASImageManager's list and its pointer will be returned. <br/>
</p>
 <h2>SEE ALSO</h2><p>file2ASImage() <br/> libAfterImage/import/file2pixmap()</p> <h2>NAMEfile2pixmap()</h2>
<p>- convenience function to load file into X Pixmap.</p>
 <h2>SYNOPSIS</h2><p>Pixmap file2pixmap( struct ASVisual *asv, Window root, <br/> const char *realfilename, <br/> Pixmap *mask_out); <br/>
</p>
 <h2>INPUTS</h2>
<dl> 
<dt>asv</dt> 
<dd>- pointer to valid ASVisual structure.</dd> 
<dt>root</dt> 
<dd>- root window ID for the destination screen.</dd> 
<dt>realfilename</dt> 
<dd>- full image file's name with path.  </dd>
</dl> <h2>RETURN VALUE</h2><p>Pixmap ID of the X Pixmap filled with loaded image. If mask_out is not NULL it will point to image mask Pixmap ID if there is an alpha channel in image, None otherwise. On failure None will be returned. <br/>
</p>
 <h2>DESCRIPTION</h2><p>file2pixmap() will attempt to open specified file and autodetect its format. If format is known it will load it into ASImage first, and then convert it into X Pixmap. In case image has alpha channel - mask Pixmap will be produced if mask_out is not NULL. <br/>
</p>
