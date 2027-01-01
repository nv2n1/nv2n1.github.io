---
title: "opj_dump(1)"
name: "opj_dump"
section: "1"
letter: "o"
url: "/docs/linux/man/1-opj_dump/"
description: "opj_dump – This program reads in a jpeg2000 image and dumps the contents to stdout. It is part of the OpenJPEG library."
---

<p>opj_dump – This program reads in a jpeg2000 image and dumps the contents to stdout. It is part of the OpenJPEG library.</p>
<p>Valid input image extensions are <b>.j2k, .jp2, .jpt</b></p>
 <h2>SYNOPSIS</h2>
<p>opj_dump -i infile.j2k</p><p>opj_dump -ImgDir images/ Dump all files in images/</p><p>opj_dump -h Print help message and exit</p><h2>OPTIONS</h2>
<dl> 
<dt><b>-i name</b></dt> 
<dd>(jpeg2000 input file name)</dd> 
<dt><b>-ImgDir directory_name</b></dt> 
<dd>(directory containing jpeg2000 input files)</dd>
</dl> <h2>AUTHORS</h2>
<p>Copyright (c) 2010, Mathieu Malaterre</p> <h2>SEE ALSO</h2>
<p>opj_compress(1) opj_decompress(1)</p>
