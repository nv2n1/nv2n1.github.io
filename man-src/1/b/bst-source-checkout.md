---
title: "bst-source-checkout(1)"
name: "bst-source-checkout"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bst-source-checkout/"
description: "bst-source-checkout – Checkout sources of an element"
---

<p>bst-source-checkout – Checkout sources of an element</p> <h2>SYNOPSIS</h2>
<pre><code>bst source checkout [OPTIONS] [ELEMENT]</code></pre><h2>DESCRIPTION</h2>
<p>Checkout sources of an element to the specified location</p>
<p> <br/> When this command is executed from a workspace directory, the default <br/> is to checkout the sources of the workspace element.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-f,</b> --force</dt> 
<dd>Allow files to be overwritten</dd> 
<dt><b>--except</b> PATH</dt> 
<dd>Except certain dependencies</dd> 
<dt><b>-d,</b> --deps [build|none|run|all]</dt> 
<dd>The dependencies whose sources to checkout [default: none]</dd> 
<dt><b>--tar</b> LOCATION</dt> 
<dd>Create a tarball containing the sources instead of a file tree.</dd> 
<dt><b>--compression</b> [gz|xz|bz2]</dt> 
<dd>The compression option of the tarball created.</dd> 
<dt><b>--include-build-scripts</b></dt> 
 
<dt><b>--directory</b> DIRECTORY</dt> 
<dd>The directory to checkout the sources to</dd> 
<dt><b>--source-remote</b> REMOTE</dt> 
<dd>A remote for downloading cached sources</dd> 
<dt><b>--ignore-project-source-remotes</b></dt> 
<dd>Ignore remote source cache servers recommended by projects</dd>
</dl>
