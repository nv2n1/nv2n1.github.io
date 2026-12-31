---

title: "wimlib-imagex-info(1)"
name: "wimlib-imagex-info"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wimlib-imagex-info/"
description: "wiminfo – Display or change information about a WIM file or image"
---

<p>wiminfo – Display or change information about a WIM file or image</p> <h2>SYNOPSIS</h2>
<pre><code>wiminfo WIMFILE [IMAGE [NEW_NAME [NEW_DESC]]] [OPTION...]</code></pre><h2>DESCRIPTION</h2>
<p><b>wiminfo</b>, or equivalently <b>wimlib-imagex info</b>, displays information about <i>WIMFILE</i> or the specified <i>IMAGE</i> in it, and optionally changes properties of <i>IMAGE</i> such as its name and description, or changes the bootable image of the WIM.</p>
<p>If neither an image nor any flags other than <b>--check</b> are specified, then basic information about the WIM and the images contained in it is shown. If an image is specified by <i>IMAGE</i> (as a 1-based image index or an image name), then the information is restricted to that concerning the specified image.</p>
<p>Changes to the WIM are made if <i>NEW_NAME</i> and/or <b>--boot</b> and/or <b>--image-property</b> are specified. <i>NEW_NAME</i> is taken to be the new name of the image specified by <i>IMAGE</i> while <i>NEW_DESC</i> is taken to be its new description. If <i>NEW_DESC</i> is not specified, then the image's description is not changed.</p>
<p><b>wiminfo</b> does not support modifying a split WIM, although you may display information about one, including any of its parts.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--boot</b></dt> 
<dd>Mark the specified <i>IMAGE</i> as the &quot;bootable&quot; image of the WIM. The &quot;bootable&quot; image is the image which the Windows bootloader will use when loading Windows PE from the WIM.</dd> 
<dt><b>--check</b></dt> 
<dd>Verify the integrity of WIM if it contains extra integrity information. In addition, if modifying the WIM, add extra integrity information if it was not present before.</dd> 
<dt><b>--nocheck</b></dt> 
<dd>If modifying the WIM, remove its extra integrity information, if it had any.</dd> 
<dt><b>--include-integrity</b></dt> 
<dd>If modifying the WIM, add extra integrity information if it was not present before, i.e. like <b>--check</b> but don't also do the verification beforehand.</dd> 
<dt><b>--image-property</b> <i>NAME</i>=<i>VALUE</i></dt> 
<dd>Assign an arbitrary property to the specified <i>IMAGE</i> in the XML document of the WIM. <i>NAME</i> is an element path such as &quot;WINDOWS/VERSION/MAJOR&quot;, and <i>VALUE</i> is the string to place in the element, such as &quot;10&quot;. See the documentation for this option to <b>wimcapture</b>(1) for more details. This option may be specified multiple times.</dd> 
<dt><b>--header</b></dt> 
<dd>Show detailed information from the WIM header.</dd> 
<dt><b>--blobs</b></dt> 
<dd>List all the &quot;blobs&quot; (unique file data) in the WIM.</dd> 
<dt><b>--extract-xml</b>=<i>FILE</i></dt> 
<dd>Extract the WIM's raw XML document to <i>FILE</i>.</dd> 
<dt><b>--xml</b></dt> 
<dd>Extract the WIM's raw XML document to standard output.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-wimlib-imagex/">wimlib-imagex</a></b>(1) <b>wimdir</b>(1)</p>
