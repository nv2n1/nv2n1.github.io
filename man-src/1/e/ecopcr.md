---
title: "ecoPCR(1)"
name: "ecopcr"
section: "1"
letter: "e"
url: "/docs/linux/man/1-ecopcr/"
description: "ecoPCR – searching for sequence and taxonomy hybriding with given primers"
---

<p>ecoPCR – searching for sequence and taxonomy hybriding with given primers</p> <h2>SYNOPSIS</h2>
<pre><code>ecoPCR [options] &lt;nucleotidic patterns&gt;</code></pre><h2>DESCRIPTION</h2>
<p>ecoPCR is an electronic PCR software developed by LECA and Helix-Project. It helps to estimate Barcode primers quality.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b> : Salt concentration in M for Tm computation (default 0.05 M)</dt> 
 
<dt><b>-c</b> : Consider that the database sequences are [c]ircular</dt> 
 
<dt><b>-d</b> : [D]atabase : to match the expected format, the database</dt> 
<dd>has to be formatted first by the ecoPCRFormat(1) program. ecoPCRFormat(1) creates three file types:</dd>
<dd>.sdx : contains the sequences</dd> 
 
<dd>.tdx : contains information concerning the taxonomy</dd> 
 
<dd>.rdx : contains the taxonomy rank</dd> 
 
<dd>ecoPCR needs all the file type. As a result, you have to write the database radical without any extension. For example <i>/ecoPCRDB/gbmam</i></dd></dl>
<dl> 
<dt><b>-D</b> : Keeps the specified number of nucleotides on each side of the in silico</dt> 
<dd>amplified sequences (including the amplified DNA fragment plus the two target sequences of the primers).</dd> 
<dt><b>-e</b> : [E]rror : max errors allowed by oligonucleotide (0 by default)</dt> 
 
<dt><b>-h</b> : [H]elp - print &lt;this&gt; help</dt> 
 
<dt><b>-i</b> : [I]gnore the given taxonomy id.</dt> 
<dd>Taxonomy id are available using the ecofind program. see its help typing ecofind <b>-h</b> for more information.</dd> 
<dt><b>-k</b> : [K]ingdom mode : set the kingdom mode</dt> 
<dd>super kingdom mode by default.</dd> 
<dt><b>-l</b> : minimum [L]ength : define the minimum amplication length.</dt> 
 
<dt><b>-L</b> : maximum [L]ength : define the maximum amplicationlength.</dt> 
 
<dt><b>-m</b> : Salt correction method for Tm computation (SANTALUCIA : 1</dt> 
<dd>or OWCZARZY:2, default=1)</dd> 
<dt><b>-r</b> : [R]estricts the search to the given taxonomic id.</dt> 
<dd>Taxonomy id are available using the ecofind program. see its help typing ecofind <b>-h</b> for more information.</dd> 
<dt>first argument : oligonucleotide for direct strand</dt> 
 
<dt>second argument : oligonucleotide for reverse strand</dt> 
 
<dt>Table result description :</dt> 
 
<dt>column 1 : accession number</dt> 
 
<dt>column 2 : sequence length</dt> 
 
<dt>column 3 : taxonomic id</dt> 
 
<dt>column 4 : rank</dt> 
 
<dt>column 5 : species taxonomic id</dt> 
 
<dt>column 6 : scientific name</dt> 
 
<dt>column 7 : genus taxonomic id</dt> 
 
<dt>column 8 : genus name</dt> 
 
<dt>column 9 : family taxonomic id</dt> 
 
<dt>column 10 : family name</dt> 
 
<dt>column 11 : super kingdom taxonomic id</dt> 
 
<dt>column 12 : super kingdom name</dt> 
 
<dt>column 13 : strand (direct or reverse)</dt> 
 
<dt>column 14 : first oligonucleotide</dt> 
 
<dt>column 15 : number of errors for the first strand</dt> 
 
<dt>column 16 : Tm for hybridization of primer 1 at this site</dt> 
 
<dt>column 17 : second oligonucleotide</dt> 
 
<dt>column 18 : number of errors for the second strand</dt> 
 
<dt>column 19 : Tm for hybridization of primer 1 at this site</dt> 
 
<dt>column 20 : amplification length</dt> 
 
<dt>column 21 : sequence</dt> 
 
<dt>column 22 : definition</dt> 

</dl> <h2>SEE ALSO</h2>
<p>http://www.grenoble.prabi.fr/trac/ecoPCR/</p>
