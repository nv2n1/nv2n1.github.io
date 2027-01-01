---
title: "gt-gff3(1)"
name: "gt-gff3"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gt-gff3/"
description: "gt-gff3 – Parse, possibly transform, and output GFF3 files."
---

<p>gt-gff3 – Parse, possibly transform, and output GFF3 files.</p> <h2>SYNOPSIS</h2>
<pre><code>gt gff3 [option ...] [GFF3_file ...]</code></pre><h2>DESCRIPTION</h2>
<p><b>-sort</b> [<i>yes|no</i>]</p>
<p>sort the GFF3 features (memory consumption is proportional to the input file size(s)) (default: no)</p>
<p><b>-sortlines</b> [<i>yes|no</i>]</p>
<p>sort the GFF3 features on a strict line basis (not sorted asdefined by GenomeTools) (default: no)</p>
<p><b>-sortnum</b> [<i>yes|no</i>]</p>
<p>enable natural numeric sorting for sequence regions (not sorted as defined by GenomeTools) (default: no)</p>
<p><b>-tidy</b> [<i>yes|no</i>]</p>
<p>try to tidy the GFF3 files up during parsing (default: no)</p>
<p><b>-retainids</b> [<i>yes|no</i>]</p>
<p>when available, use the original IDs provided in the source file (memory consumption is proportional to the input file size(s)) (default: no)</p>
<p><b>-checkids</b> [<i>yes|no</i>]</p>
<p>make sure the ID attributes are unique within the scope of each GFF3_file, as required by GFF3 specification (memory consumption is proportional to the input file size(s)). If features with the same Parent attribute are not separated by a <i>#</i> line the GFF3 parser tries to treat them as a multi-line feature. This requires at least matching sequence IDs and types. (default: no)</p>
<p><b>-addids</b> [<i>yes|no</i>]</p>
<p>add missing &quot;##sequence-region&quot; lines automatically (default: yes)</p>
<p><b>-fixregionboundaries</b> [<i>yes|no</i>]</p>
<p>automatically adjust &quot;##sequence-region&quot; lines to contain all their features (memory consumption is proportional to the input file size(s)) (default: no)</p>
<p><b>-addintrons</b> [<i>yes|no</i>]</p>
<p>add intron features between existing exon features (default: no)</p>
<p><b>-offset</b> [<i>value</i>]</p>
<p>transform all features by the given offset</p>
<p><b>-offsetfile</b> [<i>filename</i>]</p>
<p>transform all features by the offsets given in file (default: undefined)</p>
<p><b>-setsource</b> [<i>string</i>]</p>
<p>set the <i>source</i> value (2nd column) of each feature (default: undefined)</p>
<p><b>-typecheck</b> [<i>string</i>]</p>
<p>use an ontology given in an OBO file to validate parent-child relationships. If no argument is given, the sofa.obo file from the gtdata/obo_files directory is used. If an argument is given, it is used as an OBO filename. In the case that such a file does not exist <i>.obo</i> is added to the argument and loading the resulting filename from the gtdata/obo_files directory is attempted. (default: undefined)</p>
<p><b>-xrfcheck</b> [<i>string</i>]</p>
<p>check Dbxref and Ontology_term attributes for correct syntax according to a abbreviation definition file. If no argument is given, the GO.xrf_abbs file from the gtdata/xrf_abbr directory is used. If an argument is given, it is used as an specific filename for an abbreviation file. In the case that such a file does not exist, <i>.xrf_abbr</i> is added to the argument and loading the resulting filename from the gtdata/xrf_abbr directory is attempted. (default: undefined)</p>
<p><b>-show</b> [<i>yes|no</i>]</p>
<p>show GFF3 output (default: yes)</p>
<p><b>-v</b> [<i>yes|no</i>]</p>
<p>be verbose (default: no)</p>
<p><b>-width</b> [<i>value</i>]</p>
<p>set output width for FASTA sequence printing (0 disables formatting) (default: 0)</p>
<p><b>-o</b> [<i>filename</i>]</p>
<p>redirect output to specified file (default: undefined)</p>
<p><b>-gzip</b> [<i>yes|no</i>]</p>
<p>write gzip compressed output file (default: no)</p>
<p><b>-bzip2</b> [<i>yes|no</i>]</p>
<p>write bzip2 compressed output file (default: no)</p>
<p><b>-force</b> [<i>yes|no</i>]</p>
<p>force writing to output file (default: no)</p>
<p><b>-help</b></p>
<p>display help and exit</p>
<p><b>-version</b></p>
<p>display version information and exit</p>
<p>File format for option <i>-offsetfile</i>:</p>
<p>The file supplied to option <i>-offsetfile</i> defines a mapping table named “offsets”. It maps the sequence-region entries given in the GFF3_file to offsets. It can be defined as follows:</p>
 <pre>offsets = {
  chr1  = 1000,
  chr2  = 500
}</pre> <p>When this example is used, all features with seqid “chr1” will be offset by 1000 and all features with seqid “chr2” by 500.</p>
<p>If <i>-offsetfile</i> is used, offsets for all sequence-regions contained in the given GFF3 files must be defined.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to https://github.com/genometools/genometools/issues.</p>
