---

title: "wimlib-imagex-delete(1)"
name: "wimlib-imagex-delete"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wimlib-imagex-delete/"
description: "wimdelete – Delete an image from a WIM archive"
---

<p>wimdelete – Delete an image from a WIM archive</p> <h2>SYNOPSIS</h2>
<pre><code>wimdelete WIMFILE IMAGE [OPTION...]</code></pre><h2>DESCRIPTION</h2>
<p><b>wimdelete</b>, or equivalently <b>wimlib-imagex delete</b>, deletes the specified image from the Windows Imaging (WIM) archive <i>WIMFILE</i>.</p>
<p><i>IMAGE</i> specifies the WIM image in <i>WIMFILE</i> to delete. It may be the 1-based index of an image, the name of an image, or the keyword &quot;all&quot; to specify all images. You can use <b>wiminfo</b>(1) to list the images contained in <i>WIMFILE</i>.</p> <h2>NOTES</h2>
<p>By default, <b>wimdelete</b> rebuilds the WIM with all unnecessary file data removed. This is different from Microsoft's ImageX and DISM, which only will delete the directory tree metadata and XML data for this operation. Use <b>--soft</b> if you want the other kind of delete.</p>
<p>wimlib allows you to delete all the images from a WIM and have a WIM with 0 images, although such a file may not be very useful.</p>
<p><b>wimdelete</b> does not support split WIMs.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--check</b></dt> 
<dd>Before deleting the image, verify the WIM's integrity if extra integrity information is present. In addition, include extra integrity information in the modified WIM, even if it was not present before.</dd> 
<dt><b>--include-integrity</b></dt> 
<dd>Include extra integrity information in the modified WIM, i.e. like <b>--check</b> but don't do any verification beforehand.</dd> 
<dt><b>--soft</b></dt> 
<dd>Perform a &quot;soft delete&quot;. Specifying this flag overrides the default behavior of rebuilding the entire WIM after deleting an image. Instead, only minimal changes to correctly remove the image from the WIM will be taken. In particular, all file resources will be left alone, even if they are no longer referenced. This may not be what you want, because no space will be saved by deleting an image in this way. However, <b>wimoptimize</b> can later be used to rebuild a WIM file that has had images soft-deleted from it.</dd> 
<dt><b>--unsafe-compact</b></dt> 
<dd>Compact the WIM archive in-place, eliminating &quot;holes&quot;. This is efficient, but in general this option should <i>not</i> be used because a failed or interrupted compaction will corrupt the WIM archive. For more information, see the documentation for this option to <b>wimoptimize</b>(1).</dd>
</dl> <h2>EXAMPLES</h2>
<p>Delete the first image from 'boot.wim':</p> <p>wimdelete boot.wim 1</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-wimlib-imagex/">wimlib-imagex</a></b>(1) <b>wiminfo</b>(1) <b>wimoptimize</b>(1)</p>
