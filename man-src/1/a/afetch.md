---
title: "afetch(1)"
name: "afetch"
section: "1"
letter: "a"
url: "/docs/linux/man/1-afetch/"
description: "afetch retrieves the alignment named key from an alignment database in file alignmentdb."
---

<dl> 
<dt>afetch - retrieve an alignment from an alignment database</dt> 

</dl> <h2>SYNOPSIS</h2>
<p>afetch [options] alignmentdb key</p><p>afetch --index alignmentdb</p><h2>DESCRIPTION</h2>
<p><b>afetch</b> retrieves the alignment named <i>key</i> from an alignment database in file <i>alignmentdb.</i></p>

<p><i>alignmentdb</i> is a &quot;multiple multiple alignment&quot; file in Stockholm (e.g. native Pfam) format.</p>

<p><i>key</i> is either the name (ID) of the alignment, or its accession number (AC).</p>

<p>The <i>alignmentdb</i> file should first be SSI indexed with <b>afetch --index</b> for efficient retrieval. An SSI index is not required, but alignment retrieval without one may be painfully slow.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>Print brief help; includes version number and summary of all options, including expert options.  </dd>
</dl> <h2>EXPERT OPTIONS</h2>
<dl> 
<dt><b>--index</b></dt> 
<dd>Instead of retrieving a <i>key,</i> the special command <b>afetch --index</b> <i>alignmentdb</i> produces an SSI index of the names and accessions of the alignments in the file <i>alignmentdb.</i> This should be run once on the <i>alignmentdb</i> file to prepare it for all future afetch's.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>alistat</b>(1), <b>compalign</b>(1), <b>compstruct</b>(1), <b>revcomp</b>(1), <b>seqsplit</b>(1), <b>seqstat</b>(1), <b>sfetch</b>(1), <b>shuffle</b>(1), <b>sindex</b>(1), <b>sreformat</b>(1), <b>stranslate</b>(1), <b>weight</b>(1).</p>
 <h2>AUTHOR</h2>
<p>Biosquid and its documentation are Copyright (C) 1992-2003 HHMI/Washington University School of Medicine Freely distributed under the GNU General Public License (GPL) See COPYING in the source code distribution for more details, or contact me.</p>

<pre>Sean Eddy
HHMI/Department of Genetics
Washington University School of Medicine
4444 Forest Park Blvd., Box 8510
St Louis, MO 63108 USA
Phone: 1-314-362-7666
FAX  : 1-314-362-2157
Email: eddy@genetics.wustl.edu</pre>
