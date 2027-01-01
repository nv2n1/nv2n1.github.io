---
title: "git-annex-view(1)"
name: "git-annex-view"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-annex-view/"
description: "git-annex-view – enter a view branch"
---

<p>git-annex-view – enter a view branch</p> <h2>SYNOPSIS</h2>
<pre><code>git annex view [tag ...] [field=value ...] [field=glob ...] [?tag ...] [field?=glob] [!tag ...] [field!=value ...]</code></pre><h2>DESCRIPTION</h2>
<p>Uses metadata to build a view branch of the files in the current branch, and checks out the view branch. Only files in the current branch whose metadata matches all the specified field values and tags will be shown in the view.</p>
<p>Multiple values for a metadata field can be specified, either by using a glob (<b>field=&quot;*&quot;</b>) or by listing each wanted value. The resulting view will put files in subdirectories according to the value of their fields.</p>
<p>Once within such a view, you can make additional directories, and copy or move files into them. When you commit, the metadata will be updated to correspond to your changes. Deleting files and committing also updates the metadata.</p>
<p>As well as the usual metadata, there are fields available corresponding to the path to the file. So a file &quot;foo/bar/baz/file&quot; has fields &quot;/=foo&quot;, &quot;foo/=bar&quot;, and &quot;foo/bar/=baz&quot;. These location fields can be used the same as other metadata to construct the view.</p>
<p>For example, <b>/=foo</b> will only include files from the foo directory in the view, while <b>foo/=*</b> will preserve the subdirectories of the foo directory in the view.</p>
<p>To enter a view containing only files that lack a given metadata value or tag, specify field!=value or !tag. (Globs cannot be used here.)</p>
<p><b>field?=*</b> is like <b>field=*</b> but adds an additional directory named <b>_</b> (by default) that contains files that do not have the field set to any value. Similarly, <b>?tag</b> adds an additional directory named <b>_</b> that contains files that do not have any tags set. Moving files from the <b>_</b> directory to another directory and committing will set the metadata. And moving files into the <b>_</b> directory and committing will unset the metadata.</p>
<p>The name of the <b>_</b> directory can be changed using the annex.viewunsetdirectory git config.</p>
<p>Filenames in the view branch include their path within the original branch, to ensure that they are unique. The path comes after the main filename, and before any extensions. For example, &quot;foo/bar.baz&quot; will have a name like &quot;bar_%foo%.baz&quot;. annex.maxextensionlength can be used to configure what is treated as an extension.</p> <h2>OPTIONS</h2>
<dl> 
<dt>The git-annex-common-options(1) can be used.</dt> 

</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-git-annex/">git-annex</a>(1)</p>
<p>git-annex-metadata(1)</p>
<p>git-annex-vpop(1)</p>
<p>git-annex-vfilter(1)</p>
<p>git-annex-vadd(1)</p>
<p>git-annex-vcycle(1)</p>
<p>git-annex-adjust(1)</p> <h2>AUTHOR</h2>
<p>Joey Hess &lt;id@joeyh.name&gt;</p>
