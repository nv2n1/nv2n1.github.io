---
title: "alr-test(1)"
name: "alr-test"
section: "1"
letter: "a"
url: "/docs/linux/man/1-alr-test/"
description: "alr-test – Tests the compilation of all or some releases"
---

<p>alr-test – Tests the compilation of all or some releases</p> <h2>SYNOPSIS</h2>
<pre><code>alr test [options] [crate[versions]]...</code></pre><h2>OPTIONS</h2>
<dl> 
<dt>--continue</dt> 
<dd>Skip testing of releases already in folder</dd> 
<dt>--docker<i>[=</i><i>IMAGE]</i><i></i><i></i></dt> 
<dd>Test releases within docker IMAGE (or alire/gnat:debian-stable)</dd> 
<dt>--full</dt> 
<dd>Test all indexed crates</dd> 
<dt>--newest</dt> 
<dd>Test only the newest release in crates</dd> 
<dt>--redo</dt> 
<dd>Retest releases already in folder (implies --continue)</dd> 
<dt>--search</dt> 
<dd>Interpret arguments as substrings instead of exact crate names</dd>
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
<p>Tests the retrievability and buildability of all or specific releases. Unless <i>--continue</i> or <i>--redo</i> is given, the command expects to be run in an empty folder.</p>
<p>After completion, a report in text, markup and junit format will be available in the current directory. A complete log of each release building process will be available in respective &lt;release&gt;/alire/alr_test.log files. Version selection syntax (global policy applies within the allowed version subsets):</p>
<p>crate 	Newest/oldest version <br/> crate=version	Exact version <br/> crate^version	Major-compatible version <br/> crate~version	Minor-compatible version</p>
 <h2>SEE ALSO</h2>
<p><i>alr(1)</i>, <i>alr-action(1)</i>, <i>alr-build(1)</i>, <i>alr-clean(1)</i>, <i>alr-dev(1)</i>, <i>alr-edit(1)</i>, <i>alr-run(1)</i>, <i>alr-exec(1)</i>, <i>gprbuild(1)</i></p> <h2>AUTHOR</h2>
<p>Generated with generate-man from Alire execution</p>
