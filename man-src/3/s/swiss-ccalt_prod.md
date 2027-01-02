---
title: "SWISS::CCalt_prod(3)"
name: "swiss-ccalt_prod"
section: "3"
letter: "s"
url: "/docs/linux/man/3-swiss-ccalt_prod/"
description: "SWISS::CCalt_prod.pm"
---

<p>SWISS::CCalt_prod.pm</p> <h2>Description</h2>
<p><b>SWISS::CCalt_prod</b> represents a comment on the topic 'ALTERNATIVE PRODUCTS' within a Swiss-Prot or TrEMBL entry as specified in the user manual http://www.expasy.org/sprot/userman.html . Comments on other topics are stored in other types of objects, such as SWISS::CC (see SWISS::CCs for more information).</p>
<p>Collectively, comments of all types are stored within a SWISS::CCs container object.</p>
<p><b>Code example</b>:</p>
<p>This example is given to illustrate the internal construction of an CCalt_prod object. However, for most purposes it should be possible to use the convenience methods provided (e.g. the add, delete, get and set methods doocumented below) instead of constructing the section manually. The use of the convenience methods is also recommended to ensure the structual integrity of the CCalt_prod object.</p>

<pre> ## Create a new named isoform
 
 my %thisFormHash;
 
 ## give this some properties
 
 # some properties are single data values
 
 $thisFormHash{&quot;Name&quot;} = &quot;This&quot;;
 
 # some properties are lists of values
  
 push @{$thisFormHash{&quot;Synonyms&quot;}}, &quot;That&quot;;
 push @{$thisFormHash{&quot;Synonyms&quot;}}, &quot;The Other&quot;;
 push @{$thisFormHash{&quot;IsoId&quot;}}, &quot;P00000-01&quot;;
 push @{$thisFormHash{&quot;IsoId&quot;}}, &quot;P00000-02&quot;;
 push @{$thisFormHash{&quot;Sequence&quot;}}, &quot;VSP_000001&quot;;
 push @{$thisFormHash{&quot;Sequence&quot;}}, &quot;VSP_000002&quot;;
 $thisFormHash{&quot;Notes&quot;} = [ [ &quot;this local note&quot;, &quot;ECO:0000269|PubMed:22081402, ECO:0000269|PubMed:23203051&quot; ] ];
 $thisFormHash{&quot;Notes&quot;} = [ [ &quot;another local note without ev&quot;, &quot;&quot; ] ];
 $thisFormHash{&quot;Notes&quot;} = [ [ &quot;note block1&quot;, &quot;ECO:0000269|PubMed:22081402&quot; ], [ &quot;note block2&quot;, &quot;ECO:0000269|PubMed:23203051&quot; ] ];
  
 ## put this form onto a list of all forms created by one type of event
 
 my @newFormsList;
 
 push @newFormsList, \%thisFormHash;
 
 ## put this list into a hash describing all characteristics of this event
 
 my %eventHash;
 $eventHash{&quot;FormsList&quot;} = \@newFormsList;
 
 ## set other values of this event
 
 $eventHash{&quot;Comment&quot;} = [ [ &quot;This Comment&quot;, &quot;ECO:0000269|PubMed:23203051&quot; ] ];
 
 ## put the description of this event into a hash descrinbing all events
 
 my %eventsHash;
 $eventsHash{&quot;Alternative splicing&quot;} = \%eventHash;
 
 ## put a reference to this hash into the CCalt_products object
 
 my $hashRef;
 $hashRef = \%eventsHash;
 my $newCC = SWISS::CCalt_prod;
 $newCC-&gt;setEvents($hashRef);
 $newCC-&gt;toString();
</pre>
<p><b>More simply, using the convenience methods addComment and addForm</b>:</p>

<pre> @synonyms = (&quot;That&quot;, &quot;The other&quot;);
 @isoIds = (&quot;P00000-1&quot;, &quot;P00000-2&quot;);
 @featIds = (&quot;VSP_00001&quot;, &quot;VSP_00002&quot;);
 my $newCC = SWISS::CCalt_prod;
 $newCC -&gt; addComment(&quot;Alternative splicing&quot;, &quot;This comment&quot;);
 $newCC -&gt; addForm(&quot;Alternative splicing&quot;, 
                   &quot;This&quot;, 
                   \@synonyms, 
                   \@isoIds, 
                   \@featIds,
                   [ [ &quot;This local note&quot;, &quot;ECO:0000269|PubMed:22081402, ECO:0000269|PubMed:23203051&quot; ] ]);
 print $newCC -&gt; toString();
</pre>
<p><b>Output from both approaches:</b></p>

<pre> CC   -!- ALTERNATIVE PRODUCTS:
 CC        Event=Alternative splicing; Named isoforms=1;
 CC          Comment=This comment.
 CC        Name=This; Synonyms=That, The other;
 CC          IsoId=P00000-1, P00000-2; Sequence=VSP_00001, VSP_00002;
 CC          Note=This local note.
 CC          {ECO:0000269|PubMed:22081402, ECO:0000269|PubMed:23203051};
</pre>
<p><b>Example of adding evidence tags to a synonym</b>:</p>
<p>$CC -&gt; addEvidenceTag('EP8', &quot;Alternative splicing&quot;, &quot;Synonyms&quot;, &quot;VI&quot;, &quot;B&quot;);</p>
<p>to add the tag 'EP8' to synonym B of isoform VI, produced by alternative splicing</p>
<p><b>Handling mutliple events</b>:</p>
<p>With the release of UniProt 8.0, the format of the CC ALTERNATIVE PRODUCTS blocks has changed slightly. In particular, isoforms are no longer stored according to the events that have generated them, so this:</p>

<pre> CC   -!- ALTERNATIVE PRODUCTS:
 CC        Event=Alternative splicing; Named isoforms=1;
 CC          Comment=This comment.
 CC        Name=This; Synonyms=That, The other;
 CC          IsoId=P00000-1, P00000-2; Sequence=VSP_00001, VSP_00002;
 CC          Note=This local note.
 CC        Event=Alternative initiation;
 CC          Comment=Another comment.
</pre>
<p>has become this:</p>

<pre> CC   -!- ALTERNATIVE PRODUCTS:
 CC        Event=Alternative splicing, Alternative initation; Named isoforms=1;
 CC          Comment=This comment. Another comment;
 CC        Name=This; Synonyms=That, The other;
 CC          IsoId=P00000-1, P00000-2; Sequence=VSP_00001, VSP_00002;
 CC          Note=Produced by alternative splicing. This local note;
</pre>
<p>The API is quite event-centric, reflecting the previous file format (where different content was available according to the event type). To get all isoforms (for whatever events are annotated) under the new format, do:</p>

<pre> $CC-&gt;keyEvent;
</pre>
<p>which will return an arbitrary event that can be used a parameter in other methods. Any of the events annotated will function as parameters to retrieve information about assocaticated isoforms: it is not necessary to supply the complete list.</p> <h2>Inherits from</h2>
<p>SWISS::BaseClass.pm</p> <h2>Attributes</h2>
<dl> 
<dt>topic</dt> 
<dd>The topic of this comment ('ALTERNATIVE PRODUCTS').</dd>
</dl> <h3>Standard methods</h3>
<dl> 
<dt>new</dt> 
 
<dt>fromText</dt> 

</dl> <h3>Reading/Writing methods</h3>
<dl> 
<dt>addEvent ($eventName)</dt> 
<dd>Allows the user to insert &quot;events blocks&quot; into the CCalt_prod object.</dd> 
<dt>addEvidenceTag($tag, $event, $type, $name, $synonym)</dt> 
<dd>Add $tag to the tag list associated with the specified component of a CCalt_prod object. The event and type (of the item to which the tag is to be added, i.e. &quot;Comment&quot;, &quot;Name&quot;, &quot;Note&quot;, or &quot;Synonyms&quot;) must always be specified: unless the type is &quot;Comment&quot;, the name must also be specifed (i.e. the contents of the Name field for the isoform to which the tag is being attached); the name of the synonym to which the tag are being attached must also be given if the type is &quot;Synonyms&quot;. n.b. now Comment and Note are &quot;multi block&quot; ( [ [ blocktext, blockevs ]... ] , so <br/> here the ev tag will be added on last the 'block'; it would be better to <br/> directly manipulate this [ [ blocktxt, blockevs ] ... ] structure obtained <br/> via getComment/Note</dd> 
<dt>addForm ($eventName, $formName, \@synonyms, \@isoIds, \@featIds, $note)</dt> 
<dd>Allows the user to add a form into a given event block. See code example (above) for more details.</dd> 
<dt>deleteComment ($eventName)</dt> 
<dd>Deletes the comment associated with this event.</dd> 
<dt>deleteEvent ($eventName)</dt> 
<dd>Deletes an event from this CCalt_prod objects.</dd> 
<dt>deleteEvidenceTag($tag, $event, $type, $name, $synonym)</dt> 
<dd>Deletes $tag from the tag list associated with the specified component of a CCalt_prod object. The event and type (of the item from which the tag is to be deleted, i.e. &quot;Comment&quot;, &quot;Name&quot;, &quot;Note&quot;, or &quot;Synonyms&quot;) must always be specified: unless the type is &quot;Comment&quot;, the name must also be specifed (i.e. the contents of the Name field for the isoform from which the tag is being deleted); the name of the synonym from which the tag is being deleted must also be given if the type is &quot;Synonyms&quot;.</dd> 
<dt>deleteForm ($eventName, $formName)</dt> 
<dd>Deletes a form associated with a given event.</dd> 
<dt>keyEvent ()</dt> 
<dd>Extracts one of the events annotated in this entry, which can then be used to retrieve data associated with this event</dd> 
<dt>getComment($eventName)</dt> 
<dd>Returns the comment for this event.</dd> 
<dt>getEventNames</dt> 
<dd>Returns a list of all event names for this CCalt_prod object.</dd> 
<dt>getEvidenceTags($event, $type, $name, $synonym)</dt> 
<dd>Returns a list of the tags attached to the specified component of a CCalt_prod object. The event and type (of the item to which the tag is attached, i.e. &quot;Comment&quot;, &quot;Name&quot;, &quot;Note&quot;, or &quot;Synonyms&quot;) must always be specified: unless the type is &quot;Comment&quot;, the name must also be specifed (i.e. the contents of the Name field for the isoform whose tags are being fetched); the name of the synonym whose tags are being fetched must also be given if the type is &quot;Synonyms&quot;. n.b. now Comment and Note are &quot;multi block&quot; ( [ [ blocktext, blockevs ]... ] , so <br/> here all the evidences from all the block are pooled together</dd> 
<dt>getEvidenceTagsString($event, $type, $name, $synonym)</dt> 
<dd>Returns the tags attached to the specified component of a CCalt_prod object as a string literal. The event and type (of the item to which the tag is attached, i.e. &quot;Comment&quot;, &quot;Name&quot;, &quot;Note&quot;, or &quot;Synonyms&quot;) must always be specified: unless the type is &quot;Comment&quot;, the name must also be specifed (i.e. the contents of the Name field for the isoform whose tags are being fetched); the name of the synonym whose tags are being fetched must also be given if the type is &quot;Synonyms&quot;. n.b. now Comment and Note are &quot;multi block&quot; ( [ [ blocktext, blockevs ]... ] , so <br/> here all the evidences from all the block are pooled together</dd> 
<dt>getFeatIds ($eventName, $formName)</dt> 
<dd>Returns a list of all feature IDs associated with this form produced by this event.</dd> 
<dt>getFormNames ($eventName)</dt> 
<dd>Returns a list of all form names for this form produced by this event.</dd> 
<dt>getIsoIds ($eventName, $formName)</dt> 
<dd>Returns a list of all IsoIds for this form produced by this event.</dd> 
<dt>getNamedFormCount($eventName)</dt> 
<dd>Returns the number of named and identified forms for this event.</dd> 
<dt>getNote ($eventName, $formName)</dt> 
<dd>Returns the local note of this form produced by this event.</dd> 
<dt>getSynonyms ($eventName, $formName)</dt> 
<dd>Returns a list of all synonyms of this form produced by this event.</dd> 
<dt>hasEvidenceTag ($tag, $event, $type, $name, $synonym)</dt> 
<dd>Returns 1 if the specified component of a CCalt_prod object has the specified tag. The event and type (of the item to which the tag is attached, i.e. &quot;Comment&quot;, &quot;Name&quot;, &quot;Note&quot;, or &quot;Synonyms&quot;) must always be specified: unless the type is &quot;Comment&quot;, the name must also be specifed (i.e. the contents of the Name field for the isoform whose tags are being fetched); the name of the synonym whose tags are being fetched must also be given if the type is &quot;Synonyms&quot;.</dd> 
<dt>setComment ($eventName, $comment)</dt> 
<dd> <pre>  Allows the user to add a global comment for a particular event.
    </pre> </dd> 
<dt>setEvidenceTags(\@tags, $event, $type, $name, $synonym)</dt> 
<dd>Sets the evidence tags of the specified component of a CCalt_prod object to the array pointed to by \@tags. The event and type (of the item to which the tag are to be added, i.e. &quot;Comment&quot;, &quot;Name&quot;, &quot;Note&quot;, or &quot;Synonyms&quot;) must always be specified: unless the type is &quot;Comment&quot;, the name must also be specifed (i.e. the contents of the Name field for the isoform to which tags are being attached); the name of the synonym to which tags are being attached must also be given if the type is &quot;Synonyms&quot;. n.b. now Comment and Note are &quot;multi block&quot; ( [ [ blocktext, blockevs ]... ] , so <br/> here the ev tag will be set on last the 'block'; it would be better to <br/> directly manipulate this [ [ blocktxt, blockevs ] ... ] structure obtained <br/> via getComment/Note</dd> 
<dt>setEvent (%eventHash)</dt> 
<dd>Can be used to manually insert a hash representing one event. Use of this method is not recommeded, see code examples for how to use the convenience methods to create a CCalt_prod object.</dd> 
<dt>setFeatIds($eventName, $oldName, \@featIds)</dt> 
<dd>Sets the feature Ids for the named form (associated with the specified event) to the supplied list.</dd> 
<dt>setFormName($eventName, $oldName, $newName)</dt> 
<dd>Changes the name of the formed named $OldName, associated with this event, to the $newName.</dd> 
<dt>setIsoIds($eventName, $oldName, \@isoIds)</dt> 
<dd>Sets the Isoform Ids for the named form (associated with the specified event) to the supplied list.</dd> 
<dt>setNote($eventName, $name, $note)</dt> 
<dd>Sets the local note for the named form (associated with the specified event).</dd> 
<dt>setSynonyms($eventName, $name, \@synonyms)</dt> 
<dd>Sets the synonyms for the named form (associated with the specified event) to the supplied list.</dd> 
<dt>toString</dt> 
<dd>Returns a string representation of this comment.</dd>
</dl> <h2>POD ERRORS</h2>
<p>Hey! <b>The above document had some coding errors, which are explained below:</b></p>
<dl> 
<dt>Around line 1524:</dt> 
<dd>=back doesn't take any parameters, but you said =back =head1 Methods</dd>
</dl>
