---
title: "alr-get(1)"
name: "alr-get"
section: "1"
letter: "a"
url: "/docs/linux/man/1-alr-get/"
description: "alr-get – Fetches a crate release"
---

<p>alr-get – Fetches a crate release</p> <h2>SYNOPSIS</h2>
<pre><code>alr get [options] &lt;crate&gt;[allowed versions]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt>-b, --build</dt> 
<dd>Build after download</dd> 
<dt>--dirname</dt> 
<dd>Display deployment folder</dd> 
<dt>-o, --only</dt> 
<dd>Retrieve requested crate only, without dependencies</dd>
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
<p>Retrieve a crate, in the case of regular ones, or install a system package provided by the platform. A regular crate is deployed under an immediate folder with naming 'name_version_hash'.</p>
<p>Version selection syntax (global policy applies within the allowed version subsets):</p>
<p>crate 	Newest/oldest version <br/> crate=version	Exact version <br/> crate^version	Major-compatible version <br/> crate~version	Minor-compatible version</p>
 <h2>SEE ALSO</h2>
<p><i>alr(1)</i>, <i>alr-index(1)</i>, <i>alr-init(1)</i>, <i>alr-pin(1)</i>, <i>alr-search(1)</i>, <i>alr-show(1)</i>, <i>alr-update(1)</i>, <i>alr-with(1)</i>, <i>gprbuild(1)</i></p> <h2>AUTHOR</h2>
<p>Generated with generate-man from Alire execution</p>
