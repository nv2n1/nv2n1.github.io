---
title: "Bio::SeqIO::embl(3)"
name: "bio-seqio-embl"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-seqio-embl/"
description: "Bio::SeqIO::embl – EMBL sequence input/output stream"
---

<p>Bio::SeqIO::embl – EMBL sequence input/output stream</p> <h2>SYNOPSIS</h2>
<p>It is probably best not to use this object directly, but rather go through the SeqIO handler system. Go:</p><pre><code>    $stream = Bio::SeqIO-&gt;new(-file =&gt; $filename, -format =&gt; 'EMBL');
    while ( (my $seq = $stream-&gt;next_seq()) ) {
        # do something with $seq
    }</code></pre><h2>DESCRIPTION</h2>
<p>This object can transform Bio::Seq objects to and from EMBL flat file databases.</p>
<p>There is a lot of flexibility here about how to dump things which should be documented more fully.</p>
<p>There should be a common object that this and Genbank share (probably with Swissprot). Too much of the magic is identical.</p> <h3>Optional functions</h3>
<dl> 
<dt><b>_show_dna()</b></dt> 
<dd>(output only) shows the dna or not</dd> 
<dt><b>_post_sort()</b></dt> 
<dd>(output only) provides a sorting func which is applied to the FTHelpers before printing</dd> 
<dt><b>_id_generation_func()</b></dt> 
<dd>This is function which is called as  <pre>   print &quot;ID   &quot;, $func($annseq), &quot;\n&quot;;
    </pre> <p>To generate the ID line. If it is not there, it generates a sensible ID line using a number of tools.</p> <p>If you want to output annotations in EMBL format they need to be stored in a Bio::Annotation::Collection object which is accessible through the Bio::SeqI interface method <b>annotation()</b>.</p> <p>The following are the names of the keys which are polled from a Bio::Annotation::Collection object.</p>  <pre> reference  - Should contain Bio::Annotation::Reference objects
 comment    - Should contain Bio::Annotation::Comment objects
 dblink     - Should contain Bio::Annotation::DBLink objects
    </pre> </dd>
</dl> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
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
<p>Email birney@ebi.ac.uk</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>next_seq</h3>
<pre> Title   : next_seq
 Usage   : $seq = $stream-&gt;next_seq()
 Function: returns the next sequence in the stream
 Returns : Bio::Seq object
 Args    :
</pre> <h3>_write_ID_line</h3>
<pre> Title   : _write_ID_line
 Usage   : $self-&gt;_write_ID_line($seq);
 Function: Writes the EMBL Release 87 format ID line to the stream, unless
         : there is a user-supplied ID line generation function in which
         : case that is used instead.
         : ( See Bio::SeqIO::embl::_id_generation_function(). )
 Returns : nothing
 Args    : Bio::Seq object
</pre> <h3>_is_valid_division</h3>
<pre> Title   : _is_valid_division
 Usage   : $self-&gt;_is_valid_division($div)
 Function: tests division code for validity
 Returns : true if $div is a valid EMBL release 87 taxonomic division.
 Args    : taxonomic division code string
</pre> <h3>_is_valid_molecule_type</h3>
<pre> Title   : _is_valid_molecule_type
 Usage   : $self-&gt;_is_valid_molecule_type($mol)
 Function: tests molecule type for validity
 Returns : true if $mol is a valid EMBL release 87 molecule type.
 Args    : molecule type string
</pre> <h3>write_seq</h3>
<pre> Title   : write_seq
 Usage   : $stream-&gt;write_seq($seq)
 Function: writes the $seq object (must be seq) to the stream
 Returns : 1 for success and undef for error
 Args    : array of 1 to n Bio::SeqI objects
</pre> <h3>_print_EMBL_FTHelper</h3>
<pre> Title   : _print_EMBL_FTHelper
 Usage   :
 Function: Internal function
 Returns : 1 if writing succeeded, otherwise undef
 Args    :
</pre> <h3><b>_read_EMBL_Contig()</b></h3>
<pre> Title   : _read_EMBL_Contig
 Usage   : 
 Function: convert CO lines into annotations
 Returns : 
 Args    :
</pre> <h3>_read_EMBL_References</h3>
<pre> Title   : _read_EMBL_References
 Usage   :
 Function: Reads references from EMBL format. Internal function really
 Example :
 Returns :
 Args    :
</pre> <h3>_read_EMBL_Species</h3>
<pre> Title   : _read_EMBL_Species
 Usage   :
 Function: Reads the EMBL Organism species and classification
           lines.
 Example :
 Returns : A Bio::Species object
 Args    : a reference to the current line buffer, accession number
</pre> <h3>_read_EMBL_DBLink</h3>
<pre> Title   : _read_EMBL_DBLink
 Usage   :
 Function: Reads the EMBL database cross reference (&quot;DR&quot;) lines
 Example :
 Returns : A list of Bio::Annotation::DBLink objects
 Args    :
</pre> <h3>_read_EMBL_TaxID_DBLink</h3>
<pre> Title   : _read_EMBL_TaxID_DBLink
 Usage   :
 Function: Reads the EMBL database cross reference to NCBI TaxID (&quot;OX&quot;) lines
 Example :
 Returns : A list of Bio::Annotation::DBLink objects
 Args    :
</pre> <h3>_filehandle</h3>
<pre> Title   : _filehandle
 Usage   : $obj-&gt;_filehandle($newval)
 Function:
 Example :
 Returns : value of _filehandle
 Args    : newvalue (optional)
</pre> <h3>_read_FTHelper_EMBL</h3>
<pre> Title   : _read_FTHelper_EMBL
 Usage   : _read_FTHelper_EMBL($buffer)
 Function: reads the next FT key line
 Example :
 Returns : Bio::SeqIO::FTHelper object
 Args    : filehandle and reference to a scalar
</pre> <h3>_write_line_EMBL</h3>
<pre> Title   : _write_line_EMBL
 Usage   :
 Function: internal function
 Example :
 Returns : 1 if writing succeeded, else undef
 Args    :
</pre> <h3>_write_line_EMBL_regex</h3>
<pre> Title   : _write_line_EMBL_regex
 Usage   :
 Function: internal function for writing lines of specified
           length, with different first and the next line
           left hand headers and split at specific points in the
           text
 Example :
 Returns : nothing
 Args    : file handle, first header, second header, text-line, regex for line breaks, total line length
</pre> <h3>_post_sort</h3>
<pre> Title   : _post_sort
 Usage   : $obj-&gt;_post_sort($newval)
 Function:
 Returns : value of _post_sort
 Args    : newvalue (optional)
</pre> <h3>_show_dna</h3>
<pre> Title   : _show_dna
 Usage   : $obj-&gt;_show_dna($newval)
 Function:
 Returns : value of _show_dna
 Args    : newvalue (optional)
</pre> <h3>_id_generation_func</h3>
<pre> Title   : _id_generation_func
 Usage   : $obj-&gt;_id_generation_func($newval)
 Function:
 Returns : value of _id_generation_func
 Args    : newvalue (optional)
</pre> <h3>_ac_generation_func</h3>
<pre> Title   : _ac_generation_func
 Usage   : $obj-&gt;_ac_generation_func($newval)
 Function:
 Returns : value of _ac_generation_func
 Args    : newvalue (optional)
</pre> <h3>_sv_generation_func</h3>
<pre> Title   : _sv_generation_func
 Usage   : $obj-&gt;_sv_generation_func($newval)
 Function:
 Returns : value of _sv_generation_func
 Args    : newvalue (optional)
</pre> <h3>_kw_generation_func</h3>
<pre> Title   : _kw_generation_func
 Usage   : $obj-&gt;_kw_generation_func($newval)
 Function:
 Returns : value of _kw_generation_func
 Args    : newvalue (optional)
</pre>
