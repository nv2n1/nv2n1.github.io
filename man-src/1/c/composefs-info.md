---
title: "composefs-info(1)"
name: "composefs-info"
section: "1"
letter: "c"
url: "/docs/linux/man/1-composefs-info/"
description: "composefs-info – print information about a composefs image"
---

<p>composefs-info – print information about a composefs image</p>

 <h2>SYNOPSIS</h2>
<pre><code>composefs-info [ls|objects|missing-objects|dump] IMAGE [IMAGE2 IMAGE3 ...]</code></pre><h2>DESCRIPTION</h2>
<p>The composefs-info command lets you inspect a composefs image. It has several sub-commands:</p>
<dl> 
<dt><b>ls</b></dt> 
<dd>Prints a simple list of the files and directorie in the images as well as their backing file or symlink target.  </dd> 
<dt><b>objects</b></dt> 
<dd>Prints a list of all the backing files referenced by the images, in sorted order.  </dd> 
<dt><b>missing-objects</b></dt> 
<dd>Prints a list of all the missing backing files referenced by the images, in sorted order, given a backing file store passed in using the --basedir option.  </dd> 
<dt><b>dump</b></dt> 
<dd>Prints a full dump of the images in a line based textual format. See <b>composefs-dump(5)</b> for more details. This format is also accepted as input to mkcomposefs if the --from-file option is used.  </dd> 
<dt><b>measure-file</b></dt> 
<dd>Interpret the provided paths as generic files, and print their fsverity digest.   </dd>
</dl> <h2>OPTIONS</h2>
<p>The provided <i>IMAGE</i> argument must be a composefs file. Multiple images can be specified.</p>

<p><b>compoosefs-info</b> accepts the following options:</p>
<dl> 
<dt><b>--basedir</b>=<i>PATH</i></dt> 
<dd>This should point to a directory of backing files, and will be used by the <b>missing-objects</b> command to know what files are available.  </dd> 
<dt><b>--filter</b>=<i>NAME</i></dt> 
<dd>Only print entries whose name matches one of these. Can be specified multiple times. Cannot be a full path (e.g. cannot contain <b>/</b>). This is intended to be used for tooling to efficiently lookup metadata files embedded in the image without loading and printing the entire image.   </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>composefs-info(1)</b>, <b>composefs-dump(5)</b></p>

<p>composefs upstream ⟨https://github.com/containers/composefs⟩</p>
