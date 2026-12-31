---

title: "mewencode(1)"
name: "mewencode"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mewencode/"
description: "mewencode, mewdecode, mewcat – MIME encoder/decoder"
---

<p><b>mewencode</b>, <b>mewdecode</b>, <b>mewcat</b> - MIME encoder/decoder</p> <h2>SYNOPSIS</h2>
<p>mewencode [-options] [infile [outfile]]</p><p>mewdecode [-options] [infile [outfile]]</p><p>mewcat [-options] [infile]</p><h2>DESCRIPTION</h2>
<p>The <b>mewencode</b> utility encode/decode MIME objects.</p>
<p>The options are as follows:</p>
<dl> 
<dt><b>-e</b></dt> 
<dd>Encoding.</dd> 
<dt><b>-d</b></dt> 
<dd>Decoding.</dd> 
<dt><b>-8</b></dt> 
<dd>See if any 8bit characters are contained.</dd> 
<dt><b>-b</b></dt> 
<dd>MIME base64 en/decoding.</dd> 
<dt><b>-q</b></dt> 
<dd>MIME quoted-printable en/decoding.</dd> 
<dt><b>-g</b></dt> 
<dd>MIME gzip64 en/decoding(not yet specified in RFC).</dd> 
<dt><b>-z</b></dt> 
<dd>The same as -g.</dd> 
<dt><b>-u</b></dt> 
<dd>Uudecoding.</dd> 
<dt><b>-l</b><i> length</i></dt> 
<dd>Line <i>length</i> into which base64/quoted-printable/gzip64 encoding truncate.</dd> 
<dt><b>-t</b></dt> 
<dd>On base64/gzip64 encoding, local newline is treated as CRLF. On base/gzip64 decoding, any newline is translated into local newline. Specify this option only when the input is a line based object(e.g. Content-Type: is text/plain or application/postscript).</dd> 
<dt><b>-h</b></dt> 
<dd>Display this help message.</dd> 
<dt><b>-v</b></dt> 
<dd>Display the version.</dd>
</dl>
