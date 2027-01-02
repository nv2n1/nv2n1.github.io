---
title: "alr-search(1)"
name: "alr-search"
section: "1"
letter: "a"
url: "/docs/linux/man/1-alr-search/"
description: "alr-search – Search a string in release names and properties"
---

<p>alr-search – Search a string in release names and properties</p> <h2>SYNOPSIS</h2>
<pre><code>alr search [options] &lt;search term&gt; | [--crates] [--full] --list</code></pre><h2>OPTIONS</h2>
<dl> 
<dt>--crates</dt> 
<dd>Restrict search and output to crate names and descriptions</dd> 
<dt>--external-detect</dt> 
<dd>Detect externally-provided releases (implies --external)</dd> 
<dt>--full</dt> 
<dd>Show all versions of a crate (newest only otherwise)</dd> 
<dt>--list</dt> 
<dd>List all available releases</dd> 
<dt>--external</dt> 
<dd>Include externally-provided releases in search</dd> 
<dt>--property=<i>TEXT</i></dt> 
<dd>Search TEXT in property values</dd>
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
<p>Searches the given substring in crate names (or properties with <i>--property</i>), and shows the most recent release of matching crates (unless <i>--full</i> is specified).</p>
<p>Use <i>--crates</i> to get a simple list of only crate names and descriptions. Otherwise, besides version, description and release notes, a status column with the following status flags is provided:</p>
<p>E: the release is externally provided. <br/> S: the release is available through a system package. <br/> U: the release is not available in the current platform. <br/> X: the release has dependencies that cannot be resolved.</p>
<p>The reasons for unavailability (U) can be ascertained with 'alr show &lt;crate&gt;=&lt;version&gt;'. Unresolvable releases (X) should not happen in platforms with assigned maintainers. Common reasons are missing system dependencies that have been phased out by the platform without being updated yet in the community index.</p>
 <h2>SEE ALSO</h2>
<p><i>alr(1)</i>, <i>alr-get(1)</i>, <i>alr-index(1)</i>, <i>alr-init(1)</i>, <i>alr-pin(1)</i>, <i>alr-show(1)</i>, <i>alr-update(1)</i>, <i>alr-with(1)</i>, <i>gprbuild(1)</i></p> <h2>AUTHOR</h2>
<p>Generated with generate-man from Alire execution</p>
