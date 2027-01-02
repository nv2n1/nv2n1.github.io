---
title: "gri_unpage(1)"
name: "gri_unpage"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gri_unpage/"
description: "gri_unpage – split a multi-page Gri output file into separate files."
---

<p>gri_unpage – split a multi-page Gri output file into separate files.</p> <h2>DESCRIPTION</h2>
<p>gri_unpage is used to split a multi-page Gri output file (in which the <b>new page</b> command was used) into separate PostScript files, one for each page.</p> <h2>USAGE</h2>
<p># gri_unpage name.ps</p>
<dl> 
 
<dd>Creates files name-1.ps, name-2.ps, etc, one for each page of name.ps.</dd>
</dl> <h2>OPTIONS:</h2>
<p>The OPTIONS, available if your 'perl' has 'getopts' library, are:</p>
<p><b>-l</b> <b>--</b> sets the bounding box to letter page size.</p>
<dl> 
 
<dd>By default, the bounding box size is extracted from the original file, and is used for all newly created files.</dd>
</dl> <h2>BUGS:</h2>
<p>1. Bounding box is always the same size (grabbed from the original).</p>
<p>2. Assumes that all Gri fonts are used even if they aren't.</p>
 <h2>SEE ALSO</h2>
<p><b>gri(1), gri_merge(1)</b></p>
