---
title: "Bio::SeqFeature::Computation(3)"
name: "bio-seqfeature-computation"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-seqfeature-computation/"
description: "Bio::SeqFeature::Computation – Computation SeqFeature"
---

<p>Bio::SeqFeature::Computation – Computation SeqFeature</p> <h2>SYNOPSIS</h2>
<pre><code>   $feat = Bio::SeqFeature::Computation-&gt;new(
       -start =&gt; 10,
       -end =&gt; 100,
       -strand =&gt; -1,
       -primary =&gt; 'repeat',
       -program_name =&gt; 'GeneMark',
       -program_date =&gt; '12-5-2000',
       -program_version =&gt; 'x.y',
       -database_name =&gt; 'Arabidopsis',
       -database_date =&gt; '12-dec-2000',
       -computation_id =&gt; 2231,
       -score =&gt; { no_score =&gt; 334 }
   );</code></pre><h2>DESCRIPTION</h2>
<p>Bio::SeqFeature::Computation extends the Generic seqfeature object with a set of computation related fields and a more flexible set of storing more types of score and subseqfeatures. It is compatible with the Generic SeqFeature object.</p>
<p>The new way of storing score values is similar to the tag structure in the Generic object. For storing sets of subseqfeatures the array containing the subseqfeatures is now a hash which contains arrays of seqfeatures Both the score and subSeqfeature methods can be called in exactly the same way, the value's will be stored as a 'default' score or subseqfeature.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to one of the Bioperl mailing lists. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Ewan Birney, Mark Fiers</h2>
<p>Ewan Birney &lt;birney@sanger.ac.uk&gt;</p>
<p>Mark Fiers &lt;m.w.e.j.fiers@plant.wag-ur.nl&gt;</p> <h2>DEVELOPERS</h2>
<p>This class has been written with an eye out of inheritance. The fields the actual object hash are:</p>

<pre>   _gsf_sub_hash  = reference to a hash containing sets of sub arrays
   _gsf_score_hash= reference to a hash for the score values
</pre> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>has_score</h3>
<pre> Title   : has_score
 Usage   : $value = $self-&gt;has_score('some_score')
 Function: Tests whether a feature contains a score
 Returns : TRUE if the SeqFeature has the score,
           and FALSE otherwise.
 Args    : The name of a score
</pre> <h3>add_score_value</h3>
<pre> Title   : add_score_value
 Usage   : $self-&gt;add_score_value('P_value',224);
 Returns : TRUE on success
 Args    : score (string) and value (any scalar)
</pre> <h3>score</h3>
<pre> Title   : score
 Usage   : $value = $comp_obj-&gt;score()
           $comp_obj-&gt;score($value)
 Function: Returns the 'default' score or sets the 'default' score
           This method exist for compatibility options           
           It would equal ($comp_obj-&gt;each_score_value('default'))[0];
 Returns : A value
 Args    : (optional) a new value for the 'default' score
</pre> <h3>each_score_value</h3>
<pre> Title   : each_score_value
 Usage   : @values = $gsf-&gt;each_score_value('note');
 Function: Returns a list of all the values stored
           under a particular score.
 Returns : A list of scalars
 Args    : The name of the score
</pre> <h3>all_scores</h3>
<pre> Title   : all_scores
 Usage   : @scores = $feat-&gt;all_scores()
 Function: Get a list of all the scores in a feature
 Returns : An array of score names
 Args    : none
</pre> <h3>remove_score</h3>
<pre> Title   : remove_score
 Usage   : $feat-&gt;remove_score('some_score')
 Function: removes a score from this feature
 Returns : nothing
 Args    : score (string)
</pre> <h3>computation_id</h3>
<pre> Title   : computation_id
 Usage   : $computation_id = $feat-&gt;computation_id()
           $feat-&gt;computation_id($computation_id)
 Function: get/set on program name information
 Returns : string
 Args    : none if get, the new value if set
</pre> <h3>program_name</h3>
<pre> Title   : program_name
 Usage   : $program_name = $feat-&gt;program_name()
           $feat-&gt;program_name($program_name)
 Function: get/set on program name information
 Returns : string
 Args    : none if get, the new value if set
</pre> <h3>program_date</h3>
<pre> Title   : program_date
 Usage   : $program_date = $feat-&gt;program_date()
           $feat-&gt;program_date($program_date)
 Function: get/set on program date information
 Returns : date (string)
 Args    : none if get, the new value if set
</pre> <h3>program_version</h3>
<pre> Title   : program_version
 Usage   : $program_version = $feat-&gt;program_version()
           $feat-&gt;program_version($program_version)
 Function: get/set on program version information
 Returns : date (string)
 Args    : none if get, the new value if set
</pre> <h3>database_name</h3>
<pre> Title   : database_name
 Usage   : $database_name = $feat-&gt;database_name()
           $feat-&gt;database_name($database_name)
 Function: get/set on program name information
 Returns : string
 Args    : none if get, the new value if set
</pre> <h3>database_date</h3>
<pre> Title   : database_date
 Usage   : $database_date = $feat-&gt;database_date()
           $feat-&gt;database_date($database_date)
 Function: get/set on program date information
 Returns : date (string)
 Args    : none if get, the new value if set
</pre> <h3>database_version</h3>
<pre> Title   : database_version
 Usage   : $database_version = $feat-&gt;database_version()
           $feat-&gt;database_version($database_version)
 Function: get/set on program version information
 Returns : date (string)
 Args    : none if get, the new value if set
</pre> <h3>get_SeqFeature_type</h3>
<pre> Title   : get_SeqFeature_type
 Usage   : $SeqFeature_type = $feat-&gt;get_SeqFeature_type()
           $feat-&gt;get_SeqFeature_type($SeqFeature_type)
 Function: Get SeqFeature type which is automatically set when adding
           a computation (SeqFeature) to a computation object
 Returns : SeqFeature_type (string)
 Args    : none if get, the new value if set
</pre> <h3>get_all_SeqFeature_types</h3>
<pre> Title   : get_all_SeqFeature_types
 Usage   : @all_SeqFeature_types = $comp-&gt;get_all_SeqFeature_types();
 Function: Returns an array with all subseqfeature types
 Returns : An array
 Args    : none
</pre> <h3>get_SeqFeatures</h3>
<pre> Title   : get_SeqFeatures('feature_type')
 Usage   : @feats = $feat-&gt;get_SeqFeatures();
           @feats = $feat-&gt;get_SeqFeatures('feature_type');           
 Function: Returns an array of sub Sequence Features of a specific
           type or, if the type is omitted, all sub Sequence Features
 Returns : An array
 Args    : (optional) a SeqFeature type (ie exon, pattern)
</pre> <h3>add_SeqFeature</h3>
<pre> Title   : add_SeqFeature
 Usage   : $feat-&gt;add_SeqFeature($subfeat);
           $feat-&gt;add_SeqFeature($subfeat,'seqfeature_type')
           $feat-&gt;add_SeqFeature($subfeat,'EXPAND')
           $feat-&gt;add_SeqFeature($subfeat,'EXPAND','seqfeature_type')
 Function: adds a SeqFeature into a specific subSeqFeature array.
           with no 'EXPAND' qualifer, subfeat will be tested
           as to whether it lies inside the parent, and throw
           an exception if not.
           If EXPAND is used, the parents start/end/strand will
           be adjusted so that it grows to accommodate the new
           subFeature,
           optionally a seqfeature type can be defined.
 Returns : nothing
 Args    : An object which has the SeqFeatureI interface
           (optional) 'EXPAND'
           (optional) 'SeqFeature_type'
</pre> <h3>remove_SeqFeatures</h3>
<pre> Title   : remove_SeqFeatures
 Usage   : $sf-&gt;remove_SeqFeatures
           $sf-&gt;remove_SeqFeatures('SeqFeature_type');
 Function: Removes all sub SeqFeature or all sub SeqFeatures of a specified type 
           (if you want to remove a more specific subset, take an array of them
           all, flush them, and add back only the guys you want)
 Example :
 Returns : none
 Args    : none
</pre>
