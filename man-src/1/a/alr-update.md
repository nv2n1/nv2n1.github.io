---
title: "alr-update(1)"
name: "alr-update"
section: "1"
letter: "a"
url: "/docs/linux/man/1-alr-update/"
description: "alr-update – Updates alire catalog and working release dependencies"
---

<p>alr-update – Updates alire catalog and working release dependencies</p> <h2>SYNOPSIS</h2>
<pre><code>alr update [options] [crate]...</code></pre><h2>OPTIONS</h2>
<dl> 
<dt>--online</dt> 
<dd>Fetch index updates before attempting crate updates</dd>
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
<p>Resolves unpinned dependencies using available indexes.</p>
<p>Invoked without arguments will consider all unpinned crates for updating. One or more crates can be given as argument, in which case only these crates will be candidates for updating. Requesting the update of a pinned crate is not allowed.</p>
 <h2>SEE ALSO</h2>
<p><i>alr(1)</i>, <i>alr-get(1)</i>, <i>alr-index(1)</i>, <i>alr-init(1)</i>, <i>alr-pin(1)</i>, <i>alr-search(1)</i>, <i>alr-show(1)</i>, <i>alr-with(1)</i>, <i>gprbuild(1)</i></p> <h2>AUTHOR</h2>
<p>Generated with generate-man from Alire execution</p>
