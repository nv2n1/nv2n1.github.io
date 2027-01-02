---
title: "SWISS::CCseq_caution(3)"
name: "swiss-ccseq_caution"
section: "3"
letter: "s"
url: "/docs/linux/man/3-swiss-ccseq_caution/"
description: "SWISS::CCinteraction"
---

<p>SWISS::CCinteraction</p> <h2>Description</h2>
<p><b>SWISS::CCinteraction</b> represents a comment on the topic 'INTERACTION' within a Swiss-Prot or TrEMBL entry as specified in the user manual http://www.expasy.org/sprot/userman.html . Comments on other topics are stored in other types of objects, such as SWISS::CC (see SWISS::CCs for more information).</p>
<p>Collectively, comments of all types are stored within a SWISS::CCs container object.</p>
<p>Each element of the list is a hash with the following keys:</p>

<pre>  accession
  identifier
  xeno
  NbExp
  IntAct      (array reference)
</pre> <h2>Inherits from</h2>
<p>SWISS::ListBase.pm</p> <h2>Attributes</h2>
<dl> 
<dt>topic</dt> 
<dd>The topic of this comment ('SEQUENCE CAUTION').</dd> 
<dt>form</dt> 
<dd>The protein form concerned by this comment (undef/empty = canonical/displayed form OR unknown</dd>
</dl> <h3>Standard methods</h3>
<dl> 
<dt>new</dt> 
 
<dt>fromText</dt> 
 
<dt>toString</dt> 
<dd>Returns a string representation of this comment.</dd>
</dl> <h2>POD ERRORS</h2>
<p>Hey! <b>The above document had some coding errors, which are explained below:</b></p>
<dl> 
<dt>Around line 160:</dt> 
<dd>=back doesn't take any parameters, but you said =back =head1 Methods</dd>
</dl>
