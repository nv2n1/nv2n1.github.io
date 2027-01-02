---
title: "nala-show(8)"
name: "nala-show"
section: "8"
letter: "n"
url: "/docs/linux/man/8-nala-show/"
description: "nala-show – Show information about a package"
---

<p>nala-show – Show information about a package</p> <h2>SYNOPSIS</h2>
<pre><code>nala show [--options] PKGS ...</code></pre><h2>DESCRIPTION</h2>
<p>Show information about a package such as the name, version, dependencies etc.</p>
<p>This command is very similar to <b>apt show</b> except information is highlighted for readability.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b>, <b>--all-versions</b></dt> 
<dd>Show all versions of a package.</dd> 
<dt><b>--debug</b></dt> 
<dd>Print helpful information for solving issues. If you're submitting a bug report try running the command again with <i>--debug</i> and providing the output to the devs, it may be helpful.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Disable scrolling text and print extra information</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Shows this man page.</dd>
</dl> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2021, 2022 Blake Lee</p>
