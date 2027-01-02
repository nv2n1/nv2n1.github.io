---
title: "cif_list_tags(1)"
name: "cif_list_tags"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cif_list_tags/"
description: "cif_list_tags – parse CIF file(s) and output a list of CIF data items."
---

<p>cif_list_tags – parse CIF file(s) and output a list of CIF data items.</p>
 <h2>SYNOPSIS</h2>
<p>src/components/codcif/cif_list_tags --options &lt; input.cif</p><p>src/components/codcif/cif_list_tags --options input.cif</p><p>src/components/codcif/cif_list_tags --options input1.cif input2.cif inputs*.cif</p><h2>DESCRIPTION</h2>
<p>Parse CIF file(s) and output a list of CIF data items.</p>
 <h2>OPTIONS</h2>
<p>--datablock-name, --dataname <br/> Print data block names in the output (default).</p>
<p>--no-datablock-name, --no-dataname <br/> Do not print data block names in the output.</p>

<p>-c, --compile-only <br/> Only compile the CIF (check syntax). Prints out <br/> the filename and 'OK' or 'FAILED' to STDOUT, along <br/> with error messages to STDERR.</p>

<p>-q, --quiet <br/> Be quiet, only output error messages and data.</p>
<p>-q-, --no-quiet, --verbose <br/> Produce verbose output of the parsing process.</p>

<p>-r, --record-separator $'0 <br/> --separator $'0 <br/> Use the specified string to separate values <br/> of different data items (default &quot; &quot;).</p>

<p>-d, --debug <br/> Print internal program data structures for debugging.</p>

<p>--version <br/> Print program version (SVN Id) and exit.</p>
<p>--help <br/> Print short usage message (this message) and exit.</p>
 <h2>REPORTING BUGS</h2>
<p>Report cif_list_tags bugs using e-mail: cod-bugs@ibt.lt</p>
