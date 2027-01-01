---
title: "Bio::Tools::pICalculator(3)"
name: "bio-tools-picalculator"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-tools-picalculator/"
description: "Bio::Tools::pICalculator – calculate the isoelectric point of a protein"
---

<p>Bio::Tools::pICalculator – calculate the isoelectric point of a protein</p> <h2>DESCRIPTION</h2>
<p>Calculates the isoelectric point of a protein, the pH at which there is no overall charge on the protein. Calculates the charge on a protein at a given pH. Can use built-in sets of pK values or custom pK sets.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Bio::Tools::pICalculator;
  use Bio::SeqIO;
  my $in = Bio::SeqIO-&gt;new( -fh =&gt; \*STDIN ,
                            -format =&gt; 'Fasta' );
  my $calc = Bio::Tools::pICalculator-&gt;new(-places =&gt; 2,
                                           -pKset =&gt; 'EMBOSS');
  while ( my $seq = $in-&gt;next_seq ) {
     $calc-&gt;seq($seq);
     my $iep = $calc-&gt;iep;
     print sprintf( "%s\t%s\t%.2f\n",
                    $seq-&gt;id,
                    $iep,
                    $calc-&gt;charge_at_pH($iep) );
     for( my $i = 0; $i &lt;= 14; $i += 0.5 ){
        print sprintf( "pH = %.2f\tCharge = %.2f\n",
                       $i,
                       $calc-&gt;charge_at_pH($i) );
     }
  }</code></pre><h2>SEE ALSO</h2>
<p>http://fields.scripps.edu/DTASelect/20010710-pI-Algorithm.pdf http://emboss.sourceforge.net/apps/cvs/emboss/apps/iep.html http://us.expasy.org/tools/pi_tool.html</p> <h2>LIMITATIONS</h2>
<p>There are various sources for the pK values of the amino acids. The set of pK values chosen will affect the pI reported.</p>
<p>The charge state of each residue is assumed to be independent of the others. Protein modifications (such as a phosphate group) that have a charge are ignored.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to one of the Bioperl mailing lists. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR</h2>
<p>Mark Southern (mark_southern@merck.com). From an algorithm by David Tabb found at http://fields.scripps.edu/DTASelect/20010710-pI-Algorithm.pdf. Modification for Bioperl, additional documentation by Brian Osborne.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2002, Merck &amp; Co. Inc. All Rights Reserved. This module is free software. It may be used, redistributed and/or modified under the terms of the Perl Artistic License (see http://www.perl.com/perl/misc/Artistic.html)</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Private methods are usually preceded by a _.</p> <h3>desc</h3>
<pre> Title   : new
 Usage   : Bio::Tools::pICalculator-&gt;new
 Function: Instantiates the Bio::Tools::pICalculator object
 Example : $calc = Bio::Tools::pICalculator-&gt;new( -pKset =&gt; \%pKvalues,
                                                  # a Bio::Seq object
                                                  -seq =&gt; $seq,
                                                  -places =&gt; 2 );
           or:
           $calc = Bio::Tools::pICalculator-&gt;new( -pKset =&gt; 'string',
                                                  # a Bio::Seq object
                                                  -seq =&gt; $seq,
                                                  -places =&gt; 1 );
           Constructs a new pICalculator. Arguments are a flattened hash.
           Valid, optional keys are:
           pKset - A reference to a hash with key value pairs for the 
                   pK values of the charged amino acids. Required keys
                   are:
                   N_term   C_term   K   R   H   D   E   C   Y
           pKset - A string ( 'DTASelect' or 'EMBOSS' ) that will 
                   specify an internal set of pK values to be used. The 
                   default is 'EMBOSS'
           seq - A Bio::Seq sequence object to analyze
           places - The number of decimal places to use in the
                    isoelectric point calculation. The default is 2.
 Returns : The description
 Args    : The description or none
</pre> <h3>seq</h3>
<pre> Title   : seq
 Usage   : $calc-&gt;seq($seqobj)
 Function: Sets or returns the Bio::Seq used in the calculation
 Example : $seqobj = Bio::Seq-&gt;new(-seq=&gt;&quot;gghhhmmm&quot;,-id=&gt;&quot;GHM&quot;);
           $calc = Bio::Tools::pICalculator-&gt;new;
           $calc-&gt;seq($seqobj);
 Returns : Bio::Seq object
 Args    : Bio::Seq object or none
</pre> <h3>pKset</h3>
<pre> Title   : pKset
 Usage   : $pkSet = $calc-&gt;pKSet(\%pKSet)
 Function: Sets or returns the hash of pK values used in the calculation
 Example : $calc-&gt;pKset('emboss')
 Returns : reference to pKset hash
 Args    : The reference to a pKset hash, a string, or none. Examples:
           pKset - A reference to a hash with key value pairs for the
                   pK values of the charged amino acids. Required keys
                   are:
                   N_term   C_term   K   R   H   D   E   C   Y
           pKset - A valid string ( 'DTASelect' or 'EMBOSS' ) that will 
                   specify an internal set of pK values to be used. The 
                   default is 'EMBOSS'
</pre> <h3>iep</h3>
<pre> Title   : iep
 Usage   : $calc-&gt;iep
 Function: Returns the isoelectric point
 Example : $calc = Bio::Tools::pICalculator-&gt;new(-places =&gt; 2);
           $calc-&gt;seq($seqobj);
           $iep = $calc-&gt;iep;
 Returns : The isoelectric point of the sequence in the Bio::Seq object
 Args    : None
</pre> <h3>charge_at_pH</h3>
<pre> Title   : charge_at_pH
 Usage   : $charge = $calc-&gt;charge_at_pH($pH)
 Function: Sets or gets the description of the sequence
 Example : $calc = Bio::Tools::pICalculator-&gt;new(-places =&gt; 2);
           $calc-&gt;seq($seqobj);
           $charge = $calc-&gt;charge_at_ph(&quot;7&quot;);
 Returns : The predicted charge at the given pH
 Args    : pH
</pre>
