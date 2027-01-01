---
title: "g.dirseps(1)"
name: "g-dirseps"
section: "1"
letter: "g"
url: "/docs/linux/man/1-g-dirseps/"
description: "g.dirseps – Internal GRASS utility for converting directory separator characters. Converts any directory separator characters in the input string to or from native host format, and writes the changed path to standard..."
---

<p><i></i><b>g.dirseps</b> - Internal GRASS utility for converting directory separator characters. <br/> Converts any directory separator characters in the input string to or from native host format, and writes the changed path to standard output. Useful in scripts for Windows compatibility.</p> <h2>KEYWORDS</h2>
<p>general, map management, scripts</p> <h2>SYNOPSIS</h2>
<p>g.dirseps g.dirseps --help g.dirseps [-hg] [path=string] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-h</b></dt> 
<dd>Convert directory separators to native host format</dd> 
<dt><b>-g</b></dt> 
<dd>Convert directory separators to GRASS internal format</dd> 
<dt><b>--help</b></dt> 
<dd>Print usage summary</dd> 
<dt><b>--verbose</b></dt> 
<dd>Verbose module output</dd> 
<dt><b>--quiet</b></dt> 
<dd>Quiet module output</dd> 
<dt><b>--ui</b></dt> 
<dd>Force launching GUI dialog</dd>
</dl><h3>Parameters:</h3><dl> 
<dt><b>path</b>=<i>string</i></dt> 
<dd>Path to be converted (read from stdin if not specified)</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>g.dirseps</i> is an internal tool only. It copies input string to stdout, changing directory separator characters as specified by flags. It is used for interoperability between Unix and MS-Windows pathnames.</p> <h2>AUTHOR</h2>
<p>Paul Kelly</p> <h2>SOURCE CODE</h2>
<p>Available at: g.dirseps source code (history)</p>
<p>Latest change: Friday Feb 07 19:16:09 2025 in commit: a82a39f673b97fafcfce1604dc3e6015cb96487a</p>
<p>Main index | General index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
