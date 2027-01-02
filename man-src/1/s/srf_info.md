---
title: "srf_info(1)"
name: "srf_info"
section: "1"
letter: "s"
url: "/docs/linux/man/1-srf_info/"
description: "srf_info – Lists information about the contents of an SRF file"
---

<p><b>srf_info</b> - Lists information about the contents of an SRF file</p>
 <h2>SYNOPSIS</h2>
<pre><code>srf_info [-l bitmap] srf_archive ...</code></pre><h2>DESCRIPTION</h2>
<p><b>srf_info</b> lists some simple frequency metrics on the contents of an SRF file, both in terms of how many traces there are and the sort of data held within them.</p>
<p>For efficiencies sake some control is given over which statistics to gather and display. This is controlled by the <i>-l</i> level parameter. The value is the summation of one or more of the following values, representing the data to display.</p>

<dl> 
<dt>1</dt> 
<dd>Count of good/bad reads.</dd> 
<dt>2</dt> 
<dd>Counts and compressed size for selected chunk types.</dd> 
<dt>4</dt> 
<dd>Trace count and trace name prefix for each trace_header.</dd> 
<dt>8</dt> 
<dd>Base count.  </dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-l</b> bitmap</dt> 
<dd>Controls which statistics to gather and display. Bitmap is a value from 0 to 15 (1+2+4+8) as described in the DESCRIPTION section above.  </dd>
</dl> <h2>EXAMPLES</h2>
<p>To count the total number of good and bad reads along with a break down of trace names per SRF data-block-header we would use bitmap values 1 and 4 combined.</p>

<pre>    srf_info -l 5 foo.srf</pre>

<p>To count the total number of reads for all srf files in a directory.</p>

<pre>    srf_info -l 1 *.srf</pre>
 <h2>AUTHOR</h2>
<p>Steven Leonard, Wellcome Trust Sanger Institute</p>
