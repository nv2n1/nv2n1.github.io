---
title: "Bio::Tools::HMMER::Results(3)"
name: "bio-tools-hmmer-results"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-tools-hmmer-results/"
description: "Bio::Tools::HMMER::Results – Object representing HMMER output results"
---

<p>Bio::Tools::HMMER::Results – Object representing HMMER output results</p> <h2>SYNOPSIS</h2>
<pre><code>   # parse a hmmsearch file (can also parse a hmmpfam file)
   $res = Bio::Tools::HMMER::Results-&gt;new( -file =&gt; 'output.hmm' ,
                                          -type =&gt; 'hmmsearch');
   # print out the results for each sequence
   foreach $seq ( $res-&gt;each_Set ) {
       print "Sequence bit score is",$seq-&gt;bits,"\n";
       foreach $domain ( $seq-&gt;each_Domain ) {
           print " Domain start ",$domain-&gt;start," end ",$domain-&gt;end,
           " score ",$domain-&gt;bits,"\n";
       }
   }
   # new result object on a sequence/domain cutoff of
   # 25 bits sequence, 15 bits domain
   $newresult = $res-&gt;filter_on_cutoff(25,15);
   # alternative way of getting out all domains directly
   foreach $domain ( $res-&gt;each_Domain ) {
       print "Domain on ",$domain-&gt;seq_id," with score ",
       $domain-&gt;bits," evalue ",$domain-&gt;evalue,"\n";
   }</code></pre><h2>DESCRIPTION</h2>
<p>This object represents HMMER output, either from hmmsearch or hmmpfam. For hmmsearch, a series of HMMER::Set objects are made, one for each sequence, which have the the bits score for the object. For hmmpfam searches, only one Set object is made.</p>
<p>These objects come from the original HMMResults modules used internally in Pfam, written by Ewan Birney. Ewan then converted them to BioPerl objects in 1999. That conversion is meant to be backwardly compatible, but may not be (caveat emptor).</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to one of the Bioperl mailing lists. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Ewan Birney</h2>
<p>Email birney@ebi.ac.uk</p> <h2>CONTRIBUTORS</h2>
<p>Jason Stajich, jason-at-bioperl.org</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>next_feature</h3>
<pre> Title   : next_feature
 Usage   : while( my $feat = $res-&gt;next_feature ) { # do something }
 Function: SeqAnalysisParserI implementing function
 Example :
 Returns : A Bio::SeqFeatureI compliant object, in this case,
           each DomainUnit object, ie, flattening the Sequence
           aspect of this.
 Args    : None
</pre> <h3>number</h3>
<pre> Title   : number
 Usage   : print &quot;There are &quot;,$res-&gt;number,&quot; domains hit\n&quot;;
 Function: provides the number of domains in the HMMER report
</pre> <h3>seqfile</h3>
<pre> Title   : seqfile
 Usage   : $obj-&gt;seqfile($newval)
 Function:
 Example :
 Returns : value of seqfile
 Args    : newvalue (optional)
</pre> <h3>hmmfile</h3>
<pre> Title   : hmmfile
 Usage   : $obj-&gt;hmmfile($newval)
 Function:
 Example :
 Returns : value of hmmfile
 Args    : newvalue (optional)
</pre> <h3>add_Domain</h3>
<pre> Title   : add_Domain
 Usage   : $res-&gt;add_Domain($unit)
 Function: adds a domain to the results array. Mainly used internally.
 Args    : A Bio::Tools::HMMER::Domain
</pre> <h3>each_Domain</h3>
<pre> Title   : each_Domain
 Usage   : foreach $domain ( $res-&gt;each_Domain() )
 Function: array of Domain units which are held in this report
 Returns : array
 Args    : none
</pre> <h3>domain_bits_cutoff_from_evalue</h3>
<pre> Title   : domain_bits_cutoff_from_evalue
 Usage   : $cutoff = domain_bits_cutoff_from_evalue(0.01);
 Function: return a bits cutoff from an evalue using the
           scores here. Somewhat interesting logic:
            Find the two bit score which straddle the evalue
            if( 25 is between these two points) return 25
            else return the midpoint.
           This logic tries to ensure that with large signal to
           noise separation one still has sensible 25 bit cutoff
 Returns :
 Args    :
</pre> <h3>write_FT_output</h3>
<pre> Title   : write_FT_output
 Usage   : $res-&gt;write_FT_output(\*STDOUT,'DOMAIN')
 Function: writes feature table output ala swissprot
 Returns :
 Args    :
</pre> <h3>filter_on_cutoff</h3>
<pre> Title   : filter_on_cutoff
 Usage   : $newresults = $results-&gt;filter_on_cutoff(25,15);
 Function: Produces a new HMMER::Results module which has
           been trimmed at the cutoff.
 Returns : a Bio::Tools::HMMER::Results module
 Args    : sequence cutoff and domain cutoff. in bits score
           if you want one cutoff, simply use same number both places
</pre> <h3>write_ascii_out</h3>
<pre> Title   : write_ascii_out
 Usage   : $res-&gt;write_ascii_out(\*STDOUT)
 Function: writes as
           seq seq_start seq_end model-acc model_start model_end model_name
 Returns :
 Args    :
  FIXME: Now that we have no modelacc, this is probably a bad thing.
</pre> <h3>write_GDF_bits</h3>
<pre> Title   : write_GDF_bits
 Usage   : $res-&gt;write_GDF_bits(25,15,\*STDOUT)
 Function: writes GDF format with a sequence,domain threshold
 Returns :
 Args    :
</pre> <h3>add_Set</h3>
<pre> Title   : add_Set
 Usage   : Mainly internal function
 Function:
 Returns :
 Args    :
</pre> <h3>each_Set</h3>
<pre> Title   : each_Set
 Usage   :
 Function:
 Returns :
 Args    :
</pre> <h3>get_Set</h3>
<pre> Title   : get_Set
 Usage   : $set = $res-&gt;get_Set('sequence-name');
 Function: returns the Set for a particular sequence
 Returns : a HMMER::Set object
 Args    : name of the sequence
</pre> <h3>_parse_hmmpfam</h3>
<pre> Title   : _parse_hmmpfam
 Usage   : $res-&gt;_parse_hmmpfam($filehandle)
 Function:
 Returns :
 Args    :
</pre> <h3>_parse_hmmsearch</h3>
<pre> Title   : _parse_hmmsearch
 Usage   : $res-&gt;_parse_hmmsearch($filehandle)
 Function:
 Returns :
 Args    :
</pre> <h3>parsetype</h3>
<pre> Title   : parsetype
 Usage   : $obj-&gt;parsetype($newval)
 Function:
 Returns : value of parsetype
 Args    : newvalue (optional)
</pre>
