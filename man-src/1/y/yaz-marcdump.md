---
title: "yaz-marcdump(1)"
name: "yaz-marcdump"
section: "1"
letter: "y"
url: "/docs/linux/man/1-yaz-marcdump/"
description: "yaz-marcdump – MARC record dump utility"
---

<p>yaz-marcdump – MARC record dump utility</p> <h2>SYNOPSIS</h2>
<pre><code>yaz-marcdump [-i format] [-o format] [-f from] [-t to] [-l spec] [-c cfile] [-s prefix] [-C size] [-O offset] [-L limit] [-n] [-p] [-r] [-v] [-V] [file...]</code></pre><h2>DESCRIPTION</h2>
<p><b>yaz-marcdump</b> reads MARC records from one or more files. It parses each record and supports output in line-format, ISO2709, <b>MARCXML</b>[1], <b>MARC-in-JSON</b>[2], <b>MarcXchange</b>[3] as well as Hex output.</p>
<p>This utility parses records ISO2709(raw MARC), line format, MARC-in-JSON format as well as XML if that is structured as MARCXML/MarcXchange.</p>
<p>MARC-in-JSON encoding/decoding is supported in YAZ 5.0.5 and later.</p>

<p><br/>
<b>Note</b>
</p><p>As of YAZ 2.1.18, OAI-MARC is no longer supported. OAI-MARC is deprecated. Use MARCXML instead.</p>
 <p>By default, each record is written to standard output in a line format with newline for each field, $x for each sub-field x. The output format may be changed with option -o,</p>
<p><b>yaz-marcdump</b> can also be requested to perform character set conversion of each record.</p> <h2>OPTIONS</h2>
<p>-i <i>format</i></p>
<p>Specifies input format. Must be one of marcxml, marc (ISO2709), marcxchange (ISO25577), line (line mode MARC), turbomarc (Turbo MARC), or json (MARC-in-JSON).</p>
<p>-o <i>format</i></p>
<p>Specifies output format. Must be one of marcxml, marc (ISO2709), marcxchange (ISO25577), line (line mode MARC), turbomarc (Turbo MARC), or json (MARC-in-JSON).</p>
<p>-f <i>from</i></p>
<p>Specify the character set of the input MARC record. Should be used in conjunction with option -t. Refer to the yaz-iconv man page for supported character sets.</p>
<p>-t <i>to</i></p>
<p>Specify the character set of the output. Should be used in conjunction with option -f. Refer to the yaz-iconv man page for supported character sets.</p>
<p>-l <i>leaderspec</i></p>
<p>Specify a simple modification string for MARC leader. The <i>leaderspec</i> is a list of pos=value pairs, where pos is an integer offset (0 - 23) for leader. Value is either a quoted string or an integer (character value in decimal). Pairs are comma separated. For example, to set leader at offset 9 to a, use 9='a'.</p>
<p>-s <i>prefix</i></p>
<p>Writes a chunk of records to a separate file with prefix given, i.e. splits a record batch into files with only at most &quot;chunk&quot; ISO2709 records per file. By default chunk is 1 (one record per file). See option -C.</p>
<p>-C <i>chunksize</i></p>
<p>Specifies chunk size; to be used conjunction with option -s.</p>
<p>-O <i>offset</i></p>
<p>Integer offset for at what position records whould be written. 0=first record, 1=second, .. With -L option, this allows a specific range of records to be processed.</p>
<p>-L <i>limit</i></p>
<p>Integer limit for how many records should at most be written. With -O option, this allows a specific range of records to be processed.</p>
<p>-p</p>
<p>Makes yaz-marcdump print record number and input file offset of each record read.</p>
<p>-n</p>
<p>MARC output is omitted so that MARC input is only checked.</p>
<p>-r</p>
<p>Writes to stderr a summary about number of records read by yaz-marcdump.</p>
<p>-v</p>
<p>Writes more information about the parsing process. Useful if you have ill-formatted ISO2709 records as input.</p>
<p>-V</p>
<p>Prints YAZ version.</p> <h2>EXAMPLES</h2>
<p>The following command converts MARC21/USMARC in MARC-8 encoding to MARC21/USMARC in UTF-8 encoding. Leader offset 9 is set to 'a'. Both input and output records are ISO2709 encoded.</p>
 <pre>    yaz-marcdump -f MARC-8 -t UTF-8 -o marc -l 9=97 marc21.raw &gt;marc21.utf8.raw
   </pre> <p>The same records may be converted to MARCXML instead in UTF-8:</p>
 <pre>    yaz-marcdump -f MARC-8 -t UTF-8 -o marcxml marc21.raw &gt;marcxml.xml
   </pre> <p>Turbo MARC is a compact XML notation with same semantics as MARCXML, but which allows for faster processing via XSLT. In order to generate Turbo MARC records encoded in UTF-8 from MARC21 (ISO), one could use:</p>
 <pre>    yaz-marcdump -f MARC8 -t UTF8 -o turbomarc -i marc marc21.raw &gt;out.xml
   </pre>  <h2>FILES</h2>
<p><i>prefix</i>/bin/yaz-marcdump</p>
<p><i>prefix</i>/include/yaz/marcdisp.h</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-yaz/">yaz</a></b>(7)</p>
<p><b>yaz-iconv</b>(1)</p> <h2>AUTHORS</h2>
<p><b>Index Data</b></p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>MARCXML</dd>
</dl>
<p>https://loc.gov/standards/marcxml/</p>
<dl> 
<dt> 2.</dt> 
<dd>MARC-in-JSON</dd>
</dl>
<p>https://rossfsinger.com/blog/2010/09/a-proposal-to-serialize-marc-in-json/</p>
<dl> 
<dt> 3.</dt> 
<dd>MarcXchange</dd>
</dl>
<p>https://loc.gov/standards/iso25577/</p>
