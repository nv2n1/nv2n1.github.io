---
title: "Bio::SeqIO::genbank(3)"
name: "bio-seqio-genbank"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-seqio-genbank/"
description: "Bio::SeqIO::genbank – GenBank sequence input/output stream"
---

<p>Bio::SeqIO::genbank – GenBank sequence input/output stream</p> <h2>SYNOPSIS</h2>
<p>It is probably best not to use this object directly, but rather go through the SeqIO handler:</p><pre><code>    $stream = Bio::SeqIO-&gt;new(-file   =&gt; $filename,
                              -format =&gt; 'GenBank');
    while ( my $seq = $stream-&gt;next_seq ) {
        # do something with $seq
    }</code></pre><h2>DESCRIPTION</h2>
<p>This object can transform Bio::Seq objects to and from GenBank flat file databases.</p>
<p>There is some flexibility here about how to write GenBank output that is not fully documented.</p> <h3>Optional functions</h3>
<dl> 
<dt><b>_show_dna()</b></dt> 
<dd>(output only) shows the dna or not</dd> 
<dt><b>_post_sort()</b></dt> 
<dd>(output only) provides a sorting func which is applied to the FTHelpers before printing</dd> 
<dt><b>_id_generation_func()</b></dt> 
<dd>This is function which is called as  <pre>   print &quot;ID   &quot;, $func($seq), &quot;\n&quot;;
    </pre> <p>To generate the ID line. If it is not there, it generates a sensible ID line using a number of tools.</p> <p>If you want to output annotations in Genbank format they need to be stored in a Bio::Annotation::Collection object which is accessible through the Bio::SeqI interface method <b>annotation()</b>.</p> <p>The following are the names of the keys which are pulled from a Bio::Annotation::Collection object:</p>  <pre> reference       - Should contain Bio::Annotation::Reference objects
 comment         - Should contain Bio::Annotation::Comment objects
 dblink          - Should contain a Bio::Annotation::DBLink object
 segment         - Should contain a Bio::Annotation::SimpleValue object
 origin          - Should contain a Bio::Annotation::SimpleValue object
 wgs             - Should contain a Bio::Annotation::SimpleValue object
    </pre> </dd>
</dl> <h2>Where does the data go?</h2>
<p>Data parsed in Bio::SeqIO::genbank is stored in a variety of data fields in the sequence object that is returned. Here is a partial list of fields.</p>
<p>Items listed as RichSeq or Seq or PrimarySeq and then <b>NAME()</b> tell you the top level object which defines a function called <b>NAME()</b> which stores this information.</p>
<p>Items listed as Annotation 'NAME' tell you the data is stored the associated Bio::AnnotationCollectionI object which is associated with Bio::Seq objects. If it is explicitly requested that no annotations should be stored when parsing a record of course they will not be available when you try and get them. If you are having this problem look at the type of SeqBuilder that is being used to construct your sequence object.</p>

<pre> Comments             Annotation 'comment'
 References           Annotation 'reference'
 Segment              Annotation 'segment'
 Origin               Annotation 'origin'
 Dbsource             Annotation 'dblink'
 Accessions           PrimarySeq accession_number()
 Secondary accessions RichSeq get_secondary_accessions()
 GI number            PrimarySeq primary_id()
 LOCUS                PrimarySeq display_id()
 Keywords             RichSeq get_keywords()
 Dates                RichSeq get_dates()
 Molecule             RichSeq molecule()
 Seq Version          RichSeq seq_version()
 PID                  RichSeq pid()
 Division             RichSeq division()
 Features             Seq get_SeqFeatures()
 Alphabet             PrimarySeq alphabet()
 Definition           PrimarySeq description() or desc()
 Version              PrimarySeq version()
 Sequence             PrimarySeq seq()
</pre>
<p>There is more information in the Feature-Annotation HOWTO about each field and how it is mapped to the Sequence object &lt;http://bioperl.org/howtos/Features_and_Annotations_HOWTO.html&gt;.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to one of the Bioperl mailing lists. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Bioperl Project</h2>
<p>bioperl-l at bioperl.org</p>
<p>Original author Elia Stupka, elia -at- tigem.it</p> <h2>CONTRIBUTORS</h2>
<p>Ewan Birney birney at ebi.ac.uk Jason Stajich jason at bioperl.org Chris Mungall cjm at fruitfly.bdgp.berkeley.edu Lincoln Stein lstein at cshl.org Heikki Lehvaslaiho, heikki at ebi.ac.uk Hilmar Lapp, hlapp at gmx.net Donald G. Jackson, donald.jackson at bms.com James Wasmuth, james.wasmuth at ed.ac.uk Brian Osborne, bosborne at alum.mit.edu Chris Fields, cjfields at bioperl dot org</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>next_seq</h3>
<pre> Title   : next_seq
 Usage   : $seq = $stream-&gt;next_seq()
 Function: returns the next sequence in the stream
 Returns : Bio::Seq object
 Args    :
</pre> <h3>write_seq</h3>
<pre> Title   : write_seq
 Usage   : $stream-&gt;write_seq($seq)
 Function: writes the $seq object (must be seq) to the stream
 Returns : 1 for success and 0 for error
 Args    : array of 1 to n Bio::SeqI objects
</pre> <h3>_print_GenBank_FTHelper</h3>
<pre> Title   : _print_GenBank_FTHelper
 Usage   :
 Function:
 Example :
 Returns :
 Args    :
</pre> <h3>_read_GenBank_References</h3>
<pre> Title   : _read_GenBank_References
 Usage   :
 Function: Reads references from GenBank format. Internal function really
 Returns :
 Args    :
</pre> <h3>_add_ref_to_array</h3>
<p>Title: _add_ref_to_array Usage: Function: Adds a Reference object to an array of Reference objects, takes <br/> care of possible cleanups to be done (currently, only author and title <br/> will be chopped of trailing semicolons). Args: A reference to an array of Reference objects and <br/> the Reference object to be added Returns: nothing</p> <h3>_read_GenBank_Species</h3>
<pre> Title   : _read_GenBank_Species
 Usage   :
 Function: Reads the GenBank Organism species and classification
           lines. Able to deal with unconvential Organism naming
           formats, and varietas in plants
 Example : ORGANISM  unknown marine gamma proteobacterium NOR5
           $genus = undef
           $species = unknown marine gamma proteobacterium NOR5
           ORGANISM  Drosophila sp. 'white tip scutellum'
           $genus = Drosophila
           $species = sp. 'white tip scutellum'
           (yes, this really is a species and that is its name)
           $subspecies = undef
           ORGANISM  Ajellomyces capsulatus var. farciminosus
           $genus = Ajellomyces
           $species = capsulatus
           $subspecies = var. farciminosus
           ORGANISM  Hepatitis delta virus
           $genus = undef (though this virus has a genus in its lineage, we
                           cannot know that without a database lookup)
           $species = Hepatitis delta virus
 Returns : A Bio::Species object
 Args    : A reference to the current line buffer
</pre> <h3>_read_FTHelper_GenBank</h3>
<pre> Title   : _read_FTHelper_GenBank
 Usage   : _read_FTHelper_GenBank($buffer)
 Function: reads the next FT key line
 Example :
 Returns : Bio::SeqIO::FTHelper object
 Args    : filehandle and reference to a scalar
</pre> <h3>_write_line_GenBank</h3>
<pre> Title   : _write_line_GenBank
 Usage   :
 Function: internal function
 Example :
 Returns :
 Args    :
</pre> <h3>_write_line_GenBank_regex</h3>
<pre> Title   : _write_line_GenBank_regex
 Usage   :
 Function: internal function for writing lines of specified
           length, with different first and the next line
           left hand headers and split at specific points in the
           text
 Example :
 Returns : nothing
 Args    : file handle,
           first header,
           second header,
           text-line,
           regex for line breaks,
           total line length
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
