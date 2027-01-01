---
title: "qprint(1)"
name: "qprint"
section: "1"
letter: "q"
url: "/docs/linux/man/1-qprint/"
description: "qprint – encode / decode file as RFC 1521 MIME Quoted-Printable"
---

<p>qprint – encode / decode file as RFC 1521 MIME Quoted-Printable</p> <h2>SYNOPSIS</h2>
<pre><code>qprint -d|-e [ options ] [ infile [ outfile ] ]</code></pre><h2>DESCRIPTION</h2>
<p>The MIME (Multipurpose Internet Mail Extensions) specification RFC 1521 and successors) defines a mechanism for encoding text consisting primarily of printable ASCII characters, but which may contain characters (for example, accented letters in the ISO 8859 Latin-1 character set) which cannot be encoded as 7-bit ASCII or are non-printable characters which may confuse mail transfer agents.</p>
<p><b>qprint</b> is a command line utility which encodes and decodes files in this format. It can be used within a pipeline as an encoding or decoding filter, and is most commonly used in this manner as part of an automated mail processing system. With appropriate options, <b>qprint</b> can encode pure binary files, but it's a poor choice since it may inflate the size of the file by as much as a factor of three. The Base64 MIME encoding is a better choice for such data.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-b</b>, <b>--binary</b></dt> 
<dd>Treat the input (when encoding) or output (when decoding) file as pure binary, and process end of line sequences as binary data. Encoding and decoding a file with this option preserves the exact sequence of bytes in the input, but does not perform the translation of end of line sequences normally performed by Quoted-Printable encoding.</dd> 
<dt><b>--copyright</b></dt> 
<dd>Print program copyright information.</dd> 
<dt><b>-d</b>, <b>--decode</b></dt> 
<dd>Decodes the input, previously created by <b>qprint</b>, to recover the original input file.</dd> 
<dt><b>-e</b>, <b>--encode</b></dt> 
<dd>Encodes the input into an output text file containing its qprint encoding.</dd> 
<dt><b>-i</b>, <b>--ebcdic</b></dt> 
<dd>Encode ASCII characters for which no equivalent exists in the EBCDIC character set. This renders files more portable when transported to EBCDIC systems.</dd> 
<dt><b>-n</b>, <b>--noerrcheck</b></dt> 
<dd>Suppress error checking when decoding. By default, upon encountering a non white space character which does not belong to the qprint set, or discovering the input file is incorrectly padded to a multiple of four characters, <b>qprint</b> issues an error message and terminates processing with exit status 1. The <b>-n</b> option suppresses even this rudimentary error checking; invalid characters are silently ignored and the output truncated to the last three valid octets if the input is incorrectly padded.</dd> 
<dt><b>-p</b> ,<b>--paranoid</b></dt> 
<dd>Every character in the input file will be encoded as an escape sequence. You must also specify the <b>-b</b> or <b>--binary</b> option if you wish end of line sequences to be escaped as well. This option is a last resort when there's no other way to transmit the file, but an encoding explicitly designed for binary data such as Base64 is a much more economical choice.</dd> 
<dt><b>-u</b>, <b>--help</b></dt> 
<dd>Print how-to-call information.</dd> 
<dt><b>--version</b></dt> 
<dd>Print program version information.</dd>
</dl> <h2>EXIT STATUS</h2>
<p><b>qprint</b> returns status 0 if processing was completed without errors, 1 if an I/O error occurred or errors were detected in decoding a file which indicate it is incorrect or incomplete, and 2 if processing could not be performed at all due, for example, to a nonexistent input file.</p> <h2>FILES</h2>
<p>If no <i>infile</i> is specified or <i>infile</i> is a single ``-'', <b>qprint</b> reads from standard input; if no <i>outfile</i> is given, or <i>outfile</i> is a single ``-'', output is sent to standard output. The input and output are processed strictly serially; consequently <b>qprint</b> may be used in pipelines. The program can process files of any size supported by the system containing text lines of arbitrary length.</p> <h2>BUGS</h2>
<p>Encoding a file with a large percentage of non-ASCII characters may dramatically increase its size. This is inherent in the design of Quoted-Printable encoding.</p>
<p>Please report bugs and documentation errors to <b>bugs@fourmilab.ch</b>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-base64/">base64</a></b>(1), <b><a href="/docs/linux/man/1-uuencode/">uuencode</a></b>(1), RFC1521</p> <h2>AUTHOR</h2> <pre>John Walker
http://www.fourmilab.ch/</pre> <p>This software is in the public domain. Permission to use, copy, modify, and distribute this software and its documentation for any purpose and without fee is hereby granted, without any conditions or restrictions. This software is provided ``as is'' without express or implied warranty.</p>
<p>This is version 1.1 of <b>qprint</b>. The current version of this program may be downloaded from http://www.fourmilab.ch/webtools/qprint.</p>
