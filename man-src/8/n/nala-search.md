---
title: "nala-search(8)"
name: "nala-search"
section: "8"
letter: "n"
url: "/docs/linux/man/8-nala-search/"
description: "nala-search – Search package names and descriptions"
---

<p>nala-search – Search package names and descriptions</p> <h2>SYNOPSIS</h2>
<pre><code>nala search [--options] REGEX ...</code></pre><h2>DESCRIPTION</h2>
<p>Search package names and descriptions using a word, regex or glob</p>
<p>By default <b>search</b> will only use regex.</p>
<p>If you start your query with <i>g/</i>, <b>search</b> will only Glob.</p>
<p><i>Note: You may need to quote the pattern so the shell doesn't</i> <i>glob first</i></p>
<p>Examples:</p> <p>Glob that will match <b>nala</b> and anything text after it:</p> <p><b>sudo nala search</b> <i>&quot;g/nala*&quot;</i></p> <p>A question mark in a glob will match any single character:</p> <p><b>sudo nala search</b> <i>&quot;g/na?a&quot;</i></p>
<p>This would match <b>nala</b> or even <b>nada</b></p> <p>Regex works similar to globbing but is much more powerful.</p>
<p>For more information on Glob and Regex pattern matching:</p> <p><b>man</b> <i>glob.7</i></p>
<p><b>man</b> <i>regex.7</i></p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--full</b></dt> 
<dd>Print the full description of each package.</dd> 
<dt><b>-n</b>, <b>--names</b></dt> 
<dd>Search only package names.</dd>
</dl> <p>This is faster than searching names and descriptions.</p> <dl> 
<dt><b>-i</b>, <b>--installed</b></dt> 
<dd>List only packages that are installed.</dd> 
<dt><b>-N</b>, <b>--nala-installed</b></dt> 
<dd>List only packages explicitly installed with <b>nala</b>.</dd> 
<dt><b>-u</b>, <b>--upgradable</b></dt> 
<dd>List only packages that are upgradable.</dd> 
<dt><b>-a</b>, <b>--all-versions</b></dt> 
<dd>Show all versions of a package.</dd> 
<dt><b>-A</b>, <b>--all-arches</b></dt> 
<dd>Show all architectures of a package.</dd> 
<dt><b>-V</b>, <b>--virtual</b></dt> 
<dd>List only virtual packages.</dd> 
<dt><b>--debug</b></dt> 
<dd>Print helpful information for solving issues. If you're submitting a bug report try running the command again with <i>--debug</i> and providing the output to the devs, it may be helpful.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Disable scrolling text and print extra information</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Shows this man page.</dd>
</dl> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2021, 2022 Blake Lee</p>
