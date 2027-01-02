---
title: "img2cif(1)"
name: "img2cif"
section: "1"
letter: "i"
url: "/docs/linux/man/1-img2cif/"
description: "img2cif – filter to convert detector images to CBF format"
---

<p>img2cif – filter to convert detector images to CBF format</p> <h2>SYNOPSIS</h2>
<pre><code>img2cif [options] files...</code></pre><h2>DESCRIPTION</h2>
<p><b>img2cif</b> is a program that converts an image file from a MAR180, MAR300, MAR345 or ADSC CCD detector to CBF format. In addition, <b>img2cif</b> includes code to process files from stdin and to stdout, so the program can be used in a pipe.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-i</b><i> input_image</i></dt> 
<dd>(default: stdin) the input_image file in MAR300, MAR345 or ADSC CCD detector format is given. If no input_image file is specified or is given as &quot;-&quot;, an image is copied from stdin to a temporary file.</dd> 
<dt><b>-o</b><i> output_cif</i></dt> 
<dd>(default: stdout) the output cif (if base64 or quoted-printable encoding is used) or cbf (if no encoding is used). if no output_cif is specified or is given as &quot;-&quot;, the output is written to stdout</dd> 
<dt><b>-c</b><i> compression_scheme</i></dt> 
<dd>(packed, canonical or none, default packed)</dd> 
<dt><b>-m</b><i> [no]headers</i></dt> 
<dd>(default headers for cifs, noheaders for cbfs) selects MIME (N. Freed, N. Borenstein, RFC 2045, November 1996) headers within binary data value text fields.</dd> 
<dt><b>-d</b><i> [no]digest</i></dt> 
<dd>(default md5 digest [R. Rivest, RFC 1321, April 1992 using&quot;RSA Data Security, Inc. MD5 Message-Digest Algorithm&quot;] when MIME headers are selected)</dd> 
<dt><b>-e</b><i> encoding</i></dt> 
<dd>(base64, quoted-printable, decimal, hexadecimal, octal or none, default: base64) specifies one of the standard MIME encodings (base64 or quoted-printable) or a non-standard decimal, hexamdecimal or octal encoding for an ascii cif or &quot;none&quot; for a binary cbf</dd> 
<dt><b>-b</b><i> direction</i></dt> 
<dd>(forward or backwards, default: natural direction) specifies the direction of mapping of bytes into words for decimal, hexadecimal or octal output, marked by '&gt;' for forward or '&lt;' for backwards as the second character of each line of output, and in '#' comment lines.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>convert_image</b>(1), <b>cif2cbf</b>(1), <b>makecbf</b>(1).</p>
 <h2>AUTHOR</h2>
<p><b>img2cif</b> was written by Herbert J. Bernstein.</p>
<p>This manual page was written by Morten Kjeldgaard &lt;mok@bioxray.au.dk&gt;, for the Debian project (but may be used by others).</p>
