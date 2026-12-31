---

title: "ldns-compare-zones(1)"
name: "ldns-compare-zones"
section: "1"
letter: "l"
url: "/docs/linux/man/1-ldns-compare-zones/"
description: "ldns-compare-zones – read and compare two zonefiles and print differences"
---

<p>ldns-compare-zones – read and compare two zonefiles and print differences</p> <h2>SYNOPSIS</h2>
<pre><code>ldns-compare-zones [-c] [-U] [-u] [-i] [-d] [-Z] [-z] [-s] ZONEFILE1 ZONEFILE2</code></pre><h2>DESCRIPTION</h2>
<p><b>ldns-compare-zones</b> reads two DNS zone files and prints number of differences.</p>
<pre>Output is formatted to:
        +NUM_INS        -NUM_DEL        ~NUM_CHG
Except with the <i>-U</i> or <i>-u</i> option.  Then the output is formatted to:
        +NUM_INS        -NUM_DEL        ~NUM_CHG        =NUM_EQ
</pre>
<p>The major comparison is based on the owner name. If an owner name is present in zonefile 1, but not in zonefile 2, the resource records with this owner name are considered deleted, and counted as NUM_DEL. If an owner name is present in zonefile 2, but not in zonefile 1, the resource records with this owner name are considered inserted, and counted as NUM_INS. If an owner name is present in both, but there is a difference in the amount or content of the records, these are considered changed, and counted as NUM_CHG.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-c</b></dt> 
<dd>Print resource records whose owner names are in both zone files, but with different resource records. (a.k.a. changed)</dd> 
<dt><b>-U</b></dt> 
<dd>From resource records whose owner names are in both zone files, but with different resource records, print the unchanged records too (a.k.a. changed++).</dd> 
<dt><b>-u</b></dt> 
<dd>Print resource records whose owner names are in both zone files, and which resource records are the same. (a.k.a. unchanged)</dd> 
<dt><b>-i</b></dt> 
<dd>Print resource records whose owner names are present only in ZONEFILE2 (a.k.a. inserted)</dd> 
<dt><b>-d</b></dt> 
<dd>Print resource records whose owner names are present only in ZONEFILE1 (a.k.a. deleted)</dd> 
<dt><b>-a</b></dt> 
<dd>Print all changes (except unchanged). Specifying this option is the same as specifying -c -i and -d.</dd> 
<dt><b>-Z</b></dt> 
<dd>exclude ZONEMD records from comparison</dd> 
<dt><b>-z</b></dt> 
<dd>Suppress zone sorting; this option is not recommended; it can cause records to be incorrectly marked as changed, depending of the nature of the changes.</dd> 
<dt><b>-s</b></dt> 
<dd>Do not exclude the SOA record from the comparison. The SOA record may then show up as changed due to a new serial number. Off by default since you may be interested to know if (other zone apex elements) have changed.</dd> 
<dt><b>-e</b></dt> 
<dd>Exit with status code 2 when zones differ.</dd> 
<dt><b>-h</b></dt> 
<dd>Show usage and exit</dd> 
<dt><b>-v</b></dt> 
<dd>Show the version and exit</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Ondřej Surý &lt;ondrej@sury.org&gt; for CZ.NIC, z.s.p.o. (czech domain registry)</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;ondrej@sury.org&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2005 CZ.NIC, z.s.p.o.. This is free software. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
