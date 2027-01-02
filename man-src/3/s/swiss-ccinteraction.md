---
title: "SWISS::CCinteraction(3)"
name: "swiss-ccinteraction"
section: "3"
letter: "s"
url: "/docs/linux/man/3-swiss-ccinteraction/"
description: "SWISS::CCinteraction"
---

<p>SWISS::CCinteraction</p> <h2>Description</h2>
<p><b>SWISS::CCinteraction</b> represents a comment on the topic 'INTERACTION' within a Swiss-Prot or TrEMBL entry as specified in the user manual http://www.expasy.org/sprot/userman.html . Comments on other topics are stored in other types of objects, such as SWISS::CC (see SWISS::CCs for more information).</p>
<p>Collectively, comments of all types are stored within a SWISS::CCs container object.</p>
<p>Each element of the list is a hash with the following keys:</p>

<pre>  'interactant' (previously named 'accession') accession or IsoId or ProId [accession] of &quot;interactant 2&quot;
  'identifier'  (previously named 'identifier') gene name (of &quot;interactant 2&quot;)
  'self'        accession or IsoId or ProId of &quot;interactant 1&quot; (that should come from the src entry itself)
  'xeno'
  'nbexp'
  'intact'      (array reference)
</pre> <h2>Inherits from</h2>
<p>SWISS::ListBase.pm</p> <h2>Methods</h2> <h3>Standard methods</h3>
<dl> 
<dt>new</dt> 
 
<dt>fromText</dt> 
 
<dt>toString</dt> 
<dd>Returns a string representation of this comment.</dd>
</dl>
