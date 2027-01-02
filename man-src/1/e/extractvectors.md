---
title: "extractvectors(1)"
name: "extractvectors"
section: "1"
letter: "e"
url: "/docs/linux/man/1-extractvectors/"
description: "extractvectors – Vector Extraction Tool for OMNeT++ Vector Files"
---

<p><code>extractvectors</code> – Vector Extraction Tool for OMNeT++ Vector Files</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>extractvectors</code></td> <td>[Input File] [Output File] [Vector Name Prefix] [...] <code>-quiet</code></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>extractvectors</code> is an extraction tool for vectors written by OMNeT++ to a data table. ExtractVectors supports on-the-fly BZip2 decompression and compression.</p> <h2>ARGUMENTS</h2>
<p>The following arguments may be provided:</p>
<dl> 
<dt>Input File</dt> 
<dd>The name of the input vector file.</dd> 
<dt>Output File</dt> 
<dd>The name of the output data table to be created.</dd> 
<dt>Vector Name Prefix</dt> 
<dd>Name prefix of vectors to be extracted. Multiple vector name prefixes may be specified. If no name prefix is given, all vectors will be extracted.</dd> 
<dt><code>-quiet</code></dt> 
<dd>Do not print verbose status information.</dd>
</dl> <h2>EXAMPLE</h2>
<p>Consider an OMNeT++ vector file containing the vectors &quot;Slow Start Threshold &lt;assoc&gt;:&lt;path&gt;&quot; and &quot;Congestion Window &lt;assoc&gt;:&lt;path&gt;&quot;, contained with a lot of other vectors in the BZip2-compressed vector file results.vec.bz2. ExtractVectors can be used to extract all vectors beginning with &quot;Slow Start Threshold&quot; or &quot;Congestion Window&quot; into a BZip2-compressed data table results.data.bz2 by the following command: <br/> extractvectors results.vec.bz2 results.data.bz2 \ <br/> &quot;Slow Start Threshold&quot; \ <br/> &quot;Congestion Window&quot; <br/> For each vector entry, an output line containing time (Time), event number (Event), object name (Object), vector name (Vector) and the vector value (Value) will be created. <br/> Example: <br/> Time Event Object Vector Value <br/> 0.003672 174 &quot;net.client[0].sctp&quot; &quot;Slow Start Threshold 2:Total&quot; 10000000 <br/> 0.003672 174 &quot;net.client[0].sctp&quot; &quot;Slow Start Threshold 2:Total&quot; 10000000 <br/> 0.003672 174 &quot;net.client[0].sctp&quot; &quot;Congestion Window 2:Total&quot; 4380 <br/> 0.003672 174 &quot;net.client[0].sctp&quot; &quot;Congestion Window 2:Total&quot; 8760 <br/> 0.003913 238 &quot;net.server[0].sctp&quot; &quot;Slow Start Threshold 4:Total&quot; 10000000 <br/> 0.003913 238 &quot;net.server[0].sctp&quot; &quot;Slow Start Threshold 4:Total&quot; 10000000 <br/> 0.003913 238 &quot;net.server[0].sctp&quot; &quot;Congestion Window 4:Total&quot; 3000 <br/> 0.003913 238 &quot;net.server[0].sctp&quot; &quot;Congestion Window 4:Total&quot; 6000</p> <h2>AUTHORS</h2>
<p>Thomas Dreibholz <br/> https://www.nntb.no/~dreibh/omnetpp <br/> mailto://thomas.dreibholz@gmail.com</p>
