---
title: "SWISS::FTs(3)"
name: "swiss-fts"
section: "3"
letter: "s"
url: "/docs/linux/man/3-swiss-fts/"
description: "SWISS::FTs"
---

<p>SWISS::FTs</p> <h2>Description</h2>
<p><b>SWISS::FTs</b> represents the FT (feature) lines within an SWISS-PROT + TrEMBL entry as specified in the user manual http://www.expasy.org/sprot/userman.html .</p> <h2>Inherits from</h2>
<p>SWISS::ListBase.pm</p> <h2>Attributes</h2>
<dl> 
<dt>&quot;list&quot;</dt> 
<dd>An array of arrays. Each element is an array containing: a feature key, from position, to position, description, qualifier, FTId and an evidence tag. Examples: (&gt;=2019.11 format:) [' MOD_RES', 3, 32, 'Phosphoserine', 'By similarity', 'PRO_0000089360', 'Q9ULC5-3', ' {ECO:0000244|PubMed:18691976}'] (old format with old EBI-style ev:) ['CHAIN', 25, 126, 'Alpha chain', 'By similarity', '/FTId=PRO_0000023008', undef, '{EC1}']</dd>
</dl> <h2>Methods</h2> <h3>Standard methods</h3>
<dl> 
<dt>new</dt> 
 
<dt>fromText</dt> 
 
<dt>toText</dt> 
 
<dt>sort</dt> 

</dl>
