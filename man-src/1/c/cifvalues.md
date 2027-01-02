---
title: "cifvalues(1)"
name: "cifvalues"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cifvalues/"
description: "cifvalues – get specified data values from a CIF file(s)."
---

<p>cifvalues – get specified data values from a CIF file(s).</p>
 <h2>SYNOPSIS</h2>
<p>src/components/codcif/cifvalues --options &lt; input.cif</p><p>src/components/codcif/cifvalues --options input.cif</p><p>src/components/codcif/cifvalues --options input1.cif input2.cif inputs*.cif</p><h2>DESCRIPTION</h2>
<p>Get specified data values from a CIF file(s).</p>
 <h2>OPTIONS</h2>
<p>-h, --header, -h-, --no-header <br/> Print/do not print (default) the column name header</p>

<p>-t, --tags _cell_length_a,_cell_volume <br/> Extract the specified data items (no default).</p>

<p>-g, --group-separator $'0 <br/> --newline-characters $'0 <br/> Specify a group separator that separates TSV/CSV/ADT &quot;lines&quot; (default &quot;0)</p>

<p>-r, --record-separator $'' <br/> --separator $'' <br/> Use the specified string to separate values <br/> of different data items (default &quot; &quot;).</p>

<p>-u, --unit-separator &quot;|&quot; <br/> --value-separator &quot;|&quot; <br/> --vseparator &quot;|&quot; <br/> Use the specified string to separate multiple <br/> values of each looped data item (default &quot;|&quot;).</p>

<p>-p, --replacement &quot; &quot; <br/> A character to which all separators are replaced <br/> in the non-quoting output formats (TSV and ADT).</p>

<p>-q, --quote '&quot;' <br/> Quote the strings containing separators using the <br/> specified quoting character (default for CSV output).</p>
<p>-q-,--no-quote <br/> Do not quote the strings containing separators, <br/> replace separators by the --replacement character.</p>

<p>-Q, --always-quote <br/> Always quote the values even if they do not contain separators</p>
<p>-Q-,--not-always-quote <br/> Quote the values only if they contain separators (default)</p>
<p>-D, --dos-newlines</p>
<p>-M, --mac-newlines</p>
<p>-U, --unix-newlines <br/> Set new line convention to DOS, MAC or Unix (default) <br/> Same as --group-separator with an appropriate string</p>
<p> <br/> (e.g. --dos-newlines in bash is --group-sep $''$'0)</p>

<p>--tsv-output, --csv-output, --adt-output <br/> Set separators for the TSV, CSV or ADT <br/> (ASCII delimited text, using ASCII GS, RS and US chars) <br/> output. Default is TSV output.</p>
<p>--filename <br/> Print filename in the output.</p>
<p>--no-filename <br/> Don't print filename in the output (default).</p>

<p>--datablock-name, --dataname <br/> Print data block names in the output (default).</p>
<p>--no-datablock-name, --no-dataname <br/> Do not print data block names in the output.</p>

<p>-d, --debug <br/> Print internal program data structures for debugging.</p>

<p>--version <br/> Print program version (SVN Id) and exit.</p>
<p>--help <br/> Print short usage message (this message) and exit.</p>
 <h2>REPORTING BUGS</h2>
<p>Report cifvalues bugs using e-mail: cod-bugs@ibt.lt</p>
