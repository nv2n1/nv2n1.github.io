---

title: "wimlib-imagex-dir(1)"
name: "wimlib-imagex-dir"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wimlib-imagex-dir/"
description: "wimdir – List the files contained in a WIM image"
---

<p>wimdir – List the files contained in a WIM image</p> <h2>SYNOPSIS</h2>
<pre><code>wimdir WIMFILE [IMAGE] [OPTION...]</code></pre><h2>DESCRIPTION</h2>
<p><b>wimdir</b>, or equivalently <b>wimlib-imagex dir</b>, lists the files and directories contained in the specified image of the Windows Imaging (WIM) archive <i>WIMFILE</i>.</p>
<p><i>IMAGE</i> specifies the image in <i>WIMFILE</i> to list. It may be the 1-based index of an image, the name of an image, or the keyword &quot;all&quot; to specify all images. It may be omitted if <b>WIMFILE</b> contains only one image. You can use <b>wiminfo</b>(1) to list the images contained in <i>WIMFILE</i>.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--path</b>=<i>PATH</i></dt> 
<dd>List the files under <i>PATH</i> instead of under the root directory.</dd> 
<dt><b>--detailed</b></dt> 
<dd>List detailed information about each file.</dd> 
<dt><b>--one-file-only</b></dt> 
<dd>List information about the specified file only. Intended for use with both <b>--path</b> and <b>--detailed</b>.</dd> 
<dt><b>--ref</b>=&quot;<i>GLOB</i>&quot;</dt> 
<dd>File glob of additional WIMs or split WIM parts to reference resources from. This option can be specified multiple times. This option is only useful when <b>--detailed</b> is also specified.</dd>
</dl> <h2>NOTES</h2>
<p><b>wimdir</b> supports split WIMs, but it only works on the first part of the split WIM.</p>
<p>Detailed metadata such as timestamps and data streams is not shown unless the <b>--detailed</b> option is used.</p> <h2>EXAMPLES</h2>
<p>List all files and directories in the first image of 'boot.wim':</p> <p>wimdir boot.wim 1</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-wimlib-imagex/">wimlib-imagex</a></b>(1) <b>wiminfo</b>(1)</p>
