---
title: "gt-gff3validator(1)"
name: "gt-gff3validator"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gt-gff3validator/"
description: "gt-gff3validator – Strictly validate given GFF3 files."
---

<p>gt-gff3validator – Strictly validate given GFF3 files.</p> <h2>SYNOPSIS</h2>
<pre><code>gt gff3validator [option ...] [GFF3_file ...]</code></pre><h2>DESCRIPTION</h2>
<p><b>-typecheck</b> [<i>string</i>]</p>
<p>use an ontology given in an OBO file to validate parent-child relationships. If no argument is given, the sofa.obo file from the gtdata/obo_files directory is used. If an argument is given, it is used as an OBO filename. In the case that such a file does not exist <i>.obo</i> is added to the argument and loading the resulting filename from the gtdata/obo_files directory is attempted. (default: undefined)</p>
<p><b>-xrfcheck</b> [<i>string</i>]</p>
<p>check Dbxref and Ontology_term attributes for correct syntax according to a abbreviation definition file. If no argument is given, the GO.xrf_abbs file from the gtdata/xrf_abbr directory is used. If an argument is given, it is used as an specific filename for an abbreviation file. In the case that such a file does not exist, <i>.xrf_abbr</i> is added to the argument and loading the resulting filename from the gtdata/xrf_abbr directory is attempted. (default: undefined)</p>
<p><b>-help</b></p>
<p>display help and exit</p>
<p><b>-version</b></p>
<p>display version information and exit</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to https://github.com/genometools/genometools/issues.</p>
