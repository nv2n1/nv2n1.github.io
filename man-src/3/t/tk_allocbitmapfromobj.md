---
title: "tk_allocbitmapfromobj(3)"
name: "tk_allocbitmapfromobj"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk_allocbitmapfromobj/"
description: "Tk_AllocBitmapFromObj, Tk_GetBitmap, Tk_GetBitmapFromObj, Tk_DefineBitmap, Tk_NameOfBitmap, Tk_SizeOfBitmap, Tk_FreeBitmapFromObj, Tk_FreeBitmap – maintain database of single-plane pixmaps"
---

<p>Tk_AllocBitmapFromObj, Tk_GetBitmap, Tk_GetBitmapFromObj, Tk_DefineBitmap, Tk_NameOfBitmap, Tk_SizeOfBitmap, Tk_FreeBitmapFromObj, Tk_FreeBitmap – maintain database of single-plane pixmaps</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tk.h&gt;
Pixmap
Tk_AllocBitmapFromObj(interp, tkwin, objPtr)
Pixmap
Tk_GetBitmap(interp, tkwin, info)
Pixmap
Tk_GetBitmapFromObj(tkwin, objPtr)
int
Tk_DefineBitmap(interp, name, source, width, height)
const char *
Tk_NameOfBitmap(display, bitmap)
Tk_SizeOfBitmap(display, bitmap, widthPtr, heightPtr)
Tk_FreeBitmapFromObj(tkwin, objPtr)
Tk_FreeBitmap(display, bitmap)</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Tcl_Interp <i>*interp</i> (in)</dt> 
<dd>Interpreter to use for error reporting; if NULL then no error message is left after errors.</dd> 
<dt>Tk_Window <i>tkwin</i> (in)</dt> 
<dd>Token for window in which the bitmap will be used.</dd> 
<dt>Tcl_Obj <i>*objPtr</i> (in/out)</dt> 
<dd>String value describes desired bitmap; internal rep will be modified to cache pointer to corresponding Pixmap.</dd> 
<dt>const char <i>*info</i> (in)</dt> 
<dd>Same as <i>objPtr</i> except description of bitmap is passed as a string and resulting Pixmap is not cached.</dd> 
<dt>const char <i>*name</i> (in)</dt> 
<dd>Name for new bitmap to be defined.</dd> 
<dt>const void <i>*source</i> (in)</dt> 
<dd>Data for bitmap, in standard bitmap format. Must be stored in static memory whose value will never change.</dd> 
<dt>int <i>width</i> (in)</dt> 
<dd>Width of bitmap.</dd> 
<dt>int <i>height</i> (in)</dt> 
<dd>Height of bitmap.</dd> 
<dt>int <i>*widthPtr</i> (out)</dt> 
<dd>Pointer to word to fill in with <i>bitmap</i>'s width.</dd> 
<dt>int <i>*heightPtr</i> (out)</dt> 
<dd>Pointer to word to fill in with <i>bitmap</i>'s height.</dd> 
<dt>Display <i>*display</i> (in)</dt> 
<dd>Display for which <i>bitmap</i> was allocated.</dd> 
<dt>Pixmap <i>bitmap</i> (in)</dt> 
<dd>Identifier for a bitmap allocated by <b>Tk_AllocBitmapFromObj</b> or <b>Tk_GetBitmap</b>.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>These procedures manage a collection of bitmaps (one-plane pixmaps) being used by an application. The procedures allow bitmaps to be re-used efficiently, thereby avoiding server overhead, and also allow bitmaps to be named with character strings.</p>
<p><b>Tk_AllocBitmapFromObj</b> returns a Pixmap identifier for a bitmap that matches the description in <i>objPtr</i> and is suitable for use in <i>tkwin</i>. It re-uses an existing bitmap, if possible, and creates a new one otherwise. <i>ObjPtr</i>'s value must have one of the following forms:</p>
<dl> 
<dt><b>@</b><i>fileName</i></dt> 
<dd><i>FileName</i> must be the name of a file containing a bitmap description in the standard X11 format.</dd> 
<dt><i>name</i></dt> 
<dd><i>Name</i> must be the name of a bitmap defined previously with a call to <b>Tk_DefineBitmap</b>. The following names are pre-defined by Tk:</dd>
</dl> <dl> 
<dt><b>error</b></dt> 
<dd>The international “don't” symbol: a circle with a diagonal line across it.</dd> 
<dt><b>gray75</b></dt> 
<dd>75% gray: a checkerboard pattern where three out of four bits are on.</dd> 
<dt><b>gray50</b></dt> 
<dd>50% gray: a checkerboard pattern where every other bit is on.</dd> 
<dt><b>gray25</b></dt> 
<dd>25% gray: a checkerboard pattern where one out of every four bits is on.</dd> 
<dt><b>gray12</b></dt> 
<dd>12.5% gray: a pattern where one-eighth of the bits are on, consisting of every fourth pixel in every other row.</dd> 
<dt><b>hourglass</b></dt> 
<dd>An hourglass symbol.</dd> 
<dt><b>info</b></dt> 
<dd>A large letter “i”.</dd> 
<dt><b>questhead</b></dt> 
<dd>The silhouette of a human head, with a question mark in it.</dd> 
<dt><b>question</b></dt> 
<dd>A large question-mark.</dd> 
<dt><b>warning</b></dt> 
<dd>A large exclamation point.</dd>
</dl>
<p>In addition, the following pre-defined names are available only on the <b>Macintosh</b> platform:</p>
<dl> 
<dt><b>document</b></dt> 
<dd>A generic document.</dd> 
<dt><b>stationery</b></dt> 
<dd>Document stationery.</dd> 
<dt><b>edition</b></dt> 
<dd>The <i>edition</i> symbol.</dd> 
<dt><b>application</b></dt> 
<dd>Generic application icon.</dd> 
<dt><b>accessory</b></dt> 
<dd>A desk accessory.</dd> 
<dt><b>folder</b></dt> 
<dd>Generic folder icon.</dd> 
<dt><b>pfolder</b></dt> 
<dd>A locked folder.</dd> 
<dt><b>trash</b></dt> 
<dd>A trash can.</dd> 
<dt><b>floppy</b></dt> 
<dd>A floppy disk.</dd> 
<dt><b>ramdisk</b></dt> 
<dd>A floppy disk with chip.</dd> 
<dt><b>cdrom</b></dt> 
<dd>A cd disk icon.</dd> 
<dt><b>preferences</b></dt> 
<dd>A folder with prefs symbol.</dd> 
<dt><b>querydoc</b></dt> 
<dd>A database document icon.</dd> 
<dt><b>stop</b></dt> 
<dd>A stop sign.</dd> 
<dt><b>note</b></dt> 
<dd>A face with balloon words.</dd> 
<dt><b>caution</b></dt> 
<dd>A triangle with an exclamation point.</dd>
</dl> <p>Under normal conditions, <b>Tk_AllocBitmapFromObj</b> returns an identifier for the requested bitmap. If an error occurs in creating the bitmap, such as when <i>objPtr</i> refers to a non-existent file, then <b>None</b> is returned and an error message is left in <i>interp</i>'s result if <i>interp</i> is not NULL. <b>Tk_AllocBitmapFromObj</b> caches information about the return value in <i>objPtr</i>, which speeds up future calls to procedures such as <b>Tk_AllocBitmapFromObj</b> and <b>Tk_GetBitmapFromObj</b>.</p>
<p><b>Tk_GetBitmap</b> is identical to <b>Tk_AllocBitmapFromObj</b> except that the description of the bitmap is specified with a string instead of an object. This prevents <b>Tk_GetBitmap</b> from caching the return value, so <b>Tk_GetBitmap</b> is less efficient than <b>Tk_AllocBitmapFromObj</b>.</p>
<p><b>Tk_GetBitmapFromObj</b> returns the token for an existing bitmap, given the window and description used to create the bitmap. <b>Tk_GetBitmapFromObj</b> does not actually create the bitmap; the bitmap must already have been created with a previous call to <b>Tk_AllocBitmapFromObj</b> or <b>Tk_GetBitmap</b>. The return value is cached in <i>objPtr</i>, which speeds up future calls to <b>Tk_GetBitmapFromObj</b> with the same <i>objPtr</i> and <i>tkwin</i>.</p>
<p><b>Tk_DefineBitmap</b> associates a name with in-memory bitmap data so that the name can be used in later calls to <b>Tk_AllocBitmapFromObj</b> or <b>Tk_GetBitmap</b>. The <i>nameId</i> argument gives a name for the bitmap; it must not previously have been used in a call to <b>Tk_DefineBitmap</b>. The arguments <i>source</i>, <i>width</i>, and <i>height</i> describe the bitmap. <b>Tk_DefineBitmap</b> normally returns <b>TCL_OK</b>; if an error occurs (e.g. a bitmap named <i>nameId</i> has already been defined) then <b>TCL_ERROR</b> is returned and an error message is left in interpreter <i>interp</i>'s result. Note: <b>Tk_DefineBitmap</b> expects the memory pointed to by <i>source</i> to be static: <b>Tk_DefineBitmap</b> does not make a private copy of this memory, but uses the bytes pointed to by <i>source</i> later in calls to <b>Tk_AllocBitmapFromObj</b> or <b>Tk_GetBitmap</b>.</p>
<p>Typically <b>Tk_DefineBitmap</b> is used by <b>#include</b>-ing a bitmap file directly into a C program and then referencing the variables defined by the file. For example, suppose there exists a file <b>stip.bitmap</b>, which was created by the <b>bitmap</b> program and contains a stipple pattern. The following code uses <b>Tk_DefineBitmap</b> to define a new bitmap named <b>foo</b>:</p> <pre>Pixmap bitmap;
#include &quot;stip.bitmap&quot;
Tk_DefineBitmap(interp, &quot;foo&quot;, stip_bits,
    stip_width, stip_height);
...
bitmap = Tk_GetBitmap(interp, tkwin, &quot;foo&quot;);</pre><p>This code causes the bitmap file to be read at compile-time and incorporates the bitmap information into the program's executable image. The same bitmap file could be read at run-time using <b>Tk_GetBitmap</b>:</p><pre>Pixmap bitmap;
bitmap = Tk_GetBitmap(interp, tkwin, &quot;@stip.bitmap&quot;);</pre><p>The second form is a bit more flexible (the file could be modified after the program has been compiled, or a different string could be provided to read a different file), but it is a little slower and requires the bitmap file to exist separately from the program.</p><p>Tk maintains a database of all the bitmaps that are currently in use. Whenever possible, it will return an existing bitmap rather than creating a new one. When a bitmap is no longer used, Tk will release it automatically. This approach can substantially reduce server overhead, so <b>Tk_AllocBitmapFromObj</b> and <b>Tk_GetBitmap</b> should generally be used in preference to Xlib procedures like <b>XReadBitmapFile</b>.</p>
<p>The bitmaps returned by <b>Tk_AllocBitmapFromObj</b> and <b>Tk_GetBitmap</b> are shared, so callers should never modify them. If a bitmap must be modified dynamically, then it should be created by calling Xlib procedures such as <b>XReadBitmapFile</b> or <b>XCreatePixmap</b> directly.</p>
<p>The procedure <b>Tk_NameOfBitmap</b> is roughly the inverse of <b>Tk_GetBitmap</b>. Given an X Pixmap argument, it returns the textual description that was passed to <b>Tk_GetBitmap</b> when the bitmap was created. <i>Bitmap</i> must have been the return value from a previous call to <b>Tk_AllocBitmapFromObj</b> or <b>Tk_GetBitmap</b>.</p>
<p><b>Tk_SizeOfBitmap</b> returns the dimensions of its <i>bitmap</i> argument in the words pointed to by the <i>widthPtr</i> and <i>heightPtr</i> arguments. As with <b>Tk_NameOfBitmap</b>, <i>bitmap</i> must have been created by <b>Tk_AllocBitmapFromObj</b> or <b>Tk_GetBitmap</b>.</p>
<p>When a bitmap is no longer needed, <b>Tk_FreeBitmapFromObj</b> or <b>Tk_FreeBitmap</b> should be called to release it. For <b>Tk_FreeBitmapFromObj</b> the bitmap to release is specified with the same information used to create it; for <b>Tk_FreeBitmap</b> the bitmap to release is specified with its Pixmap token. There should be exactly one call to <b>Tk_FreeBitmapFromObj</b> or <b>Tk_FreeBitmap</b> for each call to <b>Tk_AllocBitmapFromObj</b> or <b>Tk_GetBitmap</b>.</p> <h2>BUGS</h2>
<p>In determining whether an existing bitmap can be used to satisfy a new request, <b>Tk_AllocBitmapFromObj</b> and <b>Tk_GetBitmap</b> consider only the immediate value of the string description. For example, when a file name is passed to <b>Tk_GetBitmap</b>, <b>Tk_GetBitmap</b> will assume it is safe to re-use an existing bitmap created from the same file name: it will not check to see whether the file itself has changed, or whether the current directory has changed, thereby causing the name to refer to a different file.</p> <h2>KEYWORDS</h2>
<p>bitmap, pixmap</p>
