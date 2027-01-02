---
title: "hmm2fetch(1)"
name: "hmm2fetch"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hmm2fetch/"
description: "hmm2fetch is a small utility that retrieves an HMM called name from a HMMER model database called database."
---

<dl> 
<dt>hmm2fetch - retrieve an HMM from an HMM database</dt> 

</dl> <h2>SYNOPSIS</h2>
<pre><code>hmm2fetch [options] database name</code></pre><h2>DESCRIPTION</h2>
<p><b>hmm2fetch</b> is a small utility that retrieves an HMM called <i>name</i> from a HMMER model database called <i>database.</i> in a new format, and prints that model to standard output. For example, <i>hmm2fetch Pfam rrm</i> retrieves the RRM (RNA recognition motif) model from Pfam, if the environment variable HMMERDB is set to the location of the Pfam database. The retrieved HMM file is written in HMMER 2 ASCII format.</p>

<p>The database must have an associated GSI index file. To index an HMM database, use the program <b>hmm2index.</b></p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>Print brief help; includes version number and summary of all options, including expert options.  </dd> 
<dt><b>-n</b></dt> 
<dd>Interpret <i>name</i> as an HMM number instead of a name. Numbering starts at 0. For example, to fetch the first HMM from an HMM database called <b>foo,</b> you would do <b>hmm2fetch -n 0 foo.</b>   </dd>
</dl> <h2>SEE ALSO</h2>
<p>Master man page, with full list of and guide to the individual man pages: see <b>hmmer2(1).</b></p>
<p>For complete documentation, see the user guide (ftp://selab.janelia.org/pub/software/hmmer/2.3.2/Userguide.pdf); or see the HMMER web page, http://hmmer.janelia.org/.</p>
 <h2>COPYRIGHT</h2>
<pre>Copyright (C) 1992-2003 HHMI/Washington University School of Medicine.
Freely distributed under the GNU General Public License (GPL).</pre>
<p>See the file COPYING in your distribution for details on redistribution conditions.</p>
 <h2>AUTHOR</h2>
<pre>Sean Eddy
HHMI/Dept. of Genetics
Washington Univ. School of Medicine
4566 Scott Ave.
St Louis, MO 63110 USA
http://www.genetics.wustl.edu/eddy/</pre>
