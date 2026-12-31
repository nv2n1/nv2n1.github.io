---
title: "mrmclosehierarchy(3)"
name: "mrmclosehierarchy"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mrmclosehierarchy/"
description: "MrmCloseHierarchy – Closes a UID hierarchy \"MrmCloseHierarchy\" \"uil functions\" \"MrmCloseHierarchy\" \"uid hierarchy\""
---

<p><b>MrmCloseHierarchy</b> – Closes a UID hierarchy &quot;MrmCloseHierarchy&quot; &quot;uil functions&quot; &quot;MrmCloseHierarchy&quot; &quot;uid hierarchy&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Mrm/MrmPublic.h&gt;
Cardinal MrmCloseHierarchy(
MrmHierarchy hierarchy_id);</code></pre><p>"MRM function" "MrmCloseHierarchy" "MrmCloseHierarchy" "definition"</p><h2>DESCRIPTION</h2>
<p>The <b>MrmCloseHierarchy</b> function &quot;MrmCloseHierarchy&quot; &quot;description&quot; closes a UID hierarchy previously opened by <b>MrmOpenHierarchyPerDisplay</b>. All files associated with the hierarchy are closed by the Motif Resource Manager (MRM) and all associated memory is returned.</p>
<dl> 
<dt><i>hierarchy_id</i></dt> 
<dd>Specifies the ID of a previously opened UID hierarchy. The <i>hierarchy_id</i> was returned in a previous call to <b>MrmOpenHierarchyPerDisplay</b>.</dd>
</dl> <h2>RETURN</h2>
<p>&quot;MrmSUCCESS&quot; &quot;MrmBAD_HIERARCHY&quot; &quot;MrmFAILURE&quot;</p>
<p>This function returns one of the following status return constants:</p>
<dl> 
<dt><b>MrmSUCCESS</b></dt> 
<dd>The function executed successfully.</dd> 
<dt><b>MrmBAD_HIERARCHY</b></dt> 
<dd>The hierarchy ID was invalid.</dd> 
<dt><b>MrmFAILURE</b></dt> 
<dd>The function failed.</dd>
</dl> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-mrmopenhierarchyperdisplay/">MrmOpenHierarchyPerDisplay</a></b>(3).</p>
