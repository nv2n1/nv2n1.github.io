---
title: "SWISS::DTs(3)"
name: "swiss-dts"
section: "3"
letter: "s"
url: "/docs/linux/man/3-swiss-dts/"
description: "SWISS::DTs"
---

<p>SWISS::DTs</p> <h2>Description</h2>
<p><b>SWISS::DTs</b> represents the DT lines within an Swiss-Prot + TrEMBL entry as specified in the user manual http://www.expasy.org/sprot/userman.html .</p> <h2>Inherits from</h2>
<p>SWISS::BaseClass.pm</p> <h2>Attributes</h2>
<dl> 
<dt>&quot;CREATED_date&quot;</dt> 
<dd>Creation date</dd> 
<dt>&quot;ANN_date&quot;</dt> 
<dd>Last annotation update</dd> 
<dt>&quot;SQ_date&quot;</dt> 
<dd>Last Sequence update</dd> 
<dt>&quot;CREATED_rel&quot;</dt> 
<dd>Created for release</dd> 
<dt>&quot;ANN_rel&quot;</dt> 
<dd>Last annotation for release</dd> 
<dt>&quot;SQ_rel&quot;</dt> 
<dd>Last sequence update for release</dd> 
<dt>&quot;ANN_version&quot;</dt> 
<dd>Version number for entry annotation</dd> 
<dt>&quot;SQ_version&quot;</dt> 
<dd>Version number for sequence</dd>
</dl> <h2>Methods</h2> <h3>Standard methods</h3>
<dl> 
<dt>new</dt> 
 
<dt>fromText</dt> 
 
<dt>toText</dt> 
 
<dt>sort</dt> 

</dl> <h3>Writing methods</h3>
<dl> 
<dt>set_Created ($date, $release)</dt> 
 
<dt>set_AnnotationUpdate ($date, $release[, $version])</dt> 
 
<dt>set_SequenceUpdate ($date, $release[, $version])</dt> 

</dl> <h2>TRANSITION</h2>
<p>The format of the DT line will change in early 2004 from:</p>

<pre> DT   01-JUL-1993 (Rel. 26, Created)
 DT   01-JUL-1993 (Rel. 26, Last sequence update)
 DT   28-FEB-2003 (Rel. 41, Last annotation update)
</pre>
<p>to:</p>

<pre> DT   01-JUL-1993, integrated into UniProtKB/Swiss-Prot.
 DT   01-JUL-1993, sequence version 36.
 DT   28-FEB-2003, entry version 54.
</pre>
<p>This module supports both formats. To convert an entry from the old to the new format, do:</p>

<pre> $entry-&gt;DTs-&gt;CREATED_rel(&quot;UniProtKB/Swiss-Prot&quot;);
 $entry-&gt;DTs-&gt;ANN_version(54);
 $entry-&gt;DTs-&gt;SQ_version(36);
</pre>
