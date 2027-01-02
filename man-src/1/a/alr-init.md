---
title: "alr-init(1)"
name: "alr-init"
section: "1"
letter: "a"
url: "/docs/linux/man/1-alr-init/"
description: "alr-init – Creates a new working release with alire metadata, or generate metadata"
---

<p>alr-init – Creates a new working release with alire metadata, or generate metadata</p> <h2>SYNOPSIS</h2>
<pre><code>alr init [options] {--bin|--lib} &lt;crate name&gt;</code></pre><h2>OPTIONS</h2>
<dl> 
<dt>--bin</dt> 
<dd>New project is an executable</dd> 
<dt>--lib</dt> 
<dd>New project is a library</dd> 
<dt>--in-place</dt> 
<dd>Create alr files in current folder</dd> 
<dt>--no-skel</dt> 
<dd>Do not generate non-alire skeleton files</dd>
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
<p>Initializes a new crate containing a ready-to-build GNAT project. The crate is created as a child of the current directory, containing minimal sources for an executable or library, as specified.</p>
<p><i>--in</i>-place is intended to be used inside the crate directory.</p>
 <h2>SEE ALSO</h2>
<p><i>alr(1)</i>, <i>alr-get(1)</i>, <i>alr-index(1)</i>, <i>alr-pin(1)</i>, <i>alr-search(1)</i>, <i>alr-show(1)</i>, <i>alr-update(1)</i>, <i>alr-with(1)</i>, <i>gprbuild(1)</i></p> <h2>AUTHOR</h2>
<p>Generated with generate-man from Alire execution</p>
