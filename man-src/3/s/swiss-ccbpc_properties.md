---
title: "SWISS::CCbpc_properties(3)"
name: "swiss-ccbpc_properties"
section: "3"
letter: "s"
url: "/docs/linux/man/3-swiss-ccbpc_properties/"
description: "SWISS::CCbpc_properties.pm"
---

<p>SWISS::CCbpc_properties.pm</p> <h2>Description</h2>
<p><b>SWISS::CCbpc_properties</b> represents a comment on the topic 'BIOPHYSICOCHEMICAL PROPERTIES' within a Swiss-Prot or TrEMBL entry as specified in the user manual http://www.expasy.org/sprot/userman.html . Comments on other topics are stored in other types of objects, such as SWISS::CC (see SWISS::CCs for more information).</p>
<p>Collectively, comments of all types are stored within a SWISS::CCs container object.</p> <h2>Inherits from</h2>
<p>SWISS::BaseClass.pm</p> <h2>Attributes</h2>
<dl> 
<dt>topic</dt> 
<dd>The topic of this comment ('BIOPHYSICOCHEMICAL PROPERTIES').</dd> 
<dt>form</dt> 
<dd>The protein form concerned by this comment (undef/empty = canonical/displayed form OR unknown</dd> 
<dt>properties</dt> 
<dd>A list of all filled properties in this comment.</dd> 
<dt>fields($properties)</dt> 
<dd>A list of &quot;records&quot; for a given property (e.g. &quot;Absorption&quot;) in this comment. Each &quot;record&quot; is a reference to an array of [$field_name, [[$sentence, $evidence_tags]] ]. $field is undefined for unnamed fields.</dd>
</dl> <h3>Standard methods</h3>
<dl> 
<dt>new</dt> 
 
<dt>fromText</dt> 
 
<dt>toString</dt> 
<dd>Returns a string representation of this comment.</dd>
</dl> <h2>POD ERRORS</h2>
<p>Hey! <b>The above document had some coding errors, which are explained below:</b></p>
<dl> 
<dt>Around line 214:</dt> 
<dd>=back doesn't take any parameters, but you said =back =head1 Methods</dd>
</dl>
