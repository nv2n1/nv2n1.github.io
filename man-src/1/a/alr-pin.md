---
title: "alr-pin(1)"
name: "alr-pin"
section: "1"
letter: "a"
url: "/docs/linux/man/1-alr-pin/"
description: "alr-pin – Pin dependencies to exact versions"
---

<p>alr-pin – Pin dependencies to exact versions</p> <h2>SYNOPSIS</h2>
<pre><code>alr pin [options] [[crate[=&lt;version&gt;]] | crate --use=&lt;path&gt; [--commit=REF] [--branch=NAME] | --all]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt>--all</dt> 
<dd>Pin the complete solution</dd> 
<dt>--unpin</dt> 
<dd>Unpin a release</dd> 
<dt>--branch=<i>NAME</i></dt> 
<dd>Branch to be tracked in repository</dd> 
<dt>--commit=<i>REF</i></dt> 
<dd>Reference to be retrieved from repository</dd> 
<dt>--use=<i>PATH|URL</i></dt> 
<dd>Use a directory or repository to fulfill a dependency</dd>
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
<p>Pin releases to a particular version. By default, the current solution version is used. A pinned release is not affected by automatic updates.</p>
<p>Without arguments, show existing pins. Use <i>--all</i> to pin the whole current solution. Specify a single crate to modify its pin. Use the <i>--use</i> &lt;PATH|URL&gt; switch to use the target to fulfill a dependency locally instead of looking for indexed releases. An optional reference can be specified with <i>--commit</i>; the pin will be frozen at the commit currently matching the reference. Alternatively, a branch to track can be specified with <i>--branch</i>. Use `alr update` to refresh the tracking pin contents.</p>
 <h2>SEE ALSO</h2>
<p><i>alr(1)</i>, <i>alr-get(1)</i>, <i>alr-index(1)</i>, <i>alr-init(1)</i>, <i>alr-search(1)</i>, <i>alr-show(1)</i>, <i>alr-update(1)</i>, <i>alr-with(1)</i>, <i>gprbuild(1)</i></p> <h2>AUTHOR</h2>
<p>Generated with generate-man from Alire execution</p>
