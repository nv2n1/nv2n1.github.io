---
title: "Bio::Seq::Meta(3)"
name: "bio-seq-meta"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-seq-meta/"
description: "Bio::Seq::Meta – Generic superclass for sequence objects with residue-based meta information"
---

<p>Bio::Seq::Meta – Generic superclass for sequence objects with residue-based meta information</p> <h2>SYNOPSIS</h2>
<pre><code>  use Bio::LocatableSeq;
  use Bio::Seq::Meta;
  use Bio::Tools::OddCodes;
  use Bio::SeqIO;
  my $seq = Bio::Seq::Meta-&gt;new(-id=&gt;'test',
                                   -seq=&gt;'ACTGCTAGCT',
                                   -start=&gt;2434,
                                   -end=&gt;2443,
                                   -strand=&gt;1,
                                   -verbose=&gt;1, # to see warnings
                                  );
  # the existing sequence object can be a Bio::PrimarySeq, too
  # to test this is a meta seq object
  $seq-&gt;isa("Bio::Seq::Meta")
      || $seq-&gt;throw("$seq is not a Bio::Seq::Meta");
  $seq-&gt;meta('1234567890');
  $seq = Bio::Seq::Meta-&gt;new(-id=&gt;'test',
                             -seq=&gt;'HACILMIFGT',
                             -start=&gt;2434,
                             -end=&gt;2443,
                             -strand=&gt;1,
                             -meta=&gt;'1234567890',
                             -verbose=&gt;1, # to see warnings
                            );
  # accessors
  $string     = $seq-&gt;meta_text();
  $substring  = $seq-&gt;submeta_text(2,5);
  $unique_key = $seq-&gt;accession_number();
  # storing output from Bio::Tools::OddCodes as meta data
  my $protcodes = Bio::Tools::OddCodes-&gt;new(-seq =&gt; $seq);
  my @codes = qw(structural chemical functional charge hydrophobic);
  map { $seq-&gt;named_meta($_, ${$protcodes-&gt;$_($seq) } )} @codes;
  my $out = Bio::SeqIO-&gt;new(-format=&gt;'metafasta');
  $out-&gt;write_seq($seq);</code></pre><h2>DESCRIPTION</h2>
<p>This class implements generic methods for sequences with residue-based meta information. Meta sequences with meta data are Bio::LocatableSeq objects with additional methods to store that meta information. See Bio::LocatableSeq and Bio::Seq::MetaI.</p>
<p>The meta information in this class is always one character per residue long and blank values are space characters (ASCII 32).</p>
<p>After the latest rewrite, the meta information no longer covers all the residues automatically. Methods to check the length of meta information (meta_length)and to see if the ends are flushed to the sequence have been added (is_flush). To force the old functionality, set force_flush to true.</p>
<p>It is assumed that meta data values do not depend on the nucleotide sequence strand value.</p>
<p>Application specific implementations should inherit from this class to override and add to these methods.</p>
<p>Bio::Seq::Meta::Array allows for more complex meta values (scalars or objects) to be used.</p> <h3>Method naming</h3>
<p>Character based meta data is read and set by method <b>meta()</b> and its variants. These are the suffixes and prefixes used in the variants:</p>

<pre>    [named_] [sub] meta [_text]
</pre>
<dl> 
<dt>_text</dt> 
<dd>Suffix <b>_text</b> guaranties that output is a string. Note that it does not limit the input. <p>In this implementation, the output is always text, so these methods are redundant.</p> </dd> 
<dt>sub</dt> 
<dd>Prefix <b>sub</b>, like in <b>subseq()</b>, means that the method applies to sub region of the sequence range and takes start and end as arguments. Unlike <b>subseq()</b>, these methods are able to set values. If the range is not defined, it defaults to the complete sequence.</dd> 
<dt>named</dt> 
<dd>Prefix <b>named_</b> in method names allows the used to attach multiple meta strings to one sequence by explicitly naming them. The name is always the first argument to the method. The &quot;unnamed&quot; methods use the class wide default name for the meta data and are thus special cases &quot;named&quot; methods. <p>Note that internally names are keys in a hash and any misspelling of a name will silently store the data under a wrong name. The used names (keys) can be retrieved using method <b>meta_names()</b>. See meta_names.</p> </dd>
</dl> <h2>NOTE</h2>
<p>This Bio::Seq::MetaI implementation inherits from Bio::LocatableSeq, which itself inherits from Bio::PrimarySeq. It is not a Bio::SeqI, so bless-ing objects of this class into a Bio::SeqI or vice versa and will not work as expected (see bug 2262). This may be addressed in a future refactor of Bio::LocatableSeq.</p> <h2>SEE ALSO</h2>
<p>Bio::LocatableSeq, Bio::Seq::MetaI, Bio::Seq::Meta::Array</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to one of the Bioperl mailing lists. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Heikki Lehvaslaiho</h2>
<p>Email heikki-at-bioperl-dot-org</p> <h2>CONTRIBUTORS</h2>
<p>Chad Matsalla, bioinformatics@dieselwurks.com</p>
<p>Aaron Mackey, amackey@virginia.edu</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>new</h3>
<pre> Title   : new
 Usage   : $metaseq = Bio::Seq::Meta-&gt;new
                ( -meta =&gt; 'aaaaaaaabbbbbbbb',
                  -seq =&gt;  'TKLMILVSHIVILSRM'
                  -id  =&gt; 'human_id',
                  -accession_number =&gt; 'S000012',
                );
 Function: Constructor for Bio::Seq::Meta class, meta data being in a
           string. Note that you can provide an empty quality string.
 Returns : a new Bio::Seq::Meta object
</pre> <h3>meta</h3>
<pre> Title   : meta
 Usage   : $meta_values  = $obj-&gt;meta($values_string);
 Function:
           Get and set method for the meta data starting from residue
           position one. Since it is dependent on the length of the
           sequence, it needs to be manipulated after the sequence.
           The length of the returned value always matches the length
           of the sequence, if force_flush() is set. See L&lt;force_flush&gt;.
 Returns : meta data in a string
 Args    : new value, string, optional
</pre> <h3>meta_text</h3>
<pre> Title   : meta_text
 Usage   : $meta_values  = $obj-&gt;meta_text($values_arrayref);
 Function: Variant of meta() guarantied to return a textual
           representation  of meta data. For details, see L&lt;meta&gt;.
 Returns : a string
 Args    : new value, optional
</pre> <h3>named_meta</h3>
<pre> Title   : named_meta()
 Usage   : $meta_values  = $obj-&gt;named_meta($name, $values_arrayref);
 Function: A more general version of meta(). Each meta data set needs
           to be named. See also L&lt;meta_names&gt;.
 Returns : a string
 Args    : scalar, name of the meta data set
           new value, optional
</pre> <h3>_test_gap_positions</h3>
<pre> Title   : _test_gap_positions
 Usage   : $meta_values  = $obj-&gt;_test_gap_positions($name);
 Function: Internal test for correct position of gap characters.
           Gap being only '-' this time.
           This method is called from named_meta() when setting meta
           data but only if verbose is positive as this can be an
           expensive process on very long sequences. Set verbose(1) to
           see warnings when gaps do not align in sequence and meta
           data and turn them into errors by setting verbose(2).
 Returns : true on success, prints warnings
 Args    : none
</pre> <h3>named_meta_text</h3>
<pre> Title   : named_meta_text()
 Usage   : $meta_values  = $obj-&gt;named_meta_text($name, $values_arrayref);
 Function: Variant of named_meta() guarantied to return a textual
           representation  of the named meta data.
           For details, see L&lt;meta&gt;.
 Returns : a string
 Args    : scalar, name of the meta data set
           new value, optional
</pre> <h3>submeta</h3>
<pre> Title   : submeta
 Usage   : $subset_of_meta_values = $obj-&gt;submeta(10, 20, $value_string);
           $subset_of_meta_values = $obj-&gt;submeta(10, undef, $value_string);
 Function:
           Get and set method for meta data for subsequences.
           Numbering starts from 1 and the number is inclusive, ie 1-2
           are the first two residue of the sequence. Start cannot be
           larger than end but can be equal.
           If the second argument is missing the returned values
           should extend to the end of the sequence.
           The return value may be a string or an array reference,
           depending on the implementation. If in doubt, use
           submeta_text() which is a variant guarantied to return a
           string.  See L&lt;submeta_text&gt;.
 Returns : A reference to an array or a string
 Args    : integer, start position
           integer, end position, optional when a third argument present
           new value, optional
</pre> <h3>submeta_text</h3>
<pre> Title   : submeta_text
 Usage   : $meta_values  = $obj-&gt;submeta_text(20, $value_string);
 Function: Variant of submeta() guarantied to return a textual 
           representation  of meta data. For details, see L&lt;meta&gt;.
 Returns : a string
 Args    : new value, optional
</pre> <h3>named_submeta</h3>
<pre> Title   : named_submeta
 Usage   : $subset_of_meta_values = $obj-&gt;named_submeta($name, 10, 20, $value_string);
           $subset_of_meta_values = $obj-&gt;named_submeta($name, 10);
 Function: Variant of submeta() guarantied to return a textual
           representation  of meta data. For details, see L&lt;meta&gt;.
 Returns : A reference to an array or a string
 Args    : scalar, name of the meta data set
           integer, start position
           integer, end position, optional when a third argument present
           new value, optional
</pre> <h3>named_submeta_text</h3>
<pre> Title   : named_submeta_text
 Usage   : $meta_values  = $obj-&gt;named_submeta_text($name, 20, $value_string);
 Function: Variant of submeta() guarantied to return a textual
           representation  of meta data. For details, see L&lt;meta&gt;.
 Returns : a string
 Args    : scalar, name of the meta data
 Args    : integer, start position, optional
           integer, end position, optional
           new value, optional
</pre> <h3>meta_names</h3>
<pre> Title   : meta_names
 Usage   : @meta_names  = $obj-&gt;meta_names()
 Function: Retrieves an array of meta data set names. The default
           (unnamed) set name is guarantied to be the first name.
 Returns : an array of names
 Args    : none
</pre> <h3>meta_length</h3>
<pre> Title   : meta_length()
 Usage   : $meeta_len  = $obj-&gt;meta_length();
 Function: return the number of elements in the meta set
 Returns : integer
 Args    : -
</pre> <h3>named_meta_length</h3>
<pre> Title   : named_meta_length()
 Usage   : $meta_len  = $obj-&gt;named_meta_length($name);
 Function: return the number of elements in the named meta set
 Returns : integer
 Args    : -
</pre> <h3>force_flush</h3>
<pre> Title   : force_flush()
 Usage   : $force_flush = $obj-&gt;force_flush(1);
 Function: Automatically pad with empty values or truncate meta values
           to sequence length. Not done by default.
 Returns : boolean 1 or 0
 Args    : optional boolean value
</pre>
<p>Note that if you turn this forced padding off, the previously padded values are not changed.</p> <h3>_do_flush</h3>
<pre> Title   : _do_flush
 Usage   : 
 Function: internal method to do the force that meta values are same 
           length as the sequence . Called from L&lt;force_flush&gt;
 Returns : 
 Args    :
</pre> <h3>is_flush</h3>
<pre> Title   : is_flush
 Usage   : $is_flush  = $obj-&gt;is_flush()
           or  $is_flush = $obj-&gt;is_flush($my_meta_name)
 Function: Boolean to tell if all meta values are in
           flush with the sequence length.
           Returns true if force_flush() is set
           Set verbosity to a positive value to see failed meta sets
 Returns : boolean 1 or 0
 Args    : optional name of the meta set
</pre> <h2>Bio::PrimarySeqI methods</h2> <h3>revcom</h3>
<pre> Title   : revcom
 Usage   : $newseq = $seq-&gt;revcom();
 Function: Produces a new Bio::Seq::MetaI implementing object where
           the order of residues and their meta information is reversed.
 Returns : A new (fresh) Bio::Seq::Meta object
 Args    : none
 Throws  : if the object returns false on is_flush()
</pre>
<p>Note: The method does nothing to meta values, it reorders them, only.</p> <h3>trunc</h3>
<pre> Title   : trunc
 Usage   : $subseq = $seq-&gt;trunc(10,100);
 Function: Provides a truncation of a sequence together with meta data
 Returns : a fresh Bio::Seq::Meta implementing object
 Args    : Two integers denoting first and last residue of the sub-sequence.
</pre>
