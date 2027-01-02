---
title: "Bio::FeatureIO::ptt(3)"
name: "bio-featureio-ptt"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-featureio-ptt/"
description: "Bio::FeatureIO::ptt – read/write features in PTT format"
---

<p>Bio::FeatureIO::ptt – read/write features in PTT format</p> <h2>SYNOPSIS</h2>
<pre><code> # read features 
 my $fin = Bio::FeatureIO-&gt;new(-file=&gt;'genes.ptt', -format=&gt;'ptt');
 my @cds;
 while (my $f = $fin-&gt;next_feature) {
   push @cds, $f if $f-&gt;strand &gt; 0;
 }
 # write features (NOT IMPLEMENTED)
 my $fout = Bio::FeatureIO-&gt;new(-fh=&gt;\*STDOUT, -format=&gt;'ptt');
 for my $f (@cds) {
   $fout-&gt;write_feature($f);
 }</code></pre><h2>DESCRIPTION</h2>
<p>The PTT file format is a table of protein features. It is used mainly by NCBI who produce PTT files for all their published genomes found in &lt;ftp://ftp.ncbi.nih.gov/genomes/&gt;. It has the following format:</p>
<dl> 
<dt>Line 1</dt> 
<dd>Description of sequence to which the features belong <br/> eg. &quot;Leptospira interrogans chromosome II, complete sequence - 0..358943&quot; <p>It is usually equivalent to the DEFINITION line of a Genbank file, with the length of the sequence appended. It is unclear why &quot;0&quot; is used as a starting range, it should be &quot;1&quot;.</p> </dd> 
<dt>Line 2</dt> 
<dd>Number of feature lines in the table <br/> eg. &quot;367 proteins&quot;</dd> 
<dt>Line 3</dt> 
<dd>Column headers, tab separated <br/> eg. &quot;Location Strand Length PID Gene Synonym Code COG Product&quot;  <pre> Location : &quot;begin..end&quot; span of feature
 Strand   : &quot;+&quot; or &quot;-&quot;
 Length   : number of amino acids excluding the stop codon
 PID      : analogous to Genbank /db_xref=&quot;GI:xxxxxxxxx&quot;
 Gene     : analogous to Genbank /gene=&quot;xxxx&quot;
 Synonym  : analogous to Genbank /locus_tag=&quot;xxxx&quot;
 Synonym  : analogous to Genbank /locus_tag=&quot;xxxx&quot;
 COG      : CDD COG code with COG letter categories appended
 Product  : analogous to Genbank /product=&quot;xxxx&quot;
    </pre> </dd> 
<dt>Line 4 onwards</dt> 
<dd>Feature lines, nine columns, tab separated, &quot;-&quot; used for empty fields <br/> eg. &quot;2491..3423 + 310 24217063 metF LB002 - COG0685E 5,10-methylenetetrahydrofolate reductase&quot;</dd>
</dl> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to the Bioperl mailing list. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track of the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  http://bugzilla.open-bio.org/
</pre> <h2>AUTHOR - Torsten Seemann</h2>
<p>Email torsten.seemann AT infotech.monash.edu.au</p> <h2>CONTRIBUTORS</h2>
<p>Based on bed.pm and gff.pm by Allen Day.</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>_initialize</h3>
<pre> Title   : _initialize
 Function: Reading? parses the header of the input
           Writing?
</pre> <h3>next_feature</h3>
<pre> Title   : next_feature
 Usage   : $io-&gt;next_feature()
 Function: read the next feature from the PTT file
 Example : 
 Args    : 
 Returns : Bio::SeqFeatureI object
</pre> <h3>write_feature (NOT IMPLEMENTED)</h3>
<pre> Title   : write_feature
 Usage   : $io-&gt;write_feature($feature)
 Function: write a Bio::SeqFeatureI object in PTT format
 Example : 
 Args    : Bio::SeqFeatureI object
 Returns :
</pre> <h3>description</h3>
<pre> Title   : description
 Usage   : $obj-&gt;description($newval)
 Function: set/get the PTT file description for/from line one
 Example : 
 Returns : value of description (a scalar)
 Args    : on set, new value (a scalar or undef, optional)
</pre> <h3>protein_count</h3>
<pre> Title   : protein_count
 Usage   : $obj-&gt;protein_count($newval)
 Function: set/get the PTT protein count for/from line two
 Example : 
 Args    : on set, new value (a scalar or undef, optional)
 Returns : value of protein_count (a scalar)
</pre>
