---
title: "pskc2csv(1)"
name: "pskc2csv"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pskc2csv/"
description: "pskc2csv – Convert a PSKC file to CSV"
---

<p>pskc2csv – Convert a PSKC file to CSV</p> <h2>SYNOPSIS</h2>
<pre><code>pskc2csv [options] &lt;FILE&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>pskc2csv</b> reads a PSKC file, optionally decrypts any encrypted key material and outputs a CSV file with information from the PSKC file.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-h, --help</b></dt> 
<dd>Display usage summary.</dd>
</dl><dl> 
<dt><b>-V, --version</b></dt> 
<dd>Display version information.</dd>
</dl><dl> 
<dt><b>-o FILE, --output FILE</b></dt> 
<dd>By default <b>pskc2csv</b> writes a CSV file to stdout. This option can be used to save the CSV to a file instead.</dd>
</dl><dl> 
<dt><b>-c COL:LABEL,COL,.., --columns COL:LABEL,COL,..</b></dt> 
<dd>Specify the columns that should be written to the CSV file. Any property of <b>Key</b> instances can be used as well as <b>Policy</b> properties via <b>policy</b>. <p>For example: <b>serial</b>, <b>secret</b>, <b>counter</b>, <b>time_offset</b>, <b>time_interval</b>, <b>interval</b>, <b>time_drift</b>, <b>issuer</b>, <b>manufacturer</b>, <b>response_length</b>, <b>policy.pin_min_length</b>.</p> <p>By default <b>serial,secret,algorithm,response_length,time_interval</b> is used.</p> <p>The column can be followed by an optional label to use in the CSV file in place of the column specification.</p> </dd>
</dl><dl> 
<dt><b>-p PASS/FILE, --password PASS/FILE, --passwd PASS/FILE</b></dt> 
<dd>The password to use for decryption. If the argument refers to a file the password is read from the file instead.</dd>
</dl><dl> 
<dt><b>-s KEY/FILE, --secret KEY/FILE</b></dt> 
<dd>A hex encoded encryption key or a file containing the binary (raw data, not encoded) key.</dd>
</dl><dl> 
<dt><b>-e ENCODING, --secret-encoding ENCODING</b></dt> 
<dd>Specify the encoding to use for writing key material to the CSV file. By default HEX encoding is used. Valid encodings are: <b>base32</b>, <b>base64</b> or <b>hex</b>.</dd>
</dl><h2>Author</h2>
<p>Arthur de Jong</p> <h2>Copyright</h2>
<p>2014-2025 Arthur de Jong</p>
