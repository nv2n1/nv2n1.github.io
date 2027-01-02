---
title: "alr-with(1)"
name: "alr-with"
section: "1"
letter: "a"
url: "/docs/linux/man/1-alr-with/"
description: "alr-with – Manage release dependencies"
---

<p>alr-with – Manage release dependencies</p> <h2>SYNOPSIS</h2>
<pre><code>alr with [options] [{ [--del] &lt;crate&gt;[versions]... | --from &lt;gpr_file&gt;... | &lt;crate&gt;[versions] --use &lt;path&gt; [--commit REF] [--branch NAME]} ] | --solve | --tree | --versions</code></pre><h2>OPTIONS</h2>
<dl> 
<dt>--del</dt> 
<dd>Remove given dependencies</dd> 
<dt>--from</dt> 
<dd>Use dependencies declared within GPR project file</dd> 
<dt>--graph</dt> 
<dd>Show ASCII graph of dependencies</dd> 
<dt>--branch=<i>NAME</i></dt> 
<dd>Branch to track in repository</dd> 
<dt>--commit=<i>REF</i></dt> 
<dd>Commit to retrieve from repository</dd> 
<dt>--use=<i>PATH|URL</i></dt> 
<dd>Add a dependency pinned to some external source</dd> 
<dt>--solve</dt> 
<dd>Show complete solution to dependencies</dd> 
<dt>--tree</dt> 
<dd>Show complete dependency tree</dd> 
<dt>--versions</dt> 
<dd>Show version status of dependencies</dd>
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
<p>Inspect and manage dependencies.</p> <h3>Inspecting dependencies</h3>
<p>Run without arguments prints current dependencies. Use <i>--solve</i> to print the solution in use for these dependencies.</p> <h3>Adding dependencies from the command line</h3>
<p>Dependencies are added by giving their name, and removed by using the <i>--del</i> flag. Dependencies cannot be simultaneously added and removed in a single invocation.</p> <h3>Adding dependencies pinned to external sources</h3>
<p>When a single crate name is accompanied by an <i>--use</i> PATH|URL argument, the crate is always fulfilled for any required version by the sources found at the given target. An optional reference can be specified with <i>--commit</i>; the pin will be frozen at the commit currently matching the reference. Alternatively, a branch to track can be specified with <i>--branch</i>. Use `alr update` to refresh the tracking pin contents.</p> <h3>Adding dependencies from a GPR file</h3>
<p>The project file given with <i>--from</i> will be scanned looking for comments that contain the sequence 'alr with'. These will be processed individually as if they had been given in the command line, starting with no dependencies. That is, only dependencies given in the GPR file will be preserved. Example of GPR file contents: with &quot;libhello&quot;; <i>--</i> alr with libhello Version selection syntax (global policy applies within the allowed version subsets):</p>
<p>crate 	Newest/oldest version <br/> crate=version	Exact version <br/> crate^version	Major-compatible version <br/> crate~version	Minor-compatible version</p>
 <h2>SEE ALSO</h2>
<p><i>alr(1)</i>, <i>alr-get(1)</i>, <i>alr-index(1)</i>, <i>alr-init(1)</i>, <i>alr-pin(1)</i>, <i>alr-search(1)</i>, <i>alr-show(1)</i>, <i>alr-update(1)</i>, <i>gprbuild(1)</i></p> <h2>AUTHOR</h2>
<p>Generated with generate-man from Alire execution</p>
