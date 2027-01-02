---
title: "bst-init(1)"
name: "bst-init"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bst-init/"
description: "bst-init – Initialize a new BuildStream project"
---

<p>bst-init – Initialize a new BuildStream project</p> <h2>SYNOPSIS</h2>
<pre><code>bst init [OPTIONS] [TARGET_DIRECTORY]</code></pre><h2>DESCRIPTION</h2>
<p>Initialize a new BuildStream project</p>
<p> <br/> Creates a new BuildStream project.conf in the project <br/> directory.</p>
<p> <br/> Unless `--project-name` is specified, this will be an <br/> interactive session.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>--project-name</b> TEXT</dt> 
<dd>The project name to use</dd> 
<dt><b>--min-version</b> TEXT</dt> 
<dd>The required format version [default: 2.4]</dd> 
<dt><b>--element-path</b> PATH</dt> 
<dd>The subdirectory to store elements in [default: elements]</dd> 
<dt><b>-f,</b> --force</dt> 
<dd>Allow overwriting an existing project.conf</dd>
</dl>
