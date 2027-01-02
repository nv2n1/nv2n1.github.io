---
title: "ivdowngrade(1)"
name: "ivdowngrade"
section: "1"
letter: "i"
url: "/docs/linux/man/1-ivdowngrade/"
description: "ivdowngrade – converts Inventor 2.1 files to the Inventor 2.0 and 1.0 formats"
---

<p>ivdowngrade – converts Inventor 2.1 files to the Inventor 2.0 and 1.0 formats</p> <h2>SYNOPSIS</h2>
<pre><code>ivdowngrade [-v targetVersion] [infile outfile | infile ]</code></pre><h2>DESCRIPTION</h2>
<p><i>ivdowngrade</i> reads the input file <i>infile</i> and converts it to the Inventor format specified by <i>-v targetVersion ,</i> either 1.0 or 2.0. If the -v option is not specified, an Inventor V2.0 file will be generated. The input file can be in Inventor or VRML format. The output will always be in ascii format. If no output file is specified, ivdowngrade writes to stdout. If no input file is specified as well, ivdowngrade reads from stdin.</p>
 <h2>EXAMPLE</h2>
<dl> 
<dt><b>ivdowngrade -v 1.0 foo.iv moo.iv</b></dt> 
<dd>Downgrades the file foo.iv to Inventor V1.0 format, writing to moo.iv.</dd> 
<dt><b>ivdowngrade goo.iv</b></dt> 
<dd>Downgrades the file goo.iv to Inventor V2.0 format, writing to stdout.  </dd>
</dl> <h2>NOTES</h2>
<p>Because of differences between the 1.0 and 2.0 file formats, some data may be lost during the conversion to 1.0. For instance, the 2.0 file format for <i>SoSeparator</i> contains fields for caching and culling, but the 1.0 format for <i>SoSeparator</i> has no fields. This information is lost during the conversion process. <br/> No data is lost going from the 2.1 to the 2.0 format.</p>
 <h2>FILES</h2>
<p>/usr/share/data/models/* - Sample Inventor data files</p>
 <h2>SEE ALSO</h2>
<p>inventor, ivcat, ivview, SceneViewer, gview, webspace</p>
