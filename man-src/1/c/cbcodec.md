---

title: "cbcodec(1)"
name: "cbcodec"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cbcodec/"
description: "cbcodec – popular encoders and decoders"
---

<p>cbcodec – popular encoders and decoders</p> <h2>SYNOPSIS</h2>
<pre><code>cbcodec url [-d] [-br] [-rs base target] [-l] [-e expr] [file]
cbcodec base [-d] [-l] [-c num] [-e expr] [file]
cbcodec quote [-d] [-l] [-c num] [-e expr] [file]
cbcodec mime [-d] [-hd] [-bd] [-part num] [-l] [-ec code] [-qp] [-dc] [-e expr] [file]
cbcodec csv [-d] [-t] [-l] [-e expr] [-html] [file]
cbcodec xml [-d] [-p] [-l] [-e expr] [-tsv] [file]
cbcodec zlib [-d] [-gz] [-crc] [file]
cbcodec lzo [-d] [file]
cbcodec bzip [-d] [file]
cbcodec iconv [-ic code] [-oc code] [-ol ltype] [-cn] [-wc] [-um] [file]
cbcodec date [-wf] [-rf] [-utc] [str]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>cbcodec</b> commands.</p>
<p><b>cbcodec</b> is a tool to use encoding and decoding features provided by Cabin. This command is used in the above format. <i>file</i> specifies a input file. If it is omitted, the standard input is read.</p> <h2>OPTIONS</h2>
<p>A summary of options is included below. For a complete description, see the file:///usr/share/doc/qdbm-doc/spex.html#cabincli.</p>
<dl> 
<dt><b>-d</b></dt> 
<dd>perform decoding (unescaping), not encoding (escaping).</dd> 
<dt><b>-br</b></dt> 
<dd>break up URL into elements.</dd> 
<dt><b>-rs</b></dt> 
<dd>resolve relative URL.</dd> 
<dt><b>-l</b></dt> 
<dd>output the tailing newline.</dd> 
<dt><b>-e </b><i>expr</i></dt> 
<dd>specify input data directly.</dd> 
<dt><b>-c </b><i>num</i></dt> 
<dd>limit the number of columns of the encoded data.</dd> 
<dt><b>-hd</b></dt> 
<dd>parse MIME and extract headers in TSV format.</dd> 
<dt><b>-bd</b></dt> 
<dd>parse MIME and extract the body.</dd> 
<dt><b>-part </b><i>num</i></dt> 
<dd>parse MIME and extract a part.</dd> 
<dt><b>-ec </b><i>code</i></dt> 
<dd>specify the input encoding, which is UTF-8 by default.</dd> 
<dt><b>-qp</b></dt> 
<dd>use quoted-printable encoding, which is Base64 by default.</dd> 
<dt><b>-dc</b></dt> 
<dd>output the encoding name instead of the result string when decoding.</dd> 
<dt><b>-t</b></dt> 
<dd>parse CSV. Convert the data into TSV. Tab and new-line in a cell are deleted.</dd> 
<dt><b>-html</b></dt> 
<dd>parse CSV. Convert the data into HTML.</dd> 
<dt><b>-p</b></dt> 
<dd>parse XML. Show tags and text sections with dividing headers.</dd> 
<dt><b>-tsv</b></dt> 
<dd>parse XML. Show the result in TSV format. Characters of tabs and new-lines are URL-encoded.</dd> 
<dt><b>-gz</b></dt> 
<dd>use GZIP format.</dd> 
<dt><b>-crc</b></dt> 
<dd>output the CRC32 checksum as hexadecimal and big endian.</dd> 
<dt><b>-ic </b><i>code</i></dt> 
<dd>specify the input encoding, which is detected automatically by default.</dd> 
<dt><b>-oc </b><i>code</i></dt> 
<dd>specify the output encoding, which is UTF-8 by default.</dd> 
<dt><b>-ol </b><i>ltype</i></dt> 
<dd>convert line feed characters, with `unix'(LF), `dos'(CRLF), and `mac'(CR).</dd> 
<dt><b>-cn</b></dt> 
<dd>detect the input encoding and show its name.</dd> 
<dt><b>-wc</b></dt> 
<dd>count the number of characters of the input string of UTF-8.</dd> 
<dt><b>-um</b></dt> 
<dd>output mappings of UCS-2 characters and C strings of UTF-16BE and UTF-8.</dd> 
<dt><b>-wf</b></dt> 
<dd>output in W3CDTF format.</dd> 
<dt><b>-rf</b></dt> 
<dd>output in RFC 1123 format.</dd> 
<dt><b>-utc</b></dt> 
<dd>output the coordinate universal time.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>qdbm</b>(3), <b>cabin</b>(3).</p> <h2>AUTHOR</h2>
<p>QDBM was written by Mikio Hirabayashi &lt;mikio@fallabs.com&gt;.</p>
<p>This manual page was written by Fumitoshi UKAI &lt;ukai@debian.or.jp&gt;, for the Debian project (but may be used by others).</p>
