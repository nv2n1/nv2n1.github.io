---
title: "cif2cbf(1)"
name: "cif2cbf"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cif2cbf/"
description: "cif2cbf – convert a CIF to a CBF file"
---

<p>cif2cbf – convert a CIF to a CBF file</p> <h2>SYNOPSIS</h2>
<pre><code>cif2cbf [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>cif2cbf</b> is a program that accepts either a CIF or a CBF as input and outputs a CBF file.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-i</b><i> input_cif</i></dt> 
<dd>(default: stdin) the input file in CIF or CBF format. If input_cif is not specified or is given as &quot;-&quot;, it is copied from stdin to a temporary file.</dd> 
<dt><b>-o</b><i> output_cbf</i></dt> 
<dd>(default: stdout) the output cif (if base64 or quoted-printable encoding is used) or cbf (if no encoding is used). if no output_cif is specified or is given as &quot;-&quot;, the output is written to stdout if the output_cbf is /dev/null, no output is written.</dd>
</dl>
<p>The remaining options specify the characteristics of the output cbf. The characteristics of the input cif are derived from context.</p>
<dl> 
<dt><b>-c</b><i> compression_scheme</i></dt> 
<dd>(packed, canonical, byte_offset, v2packed, flatpacked or none, default packed)</dd> 
<dt><b>-m</b><i> [no]headers</i></dt> 
<dd>(default headers for cifs, noheaders for cbfs) selects MIME (N. Freed, N. Borenstein, RFC 2045, November 1996) headers within binary data value text fields.</dd> 
<dt><b>-d</b><i> [no]digest</i></dt> 
<dd>(default md5 digest [R. Rivest, RFC 1321, April 1992 using&quot;RSA Data Security, Inc. MD5 Message-Digest Algorithm&quot;] when MIME headers are selected)</dd> 
<dt><b>-e</b><i> encoding</i></dt> 
<dd>(base64, quoted-printable or none, default base64) specifies one of the standard MIME encodings for an ascii cif or &quot;none&quot; for a binary cbf</dd> 
<dt><b>-b</b><i> byte_order</i></dt> 
<dd>(forward or backwards, default forward (1234) on little-endian machines, backwards (4321) on big-endian machines</dd> 
<dt><b>-p</b><i> K_of_padding</i></dt> 
<dd>(0, 1, 2, 4) for no padding after binary data 1023, 2047 or 4095 bytes of padding after binary data</dd> 
<dt><b>-v</b><i> dictionary</i></dt> 
<dd>specifies a dictionary to be used to validate the input cif and to apply aliases to the output cif. This option may be specified multiple times, with dictionaries layered in the order given.</dd> 
<dt><b>-w</b></dt> 
<dd>process wide (2048 character) lines  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>convert_image</b>(1), <b>img2cif</b>(1), <b>makecbf</b>(1).</p>
 <h2>AUTHOR</h2>
<p><b>cif2cbf</b> was written by Herbert J. Bernstein.</p>
<p>This manual page was written by Morten Kjeldgaard &lt;mok@bioxray.au.dk&gt;, for the Debian project (but may be used by others).</p>
