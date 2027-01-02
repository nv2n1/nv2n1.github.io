---
title: "Bio::AlignIO::stockholm(3)"
name: "bio-alignio-stockholm"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-alignio-stockholm/"
description: "Bio::AlignIO::stockholm – stockholm sequence input/output stream"
---

<p>Bio::AlignIO::stockholm – stockholm sequence input/output stream</p> <h2>SYNOPSIS</h2>
<pre><code>  # Do not use this module directly.  Use it via the L&lt;Bio::AlignIO&gt; class.
  use Bio::AlignIO;
  use strict;
  my $in = Bio::AlignIO-&gt;new(-format =&gt; 'stockholm',
                             -file   =&gt; 't/data/testaln.stockholm');
  while( my $aln = $in-&gt;next_aln ) {
  }</code></pre><h2>DESCRIPTION</h2>
<p>This object can transform Bio::Align::AlignI objects to and from stockholm flat file databases. This has been completely refactored from the original stockholm parser to handle annotation data and now includes a <b>write_aln()</b> method for (almost) complete stockholm format output.</p>
<p>Stockholm alignment records normally contain additional sequence-based and alignment-based annotation</p>

<pre>  GF Lines (alignment feature/annotation):
  #=GF &lt;featurename&gt; &lt;Generic per-file annotation, free text&gt;
  Placed above the alignment
  GC Lines (Alignment consensus)
  #=GC &lt;featurename&gt; &lt;Generic per-column annotation, exactly 1
       character per column&gt;
  Placed below the alignment
  GS Lines (Sequence annotations)
  #=GS &lt;seqname&gt; &lt;featurename&gt; &lt;Generic per-sequence annotation, free
       text&gt;
  GR Lines (Sequence meta data)
  #=GR &lt;seqname&gt; &lt;featurename&gt; &lt;Generic per-sequence AND per-column
       mark up, exactly 1 character per column&gt;
</pre>
<p>Currently, sequence annotations (those designated with GS tags) are parsed only for accession numbers and descriptions. It is intended that full parsing will be added at some point in the near future along with a builder option for optionally parsing alignment annotation and meta data.</p>
<p>The following methods/tags are currently used for storing and writing the alignment annotation data.</p>

<pre>    Tag        SimpleAlign
                 Method
    ----------------------------------------------------------------------
     AC        accession
     ID        id
     DE        description
    ----------------------------------------------------------------------
    Tag        Bio::Annotation   TagName                    Parameters
               Class
    ----------------------------------------------------------------------
     AU        SimpleValue       record_authors             value
     SE        SimpleValue       seed_source                value
     GA        SimpleValue       gathering_threshold        value
     NC        SimpleValue       noise_cutoff               value
     TC        SimpleValue       trusted_cutoff             value
     TP        SimpleValue       entry_type                 value
     SQ        SimpleValue       num_sequences              value
     PI        SimpleValue       previous_ids               value
     DC        Comment           database_comment           comment
     CC        Comment           alignment_comment          comment
     DR        Target            dblink                     database
                                                            primary_id
                                                            comment
     AM        SimpleValue       build_method               value
     NE        SimpleValue       pfam_family_accession      value
     NL        SimpleValue       sequence_start_stop        value
     SS        SimpleValue       sec_structure_source       value
     BM        SimpleValue       build_model                value
     RN        Reference         reference                  *
     RC        Reference         reference                  comment
     RM        Reference         reference                  pubmed
     RT        Reference         reference                  title
     RA        Reference         reference                  authors
     RL        Reference         reference                  location
    ----------------------------------------------------------------------
  * RN is generated based on the number of Bio::Annotation::Reference objects
</pre> <h3>Custom annotation</h3>
<p>Some users may want to add custom annotation beyond those mapped above. Currently there are two methods to do so; however, the methods used for adding such annotation may change in the future, particularly if alignment Writer classes are introduced. In particular, do not rely on changing the global variables @WRITEORDER or %WRITEMAP as these may be made private at some point.</p>
<p>1) Use (and abuse) the 'custom' tag. The tagname for the object can differ from the tagname used to store the object in the AnnotationCollection.</p>

<pre>    # AnnotationCollection from the SimpleAlign object
    my $coll = $aln-&gt;annotation;
    my $factory = Bio::Annotation::AnnotationFactory-&gt;new(-type =&gt;
        Bio::Annotation::SimpleValue');
    my $rfann = $factory-&gt;create_object(-value =&gt; $str,
                                        -tagname =&gt; 'mytag');
    $coll-&gt;add_Annotation('custom', $rfann);
    $rfann = $factory-&gt;create_object(-value =&gt; 'foo',
                                    -tagname =&gt; 'bar');
    $coll-&gt;add_Annotation('custom', $rfann);
</pre>
<p>OUTPUT:</p>

<pre>    # STOCKHOLM 1.0
    #=GF ID myID12345
    #=GF mytag katnayygqelggvnhdyddlakfyfgaglealdffnnkeaaakiinwvaEDTTRGKIQDLV??
    #=GF mytag TPtd~????LDPETQALLV???????????????????????NAIYFKGRWE?????????~??
    #=GF mytag ??HEF?A?EMDTKPY??DFQH?TNen?????GRI??????V???KVAM??MF?????????N??
    #=GF mytag ???DD?VFGYAEL????DE???????L??D??????A??TALELAY??????????????????
    #=GF mytag ?????????????KG??????Sa???TSMLILLP???????????????D??????????????
    #=GF mytag ???????????EGTr?????AGLGKLLQ??QL????????SREef??DLNK??L???AH????R
    #=GF mytag ????????????L????????????????????????????????????????R?????????R
    #=GF mytag ??QQ???????V???????AVRLPKFSFefefdlkeplknlgmhqafdpnsdvfklmdqavlvi
    #=GF mytag gdlqhayafkvd????????????????????????????????????????????????????
    #=GF mytag ????????????????????????????????????????????????????????????????
    #=GF mytag ????????????????????????????????????????????????????????????????
    #=GF mytag ????????????????????????????????????????????????????????????????
    #=GF mytag ?????????????INVDEAG?TEAAAATAAKFVPLSLppkt??????????????????PIEFV
    #=GF mytag ADRPFAFAIR??????E?PAT?G????SILFIGHVEDPTP?msv?
    #=GF bar foo
    ...
</pre>
<p>2) Modify the global @WRITEORDER and %WRITEMAP.</p>

<pre>    # AnnotationCollection from the SimpleAlign object
    my $coll = $aln-&gt;annotation;
    # add to WRITEORDER
    my @order = @Bio::AlignIO::stockholm::WRITEORDER;
    push @order, 'my_stuff';
    @Bio::AlignIO::stockholm::WRITEORDER = @order;
    # make sure new tag maps to something
    $Bio::AlignIO::stockholm::WRITEMAP{my_stuff} = 'Hobbit/SimpleValue';
    my $rfann = $factory-&gt;create_object(-value =&gt; 'Frodo',
                                        -tagname =&gt; 'Hobbit');
    $coll-&gt;add_Annotation('my_stuff', $rfann);
    $rfann = $factory-&gt;create_object(-value =&gt; 'Bilbo',
                                     -tagname =&gt; 'Hobbit');
    $coll-&gt;add_Annotation('my_stuff', $rfann);
</pre>
<p>OUTPUT:</p>

<pre>    # STOCKHOLM 1.0
    #=GF ID myID12345
    #=GF Hobbit Frodo
    #=GF Hobbit Bilbo
    ....
</pre> <h2>FEEDBACK</h2> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHORS - Chris Fields, Peter Schattner</h2>
<p>Email: cjfields-at-uiuc-dot-edu, schattner@alum.mit.edu</p> <h2>CONTRIBUTORS</h2>
<p>Andreas Kahari, ak-at-ebi.ac.uk Jason Stajich, jason-at-bioperl.org</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>new</h3>
<pre> Title   : new
 Usage   : my $alignio = Bio::AlignIO-&gt;new(-format =&gt; 'stockholm'
                                          -file   =&gt; '&gt;file');
 Function: Initialize a new L&lt;Bio::AlignIO::stockholm&gt; reader or writer
 Returns : L&lt;Bio::AlignIO&gt; object
 Args    : -line_length :  length of the line for the alignment block
           -alphabet    :  symbol alphabet to set the sequences to.  If not set,
                           the parser will try to guess based on the alignment
                           accession (if present), defaulting to 'dna'.
           -spaces      :  (optional, def = 1) boolean to add a space in between
                           the &quot;# STOCKHOLM 1.0&quot; header and the annotation and
                           the annotation and the alignment.
</pre> <h3>next_aln</h3>
<pre> Title   : next_aln
 Usage   : $aln = $stream-&gt;next_aln()
 Function: returns the next alignment in the stream.
 Returns : L&lt;Bio::Align::AlignI&gt; object
 Args    : NONE
</pre> <h3>write_aln</h3>
<pre> Title   : write_aln
 Usage   : $stream-&gt;write_aln(@aln)
 Function: writes the $aln object into the stream in stockholm format
 Returns : 1 for success and 0 for error
 Args    : L&lt;Bio::Align::AlignI&gt; object
</pre> <h3>line_length</h3>
<pre> Title   : line_length
 Usage   : $obj-&gt;line_length($newval)
 Function: Set the alignment output line length
 Returns : value of line_length
 Args    : newvalue (optional)
</pre> <h3>spaces</h3>
<pre> Title   : spaces
 Usage   : $obj-&gt;spaces(1)
 Function: Set the 'spaces' flag, which prints extra newlines between the
           header and the annotation and the annotation and the alignment
 Returns : sequence data type
 Args    : newvalue (optional)
</pre> <h3>alignhandler</h3>
<pre> Title   : alignhandler
 Usage   : $stream-&gt;alignhandler($handler)
 Function: Get/Set the Bio::HandlerBaseI object
 Returns : Bio::HandlerBaseI
 Args    : Bio::HandlerBaseI
</pre>
