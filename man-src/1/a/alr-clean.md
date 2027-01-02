---
title: "alr-clean(1)"
name: "alr-clean"
section: "1"
letter: "a"
url: "/docs/linux/man/1-alr-clean/"
description: "alr-clean – GPRclean working release and manage cached releases"
---

<p>alr-clean – GPRclean working release and manage cached releases</p> <h2>SYNOPSIS</h2>
<pre><code>alr clean [options] [--cache] [--temp] [--] [gprclean switches and arguments]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt>--cache</dt> 
<dd>Delete cache of releases</dd> 
<dt>--temp</dt> 
<dd>Delete dangling temporary files</dd>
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
<p>no options: gprclean -r will be called to clean up the build environment.</p>
<p><i>--cache</i>: All downloaded dependencies will be deleted. <i>--temp</i>: All alr-???.tmp files in the subtree will be deleted. These files may remain when alr is interrupted via Ctrl-C or other forceful means.</p>
 <h2>SEE ALSO</h2>
<p><i>alr(1)</i>, <i>alr-action(1)</i>, <i>alr-build(1)</i>, <i>alr-dev(1)</i>, <i>alr-edit(1)</i>, <i>alr-run(1)</i>, <i>alr-test(1)</i>, <i>alr-exec(1)</i>, <i>gprbuild(1)</i></p> <h2>AUTHOR</h2>
<p>Generated with generate-man from Alire execution</p>
