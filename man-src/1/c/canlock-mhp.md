---
title: "canlock-mhp(1)"
name: "canlock-mhp"
section: "1"
letter: "c"
url: "/docs/linux/man/1-canlock-mhp/"
description: "canlock-mhp – CLI frontend for libcanlock library"
---

<p>canlock-mhp – CLI frontend for libcanlock library</p> <h2>SYNOPSIS</h2>
<p>canlock-mhp -h | -v</p><p>canlock-mhp -f fieldname</p><h2>DESCRIPTION</h2>
<p>Message Header Parser (mhp) for RFC5536 conformant Netnews articles.</p>
<p>The name of a single header field must be specified with the -f option.</p>
<p>The message in canonical format (with US-ASCII encoded CRLF line breaks) is read from stdin. If the message is in some local format (e.g. EBCDIC encoded or with LF line breaks), it must be converted to canonical format before it can be used as input.</p>
<p>The input data may be a naked header without message body, but the empty line separator after the header must always be present. The syntax of the extracted header field is not checked beyond the folding. The rest of the message need not be fully RFC5536 conformant too, as long as all header fields start on new lines (and are correctly folded, so that there is no ambiguity). Common syntax errors (like 8-bit characters in the header) are ignored.</p>
<p>If the specified header field is found, it is extracted, unfolded and printed to stdout (without trailing line break).</p>
<p>If there are multiple header fields with the specified name, the first one is used.</p> <h2>OPTIONS</h2>
<p>The following options are supported:</p>
<dl> 
<dt><b>-f</b><i> fieldname</i></dt> 
<dd>Specify the header field name to search for (without the colon).</dd> 
<dt><b>-h</b></dt> 
<dd>Print help message, then exit.</dd> 
<dt><b>-v</b></dt> 
<dd>Print version and compile time options, then exit.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>Zero on success or regular exit respectively. <br/> All other values indicate an error.</p> <h2>AUTHORS</h2>
<p>Michael Baeuerle</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;mailto:michael.baeuerle@gmx.net&gt;.</p> <h2>STANDARDS</h2>
<p><b>canlock-mhp</b> tries to comply with the following standards:</p>
<p>RFC 5536</p> <h2>SEE ALSO</h2>
<p><b>canlock-hfp</b>(1), <b>canlock</b>(1)</p>
