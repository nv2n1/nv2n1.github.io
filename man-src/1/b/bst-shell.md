---
title: "bst-shell(1)"
name: "bst-shell"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bst-shell/"
description: "bst-shell – Shell into an element's sandbox environment"
---

<p>bst-shell – Shell into an element's sandbox environment</p> <h2>SYNOPSIS</h2>
<pre><code>bst shell [OPTIONS] [TARGET] [COMMAND]...</code></pre><h2>DESCRIPTION</h2>
<p>Run a command in the target element's sandbox environment</p>
<p> <br/> When this command is executed from a workspace directory, the default <br/> is to shell into the workspace element.</p>
<p> <br/> This will stage a temporary sysroot for running the target <br/> element, assuming it has already been built and all required <br/> artifacts are in the local cache.</p>
<p> <br/> Use '--' to separate a command from the options to bst, <br/> otherwise bst may respond to them instead. e.g.</p>
<p> <br/> ? <br/> bst shell example.bst -- df -h</p>
<p> <br/> Use the --build option to create a temporary sysroot for <br/> building the element instead.</p>
<p> <br/> If no COMMAND is specified, the default is to attempt <br/> to run an interactive shell.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-b,</b> --build</dt> 
<dd>Stage dependencies and sources to build</dd> 
<dt><b>--mount</b> HOSTPATH PATH</dt> 
<dd>Mount a file or directory into the sandbox</dd> 
<dt><b>--isolate</b></dt> 
<dd>Create an isolated build sandbox</dd> 
<dt><b>-t,</b> --use-buildtree</dt> 
<dd>Stage a buildtree. Will fail if a buildtree is not available. pull-buildtrees configuration is needed if the buildtree is not available locally.</dd> 
<dt><b>--artifact-remote</b> REMOTE</dt> 
<dd>A remote for uploading and downloading artifacts</dd> 
<dt><b>--source-remote</b> REMOTE</dt> 
<dd>A remote for uploading and downloading cached sources</dd> 
<dt><b>--ignore-project-artifact-remotes</b></dt> 
<dd>Ignore remote artifact cache servers recommended by projects</dd> 
<dt><b>--ignore-project-source-remotes</b></dt> 
<dd>Ignore remote source cache servers recommended by projects</dd>
</dl>
