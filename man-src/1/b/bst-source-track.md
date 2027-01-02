---
title: "bst-source-track(1)"
name: "bst-source-track"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bst-source-track/"
description: "bst-source-track – Track new source references"
---

<p>bst-source-track – Track new source references</p> <h2>SYNOPSIS</h2>
<pre><code>bst source track [OPTIONS] [ELEMENTS]...</code></pre><h2>DESCRIPTION</h2>
<p>Consults the specified tracking branches for new versions available <br/> to build and updates the project with any newly available references.</p>
<p> <br/> Specifying no elements will result in tracking the default targets <br/> of the project. If no default targets are configured, all project <br/> elements will be tracked.</p>
<p> <br/> When this command is executed from a workspace directory, the default <br/> is to track the workspace element.</p>
<p> <br/> If no default is declared, all elements in the project will be tracked</p>
<p> <br/> By default this will track just the specified element, but you can also <br/> update a whole tree of dependencies in one go.</p>
<p> <br/> Specify `--deps` to control which sources to track:</p>
<p> <br/> ? <br/> none: No dependencies, just the specified elements <br/> all: All dependencies of all specified elements</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>--except</b> PATH</dt> 
<dd>Except certain dependencies from tracking</dd> 
<dt><b>-d,</b> --deps [build|run|all|none]</dt> 
<dd>The dependencies to track [default: none]</dd> 
<dt><b>-J,</b> --cross-junctions</dt> 
<dd>Allow crossing junction boundaries</dd>
</dl>
