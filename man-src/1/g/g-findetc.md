---
title: "g.findetc(1)"
name: "g-findetc"
section: "1"
letter: "g"
url: "/docs/linux/man/1-g-findetc/"
description: "g.findetc – Searches for GRASS support files."
---

<p><i></i><b>g.findetc</b> - Searches for GRASS support files.</p> <h2>KEYWORDS</h2>
<p>general, map management, scripts</p> <h2>SYNOPSIS</h2>
<p>g.findetc g.findetc --help g.findetc file=string [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>--help</b></dt> 
<dd>Print usage summary</dd> 
<dt><b>--verbose</b></dt> 
<dd>Verbose module output</dd> 
<dt><b>--quiet</b></dt> 
<dd>Quiet module output</dd> 
<dt><b>--ui</b></dt> 
<dd>Force launching GUI dialog</dd>
</dl><h3>Parameters:</h3><dl> 
<dt><b>file</b>=<i>string</i> <b>[required]</b></dt> 
<dd>Name of an file or directory</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>g.findetc</i> is designed for Bourne shell scripts that need to search for support data, programs and subfoldrs in any number of directories as specified in GRASS_ADDON_ETC, plus the GRASS application etc/ directory. This is designed for addon scripts that are installed outside the GRASS application directory, such as a user’s home or a system addon directory.</p> <h2>OUTPUT</h2>
<p><i>g.findetc</i> writes the full path to the file or directory to standard output</p> <h2>SEE ALSO</h2>
<p><i></i> <i>g.filename,</i> <i>g.findfile,</i> <i>g.gisenv,</i> <i>g.mapsets</i> <i></i></p> <h2>AUTHOR</h2>
<p>William Kyngesburye</p> <h2>SOURCE CODE</h2>
<p>Available at: g.findetc source code (history)</p>
<p>Latest change: Friday Feb 07 19:16:09 2025 in commit: a82a39f673b97fafcfce1604dc3e6015cb96487a</p>
<p>Main index | General index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
