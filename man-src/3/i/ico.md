---
title: "ico(3)"
name: "ico"
section: "3"
letter: "i"
url: "/docs/linux/man/3-ico/"
description: "ico – Reading and writing windows icons"
---

<p>ico – Reading and writing windows icons</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.4</p><p>package require ico ?1.1.3?</p><p>::ico::icons file ?option value...?</p><p>::ico::iconMembers file name ?option value...?</p><p>::ico::getIcon file name ?option value...?</p><p>::ico::getIconByName file name ?option value...?</p><p>::ico::getFileIcon file ?option value...?</p><p>::ico::writeIcon file name depth data ?option value...?</p><p>::ico::copyIcon file index file2 index2 ?option value...?</p><p>::ico::EXEtoICO file ?dir?</p><p>::ico::clearCache ?file?</p><p>::ico::transparentColor image color</p><p>::ico::Show file ?option value...?</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This package provides functions for reading and writing Windows icons from ICO, EXE, DLL, ICL, and BMP files. As used in this module an icon is a visual representation of an object. An icon consists of one or more images usually with varying resolution and color depth. Each icon and image has a resource identifier which may be a text string or a positive integer value. Most commands use this identifier to specify which icon or image to operate on.</p> <h2>API</h2>
<dl> 
<dt><b>::ico::icons</b> <i>file</i> ?<i>option</i> <i>value</i>...?</dt> 
<dd>Returns a list of icons found in <i>file</i> where each element is the name or numeric ID. Recognizes the following options:</dd>
</dl> <dl> 
<dt><b>-type</b> fileFormat</dt> 

</dl> 
<dl> 
<dt><b>::ico::iconMembers</b> <i>file</i> <i>name</i> ?<i>option</i> <i>value</i>...?</dt> 
<dd>Returns a list of images that make up the icon with ID <i>name</i>. Each element is itself a sublist in the format {name width height bpp}. Recognizes the following options:</dd>
</dl> <dl> 
<dt><b>-type</b> fileFormat</dt> 

</dl> 
<dl> 
<dt><b>::ico::getIcon</b> <i>file</i> <i>name</i> ?<i>option</i> <i>value</i>...?</dt> 
<dd>Extracts the icon with ID <i>name</i> from <i>file</i>. The default <b>-format</b> is <b>image</b> which will return the name of a Tk image containing the icon. The resolution and color depth are selected with the ?-res?, ?-bpp?, and ?-exact? options. If -exact is specified and there is no exact match, an error is thrown. Optionally <b>-image</b> may be used to specify the name of the Tk image that is created. If <b>-format</b> is <b>colors</b> then a list of color names in the #RRGGBB format is returned. Each list element is a horizontal row. Each horizontal row contains a list of colors for all the pixels in that row from left to right. If <b>-format</b> is <b>name</b> then the resource name of the image chosen is returned. This is useful for calling writeIcon or getIconByName. Recognizes the following <i>option</i>s.</dd>
</dl> <dl> 
<dt><b>-type</b> fileFormat</dt> 
 
<dt><b>-format</b> value</dt> 
 
<dt><b>-image</b> value</dt> 
 
<dt><b>-res</b> value</dt> 
 
<dt><b>-bpp</b> value</dt> 
 
<dt><b>-exact</b> value</dt> 

</dl> 
<dl> 
<dt><b>::ico::getIconByName</b> <i>file</i> <i>name</i> ?<i>option</i> <i>value</i>...?</dt> 
<dd>Extracts the image with ID <i>name</i> from <i>file</i>. This name should be the name of a specific image as returned by <b>::ico::iconMembers</b>, not an icon name returned from <b>::ico::icons</b>. If there is no matching resource ID in <i>file</i> an error is thrown. Recognizes the following options:</dd>
</dl> <dl> 
<dt><b>-type</b> fileFormat</dt> 
 
<dt><b>-format</b> value</dt> 

</dl> 
<dl> 
<dt><b>::ico::getFileIcon</b> <i>file</i> ?<i>option</i> <i>value</i>...?</dt> 
<dd>This command is only functional when running under Windows. It reads the Windows registry to determine the display icon for <i>file</i> as it would appear in Explorer or similar. <i>file</i> does not need to exist and may also be specified as a file extension with a leading dot. If <i>file</i> is a directory or you specify the special name <b>Folder</b> then the icon representing a folder is returned. This command takes the same arguments and usage as <b>getIcon</b>:</dd>
</dl> <dl> 
<dt><b>-format</b> value</dt> 
 
<dt><b>-image</b> value</dt> 
 
<dt><b>-res</b> value</dt> 
 
<dt><b>-bpp</b> value</dt> 
 
<dt><b>-exact</b> value</dt> 

</dl> 
<dl> 
<dt><b>::ico::writeIcon</b> <i>file</i> <i>name</i> <i>depth</i> <i>data</i> ?<i>option</i> <i>value</i>...?</dt> 
<dd>Writes an image to <i>file</i>. <i>name</i> is the resource identifier of the image in <i>file</i> to write. When writing to an EXE, DLL, or ICL file you may only overwrite existing icons with an icon of the same dimensions and color depth. No icons may be added to these file types. <p>When writing to BMP the name is ignored as this type can contain only one image. This means if the file already existed it is completely overwritten.</p> <p>When writing to an ICO or ICODATA file if the name specified does not exist then an image is appended and will be named the next in sequence (the specified name is ignored). Images in ICO and ICODATA files may be overwritten with differing dimensions or color depths. Note that you will get strange results when displaying icons if you fail to change every image which makes up a given icon.</p> </dd>
</dl> <dl> 
<dt>integer <i>depth</i> (in)</dt> 
<dd>This argument must have a value of <b>1</b>, <b>4</b>, <b>8</b>, <b>24</b>, or <b>32</b>. If <i>data</i> has more colors than the color depth allows an error will be generated.</dd> 
<dt>options <i>data</i> (in)</dt> 
<dd>This argument is either a list of colors in the format returned by <b>::ico::getIcon -format colors</b> or the name of a Tk image.</dd>
</dl> <p>Recognizes the following <i>option</i>s.</p> <dl> 
<dt><b>-type</b> fileFormat</dt> 

</dl> 
<dl> 
<dt><b>::ico::copyIcon</b> <i>file</i> <i>index</i> <i>file2</i> <i>index2</i> ?<i>option</i> <i>value</i>...?</dt> 
<dd>Copies the icon at <i>index</i> in <i>file</i> to <i>index2</i> in <i>file2</i>.</dd>
</dl> <dl> 
<dt><b>-fromtype</b> fileFormat</dt> 
 
<dt><b>-totype</b> fileFormat</dt> 

</dl> 
<dl> 
<dt><b>::ico::EXEtoICO</b> <i>file</i> ?dir?</dt> 
<dd>Extracts all icons from the executable <i>file</i> to ICO files placed in <i>dir</i>. ?dir? defaults to the directory <i>file</i> is located in. Icon files will be named in the form <i>file</i>-ID.ico where ID is the icon resource identifier.</dd>
</dl> <dl> 
<dt><b>-type</b> fileFormat</dt> 

</dl> 
<dl> 
<dt><b>::ico::clearCache</b> ?file?</dt> 
<dd>The <b>::ico::getIconList</b> command caches icon offsets inside EXE, DLL, ICL, and ICO files in order to speed up extraction. This command clears that cache for the specific ?file? or all files.</dd> 
<dt><b>::ico::transparentColor</b> <i>image</i> <i>color</i></dt> 
<dd>If <i>image</i> is a single word it is assumed to be the name of a Tk image. All pixels matching <i>color</i> in the <i>image</i> will be set transparent. Alternatively, <i>image</i> may be a color list in which case a modified list is returned.</dd> 
<dt><b>::ico::Show</b> <i>file</i> ?<i>option</i> <i>value</i>...?</dt> 
<dd>Application level command which displays a window showing all the icons in <i>file</i> and their name.</dd>
</dl> <dl> 
<dt><b>-type</b> fileFormat</dt> 
 
<dt><b>-parent</b> pathName</dt> 

</dl> <h2>EXAMPLE</h2> <pre>    button .explore -image [::ico::getIcon explorer.exe 0 -name explore -res 16 -bpp 8]
    set i [lsearch -inline [::ico::iconMembers tclkit.exe 0] {* 32 32 8}]
    set colorlist [::ico::getIconByName tclkit.exe [lindex $i 0] -format colors]
</pre> <h2>LIMITATIONS</h2>
<p>Icons may not be added or removed from file types other than ICO. Icons in these files may only be replaced with icons of the same dimensions and color depth.</p>
<p>Icons of 8bpp or lower must include black in the pallete, this means if your icon does not have black in it, you will need to leave a color free so that it may be included by writeIcon.</p>
<p>There is currently no way to read alpha channel information from 32bpp icons.</p>
<p>Tk images do not have an alpha channel so the only way to write a true 32bpp icon is from a color list. writing a 32bpp icon from a Tkimage is identical to writing a 24bpp icon.</p> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>ico</i> of the <i>Tklib Trackers</i> [http://core.tcl.tk/tklib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p> <h2>KEYWORDS</h2>
<p>dll, entry, exe, ico, icon</p>
