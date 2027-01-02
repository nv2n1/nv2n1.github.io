---
title: "bst-show(1)"
name: "bst-show"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bst-show/"
description: "bst-show – Show elements in the pipeline"
---

<p>bst-show – Show elements in the pipeline</p> <h2>SYNOPSIS</h2>
<pre><code>bst show [OPTIONS] [ELEMENTS]...</code></pre><h2>DESCRIPTION</h2>
<p>Show elements in the pipeline</p>
<p> <br/> Specifying no elements will result in showing the default targets <br/> of the project. If no default targets are configured, all project <br/> elements will be shown.</p>
<p> <br/> When this command is executed from a workspace directory, the default <br/> is to show the workspace element.</p>
<p> <br/> By default this will show all of the dependencies of the <br/> specified target element.</p>
<p> <br/> Specify ``--deps`` to control which elements to show:</p>
<p> <br/> ? <br/> none: No dependencies, just the element itself <br/> run: Runtime dependencies, including the element itself <br/> build: Build time dependencies, excluding the element itself <br/> all: All dependencies</p>
<p> <br/> **FORMAT**</p>
<p> <br/> The ``--format`` option controls what should be printed for each element, <br/> the following symbols can be used in the format string:</p>
<p> <br/> ? <br/> %{name} The element name <br/> %{description} The element description, on a single line (Since: 2.3) <br/> %{key} The abbreviated cache key (if all sources are consistent) <br/> %{full-key} The full cache key (if all sources are consistent) <br/> %{state} cached, buildable, waiting, inconsistent or junction <br/> %{config} The element configuration <br/> %{vars} Variable configuration <br/> %{env} Environment settings <br/> %{public} Public domain data <br/> %{workspaced} If the element is workspaced <br/> %{workspace-dirs} A list of workspace directories <br/> %{deps} A list of all dependencies <br/> %{build-deps} A list of build dependencies <br/> %{runtime-deps} A list of runtime dependencies <br/> %{source-info} Source provenance information <br/> %{artifact-cas-digest} The CAS digest of the built artifact</p>
<p> <br/> The value of the %{symbol} without the leading '%' character is understood <br/> as a pythonic formatting string, so python formatting features apply, <br/> example:</p>
<p> <br/> ? <br/> bst show target.bst --format 'Name: %{name: ^20} Key: %{key: ^8} State: %{state}'</p>
<p> <br/> If you want to use a newline in a format string in bash, use the '$' modifier:</p>
<p> <br/> ? <br/> bst show target.bst --format $'---------- %{name} ----------0{vars}'</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>--except</b> PATH</dt> 
<dd>Except certain dependencies</dd> 
<dt><b>-d,</b> --deps [none|run|build|all]</dt> 
<dd>The dependencies to show [default: all]</dd> 
<dt><b>--order</b> [stage|alpha]</dt> 
<dd>Staging or alphabetic ordering of dependencies [default: stage]</dd> 
<dt><b>-f,</b> --format FORMAT</dt> 
<dd>Format string for each element</dd>
</dl>
