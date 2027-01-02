---
title: "bst-artifact-pull(1)"
name: "bst-artifact-pull"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bst-artifact-pull/"
description: "bst-artifact-pull – Pull a built artifact"
---

<p>bst-artifact-pull – Pull a built artifact</p> <h2>SYNOPSIS</h2>
<pre><code>bst artifact pull [OPTIONS] [ARTIFACTS]...</code></pre><h2>DESCRIPTION</h2>
<p>Pull a built artifact from the configured remote artifact cache.</p>
<p> <br/> Specifying no elements will result in pulling the default targets <br/> of the project. If no default targets are configured, all project <br/> elements will be pulled.</p>
<p> <br/> When this command is executed from a workspace directory, the default <br/> is to pull the workspace element.</p>
<p> <br/> By default the artifact will be pulled one of the configured caches <br/> if possible, following the usual priority order. If the `--artifact-remote` <br/> flag is given, only the specified cache will be queried.</p>
<p> <br/> Specify `--deps` to control which artifacts to pull:</p>
<p> <br/> ? <br/> none: No dependencies, just the element itself <br/> run: Runtime dependencies, including the element itself <br/> build: Build time dependencies, excluding the element itself <br/> all: All dependencies</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-d,</b> --deps [build|none|run|all]</dt> 
<dd>The dependency artifacts to pull [default: none]</dd> 
<dt><b>--artifact-remote</b> REMOTE</dt> 
<dd>A remote for downloading artifacts</dd> 
<dt><b>--ignore-project-artifact-remotes</b></dt> 
<dd>Ignore remote artifact cache servers recommended by projects</dd>
</dl>
