---
title: "SWISS::CCcofactor(3)"
name: "swiss-cccofactor"
section: "3"
letter: "s"
url: "/docs/linux/man/3-swiss-cccofactor/"
description: "SWISS::CCcofactor"
---

<p>SWISS::CCcofactor</p> <h2>Description</h2>
<p><b>SWISS::CCcofactor</b> represents a comment on the topic 'COFACTOR' within a Swiss-Prot or TrEMBL entry as specified in the user manual http://www.expasy.org/sprot/userman.html . Comments on other topics are stored in other types of objects, such as SWISS::CC (see SWISS::CCs for more information).</p>
<p>Collectively, comments of all types are stored within a SWISS::CCs container object.</p> <h2>Inherits from</h2>
<p>SWISS::ListBase.pm</p> <h2>Attributes</h2>
<dl> 
<dt>topic</dt> 
<dd>The topic of this comment ('COFACTOR').</dd> 
<dt>form</dt> 
<dd>The protein form concerned by this comment (undef/empty = canonical/displayed form OR unknown)</dd> 
<dt>comment</dt> 
<dd>The &quot;text&quot; version of this comment (without evidences and new lines).</dd> 
<dt>note</dt> 
<dd>The note and evidence (Note= in new format or full description in old format) reference to an array of [ $note, $note_ev ] (strings)</dd> 
<dt>elements</dt> 
<dd>An array of [name_str, evidence_tags_str], if any.</dd> 
<dt>structured_names</dt> 
<dd>(only for new structured CC COFACTOR) The names as array of 'name' txt, 'chebi' id, 'ev' string (hash) structures e.g. [ { 'name'-&gt;'FAD', 'chebi'-&gt;'CHEBI:57692', 'ev'-&gt;'ECO:0000250' } ]</dd> 
<dt>structured_names( $new_values )</dt> 
<dd>(only for new structured CC COFACTOR) Set names with array of 'name' txt, 'chebi' id, 'ev' string (hash) structures like returned by get-er version</dd>
</dl> <h3>Standard methods</h3>
<dl> 
<dt>new</dt> 
 
<dt>fromText</dt> 
 
<dt>toString</dt> 
<dd>Returns a string representation of this comment.</dd>
</dl> <h2>POD ERRORS</h2>
<p>Hey! <b>The above document had some coding errors, which are explained below:</b></p>
<dl> 
<dt>Around line 203:</dt> 
<dd>=back doesn't take any parameters, but you said =back =head1 Methods</dd> 
<dt>Around line 220:</dt> 
<dd>You forgot a '=back' before '=head2'</dd>
</dl>
