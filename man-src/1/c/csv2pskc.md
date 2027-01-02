---
title: "csv2pskc(1)"
name: "csv2pskc"
section: "1"
letter: "c"
url: "/docs/linux/man/1-csv2pskc/"
description: "csv2pskc – Convert a CSV file to PSKC"
---

<p>csv2pskc – Convert a CSV file to PSKC</p> <h2>SYNOPSIS</h2>
<pre><code>csv2pskc [options] [&lt;FILE&gt;]</code></pre><h2>DESCRIPTION</h2>
<p><b>csv2pskc</b> reads a CSV file where the first line contains column labels and following lines contain key information for one key per line.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-h, --help</b></dt> 
<dd>Display usage summary.</dd>
</dl><dl> 
<dt><b>-V, --version</b></dt> 
<dd>Display version information.</dd>
</dl><dl> 
<dt><b>-o FILE, --output FILE</b></dt> 
<dd>By default <b>csv2pskc</b> writes a PSKC file to stdout. This option can be used to save to a file instead.</dd>
</dl><dl> 
<dt><b>-c COL,COL,.., --columns COL,COL,..</b></dt> 
<dd>Specify the meaning of the columns in the CSV file. By default the first row of the CSV file is expected to list the names of the columns. <p>Any property of <b>Key</b> instances can be used as well as <b>Policy</b> properties via <b>policy</b>. For example: <b>serial</b>, <b>secret</b>, <b>counter</b>, <b>time_offset</b>, <b>time_interval</b>, <b>interval</b>, <b>time_drift</b>, <b>issuer</b>, <b>manufacturer</b>, <b>response_length</b>, <b>policy.pin_min_length</b>.</p> <p>This option can either specify a list of columns or a COL:KEY mapping where COL refers to the value found in the first line of the CSV file and KEY refers to a property as described above.</p> <p>It is possible to map a single column in the CSV file to multiple PSKC properties (e.g. use of <b>id+serial</b> sets both the ID and device serial number to the value found in that column).</p> </dd>
</dl><dl> 
<dt><b>--skip-rows N</b></dt> 
<dd>By default the first row is treated as a header which contains labels. This option can be used to either skip more row (the first row of the CSV file will still be treated as a header) or to indicate that there is no header row. <p>In the latter case the <b>--columns</b> option is required.</p> </dd>
</dl><dl> 
<dt><b>-x COL=VALUE, --set COL=VALUE</b></dt> 
<dd>Specify properties that are added to all keys in the generated PSKC file. Accepted labels are the same as for the <b>--columns</b> option. <p>This can be useful for setting the <b>issuer</b>, <b>manufacturer</b> or other common properties globally.</p> </dd>
</dl><dl> 
<dt><b>-p PASS/FILE, --password PASS/FILE, --passwd PASS/FILE</b></dt> 
<dd>Encrypt the PSKC file with the specified password. If the argument refers to a file the password is read from the file instead.</dd>
</dl><dl> 
<dt><b>-s KEY/FILE, --secret KEY/FILE</b></dt> 
<dd>A hex encoded encryption key or a file containing the binary key (raw data, not encoded).</dd>
</dl><dl> 
<dt><b>-e ENCODING, --secret-encoding ENCODING</b></dt> 
<dd>Specify the encoding to use for reading key material from the CSV file. By default HEX encoding is used. Valid encodings are: <b>base32</b>, <b>base64</b> or <b>hex</b>.</dd>
</dl><h2>Author</h2>
<p>Arthur de Jong</p> <h2>Copyright</h2>
<p>2014-2025 Arthur de Jong</p>
