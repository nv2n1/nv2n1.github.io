---
title: "cifparse(1)"
name: "cifparse"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cifparse/"
description: "cifparse – parse CIF file(s), check syntax, and optionally output pretty-printed data."
---

<p>cifparse – parse CIF file(s), check syntax, and optionally output pretty-printed data.</p>
 <h2>SYNOPSIS</h2>
<p>src/components/codcif/cifparse --options &lt; input.cif</p><p>src/components/codcif/cifparse --options input.cif</p><p>src/components/codcif/cifparse --options input1.cif input2.cif inputs*.cif</p><h2>DESCRIPTION</h2>
<p>Parse CIF file(s), check syntax, and optionally output pretty-printed data.</p>
 <h2>OPTIONS</h2>
<p>-c, --compile-only <br/> Only compile the CIF (check syntax). Prints out <br/> the filename and 'OK' or 'FAILED' to STDOUT, along <br/> with error messages to STDERR.</p>

<p>-f, --fix-syntax <br/> Attempt to fix some errors in inputs CIF files, such as <br/> missing data_ headers or unterminated quoted strings.</p>

<p>-f-, --dont-fix-syntax <br/> Do not attempt to fix syntax errors in input CIF files.</p>

<p>-p, --print <br/> Print out data in CIF format (a kind of CIF pretty-printer).</p>

<p>-d, --debug lex,yacc <br/> Specify one or several (comma-separated) debugging options.</p>
<p> <br/> Currently supported debugging options are: <br/> dump <br/> Dump internal data structures for inspection. <br/> lex <br/> Switch on (F)LEX token printout. <br/> yacc <br/> Ask YACC/BISON to report which rules they reduce. <br/> yylval <br/> Print out YACC/BISON's yylval. <br/> text <br/> Dump the perceived input file text. <br/> code <br/> Dump intermediate CIF code representation.</p>

<p>-l, --line-length-limit 80 <br/> Set the maximum line length for --report-long checks.</p>

<p>-w, --dataname-length-limit 74 <br/> Set the maximum tag length for --report-long checks.</p>

<p>-q, --quiet <br/> Be quiet, only output error messages and data.</p>
<p>-q-, --no-quiet, --verbose <br/> Produce verbose output of the parsing process.</p>

<p>-r, --report-long-items <br/> Report CIF items (lines, data names) that are longer <br/> than mandated by the standard.</p>
<p>-r-, --do-not-report-long-items <br/> Ignore long items in CIF, process all data.</p>

<p>-s, --suppress-errors <br/> Suppress error messages from the parser.</p>
<p>-s-, --do-not-suppress-errors <br/> Print parser messages to STDERR (default).</p>

<p>-M, --dump-messages <br/> Do not use accumulated CIF messages (default).</p>
<p>-M-, --do-not-dump-messages <br/> Dump accumulated message texts from the CIF object.</p>

<p>-u, --unfold-lines <br/> Unfold long lines (default).</p>
<p>-u-, --do-not-unfold-lines <br/> Leave folded lines as they are.</p>

<p>--version <br/> Print program version (SVN Id) and exit.</p>
<p>--help <br/> Print short usage message (this message) and exit.</p>
 <h2>REPORTING BUGS</h2>
<p>Report cifparse bugs using e-mail: cod-bugs@ibt.lt</p>
