---
title: "alr-run(1)"
name: "alr-run"
section: "1"
letter: "a"
url: "/docs/linux/man/1-alr-run/"
description: "alr-run – Launch an executable built by the release"
---

<p>alr-run – Launch an executable built by the release</p> <h2>SYNOPSIS</h2>
<pre><code>alr run [options] [executable] [--args=ARGS] [--skip-build] | [--list]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt>-a, --args=<i>ARGS</i></dt> 
<dd>Arguments to pass through (quote them if more than one)</dd> 
<dt>--list</dt> 
<dd>List executables produced by current release</dd> 
<dt>-s, --skip-build</dt> 
<dd>Skip building step</dd>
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
<p>Compiles the crate (unless <i>--skip</i>-build is specified) and then executes the default or given resulting executable.</p>
<p>With <i>--list</i>, a list of declared executables is produced instead of invoking the compiler, and its location (if already built) is given.</p>
 <h2>SEE ALSO</h2>
<p><i>alr(1)</i>, <i>alr-action(1)</i>, <i>alr-build(1)</i>, <i>alr-clean(1)</i>, <i>alr-dev(1)</i>, <i>alr-edit(1)</i>, <i>alr-test(1)</i>, <i>alr-exec(1)</i>, <i>gprbuild(1)</i></p> <h2>AUTHOR</h2>
<p>Generated with generate-man from Alire execution</p>
