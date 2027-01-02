---
title: "bst-artifact-checkout(1)"
name: "bst-artifact-checkout"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bst-artifact-checkout/"
description: "bst-artifact-checkout – Checkout contents of an artifact"
---

<p>bst-artifact-checkout – Checkout contents of an artifact</p> <h2>SYNOPSIS</h2>
<pre><code>bst artifact checkout [OPTIONS] [TARGET]</code></pre><h2>DESCRIPTION</h2>
<p>Checkout contents of an artifact</p>
<p> <br/> When this command is executed from a workspace directory, the default <br/> is to checkout the artifact of the workspace element.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-f,</b> --force</dt> 
<dd>Allow files to be overwritten</dd> 
<dt><b>-d,</b> --deps [run|build|none|all]</dt> 
<dd>The dependencies to checkout [default: run]</dd> 
<dt><b>--integrate</b> / --no-integrate</dt> 
<dd>Whether to run integration commands</dd> 
<dt><b>--hardlinks</b></dt> 
<dd>Checkout hardlinks instead of copying if possible</dd> 
<dt><b>--tar</b> LOCATION</dt> 
<dd>Create a tarball from the artifact contents instead of a file tree. If LOCATION is '-', the tarball will be dumped to the standard output.</dd> 
<dt><b>--compression</b> [gz|xz|bz2]</dt> 
<dd>The compression option of the tarball created.</dd> 
<dt><b>--directory</b> DIRECTORY</dt> 
<dd>The directory to checkout the artifact to</dd> 
<dt><b>--artifact-remote</b> REMOTE</dt> 
<dd>A remote for downloading artifacts</dd> 
<dt><b>--ignore-project-artifact-remotes</b></dt> 
<dd>Ignore remote artifact cache servers recommended by projects</dd>
</dl>
