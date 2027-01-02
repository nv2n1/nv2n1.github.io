---
title: "bst-artifact-push(1)"
name: "bst-artifact-push"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bst-artifact-push/"
description: "bst-artifact-push – Push a built artifact"
---

<p>bst-artifact-push – Push a built artifact</p> <h2>SYNOPSIS</h2>
<pre><code>bst artifact push [OPTIONS] [ARTIFACTS]...</code></pre><h2>DESCRIPTION</h2>
<p>Push built artifacts to a remote artifact cache, possibly pulling them first.</p>
<p> <br/> Specifying no elements will result in pushing the default targets <br/> of the project. If no default targets are configured, all project <br/> elements will be pushed.</p>
<p> <br/> When this command is executed from a workspace directory, the default <br/> is to push the workspace element.</p>
<p> <br/> If bst has been configured to include build trees on artifact pulls, <br/> an attempt will be made to pull any required build trees to avoid the <br/> skipping of partial artifacts being pushed.</p>
<p> <br/> Specify `--deps` to control which artifacts to push:</p>
<p> <br/> ? <br/> none: No dependencies, just the element itself <br/> run: Runtime dependencies, including the element itself <br/> build: Build time dependencies, excluding the element itself <br/> all: All dependencies</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-d,</b> --deps [build|none|run|all]</dt> 
<dd>The dependencies to push [default: none]</dd> 
<dt><b>--artifact-remote</b> REMOTE</dt> 
<dd>A remote for uploading artifacts</dd> 
<dt><b>--ignore-project-artifact-remotes</b></dt> 
<dd>Ignore remote artifact cache servers recommended by projects</dd>
</dl>
