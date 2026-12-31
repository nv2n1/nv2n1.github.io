---

title: "dmtxquery(1)"
name: "dmtxquery"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dmtxquery/"
description: "dmtxquery – extract information from dmtxread output"
---

<p>dmtxquery – extract information from dmtxread output</p> <h2>SYNOPSIS</h2>
<pre><code>dmtxquery PROPERTY [OPTION]... [FILE]...</code></pre><h2>DESCRIPTION</h2>
<p>dmtxquery extracts information from the XML output from dmtxread for individual or grouped barcode scan results.</p> <h2>PROPERTY</h2>
<p>barcode.count count of all barcodes found in image</p>
<p>barcode.<b>N</b>.<b>BPROP</b> print BPROP property of Nth barcode</p>
<p>message.count count of all messages found in image</p>
<p>message.<b>N</b>.<b>MPROP</b> print MPROP property of Nth message</p>
<p>message.<b>N</b>.barcode.count count of all barcodes in Nth message</p>
<p>message.<b>N</b>.barcode.<b>M</b> Mth barcode of Nth message, print all</p>
<p>message.<b>N</b>.barcode.<b>M</b>.<b>BPROP</b> Mth barcode of Nth message, print BPROP</p>
<p><b>BPROP</b> barcode properties: <br/> message message_number message_position <br/> matrix_size data_codewords error_codewords <br/> rotation data_regions_count interleaved_blocks</p>
<p><b>MPROP</b> message properties: <br/> message data_codeword error_codeword</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print program version information.</dd> 
<dt><b>--help</b></dt> 
<dd>Display this help message and quit.</dd>
</dl> <h2>STANDARDS</h2>
<p>ISO/IEC 16022:2000</p>
<p>ANSI/AIM BC11 ISS</p> <h2>BUGS</h2>
<p>Email bug reports to <i>mike@dragonflylogic.com</i></p> <h2>AUTHOR</h2>
<p>Copyright (C) 2008, 2009 Mike Laughton</p>
