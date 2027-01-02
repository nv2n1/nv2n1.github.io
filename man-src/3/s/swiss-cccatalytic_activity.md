---
title: "SWISS::CCcatalytic_activity(3)"
name: "swiss-cccatalytic_activity"
section: "3"
letter: "s"
url: "/docs/linux/man/3-swiss-cccatalytic_activity/"
description: "SWISS::CCcatalytic_activity"
---

<p>SWISS::CCcatalytic_activity</p> <h2>Description</h2>
<p><b>SWISS::CCcofactor</b> represents a comment on the topic 'CATALYTIC ACTIVITY' within a Swiss-Prot or TrEMBL entry as specified in the user manual http://www.expasy.org/sprot/userman.html . Comments on other topics are stored in other types of objects, such as SWISS::CC (see SWISS::CCs for more information).</p>
<p>Collectively, comments of all types are stored within a SWISS::CCs container object.</p> <h2>Inherits from</h2>
<p>SWISS::BaseClass</p> <h2>Attributes</h2>
<dl> 
<dt>topic</dt> 
<dd>The topic of this comment ('CATALYTIC ACTIVITY').</dd> 
<dt>form</dt> 
<dd>The protein form concerned by this comment (undef/empty = canonical/displayed form OR unknown)</dd> 
<dt>comment</dt> 
<dd>The &quot;text&quot; version of this comment (without evidences and new lines).</dd> 
<dt>activity_rhea</dt> 
<dd>The rhea id (e.g. RHEA:18037) of the reaction (only for new structured CC CATALYTIC ACTIVITY)</dd> 
<dt>activity_rhea( $new_rhea_id, $new_optional_reaction_ev )</dt> 
<dd>Set rhea activity to $new_rhea_id (and reaction ev to $new_optional_reaction_ev if provided) (only for new structured CC CATALYTIC ACTIVITY)</dd> 
<dt>activity_reaction</dt> 
<dd>The reaction txt (e.g. agmatine + H2O = N-carbamoylputrescine + NH4(+))</dd> 
<dt>activity_reaction( $new_reaction_txt )</dt> 
<dd>Set reaction txt to $new_reaction_txt (on old unstructured format: extra $ev could be added)</dd> 
<dt>activity_ec</dt> 
<dd>The reaction EC (e.g. 3.5.3.12)</dd> 
<dt>activity_ec( $new_reaction_ec, , $new_optional_reaction_ev )</dt> 
<dd>Set reaction EC to $new_reaction_ec (and reaction ev to $new_optional_reaction_ev if provided) (only for new structured CC CATALYTIC ACTIVITY)</dd> 
<dt>activity_participant</dt> 
<dd>The reaction participants as a String Array (e.g. [ &quot;ChEBI:CHEBI:15377&quot;, &quot;ChEBI:CHEBI:28938&quot;, &quot;ChEBI:CHEBI:58145&quot;, &quot;ChEBI:CHEBI:58318&quot; ]) (participant are shown as dbtype:id e.g. in &quot;ChEBI:CHEBI:15377&quot; CheBI is db type, CHEBI:15377 is (CheBi) id) (only for new structured CC CATALYTIC ACTIVITY)</dd> 
<dt>activity_participant( $new_participant_array )</dt> 
<dd>Set reaction participants to $new_participant_array (array of strings) (only for new structured CC CATALYTIC ACTIVITY)</dd> 
<dt>directions</dt> 
<dd>The directions: Array of direction structures as hash e.g. [ { 'txt' =&gt; 'left-to-right', 'rhea' =&gt; 'RHEA:16846', 'ev' =&gt; '{ECO:0000269|PubMed:29420286}' } ] p.s. in well formed UniProtKB data 'txt' will be 'right-to-left' or 'left-to-right' (in that order); there should be no more than 2 directions (minimum: 0)</dd> 
<dt>direction( $new_directions )</dt> 
<dd>Set directions Array to $new_directions ... (only for new structured CC CATALYTIC ACTIVITY)</dd> 
<dt>new</dt> 
 
<dt>fromText</dt> 
 
<dt>toString</dt> 
<dd>Returns a string representation of this comment.</dd>
</dl> <h2>POD ERRORS</h2>
<p>Hey! <b>The above document had some coding errors, which are explained below:</b></p>
<dl> 
<dt>Around line 293:</dt> 
<dd>=back doesn't take any parameters, but you said =back =head1 Methods</dd> 
<dt>Around line 347:</dt> 
<dd>=back doesn't take any parameters, but you said =back =head2 Standard methods</dd>
</dl>
