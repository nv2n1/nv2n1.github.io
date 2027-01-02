---
title: "sfetch(1)"
name: "sfetch"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sfetch/"
description: "sfetch retrieves the sequence named seqname from a sequence database."
---

<dl> 
<dt>sfetch - get a sequence from a flatfile database.</dt> 

</dl> <h2>SYNOPSIS</h2>
<pre><code>sfetch [options] seqname</code></pre><h2>DESCRIPTION</h2>
<p><b>sfetch</b> retrieves the sequence named <i>seqname</i> from a sequence database.</p>

<p>Which database is used is controlled by the <b>-d</b> and <b>-D</b> options, or &quot;little databases&quot; and &quot;big databases&quot;. The directory location of &quot;big databases&quot; can be specified by environment variables, such as $SWDIR for Swissprot, and $GBDIR for Genbank (see <b>-D</b> for complete list). A complete file path must be specified for &quot;little databases&quot;. By default, if neither option is specified and the name looks like a Swissprot identifier (e.g. it has a _ character), the $SWDIR environment variable is used to attempt to retrieve the sequence <i>seqname</i> from Swissprot.</p>

<p>A variety of other options are available which allow retrieval of subsequences (<i>-f,-t</i>); retrieval by accession number instead of by name (<i>-a</i>); reformatting the extracted sequence into a variety of other formats (<i>-F</i>); etc.</p>

<p>If the database has been SSI indexed, sequence retrieval will be extremely efficient; else, retrieval may be painfully slow (the entire database may have to be read into memory to find <i>seqname</i>). SSI indexing is recommended for all large or permanent databases. The program <b>sindex</b> creates SSI indexes for any sequence file.</p>

<p><b>sfetch</b> was originally named <b>getseq,</b> and was renamed because it clashed with a GCG program of the same name.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b></dt> 
<dd>Interpret <i>seqname</i> as an accession number, not an identifier.  </dd> 
<dt><b>-d</b><i> &lt;seqfile&gt;</i></dt> 
<dd>Retrieve the sequence from a sequence file named <i>&lt;seqfile&gt;.</i> If a GSI index <i>&lt;seqfile&gt;.gsi</i> exists, it is used to speed up the retrieval.  </dd> 
<dt><b>-f</b><i> &lt;from&gt;</i></dt> 
<dd>Extract a subsequence starting from position <i>&lt;from&gt;,</i> rather than from 1. See <b>-t.</b> If <i>&lt;from&gt;</i> is greater than <i>&lt;to&gt;</i> (as specified by the <b>-t</b> option), then the sequence is extracted as its reverse complement (it is assumed to be nucleic acid sequence).  </dd> 
<dt><b>-h</b></dt> 
<dd>Print brief help; includes version number and summary of all options, including expert options.  </dd> 
<dt><b>-o</b><i> &lt;outfile&gt;</i></dt> 
<dd>Direct the output to a file named <i>&lt;outfile&gt;.</i> By default, output would go to stdout.  </dd> 
<dt><b>-r</b><i> &lt;newname&gt;</i></dt> 
<dd>Rename the sequence <i>&lt;newname&gt;</i> in the output after extraction. By default, the original sequence identifier would be retained. Useful, for instance, if retrieving a sequence fragment; the coordinates of the fragment might be added to the name (this is what Pfam does).  </dd> 
<dt><b>-t</b><i> &lt;to&gt;</i></dt> 
<dd>Extract a subsequence that ends at position <i>&lt;to&gt;,</i> rather than at the end of the sequence. See <b>-f.</b> If <i>&lt;to&gt;</i> is less than <i>&lt;from&gt;</i> (as specified by the <b>-f</b> option), then the sequence is extracted as its reverse complement (it is assumed to be nucleic acid sequence)  </dd> 
<dt><b>-D</b><i> &lt;database&gt;</i></dt> 
<dd>Retrieve the sequence from the main sequence database coded <i>&lt;database&gt;. For each code, there is an environment</i> variable that specifies the directory path to that database. Recognized codes and their corresponding environment variables are <i>-Dsw</i> (Swissprot, $SWDIR); <i>-Dpir</i> (PIR, $PIRDIR); <i>-Dem</i> (EMBL, $EMBLDIR); <i>-Dgb</i> (Genbank, $GBDIR); <i>-Dwp</i> (Wormpep, $WORMDIR); and <i>-Dowl</i> (OWL, $OWLDIR). Each database is read in its native flatfile format.  </dd> 
<dt><b>-F</b><i> &lt;format&gt;</i></dt> 
<dd>Reformat the extracted sequence into a different format. (By default, the sequence is extracted from the database in the same format as the database.) Available formats are <b>embl, fasta, genbank, gcg, strider, zuker, ig, pir, squid,</b> and <b>raw.</b>  </dd>
</dl> <h2>EXPERT OPTIONS</h2>
<dl> 
<dt><b>--informat</b><i> &lt;s&gt;</i></dt> 
<dd>Specify that the sequence file is in format <i>&lt;s&gt;,</i> rather than the default FASTA format. Common examples include Genbank, EMBL, GCG, PIR, Stockholm, Clustal, MSF, or PHYLIP; see the printed documentation for a complete list of accepted format names. This option overrides the default format (FASTA) and the <i>-B</i> Babelfish autodetection option.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>afetch</b>(1), <b>alistat</b>(1), <b>compalign</b>(1), <b>compstruct</b>(1), <b>revcomp</b>(1), <b>seqsplit</b>(1), <b>seqstat</b>(1), <b>shuffle</b>(1), <b>sindex</b>(1), <b>sreformat</b>(1), <b>stranslate</b>(1), <b>weight</b>(1).</p>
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
