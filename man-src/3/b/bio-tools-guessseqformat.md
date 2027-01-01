---
title: "Bio::Tools::GuessSeqFormat(3)"
name: "bio-tools-guessseqformat"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-tools-guessseqformat/"
description: "Bio::Tools::GuessSeqFormat – Module for determining the sequence format of the contents of a file, a string, or through a filehandle."
---

<p>Bio::Tools::GuessSeqFormat – Module for determining the sequence format of the contents of a file, a string, or through a filehandle.</p> <h2>SYNOPSIS</h2>
<pre><code>    # To guess the format of a flat file, given a filename:
    my $guesser = Bio::Tools::GuessSeqFormat-&gt;new( -file =&gt; $filename );
    my $format  = $guesser-&gt;guess;
    # To guess the format from an already open filehandle:
    my $guesser = Bio::Tools::GuessSeqFormat-&gt;new( -fh =&gt; $filehandle );
    my $format  = $guesser-&gt;guess;
    # The filehandle will be returned to its original position. Note that this
    # filehandle can be STDIN.
    # To guess the format of one or several lines of text (with
    # embedded newlines):
    my $guesser = Bio::Tools::GuessSeqFormat-&gt;new( -text =&gt; $linesoftext );
    my $format = $guesser-&gt;guess;
    # To create a Bio::Tools::GuessSeqFormat object and set the
    # filename, filehandle, or line to parse afterwards:
    my $guesser = Bio::Tools::GuessSeqFormat-&gt;new();
    $guesser-&gt;file($filename);
    $guesser-&gt;fh($filehandle);
    $guesser-&gt;text($linesoftext);
    # To guess in one go, given e.g. a filename:
    my $format = Bio::Tools::GuessSeqFormat-&gt;new( -file =&gt; $filename )-&gt;guess;</code></pre><h2>DESCRIPTION</h2>
<p>Bio::Tools::GuessSeqFormat tries to guess the format (&quot;swiss&quot;, &quot;pir&quot;, &quot;fasta&quot; etc.) of the sequence or MSA in a file, in a scalar, or through a filehandle.</p>
<p>The <b>guess()</b> method of a Bio::Tools::GuessSeqFormat object will examine the data, line by line, until it finds a line to which only one format can be assigned. If no conclusive guess can be made, undef is returned.</p>
<p>If the Bio::Tools::GuessSeqFormat object is given a filehandle, e.g. STDIN, it will be restored to its original position on return from the <b>guess()</b> method.</p> <h3>Formats</h3>
<p>Tests are currently implemented for the following formats:</p>
<ul> <li>ACeDB (&quot;ace&quot;)</li> <li>Blast (&quot;blast&quot;)</li> <li>ClustalW (&quot;clustalw&quot;)</li> <li>Codata (&quot;codata&quot;)</li> <li>EMBL (&quot;embl&quot;)</li> <li>FastA sequence (&quot;fasta&quot;)</li> <li>FastQ sequence (&quot;fastq&quot;)</li> <li>FastXY/FastA alignment (&quot;fastxy&quot;)</li> <li>Game XML (&quot;game&quot;)</li> <li>GCG (&quot;gcg&quot;)</li> <li>GCG Blast (&quot;gcgblast&quot;)</li> <li>GCG FastA (&quot;gcgfasta&quot;)</li> <li>GDE (&quot;gde&quot;)</li> <li>Genbank (&quot;genbank&quot;)</li> <li>Genscan (&quot;genscan&quot;)</li> <li>GFF (&quot;gff&quot;)</li> <li>HMMER (&quot;hmmer&quot;)</li> <li>PAUP/NEXUS (&quot;nexus&quot;)</li> <li>Phrap assembly file (&quot;phrap&quot;)</li> <li>NBRF/PIR (&quot;pir&quot;)</li> <li>Mase (&quot;mase&quot;)</li> <li>Mega (&quot;mega&quot;)</li> <li>GCG/MSF (&quot;msf&quot;)</li> <li>Pfam (&quot;pfam&quot;)</li> <li>Phylip (&quot;phylip&quot;)</li> <li>Prodom (&quot;prodom&quot;)</li> <li>Raw (&quot;raw&quot;)</li> <li>RSF (&quot;rsf&quot;)</li> <li>Selex (&quot;selex&quot;)</li> <li>Stockholm (&quot;stockholm&quot;)</li> <li>Swissprot (&quot;swiss&quot;)</li> <li>Tab (&quot;tab&quot;)</li> <li>Variant Call Format (&quot;vcf&quot;)</li>
</ul> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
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
<p>Andreas Kähäri, andreas.kahari@ebi.ac.uk</p> <h2>CONTRIBUTORS</h2>
<p>Heikki Lehväslaiho, heikki-at-bioperl-dot-org Mark A. Jensen, maj-at-fortinbras-dot-us</p> <h2>METHODS</h2>
<p>Methods available to Bio::Tools::GuessSeqFormat objects are described below. Methods with names beginning with an underscore are considered to be internal.</p> <h3>new</h3>
<pre> Title      : new
 Usage      : $guesser = Bio::Tools::GuessSeqFormat-&gt;new( ... );
 Function   : Creates a new object.
 Example    : See SYNOPSIS.
 Returns    : A new object.
 Arguments  : -file The filename of the file whose format is to
                    be guessed, e.g. STDIN, or
              -fh   An already opened filehandle from which a text
                    stream may be read, or
              -text A scalar containing one or several lines of
                    text with embedded newlines.
    If more than one of the above arguments are given, they
    are tested in the order -text, -file, -fh, and the first
    available argument will be used.
</pre> <h3>file</h3>
<pre> Title      : file
 Usage      : $guesser-&gt;file($filename);
              $filename = $guesser-&gt;file;
 Function   : Gets or sets the current filename associated with
              an object.
 Returns    : The new filename.
 Arguments  : The filename of the file whose format is to be
              guessed.
    A call to this method will clear the current filehandle and
    the current lines of text associated with the object.
</pre> <h3>fh</h3>
<pre> Title      : fh
 Usage      : $guesser-&gt;fh($filehandle);
              $filehandle = $guesser-&gt;fh;
 Function   : Gets or sets the current filehandle associated with
              an object.
 Returns    : The new filehandle.
 Arguments  : An already opened filehandle from which a text
              stream may be read.
    A call to this method will clear the current filename and
    the current lines of text associated with the object.
</pre> <h3>text</h3>
<pre> Title      : text
 Usage      : $guesser-&gt;text($linesoftext);
              $linesofext = $guesser-&gt;text;
 Function   : Gets or sets the current text associated with an
              object.
 Returns    : The new lines of texts.
 Arguments  : A scalar containing one or several lines of text,
              including embedded newlines.
    A call to this method will clear the current filename and
    the current filehandle associated with the object.
</pre> <h3>guess</h3>
<pre> Title      : guess
 Usage      : $format = $guesser-&gt;guess;
              @format = $guesser-&gt;guess; # if given a line of text
 Function   : Guesses the format of the data accociated with the
              object.
 Returns    : A format string such as &quot;swiss&quot; or &quot;pir&quot;.  If a
              format can not be found, undef is returned.
 Arguments  : None.
    If the object is associated with a filehandle, the position
    of the filehandle will be returned to its original position
    before the method returns.
</pre> <h2>HELPER SUBROUTINES</h2>
<p>All helper subroutines will, given a line of text and the line number of the same line, return 1 if the line possibly is from a file of the type that they perform a test of.</p>
<p>A zero return value does not mean that the line is not part of a certain type of file, just that the test did not find any characteristics of that type of file in the line.</p> <h3>_possibly_ace</h3>
<p>From bioperl test data, and from &quot;http://www.isrec.isb-sib.ch/DEA/module8/B_Stevenson/Practicals/transcriptome_recon/transcriptome_recon.html&quot;.</p> <h3>_possibly_blast</h3>
<pre> From various blast results.
</pre> <h3>_possibly_bowtie</h3>
<p>Contributed by kortsch.</p> <h3>_possibly_clustalw</h3>
<p>From &quot;http://www.ebi.ac.uk/help/formats.html&quot;.</p> <h3>_possibly_codata</h3>
<p>From &quot;http://www.ebi.ac.uk/help/formats.html&quot;.</p> <h3>_possibly_embl</h3>
<p>From &quot;http://www.ebi.ac.uk/embl/Documentation/User_manual/usrman.html#3.3&quot;.</p> <h3>_possibly_fasta</h3>
<p>From &quot;http://www.ebi.ac.uk/help/formats.html&quot;.</p> <h3>_possibly_fastq</h3>
<p>From bioperl test data.</p> <h3>_possibly_fastxy</h3>
<p>From bioperl test data.</p> <h3>_possibly_game</h3>
<p>From bioperl testdata.</p> <h3>_possibly_gcg</h3>
<p>From bioperl, Bio::SeqIO::gcg.</p> <h3>_possibly_gcgblast</h3>
<p>From bioperl testdata.</p> <h3>_possibly_gcgfasta</h3>
<p>From bioperl testdata.</p> <h3>_possibly_gde</h3>
<p>From &quot;http://www.ebi.ac.uk/help/formats.html&quot;.</p> <h3>_possibly_genbank</h3>
<p>From &quot;http://www.ebi.ac.uk/help/formats.html&quot;. Format of [apparantly optional] file header from &quot;http://www.umdnj.edu/rcompweb/PA/Notes/GenbankFF.htm&quot;. (TODO: dead link)</p> <h3>_possibly_genscan</h3>
<p>From bioperl test data.</p> <h3>_possibly_gff</h3>
<p>From bioperl test data.</p> <h3>_possibly_hmmer</h3>
<p>From bioperl test data.</p> <h3>_possibly_nexus</h3>
<p>From &quot;http://paup.csit.fsu.edu/nfiles.html&quot;.</p> <h3>_possibly_mase</h3>
<p>From bioperl test data. More detail from &quot;http://www.umdnj.edu/rcompweb/PA/Notes/GenbankFF.htm&quot; (TODO: dead link)</p> <h3>_possibly_mega</h3>
<p>From the ensembl broswer (AlignView data export).</p> <h3>_possibly_msf</h3>
<p>From &quot;http://www.ebi.ac.uk/help/formats.html&quot;.</p> <h3>_possibly_phrap</h3>
<p>From &quot;http://biodata.ccgb.umn.edu/docs/contigimage.html&quot;. (TODO: dead link) From &quot;http://genetics.gene.cwru.edu/gene508/Lec6.htm&quot;. (TODO: dead link) From bioperl test data (&quot;*.ace.1&quot; files).</p> <h3>_possibly_pir</h3>
<p>From &quot;http://www.ebi.ac.uk/help/formats.html&quot;. The &quot;.,()&quot; spotted in bioperl test data.</p> <h3>_possibly_pfam</h3>
<p>From bioperl test data.</p> <h3>_possibly_phylip</h3>
<p>From &quot;http://www.ebi.ac.uk/help/formats.html&quot;. Initial space allowed on first line (spotted in ensembl AlignView exported data).</p> <h3>_possibly_prodom</h3>
<p>From &quot;http://prodom.prabi.fr/prodom/current/documentation/data.php&quot;.</p> <h3>_possibly_raw</h3>
<p>From &quot;http://www.ebi.ac.uk/help/formats.html&quot;.</p> <h3>_possibly_rsf</h3>
<p>From &quot;http://www.ebi.ac.uk/help/formats.html&quot;.</p> <h3>_possibly_selex</h3>
<p>From &quot;http://www.ebc.ee/WWW/hmmer2-html/node27.html&quot;.</p>
<p>Assuming presence of Selex file header. Data exported by Bioperl on Pfam and Selex formats are identical, but Pfam file only holds one alignment.</p> <h3>_possibly_stockholm</h3>
<p>From bioperl test data.</p> <h3>_possibly_swiss</h3>
<p>From &quot;http://ca.expasy.org/sprot/userman.html#entrystruc&quot;.</p> <h3>_possibly_tab</h3>
<p>Contributed by Heikki.</p> <h3>_possibly_vcf</h3>
<p>From &quot;http://www.1000genomes.org/wiki/analysis/vcf4.0&quot;.</p>
<p>Assumptions made about sanity - format and date lines are line 1 and 2 respectively. This is not specified in the format document.</p>
