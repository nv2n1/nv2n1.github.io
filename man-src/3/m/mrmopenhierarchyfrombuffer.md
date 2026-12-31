---
title: "mrmopenhierarchyfrombuffer(3)"
name: "mrmopenhierarchyfrombuffer"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mrmopenhierarchyfrombuffer/"
description: "MrmOpenHierarchyFromBuffer – Allocates a hierarchy ID and opens a buffer containing a memory image of a UID file \"MrmOpenHierarchyFrom\\%Buffer\" \"uil functions\" \"MrmOpenHierarchyFrom\\%Buffer\""
---

<p><b>MrmOpenHierarchyFromBuffer</b> – Allocates a hierarchy ID and opens a buffer containing a memory image of a UID file &quot;MrmOpenHierarchyFrom\%Buffer&quot; &quot;uil functions&quot; &quot;MrmOpenHierarchyFrom\%Buffer&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Mrm/MrmPublic.h&gt;
Cardinal MrmOpenHierarchyFromBuffer(
unsigned char uid_buffer,
MrmHierarchy *hierarchy_id);</code></pre><h2>DESCRIPTION</h2>
<p><b>MrmOpenHierarchyFromBuffer</b> allows you to specify a buffer containing information from UID files that MRM searches in subsequent fetch operations. This function also allocates a hierarchy ID and initializes the optimized search lists in the hierarchy.</p>
<dl> 
<dt><i>buffer</i></dt> 
<dd>Specifies a stream of bytes containing information from UID files</dd> 
<dt><i>hierarchy_id</i></dt> 
<dd>Returns the search hierarchy ID. The search hierarchy ID identifies the buffer that MRM searches when performing subsequent fetch calls.</dd>
</dl> <h2>RETURN</h2>
<p>This function returns one of the following status return constants: &quot;MrmSUCCESS&quot; &quot;MrmFAILURE&quot;</p>
<dl> 
<dt><b>MrmSUCCESS</b></dt> 
<dd>The function executed successfully.</dd> 
<dt><b>MrmFAILURE</b></dt> 
<dd>The function failed.</dd>
</dl> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-mrmclosehierarchy/">MrmCloseHierarchy</a></b>(3) and <b><a href="/docs/linux/man/3-mrmopenhierarchyperdisplay/">MrmOpenHierarchyPerDisplay</a></b>(3).</p>
