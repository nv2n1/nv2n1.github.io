---
title: "SWISS::CCdisease(3)"
name: "swiss-ccdisease"
section: "3"
letter: "s"
url: "/docs/linux/man/3-swiss-ccdisease/"
description: "SWISS::CCdisease.pm"
---

<p>SWISS::CCdisease.pm</p> <h2>Description</h2>
<p><b>SWISS::CCdisease</b> represents a comment on the topic 'DISEASE' within a Swiss-Prot or TrEMBL entry as specified in the user manual http://www.expasy.org/sprot/userman.html . Comments on other topics are stored in other types of objects, such as SWISS::CC (see SWISS::CCs for more information).</p>
<p>Collectively, comments of all types are stored within a SWISS::CCs container object.</p> <h2>Inherits from</h2>
<p>SWISS::BaseClass.pm</p> <h2>Attributes</h2>
<dl> 
<dt>topic</dt> 
<dd>The topic of this comment ('DISEASE').</dd> 
<dt>form</dt> 
<dd>The protein form concerned by this comment (undef/empty = canonical/displayed form OR unknown</dd> 
<dt>disease</dt> 
<dd>The name and evidence of the disease (only for new structured CC diseases) reference to an array [ $disease, $disease_ev ]</dd> 
<dt>disease( $new_disease, $new_disease_ev )</dt> 
<dd>Set disease to $new_disease, $new_disease_ev</dd> 
<dt>mim</dt> 
<dd>The disease mim id (only for new structured CC diseases)</dd> 
<dt>mim( $new_mim )</dt> 
<dd>Set mim to $new_mim</dd> 
<dt>description</dt> 
<dd>The disease description (only for new structured CC diseases)</dd> 
<dt>note</dt> 
<dd>The note and evidence of the disease (Note= in new CC disease format or full description in old format) reference to an array of [ $block_txt, $block_ev ] arrays</dd> 
<dt>note( [[ $block_txt, $block_ev ]...] )</dt> 
<dd>Set note to array of [ $block_txt, $block_ev ] arrays</dd> 
<dt>comment</dt> 
<dd>The &quot;text&quot; version of this comment.</dd> 
<dt>new</dt> 
 
<dt>fromText</dt> 
 
<dt>toString</dt> 
<dd>Returns a string representation of this comment.</dd>
</dl> <h2>POD ERRORS</h2>
<p>Hey! <b>The above document had some coding errors, which are explained below:</b></p>
<dl> 
<dt>Around line 213:</dt> 
<dd>=back doesn't take any parameters, but you said =back =head1 Methods</dd> 
<dt>Around line 252:</dt> 
<dd>=back doesn't take any parameters, but you said =back =head2 Standard methods</dd>
</dl>
