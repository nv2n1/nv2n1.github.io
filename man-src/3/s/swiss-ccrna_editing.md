---
title: "SWISS::CCrna_editing(3)"
name: "swiss-ccrna_editing"
section: "3"
letter: "s"
url: "/docs/linux/man/3-swiss-ccrna_editing/"
description: "SWISS::CCrna_editing"
---

<p>SWISS::CCrna_editing</p> <h2>Description</h2>
<p><b>SWISS::CCrna_editing</b> represents a comment on the topic 'RNA EDITING' within a Swiss-Prot or TrEMBL entry as specified in the user manual http://www.expasy.org/sprot/userman.html . Comments on other topics are stored in other types of objects, such as SWISS::CC (see SWISS::CCs for more information).</p>
<p>Collectively, comments of all types are stored within a SWISS::CCs container object.</p> <h2>Inherits from</h2>
<p>SWISS::ListBase.pm</p> <h2>Attributes</h2>
<dl> 
<dt>topic</dt> 
<dd>The topic of this comment ('RNA EDITING').</dd> 
<dt>form</dt> 
<dd>The protein form concerned by this comment (undef/empty = canonical/displayed form OR unknown</dd> 
<dt>note</dt> 
<dd>The Note of this comment, if any. An array of [ sentence, evidence_tags ]</dd> 
<dt>term</dt> 
<dd>A string such as &quot;Undetermined&quot; or &quot;Not_applicable&quot;, if any.</dd> 
<dt>elements</dt> 
<dd>An array of [position, evidence_tags], if any.</dd>
</dl> <h3>Standard methods</h3>
<dl> 
<dt>new</dt> 
 
<dt>fromText</dt> 
 
<dt>toString</dt> 
<dd>Returns a string representation of this comment.</dd>
</dl> <h2>POD ERRORS</h2>
<p>Hey! <b>The above document had some coding errors, which are explained below:</b></p>
<dl> 
<dt>Around line 142:</dt> 
<dd>=back doesn't take any parameters, but you said =back =head1 Methods</dd>
</dl>
