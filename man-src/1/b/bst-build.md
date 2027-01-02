---
title: "bst-build(1)"
name: "bst-build"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bst-build/"
description: "bst-build – Build elements in a pipeline"
---

<p>bst-build – Build elements in a pipeline</p> <h2>SYNOPSIS</h2>
<pre><code>bst build [OPTIONS] [ELEMENTS]...</code></pre><h2>DESCRIPTION</h2>
<p>Build elements in a pipeline</p>
<p> <br/> Specifying no elements will result in building the default targets <br/> of the project. If no default targets are configured, all project <br/> elements will be built.</p>
<p> <br/> When this command is executed from a workspace directory, the default <br/> is to build the workspace element.</p>
<p> <br/> Specify `--deps` to control which dependencies must be built:</p>
<p> <br/> ? <br/> none: No dependencies, just the element itself <br/> build: Build time dependencies, excluding the element itself <br/> all: All dependencies</p>
<p> <br/> Dependencies that are consequently required to build the requested <br/> elements will be built on demand.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-d,</b> --deps [none|build|all]</dt> 
<dd>The dependencies to build</dd> 
<dt><b>--artifact-remote</b> REMOTE</dt> 
<dd>A remote for uploading and downloading artifacts</dd> 
<dt><b>--source-remote</b> REMOTE</dt> 
<dd>A remote for uploading and downloading cached sources</dd> 
<dt><b>--ignore-project-artifact-remotes</b></dt> 
<dd>Ignore remote artifact cache servers recommended by projects</dd> 
<dt><b>--ignore-project-source-remotes</b></dt> 
<dd>Ignore remote source cache servers recommended by projects</dd> 
<dt><b>-r,</b> --retry-failed</dt> 
<dd>Try to build elements for which a failed build artifact is found</dd>
</dl>
