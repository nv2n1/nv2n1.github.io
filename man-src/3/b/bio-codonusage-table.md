---
title: "Bio::CodonUsage::Table(3)"
name: "bio-codonusage-table"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-codonusage-table/"
description: "Bio::CodonUsage::Table – for access to the Codon usage Database at http://www.kazusa.or.jp/codon."
---

<p>Bio::CodonUsage::Table – for access to the Codon usage Database at http://www.kazusa.or.jp/codon.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Bio::CodonUsage::Table;
  use Bio::DB::CUTG;
  use Bio::CodonUsage::IO;
  use Bio::Tools::SeqStats;
  # Get  a codon usage table from web database
  my $cdtable = Bio::DB::CUTG-&gt;new(-sp =&gt; 'Mus musculus',
                                   -gc =&gt; 1);
  # Or from local file
  my $io      = Bio::CodonUsage::IO-&gt;new(-file =&gt; "file");
  my $cdtable = $io-&gt;next_data();
  # Or create your own from a Bio::PrimarySeq compliant object,
  # $codonstats is a ref to a hash of codon name /count key-value pairs
  my $codonstats = Bio::Tools::SeqStats-&gt;count_codons($Seq_objct);
  # '-data' must be specified, '-species' and 'genetic_code' are optional
  my $CUT = Bio::CodonUsage::Table-&gt;new(-data    =&gt; $codonstats,
                                        -species =&gt; 'Hsapiens_kinase');
  print "leu frequency is ", $cdtable-&gt;aa_frequency('LEU'), "\n";
  print "freq of ATG is ", $cdtable-&gt;codon_rel_frequency('ttc'), "\n";
  print "abs freq of ATG is ", $cdtable-&gt;codon_abs_frequency('ATG'), "\n";
  print "number of ATG codons is ", $cdtable-&gt;codon_count('ATG'), "\n";
  print "GC content at position 1 is ", $cdtable-&gt;get_coding_gc('1'), "\n";
  print "total CDSs for Mus musculus  is ", $cdtable-&gt;cds_count(), "\n";</code></pre><h2>DESCRIPTION</h2>
<p>This class provides methods for accessing codon usage table data.</p>
<p>All of the methods at present are simple look-ups of the table or are derived from simple calculations from the table. Future methods could include measuring the codon usage of a sequence , for example, or provide methods for examining codon usage in alignments.</p> <h2>SEE ALSO</h2>
<p>Bio::Tools::CodonTable, Bio::WebAgent, Bio::CodonUsage::IO, Bio::DB::CUTG</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to one of the Bioperl mailing lists. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHORS</h2>
<p>Richard Adams, Richard.Adams@ed.ac.uk</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>new</h3>
<pre> Title   : new
 Usage   : my $cut = Bio::CodonUsage::Table-&gt;new(-data =&gt; $cut_hash_ref,
                                                 -species =&gt; 'H.sapiens_kinase'
                                                 -genetic_code =&gt;1);
 Returns : a reference to a new  Bio::CodonUsage::Table object
 Args    : none or a reference to a hash of codon counts. This constructor is
           designed to be compatible with the output of
           Bio::Tools::SeqUtils::count_codons()
           Species and genetic code parameters can be entered here or via the 
           species() and genetic_code() methods separately.
</pre> <h3>all_aa_frequencies</h3>
<pre> Title   : all_aa_frequencies
 Usage   : my $freq = $cdtable-&gt;all_aa_frequencies();
 Returns : a reference to a hash where each key is an amino acid
           and each value is its frequency in all proteins in that
           species.
 Args    : none
</pre> <h3>codon_abs_frequency</h3>
<pre> Title   : codon_abs_frequency
 Usage   : my $freq = $cdtable-&gt;codon_abs_frequency('CTG');
 Purpose : To return the frequency of that codon as a percentage
           of all codons in the organism. 
 Returns : a percentage frequency
 Args    : a non-ambiguous codon string
</pre> <h3>codon_rel_frequency</h3>
<pre> Title   : codon_rel_frequency
 Usage   : my $freq = $cdtable-&gt;codon_rel_frequency('CTG');
 Purpose : To return the frequency of that codon as a percentage
           of codons coding for the same amino acid. E.g., ATG and TGG
           would return 100 as those codons are unique.
 Returns : a percentage frequency
 Args    : a non-ambiguous codon string
</pre> <h3>probable_codons</h3>
<pre> Title    : probable_codons
 Usage    : my $prob_codons = $cd_table-&gt;probable_codons(10);
 Purpose  : to obtain a list of codons for the amino acid above a given
            threshold % relative frequency
 Returns  : A reference to a hash where keys are 1 letter amino acid  codes
            and values are references to arrays of codons whose frequency
            is above the threshold.
 Arguments: a minimum threshold frequency
</pre> <h3>most_common_codons</h3>
<pre> Title    : most_common_codons
 Usage    : my $common_codons = $cd_table-&gt;most_common_codons();
 Purpose  : To obtain the most common codon for a given amino acid
 Returns  : A reference to a hash where keys are 1 letter amino acid codes
            and the values are the single most common codons for those amino acids
 Arguments: None
</pre> <h3>codon_count</h3>
<pre> Title   : codon_count
 Usage   : my $count = $cdtable-&gt;codon_count('CTG');
 Purpose : To obtain the absolute number of the codons in the
           organism. 
 Returns : an integer
 Args    : a non-ambiguous codon string
</pre> <h3>get_coding_gc</h3>
<pre> Title   : get_coding_gc
 Usage   : my $count = $cdtable-&gt;get_coding_gc(1);
 Purpose : To return the percentage GC composition for the organism at
           codon positions 1,2 or 3, or an average for all coding sequence
          ('all').
 Returns : a number (%-age GC content) or 0 if these fields are undefined
 Args    : 1,2,3 or 'all'.
</pre> <h3>set_coding_gc</h3>
<pre> Title   : set_coding_gc
 Usage   : my $count = $cdtable-&gt;set_coding_gc(-1=&gt;55.78);
 Purpose : To set the percentage GC composition for the organism at
           codon positions 1,2 or 3, or an average for all coding sequence
           ('all').  
 Returns : void
 Args    : a hash where the key must be 1,2,3 or 'all' and the value the %age GC
           at that codon position..
</pre> <h3>species</h3>
<pre> Title     : species
 Usage     : my $sp = $cut-&gt;species();
 Purpose   : Get/setter for species name of codon table
 Returns   : Void or species name string
 Args      : None or species name string
</pre> <h3>genetic_code</h3>
<pre> Title     : genetic_code
 Usage     : my $sp = $cut-&gt;genetic_code();
 Purpose   : Get/setter for genetic_code name of codon table
 Returns   : Void or genetic_code id, 1 by default
 Args      : None or genetic_code id, 1 by default if invalid argument.
</pre> <h3>cds_count</h3>
<pre> Title   : cds_count
 Usage   : my $count = $cdtable-&gt;cds_count();
 Purpose : To retrieve the total number of CDSs used to generate the Codon Table
           for that organism. 
 Returns : an integer
 Args    : none (if retrieving the value) or an integer( if setting ).
</pre> <h3>aa_frequency</h3>
<pre> Title   : aa_frequency
 Usage   : my $freq = $cdtable-&gt;aa_frequency('Leu');
 Purpose : To retrieve the frequency of an amino acid in the organism
 Returns : a percentage
 Args    : a 1 letter or 3 letter string representing the amino acid
</pre> <h3>common_codon</h3>
<pre> Title   : common_codon
 Usage   : my $freq = $cdtable-&gt;common_codon('Leu');
 Purpose : To retrieve the frequency of the most common codon of that aa
 Returns : a percentage
 Args    : a 1 letter or 3 letter string representing the amino acid
</pre> <h3>rare_codon</h3>
<pre> Title   : rare_codon
 Usage   : my $freq = $cdtable-&gt;rare_codon('Leu');
 Purpose : To retrieve the frequency of the least common codon of that aa
 Returns : a percentage
 Args    : a 1 letter or 3 letter string representing the amino acid
</pre>
