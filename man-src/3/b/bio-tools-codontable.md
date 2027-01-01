---
title: "Bio::Tools::CodonTable(3)"
name: "bio-tools-codontable"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-tools-codontable/"
description: "Bio::Tools::CodonTable – Codon table object"
---

<p>Bio::Tools::CodonTable – Codon table object</p> <h2>SYNOPSIS</h2>
<pre><code>  # This is a read-only class for all known codon tables.  The IDs are
  # the ones used by nucleotide sequence databases.  All common IUPAC
  # ambiguity codes for DNA, RNA and amino acids are recognized.
  use Bio::Tools::CodonTable;
  # defaults to ID 1 "Standard"
  $myCodonTable   = Bio::Tools::CodonTable-&gt;new();
  $myCodonTable2  = Bio::Tools::CodonTable-&gt;new( -id =&gt; 3 );
  # change codon table
  $myCodonTable-&gt;id(5);
  # examine codon table
  print  join (' ', "The name of the codon table no.", $myCodonTable-&gt;id(4),
           "is:", $myCodonTable-&gt;name(), "\n");
  # print possible codon tables
  $tables = Bio::Tools::CodonTable-&gt;tables;
  while ( ($id,$name) = each %{$tables} ) {
    print "$id = $name\n";
  }
  # translate a codon
  $aa = $myCodonTable-&gt;translate('ACU');
  $aa = $myCodonTable-&gt;translate('act');
  $aa = $myCodonTable-&gt;translate('ytr');
  # reverse translate an amino acid
  @codons = $myCodonTable-&gt;revtranslate('A');
  @codons = $myCodonTable-&gt;revtranslate('Ser');
  @codons = $myCodonTable-&gt;revtranslate('Glx');
  @codons = $myCodonTable-&gt;revtranslate('cYS', 'rna');
  # reverse translate an entire amino acid sequence into a IUPAC
  # nucleotide string
  my $seqobj    = Bio::PrimarySeq-&gt;new(-seq =&gt; 'FHGERHEL');
  my $iupac_str = $myCodonTable-&gt;reverse_translate_all($seqobj);
  # boolean tests
  print "Is a start\n"       if $myCodonTable-&gt;is_start_codon('ATG');
  print "Is a terminator\n"  if $myCodonTable-&gt;is_ter_codon('tar');
  print "Is a unknown\n"     if $myCodonTable-&gt;is_unknown_codon('JTG');</code></pre><h2>DESCRIPTION</h2>
<p>Codon tables are also called translation tables or genetic codes since that is what they represent. A bit more complete picture of the full complexity of codon usage in various taxonomic groups is presented at the NCBI Genetic Codes Home page.</p>
<p>CodonTable is a BioPerl class that knows all current translation tables that are used by primary nucleotide sequence databases (GenBank, EMBL and DDBJ). It provides methods to output information about tables and relationships between codons and amino acids.</p>
<p>This class and its methods recognized all common IUPAC ambiguity codes for DNA, RNA and animo acids. The translation method follows the conventions in EMBL and TREMBL databases.</p>
<p>It is a nuisance to separate RNA and cDNA representations of nucleic acid transcripts. The CodonTable object accepts codons of both type as input and allows the user to set the mode for output when reverse translating. Its default for output is DNA.</p>
<p>Note:</p>
<p>This class deals primarily with individual codons and amino acids. However in the interest of speed you can translate longer sequence, too. The full complexity of protein translation is tackled by Bio::PrimarySeqI::translate.</p>
<p>The amino acid codes are IUPAC recommendations for common amino acids:</p>

<pre>          A           Ala            Alanine
          R           Arg            Arginine
          N           Asn            Asparagine
          D           Asp            Aspartic acid
          C           Cys            Cysteine
          Q           Gln            Glutamine
          E           Glu            Glutamic acid
          G           Gly            Glycine
          H           His            Histidine
          I           Ile            Isoleucine
          L           Leu            Leucine
          K           Lys            Lysine
          M           Met            Methionine
          F           Phe            Phenylalanine
          P           Pro            Proline
          O           Pyl            Pyrrolysine (22nd amino acid)
          U           Sec            Selenocysteine (21st amino acid)
          S           Ser            Serine
          T           Thr            Threonine
          W           Trp            Tryptophan
          Y           Tyr            Tyrosine
          V           Val            Valine
          B           Asx            Aspartic acid or Asparagine
          Z           Glx            Glutamine or Glutamic acid
          J           Xle            Isoleucine or Valine (mass spec ambiguity)
          X           Xaa            Any or unknown amino acid
</pre>
<p>It is worth noting that, &quot;Bacterial&quot; codon table no. 11 produces an polypeptide that is, confusingly, identical to the standard one. The only differences are in available initiator codons.</p>
<p>NCBI Genetic Codes home page: <br/> (Last update of the Genetic Codes: Nov. 18, 2016) <br/> https://www.ncbi.nlm.nih.gov/Taxonomy/Utils/wprintgc.cgi?mode=c</p>
<p>ASN.1 version with ids 1 to 25 is at: <br/> ftp://ftp.ncbi.nih.gov/entrez/misc/data/gc.prt</p>
<p>Thanks to Matteo diTomasso for the original Perl implementation of these tables.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to the Bioperl mailing lists Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Heikki Lehvaslaiho</h2>
<p>Email: heikki-at-bioperl-dot-org</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>id</h3>
<pre> Title   : id
 Usage   : $obj-&gt;id(3); $id_integer = $obj-&gt;id();
 Function: Sets or returns the id of the translation table.  IDs are
           integers from 0 (special ATG-only start) to 25, excluding
           7-8 and 17-20 which have been removed. If an invalid ID is
           given the method returns 1, the standard table.
 Example :
 Returns : value of id, a scalar, warn and fall back to 1 (standard table)
           if specified id is not valid
 Args    : newvalue (optional)
</pre> <h3>name</h3>
<pre> Title   : name
 Usage   : $obj-&gt;name()
 Function: returns the descriptive name of the translation table
 Example :
 Returns : A string
 Args    : None
</pre> <h3>tables</h3>
<pre> Title   : tables
 Usage   : $obj-&gt;tables()  or  Bio::Tools::CodonTable-&gt;tables()
 Function: returns a hash reference where each key is a valid codon
           table id() number, and each value is the corresponding
           codon table name() string
 Example :
 Returns : A hashref
 Args    : None
</pre> <h3>translate</h3>
<pre> Title   : translate
 Usage   : $obj-&gt;translate('YTR')
 Function: Returns a string of one letter amino acid codes from
           nucleotide sequence input. The imput can be of any length.
           Returns 'X' for unknown codons and codons that code for
           more than one amino acid. Returns an empty string if input
           is not three characters long. Exceptions for these are:
             - IUPAC amino acid code B for Aspartic Acid and
               Asparagine, is used.
             - IUPAC amino acid code Z for Glutamic Acid, Glutamine is
               used.
             - if the codon is two nucleotides long and if by adding
               an a third character 'N', it codes for a single amino
               acid (with exceptions above), return that, otherwise
               return empty string.
           Returns empty string for other input strings that are not
           three characters long.
 Example :
 Returns : a string of one letter ambiguous IUPAC amino acid codes
 Args    : ambiguous IUPAC nucleotide string
</pre> <h3>translate_strict</h3>
<pre> Title   : translate_strict
 Usage   : $obj-&gt;translate_strict('ACT')
 Function: returns one letter amino acid code for a codon input
           Fast and simple translation. User is responsible to resolve
           ambiguous nucleotide codes before calling this
           method. Returns 'X' for unknown codons and an empty string
           for input strings that are not three characters long.
           It is not recommended to use this method in a production
           environment. Use method translate, instead.
 Example :
 Returns : A string
 Args    : a codon = a three nucleotide character string
</pre> <h3>revtranslate</h3>
<pre> Title   : revtranslate
 Usage   : $obj-&gt;revtranslate('G')
 Function: returns codons for an amino acid
           Returns an empty string for unknown amino acid
           codes. Ambiguous IUPAC codes Asx,B, (Asp,D; Asn,N) and
           Glx,Z (Glu,E; Gln,Q) are resolved. Both single and three
           letter amino acid codes are accepted. '*' and 'Ter' are
           used for terminator.
           By default, the output codons are shown in DNA.  If the
           output is needed in RNA (tr/t/u/), add a second argument
           'RNA'.
 Example : $obj-&gt;revtranslate('Gly', 'RNA')
 Returns : An array of three lower case letter strings i.e. codons
 Args    : amino acid, 'RNA'
</pre> <h3>reverse_translate_all</h3>
<pre> Title   : reverse_translate_all
 Usage   : my $iup_str = $cttable-&gt;reverse_translate_all($seq_object)
           my $iup_str = $cttable-&gt;reverse_translate_all($seq_object,
                                                         $cutable,
                                                         15);
 Function: reverse translates a protein sequence into IUPAC nucleotide
           sequence. An 'X' in the protein sequence is converted to 'NNN'
           in the nucleotide sequence.
 Returns : a string
 Args    : a Bio::PrimarySeqI compatible object (mandatory)
           a Bio::CodonUsage::Table object and a threshold if only
             codons with a relative frequency above the threshold are
             to be considered.
</pre> <h3>reverse_translate_best</h3>
<pre> Title   : reverse_translate_best
 Usage   : my $str = $cttable-&gt;reverse_translate_best($seq_object,$cutable);
 Function: Reverse translates a protein sequence into plain nucleotide
           sequence (GATC), uses the most common codon for each amino acid
 Returns : A string
 Args    : A Bio::PrimarySeqI compatible object and a Bio::CodonUsage::Table object
</pre> <h3>is_start_codon</h3>
<pre> Title   : is_start_codon
 Usage   : $obj-&gt;is_start_codon('ATG')
 Function: returns true (1) for all codons that can be used as a
           translation start, false (0) for others.
 Example : $myCodonTable-&gt;is_start_codon('ATG')
 Returns : boolean
 Args    : codon
</pre> <h3>is_ter_codon</h3>
<pre> Title   : is_ter_codon
 Usage   : $obj-&gt;is_ter_codon('GAA')
 Function: returns true (1) for all codons that can be used as a
           translation tarminator, false (0) for others.
 Example : $myCodonTable-&gt;is_ter_codon('ATG')
 Returns : boolean
 Args    : codon
</pre> <h3>is_unknown_codon</h3>
<pre> Title   : is_unknown_codon
 Usage   : $obj-&gt;is_unknown_codon('GAJ')
 Function: returns false (0) for all codons that are valid,
        true (1) for others.
 Example : $myCodonTable-&gt;is_unknown_codon('NTG')
 Returns : boolean
 Args    : codon
</pre> <h3>unambiguous_codons</h3>
<pre> Title   : unambiguous_codons
 Usage   : @codons = $self-&gt;unambiguous_codons('ACN')
 Returns : array of strings (one-letter unambiguous amino acid codes)
 Args    : a codon = a three IUPAC nucleotide character string
</pre> <h3>_unambiquous_codons</h3>
<p>deprecated, now an alias for unambiguous_codons</p> <h3>add_table</h3>
<pre> Title   : add_table
 Usage   : $newid = $ct-&gt;add_table($name, $table, $starts)
 Function: Add a custom Codon Table into the object.
           Know what you are doing, only the length of
           the argument strings is checked!
 Returns : the id of the new codon table
 Args    : name, a string, optional (can be empty)
           table, a string of 64 characters
           startcodons, a string of 64 characters, defaults to standard
</pre>
