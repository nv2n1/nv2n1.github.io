---
title: "alr-show(1)"
name: "alr-show"
section: "1"
letter: "a"
url: "/docs/linux/man/1-alr-show/"
description: "alr-show – See information about a release"
---

<p>alr-show – See information about a release</p> <h2>SYNOPSIS</h2>
<pre><code>alr show [options] [&lt;crate&gt;[allowed versions]] [--system] [--external[-detect] | --graph | --jekyll | --solve | --tree</code></pre><h2>OPTIONS</h2>
<dl> 
<dt>--detail</dt> 
<dd>Show additional details about dependencies</dd> 
<dt>--external-detect</dt> 
<dd>Add detected externals to available releases</dd> 
<dt>--external</dt> 
<dd>Show info about external definitions for a crate</dd> 
<dt>--graph</dt> 
<dd>Print ASCII graph of dependencies</dd> 
<dt>--system</dt> 
<dd>Show info relevant to current environment</dd> 
<dt>--solve</dt> 
<dd>Solve dependencies and report</dd> 
<dt>--tree</dt> 
<dd>Show complete dependency tree</dd> 
<dt>--jekyll</dt> 
<dd>Enable Jekyll output format</dd>
</dl> <h2>GLOBAL OPTIONS</h2>
<dl> 
<dt>-c, --config=<i>ARG</i></dt> 
<dd>Override configuration folder location</dd> 
<dt>-f, --force</dt> 
<dd>Keep going after a recoverable troublesome situation</dd> 
<dt>-h, --help</dt> 
<dd>Display general or command-specific help</dd> 
<dt>-n, --non-interactive</dt> 
<dd>Assume default answers for all user prompts</dd> 
<dt>--no-color</dt> 
<dd>Disables colors in output</dd> 
<dt>--no-tty</dt> 
<dd>Disables control characters in output</dd> 
<dt>--prefer-oldest</dt> 
<dd>Prefer oldest versions instead of newest when resolving dependencies</dd> 
<dt>--version</dt> 
<dd>Displays version and exits</dd> 
<dt>-q</dt> 
<dd>Limit output to errors</dd> 
<dt>-v</dt> 
<dd>Be more verbose (use twice for extra detail)</dd> 
<dt>-d, --debug[]</dt> 
<dd>Enable debug-specific log messages</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Shows information found in the loaded indexes about a specific release (see below to narrow the searched milestones). By default, only direct dependencies are reported. With <i>--solve</i>, a full solution is resolved and reported in list and graph form.</p>
<p>With <i>--external</i>, the external definitions for a crate are shown, instead of information about a particular release Version selection syntax (global policy applies within the allowed version subsets):</p>
<p>crate 	Newest/oldest version <br/> crate=version	Exact version <br/> crate^version	Major-compatible version <br/> crate~version	Minor-compatible version</p>
 <h2>SEE ALSO</h2>
<p><i>alr(1)</i>, <i>alr-get(1)</i>, <i>alr-index(1)</i>, <i>alr-init(1)</i>, <i>alr-pin(1)</i>, <i>alr-search(1)</i>, <i>alr-update(1)</i>, <i>alr-with(1)</i>, <i>gprbuild(1)</i></p> <h2>AUTHOR</h2>
<p>Generated with generate-man from Alire execution</p>
