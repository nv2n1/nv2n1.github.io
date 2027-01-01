---
title: "vdiff(1)"
name: "vdiff"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vdiff/"
description: "vdiff – display line-by-line differences between versions of files"
---

<p>vdiff – display line-by-line differences between versions of files</p> <h2>SYNOPSIS</h2>
<pre><code>vdiff [ diff-options ] [ -base path ] [ -P ] files ..</code></pre><h2>DESCRIPTION</h2>
<p><b>vdiff</b> is a differential comparator for file versions that are stored in <i>shapeTools'</i> object base, <i>AtFS</i>. The functionality of <b>vdiff</b> is very similar to the <b>diff</b> command on your host. All options and switches that are recognized by <b>diff</b> can also be specified for <b>vdiff</b>.</p>
<p>The arguments to <b>vdiff</b> can either be a single filename, or a pair of <i>version identifiers</i>. If only a filename is specified, <b>vdiff</b> prints the differences between the specified file and the most recent version of this file that is stored in the AtFS object base. A file can be compared to any stored version by specifying the version as first, and the filename as second argument. If both arguments are version identifiers, the difference between these two versions is printed.</p>
<p>Differences between files and versions can be printed in any style that is supported by the local <b>diff</b> program.</p>
<p>Version identifiers consist of the filename, and a version number or alias name for a version, enclosed in brackets. Example: <br/> retrieve.c[4.22]<b> or retrieve.c[Rel-4.1]</b> <br/>
</p>
<p><b>vdiff</b> creates temporary copies of the versions that shall be compared, invokes the <b>diff</b> command, and finally removes the temporary copies.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-base</b> <i>path</i></dt> 
<dd>If <b>vdiff</b> is told to produce a <i>context diff</i>, the filenames of the compared objects are mangeled so that the specified <i>path</i> replaces the path of the current directory in the full pathnames appearing in the diff-header. This is useful to replace an absolute pathname by a relative pathname and makes the produced context-diff easier to digest for the <b>patch</b> program.</dd> 
<dt><b>-P</b></dt> 
<dd>With the <b>-P</b> switch turned on, <b>vdiff</b> won't give up if one of the two objects that shall be compared does not exist. In this case an empty object is substituted for the missing one, causing the diff to be the complete contents of the existing object. This is useful in situations when complex patches are produced that upgrade one release of a software system to a new release, and the system has structurally changed (i.e. new files have been added to the system).</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-diff/">diff</a>(1), vcat(1)</p> <h2>AUTHOR</h2>
<p>Axel.Mahler@cs.tu-berlin.de</p>
