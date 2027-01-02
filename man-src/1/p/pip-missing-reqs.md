---
title: "pip-missing-reqs(1)"
name: "pip-missing-reqs"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pip-missing-reqs/"
description: "pip-missing-reqs – find packages that should not be in requirements"
---

<p>pip-missing-reqs – find packages that should not be in requirements</p> <h2>SYNOPSIS</h2>
<pre><code>pip-missing-reqs [options] files or directories</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>pip-missing-reqs</b> command.</p>
<p><b>pip-missing-reqs</b> is a program that looks for missing and necessary dependencies in a project's requirements.txt.</p> <h2>OPTIONS</h2>
<p>These programs follow the usual GNU command line syntax, with long options starting with two dashes (`-'). A summary of options is included below.</p>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Show summary of options.</dd> 
<dt><b>-f IGNORE_FILES, --ignore-file=IGNORE_FILES</b></dt> 
<dd>File paths globs to ignore</dd> 
<dt><b>--requirements-file=PATH</b></dt> 
<dd>Path to the requirements file (defaults to &quot;requirements.txt&quot;)</dd> 
<dt><b>-m IGNORE_MODS, --ignore-module=IGNORE_MODS</b></dt> 
<dd>Used module names (globs are ok) to ignore</dd> 
<dt><b>-d, --debug</b></dt> 
<dd>Be *really* verbose.</dd> 
<dt><b>-v, --verbose</b></dt> 
<dd>Be more verbose.</dd> 
<dt><b>--version</b></dt> 
<dd>Display version information.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>pip-extra-reqs</b>(1),</p>
