---
title: "topdiff_gui(1)"
name: "topdiff_gui"
section: "1"
letter: "t"
url: "/docs/linux/man/1-topdiff_gui/"
description: "topdiff – Top-down mass spectrometry-based identification of Differentially expressed proteoforms"
---

<p>topdiff - Top-down mass spectrometry-based identification of Differentially expressed proteoforms</p> <h2>SYNOPSIS</h2>
<pre><code>topdiff [options] database-file-name spectrum-file-names</code></pre><h2>DESCRIPTION</h2>
<p>TopDiff (Top-down mass spectrometry-based identification of Differentially expressed proteoforms) compares the abundances of proteoforms and finds differentially expressed proteoforms by using identifications of top-down mass spectrometry data of several protein samples.</p> <dl> 
<dt>1.</dt> 
<dd>Input</dd>
</dl> <ul> <li>A protein database file in the FASTA format</li> <li>Several mass spectrum data files in the msalign format</li> <li>Proteoform identification files of the mass spectrum data files in the xml format, e.g., spectra_ms2_toppic_proteoform.xml</li>
</ul>
<dl> 
<dt>2.</dt> 
<dd>Output <p>TopDiff outputs a csv file containing proteoform identifications and their abundances in the input mass spectrum data. The default output file name is sample_diff.csv.</p> </dd>
</dl><h2>OPTIONS</h2>
<p>-h [ --help ] Print the help message.</p>
<p>-f [ --fixed-mod ] &lt;C57|C58|a fixed modification file&gt; Set fixed modifications. Three available options: C57, C58, or the name of a text file specifying fixed modifications (see an example file). When C57 is selected, carbamidomethylation on cysteine is the only fixed modification. When C58 is selected, carboxymethylation on cysteine is the only fixed modification.</p>
<p>-e [ --error-tolerance ] &lt;a positive number&gt; Set the error tolerance for mapping identified proteoforms across multiple samples (in Dalton). Default value: 1.2 Dalton.</p>
<p>-t [ --tool-name ] &lt;toppic|topmg&gt; Specify the name of the database search tool: toppic or topmg. Default: toppic.</p>
<p>-o [ --output ] &lt;a file name&gt; Specify the output file name. Default: sample_diff.csv.</p> <h2>EXAMPLES</h2> <ul> <li>Compare proteoform abundances using TopPIC identifications of two spectrum files spectra1_ms2.msalign and spectra2_ms2.msalign. The protein sequence database file name is proteins.fasta. <p>topdiff proteins.fasta spectra1_ms2.msalign spectra2_ms2.msalign</p> </li> <li>Compare proteoform abundances using TopPIC identifications of two spectrum files spectra1_ms2.msalign and spectra2_ms2.msalign. The protein sequence database file name is proteins.fasta and a fixed modification, carbamidomethylation on cysteine, is used in database search. <p>topdiff -f C57 proteins.fasta spectra1_ms2.msalign spectra2_ms2.msalign</p> </li> <li>Compare proteoform abundances using TopMG identifications of two spectrum files spectra1_ms2.msalign and spectra2_ms2.msalign. The protein sequence database file name is proteins.fasta and a fixed modification, carbamidomethylation on cysteine, is used in database search. <p>topdiff -f C57 -t topmg proteins.fasta spectra1_ms2.msalign spectra2_ms2.msalign</p> </li>
</ul><h2>SEE ALSO</h2> <ul> <li>topfd (1)</li> <li>toppic (1)</li> <li>topmg (1)</li>
</ul><h2>MAN PAGE PRODUCTION</h2>
<p>This man page was written by Filippo Rusconi &lt;&lt;lopippo@debian.org&gt;&gt;. Material was taken from &lt;http://proteomics.informatics.iupui.edu/software/toppic/manual.html&gt;.</p> <h2>Author</h2>
<p>Filippo Rusconi &lt;lopippo@debian.org&gt; and upstream authors (Dr. Xiaowen Liu's Lab at Indiana University-Purdue University Indianapolis and others)</p> <h2>Copyright</h2>
<p>Filippo Rusconi and Indiana University-Purdue University Indianapolis</p>
