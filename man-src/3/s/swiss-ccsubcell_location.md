---
title: "SWISS::CCsubcell_location(3)"
name: "swiss-ccsubcell_location"
section: "3"
letter: "s"
url: "/docs/linux/man/3-swiss-ccsubcell_location/"
description: "SWISS::CCsubcell_location.pm"
---

<p>SWISS::CCsubcell_location.pm</p> <h2>Description</h2>
<p><b>SWISS::CCdisease</b> represents a comment on the topic 'SUBCELLULAR LOCATION' within a Swiss-Prot or TrEMBL entry as specified in the user manual http://www.expasy.org/sprot/userman.html . Comments on other topics are stored in other types of objects, such as SWISS::CC (see SWISS::CCs for more information).</p>
<p>Collectively, comments of all types are stored within a SWISS::CCs container object.</p> <h2>Inherits from</h2>
<p>SWISS::BaseClass.pm</p> <h2>Attributes</h2>
<dl> 
<dt>topic</dt> 
<dd>The topic of this comment ('SUBCELLULAR LOCATION').</dd> 
<dt>form</dt> 
<dd>The protein form concerned by this comment (undef/empty = canonical/displayed form OR unknown)</dd> 
<dt>locations</dt> 
<dd>The locations; reference to an array [ <br/> { 'form' =&gt; $in_form, <br/> 'component' =&gt; [ $component, $component_ev ], <br/> 'topology' =&gt; [ $topology, $topology_ev ], <br/> 'orientation' =&gt; [ $orientation, $orientation_ev ] <br/> }, ... ]</dd> 
<dt>locations( $new_locations )</dt> 
<dd>Set locations to $new_locations, that should be an array: [ <br/> { 'form' =&gt; $in_form, <br/> 'component' =&gt; [ $component, $component_ev ], <br/> 'topology' =&gt; [ $topology, $topology_ev ], <br/> 'orientation' =&gt; [ $orientation, $orientation_ev ] <br/> }, ... ]</dd> 
<dt>note</dt> 
<dd>The note and evidence of the disease reference to an array of [ $note, $note_ev ] array</dd> 
<dt>note( [ $new_note, $new_note_ev ] )</dt> 
<dd>Set note to [ $new_note, $new_note_ev ]</dd> 
<dt>comment</dt> 
<dd>The &quot;text&quot; version of this comment.</dd> 
<dt>new</dt> 
 
<dt>fromText</dt> 
 
<dt>toString</dt> 
<dd>Returns a string representation of this comment.</dd>
</dl> <h2>POD ERRORS</h2>
<p>Hey! <b>The above document had some coding errors, which are explained below:</b></p>
<dl> 
<dt>Around line 200:</dt> 
<dd>=back doesn't take any parameters, but you said =back =head1 Methods</dd> 
<dt>Around line 236:</dt> 
<dd>=back doesn't take any parameters, but you said =back =head2 Standard methods</dd>
</dl>
