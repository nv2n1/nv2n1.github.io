---
title: "alr-index(1)"
name: "alr-index"
section: "1"
letter: "a"
url: "/docs/linux/man/1-alr-index/"
description: "alr-index – Manage indexes used by current configuration"
---

<p>alr-index – Manage indexes used by current configuration</p> <h2>SYNOPSIS</h2>
<pre><code>alr index [options] --add &lt;url&gt; --name &lt;name&gt; [--before &lt;name&gt;] | --del &lt;name&gt; | [--list] | --update-all | --check</code></pre><h2>OPTIONS</h2>
<dl> 
<dt>--add=<i>URL</i></dt> 
<dd>Add an index</dd> 
<dt>--before=<i>NAME</i></dt> 
<dd>Priority order (defaults to last)</dd> 
<dt>--check</dt> 
<dd>Check index contents for unknown configuration values</dd> 
<dt>--del=<i>NAME</i></dt> 
<dd>Remove an index</dd> 
<dt>--list</dt> 
<dd>List configured indexes (default)</dd> 
<dt>--name=<i>NAME</i></dt> 
<dd>User given name for the index</dd> 
<dt>--update-all</dt> 
<dd>Update configured indexes</dd> 
<dt>--reset-community</dt> 
<dd>Add the community index, or reset any local changes</dd>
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
<p>Add, remove, list and update indexes used by the current alr configuration.</p>
<p>Updating applies only to repository-stored indexes, in which case a pull operation will be performed on them. An index initially set up with a specific commit will not be updated.</p>
 <h2>SEE ALSO</h2>
<p><i>alr(1)</i>, <i>alr-get(1)</i>, <i>alr-init(1)</i>, <i>alr-pin(1)</i>, <i>alr-search(1)</i>, <i>alr-show(1)</i>, <i>alr-update(1)</i>, <i>alr-with(1)</i>, <i>gprbuild(1)</i></p> <h2>AUTHOR</h2>
<p>Generated with generate-man from Alire execution</p>
