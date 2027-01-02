---
title: "canlock-hfp(1)"
name: "canlock-hfp"
section: "1"
letter: "c"
url: "/docs/linux/man/1-canlock-hfp/"
description: "canlock-hfp – CLI frontend for libcanlock library"
---

<p>canlock-hfp – CLI frontend for libcanlock library</p> <h2>SYNOPSIS</h2>
<p>canlock-hfp -h | -v</p><p>canlock-hfp [-d] [-n]</p><h2>DESCRIPTION</h2>
<p>Header Field Parser (hfp) for RFC 8315 conformant header fields.</p>
<p>The header field is read from stdin.</p>
<p>The input data must be an unfolded &quot;Cancel-Lock&quot; or &quot;Cancel-Key&quot; header field without line break at the end. The utility <b>canlock-mhp</b>(1) can be used to extract the field from an article.</p>
<p>If such a header field is found, it is parsed according to the syntax defined in RFC 8315. If valid c-lock or c-key (respectively) elements are found, they are printed to stdout with SP (Space) as delimiter.</p>
<p>Note: Additional formatting output is printed on stderr to make the output more human readable on a terminal. Redirect stderr to /dev/null if this is not wanted.</p> <h2>OPTIONS</h2>
<p>The following options are supported:</p>
<dl> 
<dt><b>-d</b></dt> 
<dd>Enable debug mode (messages are printed to stderr).</dd> 
<dt><b>-h</b></dt> 
<dd>Print help message, then exit.</dd> 
<dt><b>-n</b></dt> 
<dd>Prepend the data on stdout with the header field name (including the colon) and a SP (Space) delimiter.</dd> 
<dt><b>-v</b></dt> 
<dd>Print version and compile time options, then exit.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>Zero on success or regular exit respectively. <br/> All other values indicate an error.</p> <h2>AUTHORS</h2>
<p>Michael Baeuerle</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;mailto:michael.baeuerle@gmx.net&gt;.</p> <h2>STANDARDS</h2>
<p><b>canlock-hfp</b> tries to comply with the following standards:</p>
<p>RFC 8315</p> <h2>SEE ALSO</h2>
<p><b>canlock-mhp</b>(1), <b>canlock</b>(1)</p>
