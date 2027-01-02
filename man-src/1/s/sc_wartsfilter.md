---
title: "sc_wartsfilter(1)"
name: "sc_wartsfilter"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sc_wartsfilter/"
description: "sc_wartsfilter – select specific records from a warts file"
---

<p><code>sc_wartsfilter</code> – select specific records from a warts file</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>sc_wartsfilter</code></td> <td>[<code>-a</code> <var>address</var>] [<code>-i</code> <var>input-file</var>] [<code>-o</code> <var>output-file</var>] [<code>-O</code> <var>option</var>] [<code>-t</code> <var>record-type</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <code>sc_wartsfilter</code> utility selects specific records from warts(5) input, and outputs those records. The supported options to <code>sc_wartsfilter</code> are as follows:</p>
<dl> 
<dt><code>-a</code> <var>address</var></dt> 
<dd>specifies an address or prefix of interest.</dd> 
<dt><code>-i</code> <var>input-file</var></dt> 
<dd>specifies the input warts file to process.</dd> 
<dt><code>-o</code> <var>output-file</var></dt> 
<dd>specifies the output warts file to write records to.</dd> 
<dt><code>-O</code> <var>option</var></dt> 
<dd>allows the behavior of <code>sc_wartsfilter</code> to be further tailored. The current choices for this option are: <ul> <li><b>check-hops:</b> Check if an address of an intermediate hop in a trace or tracelb object matches.</li> </ul> </dd> 
<dt><code>-t</code> <var>record-type</var></dt> 
<dd>specifies a record type of interest. The current choices for this option are: <ul> <li><b>dealias</b></li> <li><b>ping</b></li> <li><b>tbit</b></li> <li><b>trace</b></li> <li><b>tracelb</b></li> </ul> </dd>
</dl> <h2>EXAMPLES</h2>
<p>The command:</p>
<p>sc_wartsfilter -i input.warts -o output.warts -a 192.0.2.5</p>
<p>outputs all warts records with a destination address 192.0.2.5 from input.warts into output.warts.</p>
<p>The command:</p>
<p>sc_wartsfilter -i input.warts -o output.warts -a 2001:db8::/32</p>
<p>outputs all warts records with a destination address within the 2001:db8::/32 prefix into output.warts.</p>
<p>The command:</p>
<p>gzcat input.warts.gz | sc_wartsfilter -t ping | sc_warts2json</p>
<p>selects all ping records from a decompressed input file and and pipes them to sc_warts2json.</p> <h2>SEE ALSO</h2>
<p>scamper(1), sc_warts2json(1), sc_wartsdump(1), warts(5)</p> <h2>AUTHORS</h2>
<p><code>sc_wartsfilter</code> was written by Matthew Luckie.</p>
