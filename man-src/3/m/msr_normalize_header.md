---
title: "msr_normalize_header(3)"
name: "msr_normalize_header"
section: "3"
letter: "m"
url: "/docs/linux/man/3-msr_normalize_header/"
description: "msr_normalize_header – Normalize or synchronize the header fields of an MSRecord structure."
---

<p>msr_normalize_header – Normalize or synchronize the header fields of an MSRecord structure.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libmseed.h&gt;
int  msr_normalize_header ( MSRecord *msr, flag verbose);</code></pre><h2>DESCRIPTION</h2>
<p><b>msr_normalize_header</b> updates the SEED structures associated with an MSRecord structure (MSRecord.fsdh and the blockette chain at MSRecord.blkts) with primary values stored at the MSRecord level (e.g. MSRecord.starttime, MSRecord.samprate, etc.).</p>
<p>The long explanation is that certain key values (start time, sample rate, etc.) are duplicated in a given MSRecord structure. For example the start time is stored at both MSRecord.starttime and in the BTIME structure in the FSDH at MSRecord.fsdh. The base values at the MSRecord level (e.g. MSRecord.starttime) are always the primary values. But before the data record can be packed these values must be translated back into the SEED structures. For these duplicated values the <b>msr_normalize_header</b> routine peforms this translation. Normally this routine will be called via internal functions when <b>msr_pack</b> is called, it could also be used to synchronize the header values when they are directly modified.</p>
 <h2>RETURN VALUE</h2>
<p><b>msr_normalize_header</b> returns the header length in bytes on success and -1 on error.</p>
 <h2>SEE ALSO</h2>
<p><b>ms_intro(3)</b>, <b>msr_pack(3)</b> and <b>msr_pack_header(3)</b>.</p>
 <h2>AUTHOR</h2>
<pre>Chad Trabant
IRIS Data Management Center</pre>
