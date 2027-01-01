---
title: "Bio::Tools::AmpliconSearch(3)"
name: "bio-tools-ampliconsearch"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-tools-ampliconsearch/"
description: "Bio::Tools::AmpliconSearch – Find amplicons in a template using degenerate PCR primers"
---

<p>Bio::Tools::AmpliconSearch – Find amplicons in a template using degenerate PCR primers</p> <h2>SYNOPSIS</h2>
<pre><code>   use Bio::PrimarySeq;
   use Bio::Tools::AmpliconSearch;
   my $template = Bio::PrimarySeq-&gt;new(
      -seq =&gt; 'aaaaaCCCCaaaaaaaaaaTTTTTTaaaaaCCACaaaaaTTTTTTaaaaaaaaaa',
   );
   my $fwd_primer = Bio::PrimarySeq-&gt;new(
      -seq =&gt; 'CCNC',
   );
   my $rev_primer = Bio::PrimarySeq-&gt;new(
      -seq =&gt; 'AAAAA',
   );
   my $search = Bio::Tools::AmpliconSearch-&gt;new(
      -template   =&gt; $template,
      -fwd_primer =&gt; $fwd_primer,
      -rev_primer =&gt; $rev_primer,
   );
   
   while (my $amplicon = $search-&gt;next_amplicon) {
      print "Found amplicon at position ".$amplicon-&gt;start.'..'.$amplicon-&gt;end.":\n";
      print $amplicon-&gt;seq-&gt;seq."\n\n";
   }
   # Now change the template (but you could change the primers instead) and look
   # for amplicons again
   $template = Bio::PrimarySeq-&gt;new(
      -seq =&gt; 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa',
   );
   $search-&gt;template($template);
   while (my $amplicon = $search-&gt;next_amplicon) {
      print "Found amplicon at position ".$amplicon-&gt;start.'..'.$amplicon-&gt;end.":\n";
      print $amplicon-&gt;seq-&gt;seq."\n\n";
   }</code></pre><h2>DESCRIPTION</h2>
<p>Perform an in silico PCR reaction, i.e. search for amplicons in a given template sequence using the specified degenerate primer.</p>
<p>The template sequence is a sequence object, e.g. Bio::Seq, and the primers can be a sequence or a Bio::SeqFeature::Primer object and contain ambiguous residues as defined in the IUPAC conventions. The primer sequences are converted into regular expressions using Bio::Tools::IUPAC and the matching regions of the template sequence, i.e. the amplicons, are returned as Bio::Seq::PrimedSeq objects.</p>
<p>AmpliconSearch will look for amplicons on both strands (forward and reverse- complement) of the specified template sequence. If the reverse primer is not provided, an amplicon will be returned and span a match of the forward primer to the end of the template. Similarly, when no forward primer is given, match from the beginning of the template sequence. When several amplicons overlap, only the shortest one to more accurately represent the biases of PCR. Future improvements may include modelling the effects of the number of PCR cycles or temperature on the PCR products.</p> <h2>TODO</h2>
<p>Future improvements may include:</p>
<ul> <li>Allowing a small number of primer mismatches</li> <li>Reporting all amplicons, including overlapping ones</li> <li>Putting a limit on the length of amplicons, in accordance with the processivity of the polymerase used</li>
</ul> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to one of the Bioperl mailing lists. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR</h2>
<p>Florent Angly &lt;florent.angly@gmail.com&gt;</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>new</h3>
<pre> Title    : new
 Usage    : my $search = Bio::Tools::AmpliconSearch-&gt;new( );
 Function : Initialize an amplicon search
 Args     : -template       Sequence object for the template sequence. This object
                            will be converted to Bio::Seq if needed in since features
                            (amplicons and primers) will be added to this object.
            -fwd_primer     A sequence object representing the forward primer
            -rev_primer     A sequence object representing the reverse primer
            -primer_file    Read primers from a sequence file. It replaces
                            -fwd_primer and -rev_primer (optional)
            -attach_primers Whether or not to attach primers to Amplicon objects. Default: 0 (off)
 Returns  : A Bio::Tools::AmpliconSearch object
</pre> <h3>template</h3>
<pre> Title    : template
 Usage    : my $template = $search-&gt;template;
 Function : Get/set the template sequence. Setting a new template resets any
            search in progress.
 Args     : Optional Bio::Seq object
 Returns  : A Bio::Seq object
</pre> <h3>fwd_primer</h3>
<pre> Title    : fwd_primer
 Usage    : my $primer = $search-&gt;fwd_primer;
 Function : Get/set the forward primer. Setting a new forward primer resets any
            search in progress.
 Args     : Optional sequence object or primer object or '' to match beginning
            of sequence.            
 Returns  : A sequence object or primer object or undef
</pre> <h3>rev_primer</h3>
<pre> Title    : rev_primer
 Usage    : my $primer = $search-&gt;rev_primer;
 Function : Get/set the reverse primer. Setting a new reverse primer resets any
            search in progress.
 Args     : Optional sequence object or primer object or '' to match end of
            sequence. 
 Returns  : A sequence object or primer object or undef
</pre> <h3>primer_file</h3>
<pre> Title    : primer_file
 Usage    : my ($fwd, $rev) = $search-&gt;primer_file;
 Function : Get/set a sequence file to read the primer from. The first sequence
            must be the forward primer, and the second is the optional reverse
            primer. After reading the file, the primers are set using fwd_primer()
            and rev_primer() and returned.
 Args     : Sequence file
 Returns  : Array containing forward and reverse primers as sequence objects.
</pre> <h3>attach_primers</h3>
<pre> Title    : attach_primers
 Usage    : my $attached = $search-&gt;attach_primers;
 Function : Get/set whether or not to attach primer objects to the amplicon
            objects.
 Args     : Optional integer (1 for yes, 0 for no)
 Returns  : Integer (1 for yes, 0 for no)
</pre> <h3>next_amplicon</h3>
<pre> Title    : next_amplicon
 Usage    : my $amplicon = $search-&gt;next_amplicon;
 Function : Get the next amplicon
 Args     : None
 Returns  : A Bio::SeqFeature::Amplicon object
</pre> <h3>annotate_template</h3>
<pre> Title    : annotate_template
 Usage    : my $template = $search-&gt;annotate_template;
 Function : Search for all amplicons and attach them to the template.
            This is equivalent to running:
               while (my $amplicon = $self-&gt;next_amplicon) {
                  # do something
               }
               my $annotated = $self-&gt;template;
 Args     : None
 Returns  : A Bio::Seq object with attached Bio::SeqFeature::Amplicons (and
            Bio::SeqFeature::Primers if you set -attach_primers to 1).
</pre>
