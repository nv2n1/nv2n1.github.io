---
title: "xcursorfilenameloadallimages(3)"
name: "xcursorfilenameloadallimages"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xcursorfilenameloadallimages/"
description: "Xcursor – Cursor management library"
---

<p>Xcursor – Cursor management library</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;X11/Xcursor/Xcursor.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>Xcursor</b> is a simple library designed to help locate and load cursors. Cursors can be loaded from files or memory. A library of common cursors exists which map to the standard X cursor names. Cursors can exist in several sizes and the library automatically picks the best size.</p> <h2>FUNCTIONAL OVERVIEW</h2>
<p>Xcursor is built in a couple of layers; at the bottom layer is code which can load cursor images from files. Above that is a layer which locates cursor files based on the library path and theme. At the top is a layer which builds cursors either out of an image loaded from a file or one of the standard X cursors. When using images loaded from files, Xcursor prefers to use the Render extension CreateCursor request if supported by the X server. Where not supported, Xcursor maps the cursor image to a standard X cursor and uses the core CreateCursor request.</p> <h3>CURSOR FILES</h3>
<p>Xcursor defines a new format for cursors on disk. Each file holds one or more cursor images. Each cursor image is tagged with a nominal size so that the best size can be selected automatically. Multiple cursors of the same nominal size can be loaded together; applications are expected to use them as an animated sequence.</p>
<p>Cursor files are stored as a header containing a table of contents followed by a sequence of chunks. The table of contents indicates the type, subtype and position in the file of each chunk. The file header looks like:</p>

<pre><i>magic</i>:	CARD32 &quot;Xcur&quot; (0x58, 0x63, 0x75, 0x72)
<i>header</i>:	CARD32 bytes in this header
<i>version</i>:	CARD32 file version number
<i>ntoc</i>:	CARD32 number of toc entries
<i>toc</i>:	LISTofTOC table of contents
</pre>
<p>Each table of contents entry looks like:</p>

<pre><i>type</i>:	CARD32 entry type
<i>subtype</i>:	CARD32 type-specific label - size for images
<i>position</i>:	CARD32 absolute byte position of table in file
</pre>
<p>Each chunk in the file has set of common header fields followed by additional type-specific fields:</p>

<pre><i>header</i>:	CARD32 bytes in chunk header (including type-specific fields)
<i>type</i>:	CARD32 must match type in TOC for this chunk
<i>subtype</i>:	CARD32 must match subtype in TOC for this chunk
<i>version</i>:	CARD32 version number for this chunk type
</pre>
<p>There are currently two chunk types defined for cursor files; comments and images. Comments look like:</p>

<pre><i>header</i>:	20 Comment headers are 20 bytes
<i>type</i>:	0xfffe0001 Comment type is 0xfffe0001
<i>subtype</i>:	{ 1 (COPYRIGHT), 2 (LICENSE), 3 (OTHER) }
<i>version</i>:	1
<i>length</i>:	CARD32 byte length of UTF-8 string
<i>string</i>:	LISTofCARD8 UTF-8 string
</pre>
<p>Images look like:</p>

<pre><i>header</i>:	36 Image headers are 36 bytes
<i>type</i>:	0xfffd0002 Image type is 0xfffd0002
<i>subtype</i>:	CARD32 Image subtype is the nominal size
<i>version</i>:	1
<i>width</i>:	CARD32 Must be less than or equal to 0x7fff
<i>height</i>:	CARD32 Must be less than or equal to 0x7fff
<i>xhot</i>:	CARD32 Must be less than or equal to width
<i>yhot</i>:	CARD32 Must be less than or equal to height
<i>delay</i>:	CARD32 Delay between animation frames in milliseconds
<i>pixels</i>:	LISTofCARD32 Packed ARGB format pixels
</pre> <h3>THEMES</h3>
<p>Xcursor (mostly) follows the freedesktop.org spec for theming icons. The default search path it uses is</p>

<p>~/.icons, /usr/share/icons, /usr/share/pixmaps</p>
<p>Within each of these directories, it searches for a directory using the theme name:</p>
<dl> 
<dt>•</dt> 
<dd>Within the theme directory, it looks for cursor files in the “cursors” subdirectory.</dd>
<dd>Xcursor looks for a specific file, which must be one of the cursor <i>shape</i> names, e.g., as used in XcursorLibraryLoadImage or XcursorLibraryShape.</dd></dl>
<dl> 
<dt>•</dt> 
<dd>If it finds no matching cursor file in the “cursors” subdirectory, Xcursor next looks for an “index.theme” file in each theme directory to look for inherited themes. Those are lines in this format:  </dd>
</dl>
<p>Inherits = <i>theme-name</i></p><p>Xcursor uses the first inherited <i>theme-name</i>, ignoring others which may exist in a given “index.theme” file. If it finds an inherited theme, Xcursor searches along the path to use that as well. Xcursor ignores other <i>keys</i> in the “index.theme” file, including “Name” (i.e., the name which a graphical application may use as the <i>presentation name</i>).</p>
<p>More than one <i>theme-name</i> may be listed on the <b>Inherits=</b> line. The freedesktop.org spec states that list items are separated by commas. Xcursor also accepts semicolon, but translates both to colon when searching the path. Xcursor expects only one <b>Inherits=</b> line; the freedesktop.org spec is unclear whether multiple keys are allowed.</p> <p>If no theme is set, or if no cursor is found for the specified theme anywhere along the path, Xcursor checks the “default” theme.</p>
<p>When Xcursor finds a cursor file, it stops searching. It always uses the first cursor file found while searching along the path.</p> <h2>DATATYPES</h2>
<dl> 
<dt><b>XcursorImage</b></dt> 
<dd>holds a single cursor image in memory. Each pixel in the cursor is a 32-bit value containing ARGB with A in the high byte.  <pre>typedef struct _XcursorImage {
    XcursorDim 	 size; 	/* nominal size for matching */
    XcursorDim 	 width; 	/* actual width */
    XcursorDim 	 height; 	/* actual height */
    XcursorDim 	 xhot; 	/* hot spot x (must be inside image) */
    XcursorDim 	 yhot; 	/* hot spot y (must be inside image) */
    XcursorPixel 	*pixels; 	/* pointer to pixels */
} XcursorImage;
    </pre> </dd> 
<dt><b>XcursorImages</b></dt> 
<dd>holds multiple XcursorImage structures. They are all freed when the XcursorImages is freed in XcursorImagesDestroy.  <pre>typedef struct _XcursorImages {
    int 	 nimage; 	/* number of images */
    XcursorImage 	**images; 	/* array of XcursorImage pointers */
} XcursorImages;
    </pre> </dd> 
<dt><b>XcursorCursors</b></dt> 
<dd>Holds multiple Cursor objects. They are all freed when the XcursorCursors is freed. These are reference counted so that multiple XcursorAnimate structures can use the same XcursorCursors.  <pre>typedef struct _XcursorCursors {
    Display 	*dpy; 	/* Display holding cursors */
    int 	 ref; 	/* reference count */
    int 	 ncursor; 	/* number of cursors */
    Cursor 	*cursors; 	/* array of cursors */
} XcursorCursors;
    </pre> </dd> 
<dt><b>XcursorAnimate</b></dt> 
<dd>References a set of cursors and a sequence within that set. Multiple XcursorAnimate structures may reference the same XcursorCursors; each holds a reference which is removed when the XcursorAnimate is freed.  <pre>typedef struct _XcursorAnimate {
    XcursorCursors 	*cursors; 	/* list of cursors to use */
    int 	 sequence; 	/* which cursor is next */
} XcursorAnimate;
    </pre> </dd> 
<dt><b>XcursorFile</b></dt> 
<dd>Xcursor provides an abstract API for accessing the file data. Xcursor provides a stdio implementation of this abstract API; applications are free to create additional implementations. These functions parallel the stdio functions in return value and expected argument values; the read and write functions flip the arguments around to match the POSIX versions.  <pre>typedef struct _XcursorFile {
    void *closure;
    int (*read)  (XcursorFile *file, unsigned char *buf, int len);
    int (*write) (XcursorFile *file, unsigned char *buf, int len);
    int (*seek)  (XcursorFile *file, long offset, int whence);
};
    </pre> </dd>
</dl> <h2>FUNCTIONS</h2> <h3>Object Management</h3>
<dl> 
<dt>XcursorImage *XcursorImageCreate (</dt> 
<dd> <pre>	int 	 <i>width</i>,
	int 	 <i>height</i>)

    </pre> </dd> 
<dt>void XcursorImageDestroy (</dt> 
<dd> <pre>	XcursorImage 	*<i>image</i>)
    </pre> <p>Allocate and free images. On allocation, the hotspot and the pixels are left uninitialized. The size is set to the maximum of <i>width</i> and <i>height</i>.</p> </dd> 
<dt>XcursorImages *XcursorImagesCreate (</dt> 
<dd> <pre>	int 	 <i>size</i>)

    </pre> </dd> 
<dt>void XcursorImagesDestroy (</dt> 
<dd> <pre>	XcursorImages 	*<i>images</i>)
    </pre> <p>Allocate and free arrays to hold multiple cursor images. On allocation, <i>nimage</i> is set to zero.</p> </dd> 
<dt>XcursorCursors *XcursorCursorsCreate (</dt> 
<dd> <pre>	Display 	*<i>dpy</i>,
	int 	 <i>size</i>)

    </pre> </dd> 
<dt>void XcursorCursorsDestroy (</dt> 
<dd> <pre>	XcursorCursors 	*<i>cursors</i>)
    </pre> <p>Allocate and free arrays to hold multiple cursors. On allocation, <i>ncursor</i> is set to zero, <i>ref</i> is set to one.</p> </dd>
</dl> <h3>Reading and writing images</h3>
<dl> 
<dt>XcursorImage *XcursorXcFileLoadImage (</dt> 
<dd> <pre>	XcursorFile 	*<i>file</i>,
	int 	 <i>size</i>)

    </pre> </dd> 
<dt>XcursorImages *XcursorXcFileLoadImages (</dt> 
<dd> <pre>	XcursorFile 	*<i>file</i>,
	int 	 <i>size</i>)

    </pre> </dd> 
<dt>XcursorImages *XcursorXcFileLoadAllImages (</dt> 
<dd> <pre>	XcursorFile 	*<i>file</i>)

    </pre> </dd> 
<dt>XcursorBool XcursorXcFileLoad (</dt> 
<dd> <pre>	XcursorFile 	*<i>file</i>,
	XcursorComments 	**<i>commentsp</i>,
	XcursorImages 	**<i>imagesp</i>)

    </pre> </dd> 
<dt>XcursorBool XcursorXcFileSave (</dt> 
<dd> <pre>	XcursorFile 	*<i>file</i>,
	const XcursorComments 	*<i>comments</i>,
	const XcursorImages 	*<i>images</i>)
    </pre> <p>These read and write cursors from an XcursorFile handle. After reading, the file pointer will be left at some random place in the file.</p> </dd> 
<dt>XcursorImage *XcursorFileLoadImage (</dt> 
<dd> <pre>	FILE 	*<i>file</i>,
	int 	 <i>size</i>)

    </pre> </dd> 
<dt>XcursorImages *XcursorFileLoadImages (</dt> 
<dd> <pre>	FILE 	*<i>file</i>,
	int 	 <i>size</i>)

    </pre> </dd> 
<dt>XcursorImages *XcursorFileLoadAllImages (</dt> 
<dd> <pre>	FILE 	*<i>file</i>)

    </pre> </dd> 
<dt>XcursorBool XcursorFileLoad (</dt> 
<dd> <pre>	FILE 	*<i>file</i>,
	XcursorComments 	**<i>commentsp</i>,
	XcursorImages 	**<i>imagesp</i>)

    </pre> </dd> 
<dt>XcursorBool XcursorFileSaveImages (</dt> 
<dd> <pre>	FILE 	*<i>file</i>,
	const XcursorImages 	*<i>images</i>)

    </pre> </dd> 
<dt>XcursorBool XcursorFileSave (</dt> 
<dd> <pre>	FILE 	*<i>file</i>,
	const XcursorComments 	*<i>comments</i>,
	const XcursorImages 	*<i>images</i>)
    </pre> <p>These read and write cursors from a stdio FILE handle. Writing flushes before returning so that any errors should be detected.</p> </dd> 
<dt>XcursorImage *XcursorFilenameLoadImage (</dt> 
<dd> <pre>	const char 	*<i>filename</i>,
	int 	 <i>size</i>)

    </pre> </dd> 
<dt>XcursorImages *XcursorFilenameLoadImages (</dt> 
<dd> <pre>	const char 	*<i>filename</i>,
	int 	 <i>size</i>)

    </pre> </dd> 
<dt>XcursorImages *XcursorFilenameLoadAllImages (</dt> 
<dd> <pre>	const char 	*<i>file</i>)

    </pre> </dd> 
<dt>XcursorBool XcursorFilenameLoad (</dt> 
<dd> <pre>	const char 	*<i>file</i>,
	XcursorComments 	**<i>commentsp</i>,
	XcursorImages 	**<i>imagesp</i>)

    </pre> </dd> 
<dt>XcursorBool XcursorFilenameSaveImages (</dt> 
<dd> <pre>	const char 	*<i>filename</i>,
	const XcursorImages 	*<i>images</i>)

    </pre> </dd> 
<dt>XcursorBool XcursorFilenameSave (</dt> 
<dd> <pre>	const char 	*<i>file</i>,
	const XcursorComments 	*<i>comments</i>,
	const XcursorImages 	*<i>images</i>)
    </pre> <p>These parallel the stdio FILE interfaces above, but take filenames.</p> </dd>
</dl> <h3>Reading library images</h3>
<dl> 
<dt>XcursorImage *XcursorLibraryLoadImage (</dt> 
<dd> <pre>	const char 	*<i>name</i>,
	const char 	*<i>theme</i>,
	int 	 <i>size</i>)

    </pre> </dd> 
<dt>XcursorImages *XcursorLibraryLoadImages (</dt> 
<dd> <pre>	const char 	*<i>name</i>,
	const char 	*<i>theme</i>,
	int 	 <i>size</i>)
    </pre> <p>These search the library path, loading the first file found of the desired <i>size</i>, using a private function (XcursorScanTheme) to find the appropriate theme:</p> </dd>
</dl> <ul> <li>If <i>theme</i> is not NULL, use that.</li> <li>If <i>theme</i> is NULL, or if there was no match for the desired theme, use “default” for the theme name.</li> <li>If neither search succeeds, these functions return NULL.</li>
</ul> <dl> 
 
<dd>The two functions differ by more than the number of images loaded:</dd>
</dl> <ul> <li>XcursorLibraryLoadImage calls XcursorFileLoadImage but</li> <li>XcursorLibraryLoadImages calls XcursorFileLoadImages, and (on success) it calls XcursorImagesSetName to associate <i>name</i> with the result.</li>
</ul> <h3>Library attributes</h3>
<dl> 
<dt>const char * XcursorLibraryPath (void)</dt> 
<dd>  <p>Returns the library search path:</p> </dd>
</dl> <ul> <li>If the environment variable <b>XCURSOR_PATH</b> is set, return that value.</li> <li>Otherwise, return the compiled-in search path.</li>
</ul> 
<dl> 
<dt>int XcursorLibraryShape (</dt> 
<dd> <pre>	const char 	*<i>library</i>)
    </pre> <p>Search Xcursor's table of cursor font names for the given “shape name” (<i>library</i>):</p> </dd>
</dl> <ul> <li>If found, return the index into that table, multiplied by two (to account for the source- and mask-values used in an X cursor font).</li> <li>If not found, return -1.</li>
</ul> <h3>Cursor APIs</h3>
<dl> 
<dt>Cursor XcursorFilenameLoadCursor (</dt> 
<dd> <pre>	Display 	*<i>dpy</i>,
	const char 	*<i>file</i>)

    </pre> </dd> 
<dt>XcursorCursors *XcursorFilenameLoadCursors (</dt> 
<dd> <pre>	Display 	*<i>dpy</i>,
	const char 	*<i>file</i>)
    </pre> <p>These load cursors from the specified file.</p> </dd> 
<dt>Cursor XcursorLibraryLoadCursor (</dt> 
<dd> <pre>	Display 	*<i>dpy</i>,
	const char 	*<i>name</i>)

    </pre> </dd> 
<dt>XcursorCursors *XcursorLibraryLoadCursors (</dt> 
<dd> <pre>	Display 	*<i>dpy</i>,
	const char 	*<i>name</i>)
    </pre> <p>These load cursors using the specified library <i>name</i>. The theme comes from the display.</p> </dd> 
<dt>Cursor XcursorImageLoadCursor(</dt> 
<dd> <pre>	Display 	*<i>dpy</i>,
	const XcursorImage 	*<i>image</i>)
    </pre> <p>This creates a cursor, given the image to display. It calls XcursorSupportsARGB to decide what type of cursor to create:</p> </dd>
</dl> <ul> <li>XRenderCreateCursor is used if ARGB is supported on the display, and</li> <li>XCreatePixmapCursor is used otherwise.</li>
</ul> 
<dl> 
<dt>Cursor XcursorImagesLoadCursor(</dt> 
<dd> <pre>	Display 	*<i>dpy</i>,
	const XcursorImages 	*<i>images</i>)
    </pre> <p>This provides an interface for creating animated cursors, if the <i>images</i> array contains multiple images, and if XcursorSupportsAnim returns true. Otherwise, it calls XcursorImageLoadCursor.</p> </dd> 
<dt>XcursorCursors *XcursorImagesLoadCursors(</dt> 
<dd> <pre>	Display 	*<i>dpy</i>,
	const XcursorImages 	*<i>images</i>)
    </pre> <p>This calls XcursorCursorsCreate to create an array of XcursorCursors, to correspond to the XcursorImages <i>images</i> array, and uses XcursorImageLoadCursor to load the corresponding cursor data.</p> </dd>
<dd>Normally it returns the resulting array pointer. On any failure, it discards the result XcursorCursorsDestroy, and returns NULL.</dd></dl> <h3>X Cursor Name APIs</h3>
<dl> 
<dt>XcursorImage *XcursorShapeLoadImage (</dt> 
<dd> <pre>	unsigned int 	 <i>shape</i>,
	const char 	*<i>theme</i>,
	int 	 <i>size</i>)

    </pre> </dd> 
<dt>XcursorImages *XcursorShapeLoadImages (</dt> 
<dd> <pre>	unsigned int 	 <i>shape</i>,
	const char 	*<i>theme</i>,
	int 	 <i>size</i>)
    </pre> <p>These map <i>shape</i> to a library name using the standard X cursor names and then load the images.</p> </dd> 
<dt>Cursor XcursorShapeLoadCursor (</dt> 
<dd> <pre>	Display 	*<i>dpy</i>,
	unsigned int 	 <i>shape</i>)

    </pre> </dd> 
<dt>XcursorCursors *XcursorShapeLoadCursors (</dt> 
<dd> <pre>	Display 	*<i>dpy</i>,
	unsigned int 	 <i>shape</i>)
    </pre> <p>These map <i>shape</i> to a library name and then load the cursors.</p> </dd>
</dl> <h3>X Cursor Comment APIs</h3>
<dl> 
<dt>XcursorComment *XcursorCommentCreate (</dt> 
<dd> <pre>	XcursorUInt 	 <i>comment_type</i>,
	int 	 <i>length</i>)
    </pre> <p>XcursorXcFileLoad uses this function to allocate an XcursorComment structure for a single cursor. The <i>comment_type</i> parameter is used as the <i>subtype</i> field, e.g., COPYRIGHT. The <i>length</i> is the number of bytes to allocate for the comment text.</p> </dd> 
<dt>void XcursorCommentDestroy(</dt> 
<dd> <pre>	XcursorComment 	*<i>comment</i>)
    </pre> <p>Deallocates the given XcursorComment structure.</p> </dd> 
<dt>XcursorComments * XcursorCommentsCreate (</dt> 
<dd> <pre>	int 	 <i>size</i>)
    </pre> <p>XcursorXcFileLoad uses this function to allocate an index of XcursorComment structure pointers. The <i>size</i> parameter tells it how many pointers will be in the index.</p> </dd> 
<dt>void XcursorCommentsDestroy (</dt> 
<dd> <pre>	XcursorComments 	*<i>comments</i>)
    </pre> <p>Deallocates the given XcursorComments structure as well as the XcursorComment structures which it points to.</p> </dd>
</dl> <h3>Animated Cursors</h3>
<dl> 
<dt>XcursorAnimate * XcursorAnimateCreate (</dt> 
<dd> <pre>	XcursorCursors 	*<i>cursors</i>)
    </pre> <p>Wrap the given array of cursors in a newly allocated XcursorAnimate structure, which adds a sequence number used in XcursorAnimateNext.</p> </dd> 
<dt>void XcursorAnimateDestroy (</dt> 
<dd> <pre>	XcursorAnimate 	*<i>animate</i>)
    </pre> <p>Discards the given <i>animate</i> data, freeing both the XcursorCursors array of cursors as well as the XcursorAnimate structure.</p> </dd> 
<dt>Cursor XcursorAnimateNext (</dt> 
<dd> <pre>	XcursorAnimate 	*<i>animate</i>)
    </pre> <p>Cyclically returns the next Cursor in the array, incrementing the sequence number to prepare for the next call.</p> </dd>
<dd>The caller is responsible for displaying the series of Cursor images. Xcursor does not do that.</dd></dl> <h3>Glyph Cursor APIs</h3>
<p>The X11 XCreateFontCursor and XCreateGlyphCursor functions use this part of the API to extend the X core cursors feature to use themes.</p>
<dl> 
<dt>void XcursorImageHash (</dt> 
<dd> <pre>	XImage 	*<i>image</i>,
	unsigned char 	 <i>hash</i>[XCURSOR_BITMAP_HASH_SIZE])
    </pre> <p>Compute a hash of the image, to display when the environment variable XCURSOR_DISCOVER is set.</p> </dd> 
<dt>void XcursorImagesSetName (</dt> 
<dd> <pre>	XcursorImages 	*<i>images</i>,
	const char 	*<i>name</i>)
    </pre> <p>Associates the given name with the images.</p> </dd> 
<dt>void XcursorNoticeCreateBitmap (</dt> 
<dd> <pre>	Display 	*<i>dpy</i>,
	Pixmap 	 <i>pid</i>,
	unsigned int 	 <i>width</i>,
	unsigned int 	 <i>height</i>)
    </pre> <p>Check if the display supports either ARGB or themes, and also if the image size fits within the maximum cursor size (64 pixels). If so, create a bitmap of the specified size, and cache the result in Xcursor, identifying it with the Pixmap-id (pid) value.</p> </dd> 
<dt>void XcursorNoticePutBitmap (</dt> 
<dd> <pre>	Display 	*<i>dpy</i>,
	Drawable 	 <i>draw</i>,
	XImage 	*<i>image</i>)
    </pre> <p>Update the image contents in the bitmap specified by the draw value (a Pixmap-id). The bitmap must have been created by XcursorNoticeCreateBitmap.</p> </dd> 
<dt>Cursor XcursorTryShapeBitmapCursor (</dt> 
<dd> <pre>	Display 	*<i>dpy</i>,
	Pixmap 	 <i>source</i>,
	Pixmap 	 <i>mask</i>,
	XColor 	*<i>foreground</i>,
	XColor 	*<i>background</i>,
	unsigned int 	 <i>x</i>,
	unsigned int 	 <i>y</i>)
    </pre> <p>If the display supports either ARGB or themes, try to load a cursor into Xcursor's cache using the <i>source</i> parameter as a Pixmap-id. The source may no longer be in the cache. Xcursor uses the hash value to identify the desired image.</p> </dd> 
<dt>Cursor XcursorTryShapeCursor (</dt> 
<dd> <pre>	Display 	*<i>dpy</i>,
	Font 	 <i>source_font</i>,
	Font 	 <i>mask_font</i>,
	unsigned int 	 <i>source_char</i>,
	unsigned int 	 <i>mask_char</i>,
	XColor _Xconst 	*<i>foreground</i>,
	XColor _Xconst 	*<i>background</i>)
    </pre> <p>If the display supports either ARGB or themes, try to load a cursor into Xcursor's cache using the <i>source_char</i> parameter as a shape. Using</p> </dd>
</dl> <ul> <li>the default size from XcursorGetDefaultSize,</li> <li>the default theme from XcursorGetTheme, and</li> <li>the <i>source_char</i> parameter as a shape,</li>
</ul> <dl> 
 
<dd>Xcursor calls XcursorShapeLoadImages to load the cursor images. If successful, Xcursor uses XcursorImagesLoadCursor to load the cursor information.</dd>
</dl> <h3>Display Information APIs</h3>
<dl> 
<dt>XcursorBool XcursorSupportsARGB (</dt> 
<dd> <pre>	Display 	*<i>dpy</i>)
    </pre> <p>Returns true if the display supports ARGB cursors. Otherwise, cursors will be mapped to a core X cursor.</p> </dd> 
<dt>XcursorBool XcursorSupportsAnim (</dt> 
<dd> <pre>	Display 	*<i>dpy</i>)
    </pre> <p>Returns true if the display supports animated cursors. Otherwise, cursors will be mapped to a core X cursor.</p> </dd> 
<dt>XcursorBool XcursorSetDefaultSize (</dt> 
<dd> <pre>	Display 	*<i>dpy</i>,
	int 	 <i>size</i>)
    </pre> <p>Sets the default size for cursors on the specified display. When loading cursors, those whose nominal size is closest to this size will be preferred.</p> </dd> 
<dt>int XcursorGetDefaultSize (</dt> 
<dd> <pre>	Display 	*<i>dpy</i>)
    </pre> <p>Gets the default cursor size.</p> </dd> 
<dt>XcursorBool XcursorSetResizable (</dt> 
<dd> <pre>	Display 	*<i>dpy</i>,
	XcursorBool 	 <i>resizable</i>)
    </pre> <p>Sets the current resizable-cursors state.</p> </dd> 
<dt>XcursorBool XcursorGetResizable (</dt> 
<dd> <pre>	Display 	*<i>dpy</i>)
    </pre> <p>Gets the current resizable-cursors state.</p> </dd> 
<dt>XcursorBool XcursorSetTheme (</dt> 
<dd> <pre>	Display 	*<i>dpy</i>,
	const char 	*<i>theme</i>)
    </pre> <p>Sets the current theme name.</p> </dd> 
<dt>char *XcursorGetTheme (</dt> 
<dd> <pre>	Display 	*<i>dpy</i>)
    </pre> <p>Gets the current theme name.</p>  </dd> 
<dt>XcursorBool XcursorGetThemeCore (</dt> 
<dd> <pre>	Display 	*<i>dpy</i>)

    </pre> </dd> 
<dt>XcursorBool XcursorSetThemeCore (</dt> 
<dd> <pre>	Display 	*<i>dpy</i>,
	XcursorBool 	 <i>theme_core</i>)
    </pre> <p>Get or set property which tells Xcursor whether to enable themes for core cursors.</p> </dd>
</dl> <h2>ENVIRONMENT</h2>
<p>Environment variables can be used to override resource settings, which in turn override compiled-in default values.</p>
<p>Some of the environment variables recognized by Xcursor are booleans, specified as follows:</p> <dl> 
<dt><i>true</i> for “t”, “1”, “y” or “on”</dt> 
 
<dt><i>false</i> for “f”, “0”, “n” or “off”</dt> 

</dl> <p>Xcursor ignores other values for these booleans.</p>
<dl> 
<dt><b>HOME</b></dt> 
<dd>Xcursor interprets “~” in the search list as the home directory, using this variable rather than the password database.</dd> 
<dt><b>XCURSOR_ANIM</b></dt> 
<dd>If the display supports the Render CreateCursor request, and the Render feature is enabled, disable <i>animated</i> cursors if the environment variable is <i>false</i>.</dd>
<dd>If the environment variable is not given, Xcursor uses the resource <b>Xcursor.anim</b>.</dd></dl>
<dl> 
<dt><b>XCURSOR_CORE</b></dt> 
<dd>If the display supports the Render CreateCursor request disable the Render feature if the environment variable is <i>false</i>.</dd>
<dd>If the environment variable is not given, Xcursor uses the resource <b>Xcursor.core</b>.</dd></dl>
<dl> 
<dt><b>XCURSOR_DISCOVER</b></dt> 
<dd>If the variable is set, Xcursor turns on a logging feature. It displays the hash value and the image so that users can see which cursor name is associated with each image.</dd>
<dd>There is no corresponding resource setting.</dd></dl>
<dl> 
<dt><b>XCURSOR_DITHER</b></dt> 
<dd>This variable sets the desired <i>dither</i>.</dd>
<dd>If the environment variable is not given, Xcursor uses the resource <b>Xcursor.dither</b>.</dd> 
 
<dd>If neither environment variable or resource is found, Xcursor uses “threshold”</dd> 
 
<dd>These are the recognized values:</dd></dl> <dl> 
<dt><b>diffuse</b></dt> 
 
<dt><b>median</b></dt> 
 
<dt><b>ordered</b></dt> 
 
<dt><b>threshold</b></dt> 

</dl> <dl> 
<dt><b>XCURSOR_PATH</b></dt> 
<dd>This variable sets the list of paths in which to search for cursors, rather than the compiled-in default list.</dd>
<dd>Directories in this path are separated by colons (:).</dd></dl>
<dl> 
<dt><b>XCURSOR_RESIZED</b></dt> 
<dd>Enables automatic resizing of cursors to improve their displayed size if the environment variable is <i>true</i>.</dd>
<dd>If the environment variable is not given, Xcursor tries the <b>Xcursor.resized</b> resource.</dd></dl>
<dl> 
<dt><b>XCURSOR_SIZE</b></dt> 
<dd>This variable sets the desired cursor size, in pixels.</dd>
<dd>If the environment variable is not given, Xcursor tries the <b>Xcursor.size</b> resource.</dd> 
 
<dd>If no size is given, whether by environment variable or resource setting, Xcursor next tries the <b>Xft.dpi</b> resource setting to guess the size of a 16-point cursor.</dd> 
 
<dd>Finally, if <b>Xft.dpi</b> is not set, Xcursor uses the display height, dividing by 48 (assuming that the height is 768).</dd></dl>
<dl> 
<dt><b>XCURSOR_THEME</b></dt> 
<dd>This variable selects the desired <i>theme</i>.</dd>
<dd>If the environment variable is not given, Xcursor tries the <b>Xcursor.theme</b> resource.</dd> 
 
<dd>If neither environment variable or resource is found, Xcursor uses the <i>default</i> theme.</dd></dl>
<dl> 
<dt><b>XCURSOR_THEME_CORE</b></dt> 
<dd>Enables themes for core cursors if the environment variable is <i>true</i>.</dd>
<dd>If the environment variable is not given, Xcursor tries the <b>Xcursor.theme_core</b> resource.</dd> 
 
<dd>An application can enable or disable themes using XcursorSetThemeCore.</dd></dl> <h2>CAVEATS</h2>
<p><b>Xcursor</b> will probably change radically in the future; weak attempts will be made to retain some level of source-file compatibility.</p> <h2>AUTHORS</h2>
<p>Keith Packard Thomas E. Dickey</p> <h2>SEE ALSO</h2>
<p>XCreateRenderCursor(3), <a href="/docs/linux/man/3-xcreatepixmapcursor/">XCreatePixmapCursor</a>(3), and <a href="/docs/linux/man/3-xcreatefontcursor/">XCreateFontCursor</a>(3)</p>
<p>as well as</p>
<dl> 
 
<dd><i>Icon Theme Specification</i> <br/> https://specifications.freedesktop.org/icon-theme-spec/</dd>
</dl>
