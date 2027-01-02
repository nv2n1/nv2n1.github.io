---
title: "alr-version(1)"
name: "alr-version"
section: "1"
letter: "a"
url: "/docs/linux/man/1-alr-version/"
description: "alr-version – Shows detailed version, configuration, and environment information"
---

<p>alr-version – Shows detailed version, configuration, and environment information</p> <h2>SYNOPSIS</h2>
<pre><code>alr version [options]</code></pre><h2>GLOBAL OPTIONS</h2>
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
<p>Shows assorted metadata about the alr executable, and about the crate or sandbox found in the current directory, if any.</p>
 <h2>SEE ALSO</h2>
<p><i>alr(1)</i>, <i>alr-config(1)</i>, <i>alr-printenv(1)</i>, <i>alr-toolchain(1)</i>, <i>gprbuild(1)</i></p> <h2>AUTHOR</h2>
<p>Generated with generate-man from Alire execution</p>
