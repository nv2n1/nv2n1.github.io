---
title: "image(3)"
name: "image"
section: "3"
letter: "i"
url: "/docs/linux/man/3-image/"
description: "image – Create and manipulate images"
---

<p>image – Create and manipulate images</p> <h2>SYNOPSIS</h2>
<p>image option ?arg arg ...?</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>The <b>image</b> command is used to create, delete, and query images. It can take several different forms, depending on the <i>option</i> argument. The legal forms are:</p>
<dl> 
<dt><b>image create </b><i>type </i>?<i>name</i>? ?<i>option value ...</i>?</dt> 
<dd>Creates a new image and a command with the same name and returns its name. <i>type</i> specifies the type of the image, which must be one of the types currently defined (e.g., <b>bitmap</b>). <i>name</i> specifies the name for the image; if it is omitted then Tk picks a name of the form <b>image</b><i>x</i>, where <i>x</i> is an integer. There may be any number of <i>option</i>-<i>value</i> pairs, which provide configuration options for the new image. The legal set of options is defined separately for each image type; see below for details on the options for built-in image types. If an image already exists by the given name then it is replaced with the new image and any instances of that image will redisplay with the new contents. It is important to note that the image command will silently overwrite any procedure that may currently be defined by the given name, so choose the name wisely. It is recommended to use a separate namespace for image names (e.g., <b>::img::logo</b>, <b>::img::large</b>).</dd> 
<dt><b>image delete </b>?<i>name name</i> ...?</dt> 
<dd>Deletes each of the named images and returns an empty string. If there are instances of the images displayed in widgets, the images will not actually be deleted until all of the instances are released. However, the association between the instances and the image manager will be dropped. Existing instances will retain their sizes but redisplay as empty areas. If a deleted image is recreated with another call to <b>image create</b>, the existing instances will use the new image.</dd> 
<dt><b>image height </b><i>name</i></dt> 
<dd>Returns a decimal string giving the height of image <i>name</i> in pixels.</dd> 
<dt><b>image inuse </b><i>name</i></dt> 
<dd>Returns a boolean value indicating whether or not the image given by <i>name</i> is in use by any widgets.</dd> 
<dt><b>image names</b></dt> 
<dd>Returns a list containing the names of all existing images.</dd> 
<dt><b>image type </b><i>name</i></dt> 
<dd>Returns the type of image <i>name</i> (the value of the <i>type</i> argument to <b>image create</b> when the image was created).</dd> 
<dt><b>image types</b></dt> 
<dd>Returns a list whose elements are all of the valid image types (i.e., all of the values that may be supplied for the <i>type</i> argument to <b>image create</b>).</dd> 
<dt><b>image width </b><i>name</i></dt> 
<dd>Returns a decimal string giving the width of image <i>name</i> in pixels.</dd>
</dl>
<p>Additional operations (e.g. writing the image to a file) may be available as subcommands of the image instance command. See the manual page for the particular image type for details.</p> <h2>BUILT-IN IMAGE TYPES</h2>
<p>The following image types are defined by Tk so they will be available in any Tk application. Individual applications or extensions may define additional types.</p>
<dl> 
<dt><b>bitmap</b></dt> 
<dd>Each pixel in the image displays a foreground color, a background color, or nothing. See the <b>bitmap</b> manual entry for more information.</dd> 
<dt><b>photo</b></dt> 
<dd>Displays a variety of full-color images, using dithering to approximate colors on displays with limited color capabilities. See the <b>photo</b> manual entry for more information.</dd>
</dl> <h2>SEE ALSO</h2>
<p>bitmap(3tk), options(3tk), photo(3tk)</p> <h2>KEYWORDS</h2>
<p>height, image, types of images, width</p>
