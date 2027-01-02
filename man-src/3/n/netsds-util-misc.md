---
title: "NetSDS::Util::Misc(3)"
name: "netsds-util-misc"
section: "3"
letter: "n"
url: "/docs/linux/man/3-netsds-util-misc/"
description: "NetSDS::Util::Misc – miscelaneous utilities"
---

<p>NetSDS::Util::Misc – miscelaneous utilities</p> <h2>SYNOPSIS</h2>
<pre><code>        use NetSDS::Util::Misc;</code></pre><h2>DESCRIPTION</h2>
<p>&quot;NetSDS::Util::Misc&quot; module contains miscelaneous functions.</p> <h2>EXPORTED FUNCTIONS</h2>
<dl> 
<dt><b>cmp_version($ver1, </b><b>$ver2</b><b>)</b> - compare versions</dt> 
<dd>Funcion comapres two version strings.</dd> 
<dt><b>usage(...)</b> - print &quot;usage&quot; text</dt> 
<dd>This function is wapper to Pod::Usage module printing POD to STDERR.</dd> 
<dt><b>get_cli(...)</b> - get CLI parameters</dt> 
<dd>Return command line arguments</dd> 
<dt><b>make_uuid()</b> - make UUD string</dt> 
<dd>Create upper case UUID string.</dd> 
<dt><b>csv_num($num)</b> - format number for CSV</dt> 
<dd>Parameters: numeric value <p>Returns: CSV formatted</p> </dd> 
<dt><b>format_msisdn($msisdn)</b> - format MSISDN</dt> 
<dd>Parameters: phone number <p>Returns: well formed MSISDN without leading +.</p> </dd>
</dl> <h2>EXAMPLES</h2>
<p>None</p> <h2>BUGS</h2>
<p>None</p> <h2>TODO</h2>
<p>1. Add other encodings support</p> <h2>SEE ALSO</h2>
<p>Pod::Usage, Data::UUID</p> <h2>AUTHORS</h2>
<p>Valentyn Solomko &lt;pere@pere.org.ua&gt;</p>
<p>Michael Bochkaryov &lt;misha@rattler.kiev.ua&gt;</p>
