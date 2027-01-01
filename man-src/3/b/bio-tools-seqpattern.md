---
title: "Bio::Tools::SeqPattern(3)"
name: "bio-tools-seqpattern"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-tools-seqpattern/"
description: "Bio::Tools::SeqPattern – represent a sequence pattern or motif"
---

<p>Bio::Tools::SeqPattern – represent a sequence pattern or motif</p> <h2>SYNOPSIS</h2>
<pre><code> use Bio::Tools::SeqPattern;
 my $pat1     = 'T[GA]AA...TAAT';
 my $pattern1 = Bio::Tools::SeqPattern-&gt;new(-SEQ =&gt;$pat1, -TYPE =&gt;'Dna');
 my $pat2     = '[VILM]R(GXX){3,2}...[^PG]';
 my $pattern2 = Bio::Tools::SeqPattern-&gt;new(-SEQ =&gt;$pat2, -TYPE =&gt;'Amino');</code></pre><h2>DESCRIPTION</h2>
<p>Bio::Tools::SeqPattern module encapsulates generic data and methods for manipulating regular expressions describing nucleic or amino acid sequence patterns (a.k.a, &quot;motifs&quot;), such as the ones produced by Bio::Tools::IUPAC.</p>
<p>Bio::Tools::SeqPattern is a concrete class that inherits from Bio::Seq.</p>
<p>This class grew out of a need to have a standard module for doing routine tasks with sequence patterns such as:</p>

<pre>  -- Forming a reverse-complement version of a nucleotide sequence pattern
  -- Expanding patterns containing ambiguity codes
  -- Checking for invalid regexp characters
  -- Untainting yet preserving special characters in the pattern
</pre>
<p>Other features to look for in the future:</p>

<pre>  -- Full pattern syntax checking
  -- Conversion between expanded and condensed forms of the pattern
</pre> <h2>MOTIVATIONS</h2>
<p>A key motivation for Bio::Tools::SeqPattern is to have a way to generate a reverse complement of a nucleotide sequence pattern. This makes possible simultaneous pattern matching on both sense and anti-sense strands of a query sequence.</p>
<p>In principle, one could do such a search more inefficiently by testing against both sense and anti-sense versions of a sequence. It is entirely equivalent to test a regexp containing both sense and anti-sense versions of the *pattern* against one copy of the sequence. The latter approach is much more efficient since:</p>

<pre>   1) You need only one copy of the sequence.
   2) Only one regexp is executed.
   3) Regexp patterns are typically much smaller than sequences.
</pre>
<p>Patterns can be quite complex and it is often difficult to generate the reverse complement pattern. The Bioperl SeqPattern.pm addresses this problem, providing a convenient set of tools for working with biological sequence regular expressions.</p>
<p>Not all patterns have been tested. If you discover a pattern that is not handled properly by Bio::Tools::SeqPattern.pm, please send me some email (sac@bioperl.org). Thanks.</p> <h2>OTHER FEATURES</h2> <h3>Extended Alphabet Support</h3>
<p>This module supports the same set of ambiguity codes for nucleotide sequences as supported by Bio::Seq. These ambiguity codes define the behavior or the expand method.</p>

<pre> ------------------------------------------
 Symbol       Meaning      Nucleic Acid
 ------------------------------------------
  A            A           (A)denine
  C            C           (C)ytosine
  G            G           (G)uanine
  T            T           (T)hymine
  U            U           (U)racil
  M          A or C        a(M)ino group
  R          A or G        pu(R)ine
  W          A or T        (W)eak bond
  S          C or G        (S)trong bond
  Y          C or T        p(Y)rimidine
  K          G or T        (K)eto group
  V        A or C or G
  H        A or C or T
  D        A or G or T
  B        C or G or T
  X      G or A or T or C
  N      G or A or T or C
  .      G or A or T or C
 ------------------------------------------
 Symbol           Meaning
 ------------------------------------------
 A        Alanine
 C        Cysteine
 D        Aspartic Acid
 E        Glutamic Acid
 F        Phenylalanine
 G        Glycine
 H        Histidine
 I        Isoleucine
 K        Lysine
 L        Leucine
 M        Methionine
 N        Asparagine
 P        Proline
 Q        Glutamine
 R        Arginine
 S        Serine
 T        Threonine
 V        Valine
 W        Tryptophan
 Y        Tyrosine
 B        Aspartic Acid, Asparagine
 Z        Glutamic Acid, Glutamine
 X        Any amino acid
 .        Any amino acid
</pre> <h3>Multiple Format Support</h3>
<p>Ultimately, this module should be able to build SeqPattern.pm objects using a variety of pattern formats such as ProSite, Blocks, Prints, GCG, etc. Currently, this module only supports patterns using a grep-like syntax.</p> <h2>USAGE</h2>
<p>A simple demo script called seq_pattern.pl is included in the examples/ directory of the central Bioperl distribution.</p> <h2>SEE ALSO</h2>
<p>Bio::Seq - Lightweight sequence object.</p>
<p>Bio::Tools::IUPAC - The IUPAC code for degenerate residues and their conversion to a regular expression.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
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
<p>Steve Chervitz, sac-at-bioperl.org</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 1997-8 Steve Chervitz. All Rights Reserved. This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>new</h2>
<pre> Title     : new
 Usage     : my $seqpat = Bio::Tools::SeqPattern-&gt;new();
 Purpose   : Verifies that the type is correct for superclass (Bio::Seq.pm)
           : and calls superclass constructor last.
 Returns   : n/a
 Argument  : Parameters passed to new()
 Throws    : Exception if the pattern string (seq) is empty.
 Comments  : The process of creating a new SeqPattern.pm object
           : ensures that the pattern string is untained.
</pre>
<p>See Also : Bio::Root::Root::new, <br/> Bio::Seq::_initialize</p> <h2>alphabet_ok</h2>
<pre> Title     : alphabet_ok
 Usage     : $mypat-&gt;alphabet_ok;
 Purpose   : Checks for invalid regexp characters.
           : Overrides Bio::Seq::alphabet_ok() to allow
           : additional regexp characters ,.*()[]&lt;&gt;{}^$
           : in addition to the standard genetic alphabet.
           : Also untaints the pattern and sets the sequence
           : object's sequence to the untained string.
 Returns   : Boolean (1 | 0)
 Argument  : n/a
 Throws    : Exception if the pattern contains invalid characters.
 Comments  : Does not call the superclass method.
           : Actually permits any alphanumeric, not just the
           : standard genetic alphabet.
</pre> <h2>expand</h2>
<pre> Title     : expand
 Usage     : $seqpat_object-&gt;expand();
 Purpose   : Expands the sequence pattern using special ambiguity codes.
 Example   : $pat = $seq_pat-&gt;expand();
 Returns   : String containing fully expanded sequence pattern
 Argument  : n/a
 Throws    : Exception if sequence type is not recognized
           : (i.e., is not one of [DR]NA, Amino)
</pre>
<p>See Also : &quot;Extended Alphabet Support&quot;, _expand_pep(), _expand_nuc()</p> <h2>_expand_pep</h2>
<pre> Title     : _expand_pep
 Usage     : n/a; automatically called by expand()
 Purpose   : Expands peptide patterns
 Returns   : String (the expanded pattern)
 Argument  : String (the unexpanded pattern)
 Throws    : n/a
</pre>
<p>See Also : expand(), _expand_nuc()</p> <h2>_expand_nuc</h2>
<pre> Title     : _expand_nuc
 Purpose   : Expands nucleotide patterns
 Returns   : String (the expanded pattern)
 Argument  : String (the unexpanded pattern)
 Throws    : n/a
</pre>
<p>See Also : expand(), _expand_pep()</p> <h2>revcom</h2>
<pre> Title     : revcom
 Usage     : revcom([1]);
 Purpose   : Forms a pattern capable of recognizing the reverse complement
           : version of a nucleotide sequence pattern.
 Example   : $pattern_object-&gt;revcom();
           : $pattern_object-&gt;revcom(1); ## returns expanded rev complement pattern.
 Returns   : Object reference for a new Bio::Tools::SeqPattern containing
           : the revcom of the current pattern as its sequence.
 Argument  : (1) boolean (optional) (default= false)
           :     true : expand the pattern before rev-complementing.
           :     false: don't expand pattern before or after rev-complementing.
 Throws    : Exception if called for amino acid sequence pattern.
 Comments  : This method permits the simultaneous searching of both
           : sense and anti-sense versions of a nucleotide pattern
           : by means of a grep-type of functionality in which any
           : number of patterns may be or-ed into the recognition
           : pattern.
           : Overrides Bio::Seq::revcom() and calls it first thing.
           : The order of _fixpat() calls is critical.
</pre>
<p>See Also : Bio::Seq::revcom, &quot;_fixpat_1&quot;, &quot;_fixpat_2&quot;, &quot;_fixpat_3&quot;, &quot;_fixpat_4&quot;, &quot;_fixpat_5&quot;</p> <h2>backtranslate</h2>
<pre> Title     : backtranslate
 Usage     : backtranslate();
 Purpose   : Produce a degenerate oligonucleotide whose translation would produce
           : the original protein motif.
 Example   : $pattern_object-&gt;backtranslate();
 Returns   : Object reference for a new Bio::Tools::SeqPattern containing
           : the reverse translation of the current pattern as its sequence.
 Throws    : Exception if called for nucleotide sequence pattern.
</pre> <h2>_fixpat_1</h2>
<pre> Title     : _fixpat_1
 Usage     : n/a; called automatically by revcom()
 Purpose   : Utility method for revcom()
           : Converts all {7,5} --&gt; {5,7}     (Part I)
           :           and [T^] --&gt; [^T]      (Part II)
           :           and *N   --&gt; N*        (Part III)
 Returns   : String (the new, partially reversed pattern)
 Argument  : String (the expanded pattern)
 Throws    : n/a
</pre>
<p>See Also : revcom()</p> <h2>_fixpat_2</h2>
<pre> Title     : _fixpat_2
 Usage     : n/a; called automatically by revcom()
 Purpose   : Utility method for revcom()
           : Converts all {5,7}Y ---&gt; Y{5,7}
           :          and {10,}. ---&gt; .{10,}
 Returns   : String (the new, partially reversed pattern)
 Argument  : String (the expanded, partially reversed pattern)
 Throws    : n/a
</pre>
<p>See Also : revcom()</p> <h2>_fixpat_3</h2>
<pre> Title     : _fixpat_3
 Usage     : n/a; called automatically by revcom()
 Purpose   : Utility method for revcom()
           : Converts all {5,7}(XXX) ---&gt; (XXX){5,7}
 Returns   : String (the new, partially reversed pattern)
 Argument  : String (the expanded, partially reversed pattern)
 Throws    : n/a
</pre>
<p>See Also : revcom()</p> <h2>_fixpat_4</h2>
<pre> Title     : _fixpat_4
 Usage     : n/a; called automatically by revcom()
 Purpose   : Utility method for revcom()
           : Converts all {5,7}[XXX] ---&gt; [XXX]{5,7}
 Returns   : String (the new, partially reversed pattern)
 Argument  : String (the expanded, partially reversed  pattern)
 Throws    : n/a
</pre>
<p>See Also : revcom()</p> <h2>_fixpat_5</h2>
<pre> Title     : _fixpat_5
 Usage     : n/a; called automatically by revcom()
 Purpose   : Utility method for revcom()
           : Converts all *[XXX]  ---&gt; [XXX]*
           :          and *(XXX)  ---&gt; (XXX)*
 Returns   : String (the new, partially reversed pattern)
 Argument  : String (the expanded, partially reversed pattern)
 Throws    : n/a
</pre>
<p>See Also : revcom()</p> <h2>_fixpat_6</h2>
<pre> Title     : _fixpat_6
 Usage     : n/a; called automatically by revcom()
 Purpose   : Utility method for revcom()
           : Converts all ?Y{5,7}  ---&gt; Y{5,7}?
           :          and ?(XXX){5,7}  ---&gt; (XXX){5,7}?
           :          and ?[XYZ]{5,7}  ---&gt; [XYZ]{5,7}?
 Returns   : String (the new, partially reversed pattern)
 Argument  : String (the expanded, partially reversed pattern)
 Throws    : n/a
</pre>
<p>See Also : revcom()</p> <h3>str</h3>
<pre> Title   : str
 Usage   : $obj-&gt;str($newval)
 Function:
 Returns : value of str
 Args    : newvalue (optional)
</pre> <h3>type</h3>
<pre> Title   : type
 Usage   : $obj-&gt;type($newval)
 Function:
 Returns : value of type
 Args    : newvalue (optional)
</pre> <h2>FOR DEVELOPERS ONLY</h2> <h3>Data Members</h3>
<p>Information about the various data members of this module is provided for those wishing to modify or understand the code. Two things to bear in mind:</p>
<dl> 
<dt>1 Do NOT rely on these in any code outside of this module.</dt> 
<dd>All data members are prefixed with an underscore to signify that they are private. Always use accessor methods. If the accessor doesn't exist or is inadequate, create or modify an accessor (and let me know, too!).</dd> 
<dt>2 This documentation may be incomplete and out of date.</dt> 
<dd>It is easy for this documentation to become obsolete as this module is still evolving. Always double check this info and search for members not described here.</dd>
</dl>
<p>An instance of Bio::Tools::RestrictionEnzyme.pm is a blessed reference to a hash containing all or some of the following fields:</p>

<pre> FIELD          VALUE
 ------------------------------------------------------------------------
 _rev     : The corrected reverse complement of the fully expanded pattern.
 INHERITED DATA MEMBERS:
 _seq     : (From Bio::Seq.pm) The original, unexpanded input sequence after untainting.
 _type    : (From Bio::Seq.pm) 'Dna' or 'Amino'
</pre>
