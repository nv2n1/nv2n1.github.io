---
title: "bst-source-push(1)"
name: "bst-source-push"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bst-source-push/"
description: "bst-source-push – Push sources in a pipeline"
---

<p>bst-source-push – Push sources in a pipeline</p> <h2>SYNOPSIS</h2>
<pre><code>bst source push [OPTIONS] [ELEMENTS]...</code></pre><h2>DESCRIPTION</h2>
<p>Push sources required to build the pipeline</p>
<p> <br/> Specifying no elements will result in pushing the sources of the default <br/> targets of the project. If no default targets are configured, sources of <br/> all project elements will be pushed.</p>
<p> <br/> When this command is executed from a workspace directory, the default <br/> is to push the sources of the workspace element.</p>
<p> <br/> By default this will only try to push sources for the specified <br/> elements.</p>
<p> <br/> Specify `--deps` to control which sources to fetch:</p>
<p> <br/> ? <br/> none: No dependencies, just the element itself <br/> run: Runtime dependencies, including the element itself <br/> build: Build time dependencies, excluding the element itself <br/> all: All dependencies</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>--except</b> PATH</dt> 
<dd>Except certain dependencies from pushing</dd> 
<dt><b>-d,</b> --deps [none|build|run|all]</dt> 
<dd>The dependencies to push [default: none]</dd> 
<dt><b>--source-remote</b> REMOTE</dt> 
<dd>A remote for uploading sources</dd> 
<dt><b>--ignore-project-source-remotes</b></dt> 
<dd>Ignore remote source cache servers recommended by projects</dd>
</dl>
