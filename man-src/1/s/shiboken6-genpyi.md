---
title: "shiboken6-genpyi(1)"
name: "shiboken6-genpyi"
section: "1"
letter: "s"
url: "/docs/linux/man/1-shiboken6-genpyi/"
description: "shiboken6-genpyi – shiboken6-genpyi"
---

<p>shiboken6-genpyi – shiboken6-genpyi</p> <h2>DESCRIPTION</h2>
<p>usage: <b>-c</b> [-h] [--quiet] [--outpath OUTPATH] module</p>
<p>pyi_generator.py <b>----------------</b></p>
<p>This script generates the .pyi file for an arbitrary module. You pass in the full path of a compiled, importable module. pyi_generator will try to generate an interface &quot;&lt;module&gt;.pyi&quot;.</p> <h3>positional arguments:</h3>
<dl> 
<dt>module</dt> 
<dd>The full path name of an importable module binary (.pyd, .so)</dd>
</dl> <h3>options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>--quiet</b></dt> 
<dd>Run quietly</dd> 
<dt><b>--outpath</b> OUTPATH</dt> 
<dd>the output directory (default = location of module binary)</dd>
</dl>
