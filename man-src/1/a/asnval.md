---
title: "asnval(1)"
name: "asnval"
section: "1"
letter: "a"
url: "/docs/linux/man/1-asnval/"
description: "asnval – validate ASN.1 biological sequence records"
---

<p>asnval – validate ASN.1 biological sequence records</p> <h2>SYNOPSIS</h2>
<pre><code>asnval [-] [-A] [-B] [-C N] [-D] [-E str] [-F] [-G] [-J] [-K] [-L filename] [-M] [-N flags] [-P N] [-Q N] [-R N] [-S N] [-T] [-U] [-X] [-Y] [-Z] [-a type] [-b] [-c] [-d path] [-e] [-f str] [-i filename] [-j] [-k] [-l] [-o filename] [-p path] [-q] [-r] [-u] [-v N] [-w] [-x str] [-y]</code></pre><h2>DESCRIPTION</h2>
<p><b>asnval</b> is a command-line tool to validate ASN.1-format biological sequence records.</p> <h2>OPTIONS</h2>
<p>A summary of options is included below.</p>
<dl> 
<dt><b>-</b></dt> 
<dd>Print usage message</dd> 
<dt><b>-A</b></dt> 
<dd>Validate Alignments</dd> 
<dt><b>-B</b></dt> 
<dd>Validate Barcodes</dd> 
<dt><b>-C</b> <i>N</i></dt> 
<dd>Max count</dd> 
<dt><b>-D</b></dt> 
<dd>Disable message suppression</dd> 
<dt><b>-E</b> <i>str</i></dt> 
<dd>Only Error Code to Show</dd> 
<dt><b>-F</b></dt> 
<dd>Test network access</dd> 
<dt><b>-G</b></dt> 
<dd>GI lookup from accession</dd> 
<dt><b>-J</b></dt> 
<dd>Require ISO-JTA?</dd> 
<dt><b>-K</b></dt> 
<dd>Summary to error file</dd> 
<dt><b>-L</b> <i>filename</i></dt> 
<dd>Log File</dd> 
<dt><b>-M</b></dt> 
<dd>Match locus_tag against General ID</dd> 
<dt><b>-N</b> <i>flags</i></dt> 
<dd>Latitude-longitude / country flags</dd>
</dl> <dl> 
<dt>0</dt> 
<dd>none</dd> 
<dt>1</dt> 
<dd>test state/province</dd> 
<dt>2</dt> 
<dd>ignore water exception</dd> 
<dt>3</dt> 
<dd>both of the above</dd>
</dl> <dl> 
<dt><b>-P</b> <i>N</i></dt> 
<dd>Highest severity for error to show:</dd>
</dl> <dl> 
<dt>0</dt> 
<dd>none</dd> 
<dt>1</dt> 
<dd>informational</dd> 
<dt>2</dt> 
<dd>warning</dd> 
<dt>3</dt> 
<dd>error (default for <b>-Q</b>)</dd> 
<dt>4</dt> 
<dd>grounds for rejection (default for <b>-P</b>, <b>-R</b>)</dd>
</dl> <dl> 
<dt><b>-Q</b> <i>N</i></dt> 
<dd>Lowest severity for error to show, per <b>P</b></dd> 
<dt><b>-R</b> <i>N</i></dt> 
<dd>Severity for error in return code, per <b>P</b></dd> 
<dt><b>-S</b> <i>N</i></dt> 
<dd>Skip count</dd> 
<dt><b>-T</b></dt> 
<dd>Use Threads</dd> 
<dt><b>-U</b></dt> 
<dd>Genome center submission</dd> 
<dt><b>-X</b></dt> 
<dd>Exon splice check</dd> 
<dt><b>-Y</b></dt> 
<dd>Check against old IDs</dd> 
<dt><b>-Z</b></dt> 
<dd>Remote CDS product fetch</dd> 
<dt><b>-a</b> <i>type</i></dt> 
<dd>Input ASN.1 type:</dd>
</dl> <dl> 
<dt>a</dt> 
<dd>Automatic (default)</dd> 
<dt>c</dt> 
<dd>Catenated</dd> 
<dt>z</dt> 
<dd>Any</dd> 
<dt>e</dt> 
<dd>seq-Entry</dd> 
<dt>b</dt> 
<dd>Bioseq</dd> 
<dt>s</dt> 
<dd>bioseq-Set</dd> 
<dt>m</dt> 
<dd>seq-subMit</dd> 
<dt>t</dt> 
<dd>baTch bioseq-set</dd> 
<dt>u</dt> 
<dd>batch seq-sUbmit</dd>
</dl> <dl> 
<dt><b>-b</b></dt> 
<dd>Batch file is Binary</dd> 
<dt><b>-c</b></dt> 
<dd>Batch file is Compressed</dd> 
<dt><b>-d</b> <i>path</i></dt> 
<dd>Path to Indexed Binary ASN.1 Data</dd> 
<dt><b>-e</b></dt> 
<dd>Ignore transcription/translation Exceptions</dd> 
<dt><b>-x</b> <i>str</i></dt> 
<dd>Substring filter</dd> 
<dt><b>-i</b> <i>filename</i></dt> 
<dd>Single input file (standard input by default)</dd> 
<dt><b>-j</b></dt> 
<dd>Validator code performance test</dd> 
<dt><b>-k</b></dt> 
<dd>Local fetching</dd> 
<dt><b>-l</b></dt> 
<dd>Lock components in advance</dd> 
<dt><b>-o</b> <i>filename</i></dt> 
<dd>Single output file</dd> 
<dt><b>-p</b> <i>path</i></dt> 
<dd>Path to ASN.1 Files</dd> 
<dt><b>-q</b></dt> 
<dd>Taxonomy lookup</dd> 
<dt><b>-r</b></dt> 
<dd>Remote Fetching from ID</dd> 
<dt><b>-u</b></dt> 
<dd>Recurse</dd> 
<dt><b>-v</b> <i>N</i></dt> 
<dd>Verbosity:</dd>
</dl> <dl> 
<dt>1</dt> 
<dd>Standard report (default)</dd> 
<dt>2</dt> 
<dd>Accession / severity / code (space delimited)</dd> 
<dt>3</dt> 
<dd>Accession / severity / code (tab delimited)</dd> 
<dt>4</dt> 
<dd>XML report</dd> 
<dt>5</dt> 
<dd>Accession / GI / severity / code (tab delimited)</dd> 
<dt>6</dt> 
<dd>Logged report</dd>
</dl> <dl> 
<dt><b>-w</b></dt> 
<dd>SeqSubmitParent flag</dd> 
<dt><b>-x</b> <i>str</i></dt> 
<dd>File selection substring (<b>.ent</b> by default)</dd> 
<dt><b>-y</b></dt> 
<dd>Special indexer tests</dd>
</dl> <h2>AUTHOR</h2>
<p>The National Center for Biotechnology Information.</p> <h2>SEE ALSO</h2>
<p><b>asndisc</b>(1), <b>cleanasn</b>(1), <b>sequin</b>(1).</p>
