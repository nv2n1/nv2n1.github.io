---
title: "Bio::SeqIO::swiss(3)"
name: "bio-seqio-swiss"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-seqio-swiss/"
description: "Bio::SeqIO::swiss – Swissprot sequence input/output stream"
---

<p>Bio::SeqIO::swiss – Swissprot sequence input/output stream</p> <h2>SYNOPSIS</h2>
<p>It is probably best not to use this object directly, but rather go through the SeqIO handler system:</p><pre><code>    use Bio::SeqIO;
    $stream = Bio::SeqIO-&gt;new(-file =&gt; $filename,
                              -format =&gt; 'swiss');
    while ( my $seq = $stream-&gt;next_seq() ) {
       # do something with $seq
    }</code></pre><h2>DESCRIPTION</h2>
<p>This object can transform Bio::Seq objects to and from Swiss-Pprot flat file databases.</p>
<p>There is a lot of flexibility here about how to dump things which needs to be documented.</p> <h3>GN (Gene name) line management details</h3>
<p>A Uniprot/Swiss-Prot entry holds information on one protein sequence. If that sequence is identical across genes and species, they are all merged into one entry. This creates complex needs for several annotation fields in swiss-prot format.</p>
<p>The latest syntax for GN line is described in the user manual:</p>

<pre>  http://www.expasy.ch/sprot/userman.html#GN_line
</pre>
<p>Each of the possibly multiple genes in an entry can have Name, Synonyms (only if there is a name), OrderedLocusNames (names from genomic sequences) and ORFNames (temporary or cosmid names). &quot;Name&quot; here really means &quot;symbol&quot;. This complexity is now dealt with the following way:</p>
<p>A new Bio::AnnotationI class was created in order to store the data in tag-value pairs. This class (Bio::Annotation::TagTree) is stored in the Bio::Annotation::Collection object and is accessed like all other annotations. The tag name is 'gene_name'.</p>
<p>There is a single Bio::Annotation::TagTree per sequence record, which corresponds to the original class that stored this data (Bio::Annotation::StructuredValue). Depending on how we progress this may change to represent each group of gene names.</p>
<p>For now, to access the gene name tree annotation, one uses the below method:</p>

<pre>   my ($gene) = $seq-&gt;annotation-&gt;get_Annotations('gene_name');
</pre>
<p>If you are only interested in displaying the values, <b>value()</b> returns a string with similar formatting.</p>
<p>There are several ways to get directly at the information you want if you know the element (tag) for the data. For gene names all data is stored with the element-tag pairs:</p>

<pre>  &quot;element1=tag1, tag2, tag3; element2=tag4, tag5;&quot;
</pre>
<p>This normally means the element will be 'Name', 'Synonyms', etc. and the gene names the values. Using <b>findval()</b>, you can do the following:</p>

<pre>  # grab a flattened list of all gene names
  my @names = $ann-&gt;findval('Name');
  # or iterated through the nodes and grab the name for each group
  for my $node ($ann-&gt;findnode('gene_name')) {
     my @names = $node-&gt;findval('Name');
  }
</pre>
<p>The current method for parsing gene name data (and reconstructing gene name output) is very generic. This is somewhat preemptive if, for instance, UniProt decides to update and add another element name to the current ones using the same formatting layout. Under those circumstances, one can iterate through the tag tree in a safe way and retrieve all node data like so.</p>

<pre>  # retrieve the gene name nodes (groups like names, synonyms, etc).
  for my $ann ($seq-&gt;annotation-&gt;get_Annotations('gene_name')) {
      # each gene name group
      for my $node ($ann-&gt;findnode('gene_name')) {
          print &quot;Gene name:\n&quot;;
          # each gene name node (tag =&gt; value pair)
          for my $n ($node-&gt;children) {
              print &quot;\t&quot;.$n-&gt;element.&quot;: &quot;.$n-&gt;children.&quot;\n&quot;;
          }
      }
  }
</pre>
<p>For more uses see Bio::Annotation::TagTree.</p>
<p>Since Uniprot/Swiss-Prot format have been around for quite some time, the parser is also able to read in the older GN line syntax where genes are separated by AND and various symbols by OR. The first symbol is taken to be the 'Name' and the remaining ones are stored as 'Synonyms'.</p>
<p>Also, for UniProt output we support using other Bio::AnnotationI, but in this case we only use the stringified version of the annotation. This is to allow for backwards compatibility with code that previously used Bio::Annotation::SimpleValue or other Bio::AnnotationI classes.</p> <h3>Optional functions</h3>
<dl> 
<dt><b>_show_dna()</b></dt> 
<dd>(output only) shows the dna or not</dd> 
<dt><b>_post_sort()</b></dt> 
<dd>(output only) provides a sorting func which is applied to the FTHelpers before printing</dd> 
<dt><b>_id_generation_func()</b></dt> 
<dd>This is function which is called as  <pre>   print &quot;ID   &quot;, $func($seq), &quot;\n&quot;;
    </pre> <p>To generate the ID line. If it is not there, it generates a sensible ID line using a number of tools.</p> <p>If you want to output annotations in Swissprot format they need to be stored in a Bio::Annotation::Collection object which is accessible through the Bio::SeqI interface method <b>annotation()</b>.</p> <p>The following are the names of the keys which are polled from a Bio::Annotation::Collection object.</p>  <pre> reference   - Should contain Bio::Annotation::Reference objects
 comment     - Should contain Bio::Annotation::Comment objects
 dblink      - Should contain Bio::Annotation::DBLink objects
 gene_name   - Should contain Bio::Annotation::SimpleValue object
    </pre> </dd>
</dl> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions, preferably to one of the Bioperl mailing lists. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Elia Stupka</h2>
<p>Email elia@tll.org.sg</p> <h2>APPENDIX</h2>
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
</pre> <h3>_generateCRCTable</h3>
<pre> Title   : _generateCRCTable
 Usage   :
 Function:
 Example :
 Returns :
 Args    :
</pre> <h3>_crc32</h3>
<pre> Title   : _crc32
 Usage   :
 Function:
 Example :
 Returns :
 Args    :
</pre> <h3>_crc64</h3>
<pre> Title   : _crc64
 Usage   :
 Function:
 Example :
 Returns :
 Args    :
</pre> <h3>_print_swissprot_FTHelper</h3>
<pre> Title   : _print_swissprot_FTHelper
 Usage   :
 Function:
 Example :
 Returns :
 Args    :
</pre> <h3>_read_swissprot_References</h3>
<pre> Title   : _read_swissprot_References
 Usage   :
 Function: Reads references from swissprot format. Internal function really
 Example :
 Returns :
 Args    :
</pre> <h3>_read_swissprot_Species</h3>
<pre> Title   : _read_swissprot_Species
 Usage   :
 Function: Reads the swissprot Organism species and classification
           lines.
             Able to deal with unconventional species names.
 Example : OS Unknown prokaryotic organism
             $genus = undef ; $species = Unknown prokaryotic organism
 Returns : A Bio::Species object
 Args    :
</pre> <h3>_filehandle</h3>
<pre> Title   : _filehandle
 Usage   : $obj-&gt;_filehandle($newval)
 Function:
 Example :
 Returns : value of _filehandle
 Args    : newvalue (optional)
</pre> <h3>_read_FTHelper_swissprot</h3>
<pre> Title   : _read_FTHelper_swissprot
 Usage   : _read_FTHelper_swissprot(\$buffer)
 Function: reads the next FT key line
 Example :
 Returns : Bio::SeqIO::FTHelper object
 Args    :
</pre> <h3>_write_line_swissprot</h3>
<pre> Title   : _write_line_swissprot
 Usage   :
 Function: internal function
 Example :
 Returns :
 Args    :
</pre> <h3>_write_line_swissprot_regex</h3>
<pre> Title   : _write_line_swissprot_regex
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
