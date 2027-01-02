---
title: "precious-lint(1)"
name: "precious-lint"
section: "1"
letter: "p"
url: "/docs/linux/man/1-precious-lint/"
description: "precious lint – Validate path(s) against lint-checkers"
---

<p>precious lint – Validate path(s) against lint-checkers</p> <h2>SYNOPSIS</h2>
<pre><code>precious lint [OPTIONS] &lt;--all|--git|--staged|--git-diff-from &lt;REF&gt;|--staged-with-stash|PATHS&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Validate path(s) against lint-checkers</p> <h3>Arguments:</h3>
<dl> 
<dt>[PATHS]...</dt> 
<dd>A list of paths on which to operate</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>--command</b> &lt;COMMAND&gt;</dt> 
<dd>The command to run. If specified, only this command will be run. This should match the command name in your config file</dd> 
<dt><b>-a</b>, <b>--all</b></dt> 
<dd>Run against all files in the current directory and below</dd> 
<dt><b>-g</b>, <b>--git</b></dt> 
<dd>Run against files that have been modified according to git</dd> 
<dt><b>-s</b>, <b>--staged</b></dt> 
<dd>Run against files that are staged for a git commit</dd> 
<dt><b>-d</b>, <b>--git-diff-from</b> &lt;REF&gt;</dt> 
<dd>Run against files that are different as compared with the given `&lt;REF&gt;`. This can be a branch name, like `master`, or an ref name like `HEAD~6` or `master@{2.days.ago}`. See `git help rev-parse` for more options. Note that this will _not_ see files with uncommitted changes in the local working directory</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Enable verbose output</dd> 
<dt><b>--debug</b></dt> 
<dd>Enable debugging output</dd> 
<dt><b>--staged-with-stash</b></dt> 
<dd>Run against file content that is staged for a git commit, stashing all unstaged content first. The stash push/pop tends to do weird things to the working directory, and is not recommended for scripting</dd> 
<dt><b>--label</b> &lt;LABEL&gt;</dt> 
<dd>If this is set, then only commands matching this label will be run. If this isn't set then commands without a label or with the label &quot;default&quot; will be run</dd> 
<dt><b>--trace</b></dt> 
<dd>Enable tracing output (maximum logging)</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print help</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print version</dd>
</dl>
