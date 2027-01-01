---
title: "Bio::Seq::SeqBuilder(3)"
name: "bio-seq-seqbuilder"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-seq-seqbuilder/"
description: "Bio::Seq::SeqBuilder – Configurable object builder for sequence stream parsers"
---

<p>Bio::Seq::SeqBuilder – Configurable object builder for sequence stream parsers</p> <h2>SYNOPSIS</h2>
<pre><code>   use Bio::SeqIO;
   # usually you won't instantiate this yourself - a SeqIO object -
   # you will have one already
   my $seqin = Bio::SeqIO-&gt;new(-fh =&gt; \*STDIN, -format =&gt; "genbank");
   my $builder = $seqin-&gt;sequence_builder();
   # if you need only sequence, id, and description (e.g. for 
   # conversion to FASTA format):
   $builder-&gt;want_none();
   $builder-&gt;add_wanted_slot('display_id','desc','seq');
   # if you want everything except the sequence and features
   $builder-&gt;want_all(1); # this is the default if it's untouched
   $builder-&gt;add_unwanted_slot('seq','features');
   # if you want only human sequences shorter than 5kb and skip all
   # others
   $builder-&gt;add_object_condition(sub {
       my $h = shift;
       return 0 if $h-&gt;{'-length'} &gt; 5000;
       return 0 if exists($h-&gt;{'-species'}) &amp;&amp;
                   ($h-&gt;{'-species'}-&gt;binomial() ne "Homo sapiens");
       return 1;
   });
   # when you are finished with configuring the builder, just use
   # the SeqIO API as you would normally
   while(my $seq = $seqin-&gt;next_seq()) {
       # do something
   }</code></pre><h2>DESCRIPTION</h2>
<p>This is an implementation of Bio::Factory::ObjectBuilderI used by parsers of rich sequence streams. It provides for a relatively easy-to-use configurator of the parsing flow.</p>
<p>Configuring the parsing process may be for you if you need much less information, or much less sequence, than the stream actually contains. Configuration can in both cases speed up the parsing time considerably, because unwanted sections or the rest of unwanted sequences are skipped over by the parser. This configuration could also conserve memory if you're running out of available RAM.</p>
<p>See the methods of the class-specific implementation section for further documentation of what can be configured.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to the Bioperl mailing list. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track of the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Hilmar Lapp</h2>
<p>Email hlapp at gmx.net</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>new</h3>
<pre> Title   : new
 Usage   : my $obj = Bio::Seq::SeqBuilder-&gt;new();
 Function: Builds a new Bio::Seq::SeqBuilder object 
 Returns : an instance of Bio::Seq::SeqBuilder
 Args    :
</pre> <h2>Methods for implementing Bio::Factory::ObjectBuilderI</h2> <h3>want_slot</h3>
<pre> Title   : want_slot
 Usage   :
 Function: Whether or not the object builder wants to populate the
           specified slot of the object to be built.
           The slot can be specified either as the name of the
           respective method, or the initialization parameter that
           would be otherwise passed to new() of the object to be
           built.
           Note that usually only the parser will call this
           method. Use add_wanted_slots and add_unwanted_slots for
           configuration.
 Example :
 Returns : TRUE if the object builder wants to populate the slot, and
           FALSE otherwise.
 Args    : the name of the slot (a string)
</pre> <h3>add_slot_value</h3>
<pre> Title   : add_slot_value
 Usage   :
 Function: Adds one or more values to the specified slot of the object
           to be built.
           Naming the slot is the same as for want_slot().
           The object builder may further filter the content to be
           set, or even completely ignore the request.
           If this method reports failure, the caller should not add
           more values to the same slot. In addition, the caller may
           find it appropriate to abandon the object being built
           altogether.
           This implementation will allow the caller to overwrite the
           return value from want_slot(), because the slot is not
           checked against want_slot().
           Note that usually only the parser will call this method,
           but you may call it from anywhere if you know what you are
           doing. A derived class may be used to further manipulate
           the value to be added.
 Example :
 Returns : TRUE on success, and FALSE otherwise
 Args    : the name of the slot (a string)
           parameters determining the value to be set
                 OR
           alternatively, a list of slotname/value pairs in the style
           of named parameters as they would be passed to new(), where
           each element at an even index is the parameter (slot) name
           starting with a dash, and each element at an odd index is
           the value of the preceding name.
</pre> <h3>want_object</h3>
<pre> Title   : want_object
 Usage   :
 Function: Whether or not the object builder is still interested in
           continuing with the object being built.
           If this method returns FALSE, the caller should not add any
           more values to slots, or otherwise risks that the builder
           throws an exception. In addition, make_object() is likely
           to return undef after this method returned FALSE.
           Note that usually only the parser will call this
           method. Use add_object_condition for configuration.
 Example :
 Returns : TRUE if the object builder wants to continue building
           the present object, and FALSE otherwise.
 Args    : none
</pre> <h3>make_object</h3>
<pre> Title   : make_object
 Usage   :
 Function: Get the built object.
           This method is allowed to return undef if no value has ever
           been added since the last call to make_object(), or if
           want_object() returned FALSE (or would have returned FALSE)
           before calling this method.
           For an implementation that allows consecutive building of
           objects, a caller must call this method once, and only
           once, between subsequent objects to be built. I.e., a call
           to make_object implies 'end_object.'
 Example :
 Returns : the object that was built
 Args    : none
</pre> <h2>Implementation specific methods</h2>
<p>These methods allow one to conveniently configure this sequence object builder as to which slots are desired, and under which circumstances a sequence object should be abandoned altogether. The default mode is <b>want_all</b>(1), which means the builder will report all slots as wanted that the object created by the sequence factory supports.</p>
<p>You can add specific slots you want through <b>add_wanted_slots()</b>. In most cases, you will want to call <b>want_none()</b> before in order to relax zero acceptance through a list of wanted slots.</p>
<p>Alternatively, you can add specific unwanted slots through <b>add_unwanted_slots()</b>. In this case, you will usually want to call <b>want_all</b>(1) before (which is the default if you never touched the builder) to restrict unrestricted acceptance.</p>
<p>I.e., <b>want_all</b>(1) means want all slots except for the unwanted, and <b>want_none()</b> means only those explicitly wanted.</p>
<p>If a slot is in both the unwanted and the wanted list, the following rules hold. In want-all mode, the unwanted list overrules. In want-none mode, the wanted list overrides the unwanted list. If this is confusing to you, just try to avoid having slots at the same time in the wanted and the unwanted lists.</p> <h3>get_wanted_slots</h3>
<pre> Title   : get_wanted_slots
 Usage   : $obj-&gt;get_wanted_slots($newval)
 Function: Get the list of wanted slots
 Example : 
 Returns : a list of strings
 Args    :
</pre> <h3>add_wanted_slot</h3>
<pre> Title   : add_wanted_slot
 Usage   :
 Function: Adds the specified slots to the list of wanted slots.
 Example :
 Returns : TRUE
 Args    : an array of slot names (strings)
</pre> <h3>remove_wanted_slots</h3>
<pre> Title   : remove_wanted_slots
 Usage   :
 Function: Removes all wanted slots added previously through
           add_wanted_slots().
 Example :
 Returns : the previous list of wanted slot names
 Args    : none
</pre> <h3>get_unwanted_slots</h3>
<pre> Title   : get_unwanted_slots
 Usage   : $obj-&gt;get_unwanted_slots($newval)
 Function: Get the list of unwanted slots.
 Example : 
 Returns : a list of strings
 Args    : none
</pre> <h3>add_unwanted_slot</h3>
<pre> Title   : add_unwanted_slot
 Usage   :
 Function: Adds the specified slots to the list of unwanted slots.
 Example :
 Returns : TRUE
 Args    : an array of slot names (strings)
</pre> <h3>remove_unwanted_slots</h3>
<pre> Title   : remove_unwanted_slots
 Usage   :
 Function: Removes the list of unwanted slots added previously through
           add_unwanted_slots().
 Example :
 Returns : the previous list of unwanted slot names
 Args    : none
</pre> <h3>want_none</h3>
<pre> Title   : want_none
 Usage   :
 Function: Disables all slots. After calling this method, want_slot()
           will return FALSE regardless of slot name.
           This is different from removed_wanted_slots() in that it
           also sets want_all() to FALSE. Note that it also resets the
           list of unwanted slots in order to avoid slots being in
           both lists.
 Example :
 Returns : TRUE
 Args    : none
</pre> <h3>want_all</h3>
<pre> Title   : want_all
 Usage   : $obj-&gt;want_all($newval)
 Function: Whether or not this sequence object builder wants to
           populate all slots that the object has. Whether an object
           supports a slot is generally determined by what can()
           returns. You can add additional 'virtual' slots by calling
           add_wanted_slot.
           This will be ON by default. Call $obj-&gt;want_none() to
           disable all slots.
 Example : 
 Returns : TRUE if this builder wants to populate all slots, and
           FALSE otherwise.
 Args    : on set, new value (a scalar or undef, optional)
</pre> <h3>get_object_conditions</h3>
<pre> Title   : get_object_conditions
 Usage   :
 Function: Get the list of conditions an object must meet in order to
           be 'wanted.' See want_object() for where this is used.
           Conditions in this implementation are closures (anonymous
           functions) which are passed one parameter, a hash reference
           the keys of which are equal to initialization
           parameters. The closure must return TRUE to make the object
           'wanted.'
           Conditions will be implicitly ANDed.
 Example :
 Returns : a list of closures
 Args    : none
</pre> <h3>add_object_condition</h3>
<pre> Title   : add_object_condition
 Usage   :
 Function: Adds a condition an object must meet in order to be 'wanted.'
           See want_object() for where this is used.
           Conditions in this implementation must be closures
           (anonymous functions). These will be passed one parameter,
           which is a hash reference with the sequence object
           initialization parameters being the keys.
           Conditions are implicitly ANDed. If you want other
           operators, perform those tests inside of one closure
           instead of multiple.  This will also be more efficient.
 Example :
 Returns : TRUE
 Args    : the list of conditions
</pre> <h3>remove_object_conditions</h3>
<pre> Title   : remove_object_conditions
 Usage   :
 Function: Removes the conditions an object must meet in order to be
           'wanted.'
 Example :
 Returns : The list of previously set conditions (an array of closures)
 Args    : none
</pre> <h2>Methods to control what type of object is built</h2> <h3>sequence_factory</h3>
<pre> Title   : sequence_factory
 Usage   : $obj-&gt;sequence_factory($newval)
 Function: Get/set the sequence factory to be used by this object
           builder.
 Example : 
 Returns : the Bio::Factory::SequenceFactoryI implementing object to use
 Args    : on set, new value (a Bio::Factory::SequenceFactoryI
           implementing object or undef, optional)
</pre>
