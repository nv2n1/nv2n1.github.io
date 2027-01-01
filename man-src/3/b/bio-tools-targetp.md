---
title: "Bio::Tools::TargetP(3)"
name: "bio-tools-targetp"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-tools-targetp/"
description: "Bio::Tools::TargetP – Results of one TargetP run"
---

<p>Bio::Tools::TargetP – Results of one TargetP run</p> <h2>SYNOPSIS</h2>
<pre><code>   use Bio::Tools::TargetP;
   #filename for  TargetP result :
   $targetp = Bio::Tools::TargetP-&gt;new(-file =&gt; 'targetp.out');
   # filehandle for TargetP :
   $targetp = Bio::Tools::TargetP-&gt;new( -fh  =&gt; \*INPUT );
   ### targetp v1.1 prediction results ##################################
   #Number of query sequences:  11
   #Cleavage site predictions included.
   #Using NON-PLANT networks.
   #
   #Name                  Len            mTP     SP  other  Loc  RC  TPlen
   #----------------------------------------------------------------------
   #swall|Q9LIP3|C72Y_AR  500          0.245  0.935  0.009   S    2     22
   #swall|Q52813|AAPQ_RH  400          0.170  0.462  0.577   _    5      -
   #swall|O86459|AAT_RHI  400          0.346  0.046  0.660   _    4      -
   # parse the results
   while($feature = $targetp-&gt;next_prediction()) {
           #$feature is a Bio::SeqFeature::Generic object
           my $method     = $targetp-&gt;analysis_method();
           my $vesion     = $targetp-&gt;analysis_method_version() || $feature-&gt;source();
           my $seqid      = $feature-&gt;seq_id();
           # ...
     }
   # essential if you gave a filename at initialization (otherwise the file
   # will stay open)
   $targetp-&gt;close();</code></pre><h2>DESCRIPTION</h2>
<p>TargetP modules will provides parsed information about protein localization. It reads in a targetp output file. It parses the results, and returns a Bio::SeqFeature::Generic object for each seqeunces found to have a subcellular localization</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to the Bioperl mailing list. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track of the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHORS - Emmanuel Quevillon</h2>
<p>Email emmanuel.quevillon@versailles.inra.fr</p>
<p>Describe contact details here</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h2>analysis_method</h2>
<pre> Usage     : $self-&gt;analysis_method();
 Purpose   : Inherited method. Overridden to ensure that the name matches
 Returns   : String
 Argument  : n/a
</pre> <h2>network</h2>
<pre>  Title   : network
  Usage   : $self-&gt;network($network)
  Function: This method Get/Set the network used for the analysis (PLANT or NON-PLANT)
  Example :
  Returns : string
  Arguments: On set, the network used
</pre> <h2>cleavage</h2>
<pre>  Title    :  cleavage
  Usage    : $self-&gt;cleavage($cleavage)
  Function : This method Get/Set if SignalP program was used to run TargetP
  Example  :
  Returns  : 1 or 0
  Arguments: On set, the cleavage used or not
</pre> <h2>next_prediction</h2>
<pre>  Usage    : $targetp-&gt;next_prediction()
  Purpose  : Returns the next TargetP prediction
  Returns  : A Bio::SeqFeature::Generic object
  Arguments: n/a
</pre> <h2>create_feature</h2>
<pre>  Title     : create_feature
  Usage     : $self-&gt;create_feature(\%hash);
  Function  : This method creates a new Bio::SeqFeature::Generic object
  Example   : 
  Returns   : Bio::SeqFeature::Generic
  Arguments : hash reference
</pre> <h3>PRIVATE METHODS</h3> <h3>_initialize_state</h3>
<pre> Title   : _initialize_state
 Usage   : n/a; usually called by _initialize() itself called by new()
 Function: This method is supposed to reset the state such that any 'history'
           is lost. State information that does not change during object
           lifetime is not considered as history, e.g. parent, name, etc shall
           not be reset. An inheriting object should only be concerned with
           state information it introduces itself, and for everything else
           call SUPER::_initialize_state(@args).
           The argument syntax is the same as for new() and _initialize(),
           i.e., named parameters following the -name=&gt;$value convention.
           The following parameters are dealt with by the implementation
           provided here:
              -INPUT, -FH, -FILE
           (tags are case-insensitive).
 Example :
 Returns :
 Args    :
</pre> <h3>_predictions</h3>
<pre>  Usage    : $targetp-&gt;_prediction()
  Purpose  : Returns the number of TargetP predictions
  Returns  : A scalar (number)
  Arguments: n/a
</pre> <h3>_parsed</h3>
<pre> Title     : _parsed
 Usage     : $targetp-&gt;_parsed(1)
 Function  : This method is used to know if the output result is parsed or not
             For internal use only
 Example   :
 Returns   : 1/0
 Arguments : 1/0 for setting
</pre> <h3>_parse_results</h3>
<pre>  Title    : _parse_results
  Usage    : $self-&gt;_parse_results()
  Function : This method parses a TargetP output
             For internal use only
  Example  :
  Returns  : n/a
  Arguments: none
</pre> <h3>_parse_line</h3>
<pre> Title    : _parse_line
 Usage    : $self-&gt;_parse_line($line)
 Function : This method parses the line result
            For internal use only
 Example  :
 Returns  : Hash reference
 Arguemnts: line to parse
</pre> <h3>_add_feature</h3>
<pre> Title    : _add_feature
 Usage    : $self-&gt;_add_feature($feature)
 Function : This method stores a feature object
            For internal use only
 Example  :
 Returns  : n/a
 Arguments: Bio::SeqFeature::Generic
</pre> <h3>_toString_location</h3>
<pre> Title    : _toString_location
 Usage    : $self-&gt;_toString_location($key)
 Function : This method convert the 'one letter code' location to 
            the corresponding definition
            For internal use only
 Example  :
 Returns  : Location or undef
 Arguments: String
</pre>
