---
title: "Bio::DB::SeqFeature::Store::FeatureFileLoader(3)"
name: "bio-db-seqfeature-store-featurefileloader"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-db-seqfeature-store-featurefileloader/"
description: "Bio::DB::SeqFeature::Store::FeatureFileLoader – feature file loader for Bio::DB::SeqFeature::Store"
---

<p>Bio::DB::SeqFeature::Store::FeatureFileLoader -- feature file loader for Bio::DB::SeqFeature::Store</p> <h2>SYNOPSIS</h2>
<pre><code>  use Bio::DB::SeqFeature::Store;
  use Bio::DB::SeqFeature::Store::FeatureFileLoader;
  # Open the sequence database
  my $db      = Bio::DB::SeqFeature::Store-&gt;new( -adaptor =&gt; 'DBI::mysql',
                                                 -dsn     =&gt; 'dbi:mysql:test',
                                                 -write   =&gt; 1 );
  my $loader = 
    Bio::DB::SeqFeature::Store::FeatureFileLoader-&gt;new(-store    =&gt; $db,
                                                       -verbose  =&gt; 1,
                                                       -fast     =&gt; 1);
  $loader-&gt;load('./my_genome.fff');</code></pre><h2>DESCRIPTION</h2>
<p>The Bio::DB::SeqFeature::Store::FeatureFileLoader object parsers FeatureFile-format sequence annotation files and loads Bio::DB::SeqFeature::Store databases. For certain combinations of SeqFeature classes and SeqFeature::Store databases it features a &quot;fast load&quot; mode which will greatly accelerate the loading of databases by a factor of 5-10.</p>
<p>FeatureFile Format (.fff) is very simple:</p>

<pre> mRNA B0511.1 Chr1:1..100 Type=UTR;Note=&quot;putative primase&quot;
 mRNA B0511.1 Chr1:101..200,300..400,500..800 Type=CDS
 mRNA B0511.1 Chr1:801..1000 Type=UTR
 reference = Chr3
 Cosmid B0511   516..619
 Cosmid B0511   3185..3294
 Cosmid B0511   10946..11208
 Cosmid B0511   13126..13511
 Cosmid B0511   11394..11539
 EST    yk260e10.5      15569..15724
 EST    yk672a12.5      537..618,3187..3294
 EST    yk595e6.5       552..618
 EST    yk595e6.5       3187..3294
 EST    yk846e07.3      11015..11208
 EST    yk53c10
        yk53c10.3       15000..15500,15700..15800
        yk53c10.5       18892..19154
 EST    yk53c10.5       16032..16105
 SwissProt      PECANEX 13153-13656     Note=&quot;Swedish fish&quot;
 FGENESH        &quot;Predicted gene 1&quot;      1-205,518-616,661-735,3187-3365,3436-3846       &quot;Pfam domain&quot;
 # file ends
</pre>
<p>There are up to four columns of WHITESPACE (not necessarily tab) delimited text. Embedded whitespace must be escaped using shell escaping rules (quoting the column or backslashing whitespace).</p>

<pre>  Column 1: The feature type. You may use type:subtype as a convention
            for method:source.
  Column 2: The feature name/ID.
  Column 3: The position of this feature in base pair
            coordinates. Ranges can be given as either 
            start-end or start..end. A chromosome position
            can be specified using the format &quot;reference:start..end&quot;.
            A discontinuous feature can be specified by giving
            multiple ranges separated by commas. Minus-strand features
            are indicated by specifying a start &gt; end.
  Column 4: Comment/attribute field. A single Note can be given, or
            a series of attribute=value pairs, separated by
            spaces or semicolons, as in &quot;score=23;type=transmembrane&quot;
</pre> <h3>Specifying Positions and Ranges</h3>
<p>A feature position is specified using a sequence ID (a genbank accession number, a chromosome name, a contig, or any other meaningful reference system, followed by a colon and a position range. Ranges are two integers separated by double dots or the hyphen. Examples: &quot;Chr1:516..11208&quot;, &quot;ctgA:1-5000&quot;. Negative coordinates are allowed, as in &quot;Chr1:-187..1000&quot;.</p>
<p>A discontinuous range (&quot;split location&quot;) uses commas to separate the ranges. For example:</p>

<pre> Gene B0511.1  Chr1:516..619,3185..3294,10946..11208
</pre>
<p>In the case of a split location, the sequence id only has to appear in front of the first range.</p>
<p>Alternatively, a split location can be indicated by repeating the features type and name on multiple adjacent lines:</p>

<pre> Gene   B0511.1 Chr1:516..619
 Gene   B0511.1 Chr1:3185..3294
 Gene   B0511.1 Chr1:10946..11208
</pre>
<p>If all the locations are on the same reference sequence, you can specify a default chromosome using a &quot;reference=&lt;seqid&gt;&quot;:</p>

<pre> reference=Chr1
 Gene   B0511.1 516..619
 Gene   B0511.1 3185..3294
 Gene   B0511.1 10946..11208
</pre>
<p>The default seqid is in effect until the next &quot;reference&quot; line appears.</p> <h3>Feature Tags</h3>
<p>Tags can be added to features by adding a fourth column consisting of &quot;tag=value&quot; pairs:</p>

<pre> Gene  B0511.1  Chr1:516..619,3185..3294 Note=&quot;Putative primase&quot;
</pre>
<p>Tags and their values take any form you want, and multiple tags can be separated by semicolons. You can also repeat tags multiple times:</p>

<pre> Gene  B0511.1  Chr1:516..619,3185..3294 GO_Term=GO:100;GO_Term=GO:2087
</pre>
<p>Several tags have special meanings:</p>

<pre> Tag     Meaning
 ---     -------
 Type    The primary tag for a subfeature.
 Score   The score of a feature or subfeature.
 Phase   The phase of a feature or subfeature.
 URL     A URL to link to (via the Bio::Graphics library).
 Note    A note to attach to the feature for display by the Bio::Graphics library.
</pre>
<p>For example, in the common case of an mRNA, you can use the &quot;Type&quot; tag to distinguish the parts of the mRNA into UTR and CDS:</p>

<pre> mRNA B0511.1 Chr1:1..100 Type=UTR
 mRNA B0511.1 Chr1:101..200,300..400,500..800 Type=CDS
 mRNA B0511.1 Chr1:801..1000 Type=UTR
</pre>
<p>The top level feature's primary tag will be &quot;mRNA&quot;, and its subparts will have types UTR and CDS as indicated. Additional tags that are placed in the first line of the feature will be applied to the top level. In this example, the note &quot;Putative primase&quot; will be applied to the mRNA at the top level of the feature:</p>

<pre> mRNA B0511.1 Chr1:1..100 Type=UTR;Note=&quot;Putative primase&quot;
 mRNA B0511.1 Chr1:101..200,300..400,500..800 Type=CDS
 mRNA B0511.1 Chr1:801..1000 Type=UTR
</pre> <h3>Feature Groups</h3>
<p>Features can be grouped so that they are rendered by the &quot;group&quot; glyph. To start a group, create a two-column feature entry showing the group type and a name for the group. Follow this with a list of feature entries with a blank type. For example:</p>

<pre> EST    yk53c10
        yk53c10.3       15000-15500,15700-15800
        yk53c10.5       18892-19154
</pre>
<p>This example is declaring that the ESTs named yk53c10.3 and yk53c10.5 belong to the same group named yk53c10.</p> <h3>Comments and the #include Directive</h3>
<p>Lines that begin with the # sign are treated as comments and ignored. When a # sign appears within a line, everything to the right of the symbol is also ignored, unless it looks like an HTML fragment or an HTML color, e.g.:</p>

<pre> # this is ignored
 [Example]
 glyph   = generic   # this comment is ignored
 bgcolor = #FF0000
 link    = http://www.google.com/search?q=$name#results
</pre>
<p>Be careful, because the processing of # signs uses a regexp heuristic. To be safe, always put a space after the # sign to make sure it is treated as a comment.</p>
<p>The special comment &quot;#include 'filename'&quot; acts like the C preprocessor directive and will insert the comments of a named file into the position at which it occurs. Relative paths will be treated relative to the file in which the #include occurs. Nested #include directives are allowed:</p>

<pre> #include &quot;/usr/local/share/my_directives.txt&quot;
 #include 'my_directives.txt'
 #include chromosome3_features.gff3
</pre>
<p>You can enclose the file path in single or double quotes as shown above. If there are no spaces in the filename the quotes are optional.</p>
<p>Include file processing is not very smart. Avoid creating circular #include references. You have been warned!</p> <h3>Caveats</h3>
<p>Note that this loader always creates denormalized features such that subfeatures and their parents are stored as one big database object. The GFF3 format and its loader is usually preferred for both space and execution efficiency.</p> <h2>METHODS</h2> <h3>new</h3>
<pre> Title   : new
 Usage   : $loader = Bio::DB::SeqFeature::Store::FeatureFileLoader-&gt;new(@options)
 Function: create a new parser
 Returns : a Bio::DB::SeqFeature::Store::FeatureFileLoader parser and loader
 Args    : several - see below
 Status  : public
</pre>
<p>This method creates a new FeatureFile loader and establishes its connection with a Bio::DB::SeqFeature::Store database. Arguments are -name=&gt;$value pairs as described in this table:</p>

<pre> Name               Value
 ----               -----
 -store             A writable Bio::DB::SeqFeature::Store database handle.
 -seqfeature_class  The name of the type of Bio::SeqFeatureI object to create
                      and store in the database (Bio::DB::SeqFeature by default)
 -sf_class          A shorter alias for -seqfeature_class
 -verbose           Send progress information to standard error.
 -fast              If true, activate fast loading (see below)
 -chunk_size        Set the storage chunk size for nucleotide/protein sequences
                       (default 2000 bytes)
 -tmp               Indicate a temporary directory to use when loading non-normalized
                       features.
</pre>
<p>When you call <b>new()</b>, a connection to a Bio::DB::SeqFeature::Store database should already have been established and the database initialized (if appropriate).</p>
<p>Some combinations of Bio::SeqFeatures and Bio::DB::SeqFeature::Store databases support a fast loading mode. Currently the only reliable implementation of fast loading is the combination of DBI::mysql with Bio::DB::SeqFeature. The other important restriction on fast loading is the requirement that a feature that contains subfeatures must occur in the FeatureFile file before any of its subfeatures. Otherwise the subfeatures that occurred before the parent feature will not be attached to the parent correctly. This restriction does not apply to normal (slow) loading.</p>
<p>If you use an unnormalized feature class, such as Bio::SeqFeature::Generic, then the loader needs to create a temporary database in which to cache features until all their parts and subparts have been seen. This temporary databases uses the &quot;bdb&quot; adaptor. The -tmp option specifies the directory in which that database will be created. If not present, it defaults to the system default tmp directory specified by File::Spec-&gt;<b>tmpdir()</b>.</p>
<p>The -chunk_size option allows you to tune the representation of DNA/Protein sequence in the Store database. By default, sequences are split into 2000 base/residue chunks and then reassembled as needed. This avoids the problem of pulling a whole chromosome into memory in order to fetch a short subsequence from somewhere in the middle. Depending on your usage patterns, you may wish to tune this parameter using a chunk size that is larger or smaller than the default.</p> <h3>load</h3>
<pre> Title   : load
 Usage   : $count = $loader-&gt;load(@ARGV)
 Function: load the indicated files or filehandles
 Returns : number of feature lines loaded
 Args    : list of files or filehandles
 Status  : public
</pre>
<p>Once the loader is created, invoke its <b>load()</b> method with a list of FeatureFile or FASTA file paths or previously-opened filehandles in order to load them into the database. Compressed files ending with .gz, .Z and .bz2 are automatically recognized and uncompressed on the fly. Paths beginning with http: or ftp: are treated as URLs and opened using the LWP GET program (which must be on your path).</p>
<p>FASTA files are recognized by their initial &quot;&gt;&quot; character. Do not feed the loader a file that is neither FeatureFile nor FASTA; I don't know what will happen, but it will probably not be what you expect.</p> <h3>accessors</h3>
<p>The following read-only accessors return values passed or created during <b>new()</b>:</p>

<pre> store()          the long-term Bio::DB::SeqFeature::Store object
 tmp_store()      the temporary Bio::DB::SeqFeature::Store object used
                    during loading
 sfclass()        the Bio::SeqFeatureI class
 fast()           whether fast loading is active
 seq_chunk_size() the sequence chunk size
 verbose()        verbose progress messages
</pre> <h3>default_seqfeature_class</h3>
<pre>  $class = $loader-&gt;default_seqfeature_class
</pre>
<p>Return the default SeqFeatureI class (Bio::Graphics::Feature).</p> <h3>load_fh</h3>
<pre>  $count = $loader-&gt;load_fh($filehandle)
</pre>
<p>Load the FeatureFile data at the other end of the filehandle and return true if successful. Internally, <b>load_fh()</b> invokes:</p>

<pre>  start_load();
  do_load($filehandle);
  finish_load();
</pre> <h3>start_load, finish_load</h3>
<p>These methods are called at the start and end of a filehandle load.</p> <h3>load_line</h3>
<pre>    $loader-&gt;load_line($data);
</pre>
<p>Load a line of a FeatureFile file. You must bracket this with calls to <b>start_load()</b> and <b>finish_load()</b>!</p>

<pre>    $loader-&gt;start_load();
    $loader-&gt;load_line($_) while &lt;FH&gt;;
    $loader-&gt;finish_load();
</pre> <h3>handle_meta</h3>
<pre>  $loader-&gt;handle_meta($meta_directive)
</pre>
<p>This method is called to handle meta-directives such as ##sequence-region. The method will receive the directive with the initial ## stripped off.</p> <h3>handle_feature</h3>
<pre>  $loader-&gt;handle_feature($gff3_line)
</pre>
<p>This method is called to process a single FeatureFile line. It manipulates information stored a data structure called $self-&gt;{load_data}.</p> <h3>store_current_feature</h3>
<pre>  $loader-&gt;store_current_feature()
</pre>
<p>This method is called to store the currently active feature in the database. It uses a data structure stored in $self-&gt;{load_data}.</p> <h3>build_object_tree</h3>
<pre> $loader-&gt;build_object_tree()
</pre>
<p>This method gathers together features and subfeatures and builds the graph that connects them.</p> <h3>build_object_tree_in_tables</h3>
<pre> $loader-&gt;build_object_tree_in_tables()
</pre>
<p>This method gathers together features and subfeatures and builds the graph that connects them, assuming that parent/child relationships will be stored in a database table.</p> <h3>build_object_tree_in_features</h3>
<pre> $loader-&gt;build_object_tree_in_features()
</pre>
<p>This method gathers together features and subfeatures and builds the graph that connects them, assuming that parent/child relationships are stored in the seqfeature objects themselves.</p> <h3>attach_children</h3>
<pre> $loader-&gt;attach_children($store,$load_data,$load_id,$feature)
</pre>
<p>This recursively adds children to features and their subfeatures. It is called when subfeatures are directly contained within other features, rather than stored in a relational table.</p> <h3>parse_attributes</h3>
<pre> @attributes = $loader-&gt;parse_attributes($attribute_line)
</pre>
<p>This method parses the information contained in the $attribute_line into a flattened hash (array). It may return one element, in which case it is an implicit</p> <h3>start_or_finish_sequence</h3>
<pre>  $loader-&gt;start_or_finish_sequence('Chr9')
</pre>
<p>This method is called at the beginning and end of a fasta section.</p> <h2>BUGS</h2>
<p>This is an early version, so there are certainly some bugs. Please use the BioPerl bug tracking system to report bugs.</p> <h2>SEE ALSO</h2>
<p>Bio::DB::SeqFeature::Store, Bio::DB::SeqFeature::Segment, Bio::DB::SeqFeature::NormalizedFeature, Bio::DB::SeqFeature::GFF3Loader, Bio::DB::SeqFeature::Store::DBI::mysql, Bio::DB::SeqFeature::Store::bdb</p> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lstein@cshl.org&gt;.</p>
<p>Copyright (c) 2006 Cold Spring Harbor Laboratory.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
