---
title: "kw-maintainers(1)"
name: "kw-maintainers"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kw-maintainers/"
description: "kw-maintainers – Display module maintainers -"
---

<p>kw-maintainers - Display module maintainers -</p> <h2>SYNOPSIS</h2>
<dl> 
<dt><b><i>kw</i> (<i>m</i> | <i>maintainers</i>) [-a | --authors] [-u | --update-patch] [--verbose]</b></dt> 
<dd>[&lt;dir&gt; | &lt;file&gt;]</dd>
</dl><h2>DESCRIPTION</h2>
<p>Based on the Linux Kernel get_maintainers script, this command shows the maintainers of a given Kernel module (a given file or directory). The <b>--authors</b> option will also print the authors of the top-level target files (non-recursively). Files with more than one author will have their names separated by &quot;,&quot;. This output should not be used by scripts because some authors include &quot;,&quot; in their names (e.g. &quot;Company X, Inc.&quot;). The <b>--update-patch</b> will update the patch <i>&lt;file&gt;</i>'s header with a <b>To:</b> field with the maintainers (excluding the authors) associated with that patch.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-a, --authors:</b></dt> 
<dd>Prints the authors of the top-level target files (non-recursively). Files with more than one author will have their names separated by &quot;,&quot;.</dd> 
<dt><b>-u, --update-patch:</b></dt> 
<dd>It will include a <b>To:</b> field in the header of the patch file with the contact of the maintainers (excluding the authors) associated with that patch.</dd> 
<dt><b>--verbose:</b></dt> 
<dd>Display commands executed under the hood.</dd>
</dl><h2>EXAMPLES</h2>
<p>For these examples, we assume that the relevant fields in your configuration files (located by default in <b>.kw/</b>) have already been setup. We recommend the use of <b>kw config</b> for managing your local and global configurations.</p>
<p>If you want to check the maintainers:</p> 
<pre>cd &lt;kernel-path&gt;
kw m drivers/iio/dummy/iio_simple_dummy.c
</pre>
