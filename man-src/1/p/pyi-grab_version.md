---
title: "pyi-grab_version(1)"
name: "pyi-grab_version"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pyi-grab_version/"
description: "pyi-grab_version – Grab the version from a PyInstaller executable"
---

<p>pyi-grab_version – Grab the version from a PyInstaller executable</p> <h2>DESCRIPTION</h2>
<p>usage: pyi-grab_version [-h] exe-file [out-filename]</p> <h3>positional arguments:</h3>
<dl> 
<dt><b>exe-file</b></dt> 
<dd>The full pathname of an executable (required).</dd> 
<dt><b>out-filename</b></dt> 
<dd>The filename where the grabbed version info will be saved.</dd>
</dl> <h3>options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show this help message and exit.</dd>
</dl>
<p>The printed output may be saved to a file, edited and used as the input for a version resource on any of the executable targets in a PyInstaller .spec.</p>
