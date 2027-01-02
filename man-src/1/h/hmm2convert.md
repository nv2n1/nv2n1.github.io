---
title: "hmm2convert(1)"
name: "hmm2convert"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hmm2convert/"
description: "hmm2convert reads an HMM file from oldhmmfile in any HMMER format, and writes it to a new file newhmmfile in a new format."
---

<dl> 
<dt>hmm2convert - convert between profile HMM file formats</dt> 

</dl> <h2>SYNOPSIS</h2>
<pre><code>hmm2convert [options] oldhmmfile newhmmfile</code></pre><h2>DESCRIPTION</h2>
<p><b>hmm2convert</b> reads an HMM file from <i>oldhmmfile</i> in any HMMER format, and writes it to a new file <i>newhmmfile</i> in a new format. <i>oldhmmfile</i> and <i>newhmmfile</i> must be different files; you can't reliably overwrite the old file. By default, the new HMM file is written in HMMER 2 ASCII format.</p>
<p>Available formats are HMMER 2 ASCII (default), HMMER 2 binary <i>(-b)</i> GCG profile <i>(-p)</i> , and Compugen XSW extended profile <i>(-P).</i></p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b></dt> 
<dd>Convert to HMMER 2 ASCII file. This is the default, so this option is unnecessary.  </dd> 
<dt><b>-b</b></dt> 
<dd>Convert to HMMER 2 binary file.  </dd> 
<dt><b>-h</b></dt> 
<dd>Print brief help; includes version number and summary of all options, including expert options.  </dd> 
<dt><b>-p</b></dt> 
<dd>Convert to GCG profile .prf format.  </dd> 
<dt><b>-A</b></dt> 
<dd>Append mode; append to <i>newhmmfile</i> rather than creating a new file.  </dd> 
<dt><b>-F</b></dt> 
<dd>Force; if <i>newhmmfile</i> already exists, and <i>-A</i> is not being used to append to the file, hmm2convert will refuse to clobber the existing file unless <i>-F</i> is used.  </dd> 
<dt><b>-P</b></dt> 
<dd>Convert the HMM to Compugen XSW extended profile format, which is similar to GCG profile format but has two extra columns for delete-open and delete-extend costs. (I do not believe that Compugen publicly supports this format; it may be undocumented.)   </dd>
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
