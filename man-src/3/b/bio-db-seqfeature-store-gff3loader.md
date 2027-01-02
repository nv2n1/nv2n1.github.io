---
title: "Bio::DB::SeqFeature::Store::GFF3Loader(3)"
name: "bio-db-seqfeature-store-gff3loader"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-db-seqfeature-store-gff3loader/"
description: "Bio::DB::SeqFeature::Store::GFF3Loader – GFF3 file loader for Bio::DB::SeqFeature::Store"
---

<p>Bio::DB::SeqFeature::Store::GFF3Loader -- GFF3 file loader for Bio::DB::SeqFeature::Store</p> <h2>SYNOPSIS</h2>
<pre><code>  use Bio::DB::SeqFeature::Store;
  use Bio::DB::SeqFeature::Store::GFF3Loader;
  # Open the sequence database
  my $db      = Bio::DB::SeqFeature::Store-&gt;new( -adaptor =&gt; 'DBI::mysql',
                                                 -dsn     =&gt; 'dbi:mysql:test',
                                                 -write   =&gt; 1 );
  my $loader = Bio::DB::SeqFeature::Store::GFF3Loader-&gt;new(-store    =&gt; $db,
                                                           -verbose  =&gt; 1,
                                                           -fast     =&gt; 1);
  $loader-&gt;load('./my_genome.gff3');</code></pre><h2>DESCRIPTION</h2>
<p>The Bio::DB::SeqFeature::Store::GFF3Loader object parsers GFF3-format sequence annotation files and loads Bio::DB::SeqFeature::Store databases. For certain combinations of SeqFeature classes and SeqFeature::Store databases it features a &quot;fast load&quot; mode which will greatly accelerate the loading of GFF3 databases by a factor of 5-10.</p>
<p>The GFF3 file format has been extended very slightly to accommodate Bio::DB::SeqFeature::Store. First, the loader recognizes is a new directive:</p>

<pre>  # #index-subfeatures [0|1]
</pre>
<p>Note that you can place a space between the two #'s in order to prevent GFF3 validators from complaining.</p>
<p>If this is true, then subfeatures are indexed (the default) so that they can be retrieved with a query. See Bio::DB::SeqFeature::Store for an explanation of this. If false, then subfeatures can only be accessed through their parent feature.</p>
<p>Second, the loader recognizes a new attribute tag called index, which if present, controls indexing of the current feature. Example:</p>

<pre> ctg123 . TF_binding_site 1000 1012 . + . ID=tfbs00001;index=1
</pre>
<p>You can use this to turn indexing on and off, overriding the default for a particular feature.</p>
<p>Note that the loader keeps a record -- in memory -- of each feature that it has processed. If you find the loader running out of memory on particularly large GFF3 files, please split the input file into smaller pieces and do the load in steps.</p> <h3>new</h3>
<pre> Title   : new
 Usage   : $loader = Bio::DB::SeqFeature::Store::GFF3Loader-&gt;new(@options)
 Function: create a new parser
 Returns : a Bio::DB::SeqFeature::Store::GFF3Loader gff3 parser and loader
 Args    : several - see below
 Status  : public
</pre>
<p>This method creates a new GFF3 loader and establishes its connection with a Bio::DB::SeqFeature::Store database. Arguments are -name=&gt;$value pairs as described in this table:</p>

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
 -ignore_seqregion  Ignore ##sequence-region directives. The default is to create a
                       feature corresponding to the directive.
 -noalias_target    Don't create an Alias attribute for a target_id named in a 
                    Target attribute. The default is to create an Alias
                    attribute containing the target_id found in a Target 
                    attribute.
</pre>
<p>When you call <b>new()</b>, a connection to a Bio::DB::SeqFeature::Store database should already have been established and the database initialized (if appropriate).</p>
<p>Some combinations of Bio::SeqFeatures and Bio::DB::SeqFeature::Store databases support a fast loading mode. Currently the only reliable implementation of fast loading is the combination of DBI::mysql with Bio::DB::SeqFeature. The other important restriction on fast loading is the requirement that a feature that contains subfeatures must occur in the GFF3 file before any of its subfeatures. Otherwise the subfeatures that occurred before the parent feature will not be attached to the parent correctly. This restriction does not apply to normal (slow) loading.</p>
<p>If you use an unnormalized feature class, such as Bio::SeqFeature::Generic, then the loader needs to create a temporary database in which to cache features until all their parts and subparts have been seen. This temporary databases uses the &quot;berkeleydb&quot; adaptor. The -tmp option specifies the directory in which that database will be created. If not present, it defaults to the system default tmp directory specified by File::Spec-&gt;<b>tmpdir()</b>.</p>
<p>The -chunk_size option allows you to tune the representation of DNA/Protein sequence in the Store database. By default, sequences are split into 2000 base/residue chunks and then reassembled as needed. This avoids the problem of pulling a whole chromosome into memory in order to fetch a short subsequence from somewhere in the middle. Depending on your usage patterns, you may wish to tune this parameter using a chunk size that is larger or smaller than the default.</p> <h3>ignore_seqregion</h3>
<pre>  $ignore_it = $loader-&gt;ignore_seqregion([$new_flag])
</pre>
<p>Get or set the ignore_seqregion flag, which if true, will cause GFF3 ##sequence-region directives to be ignored. The default behavior is to create a feature corresponding to the region.</p> <h3>noalias_target</h3>
<pre>  $noalias_target = $loader-&gt;noalias_target([$new_flag])
</pre>
<p>Get or set the noalias_target flag, which if true, will disable the creation of an Alias attribute for a target_id named in a Target attribute. The default is to create an Alias attribute containing the target_id found in a Target attribute.</p> <h3>load</h3>
<pre> Title   : load
 Usage   : $count = $loader-&gt;load(@ARGV)
 Function: load the indicated files or filehandles
 Returns : number of feature lines loaded
 Args    : list of files or filehandles
 Status  : public
</pre>
<p>Once the loader is created, invoke its <b>load()</b> method with a list of GFF3 or FASTA file paths or previously-opened filehandles in order to load them into the database. Compressed files ending with .gz, .Z and .bz2 are automatically recognized and uncompressed on the fly. Paths beginning with http: or ftp: are treated as URLs and opened using the LWP GET program (which must be on your path).</p>
<p>FASTA files are recognized by their initial &quot;&gt;&quot; character. Do not feed the loader a file that is neither GFF3 nor FASTA; I don't know what will happen, but it will probably not be what you expect.</p> <h3>accessors</h3>
<p>The following read-only accessors return values passed or created during <b>new()</b>:</p>

<pre> store()          the long-term Bio::DB::SeqFeature::Store object
 tmp_store()      the temporary Bio::DB::SeqFeature::Store object used
                    during loading
 sfclass()        the Bio::SeqFeatureI class
 fast()           whether fast loading is active
 seq_chunk_size() the sequence chunk size
 verbose()        verbose progress messages
</pre> <h3>Internal Methods</h3>
<p>The following methods are used internally and may be overridden by subclasses.</p>
<dl> 
<dt>default_seqfeature_class</dt> 
<dd> <pre>  $class = $loader-&gt;default_seqfeature_class
    </pre> <p>Return the default SeqFeatureI class (Bio::DB::SeqFeature).</p> </dd> 
<dt>subfeatures_normalized</dt> 
<dd> <pre>  $flag = $loader-&gt;subfeatures_normalized([$new_flag])
    </pre> <p>Get or set a flag that indicates that the subfeatures are normalized. This is deduced from the SeqFeature class information.</p> </dd> 
<dt>subfeatures_in_table</dt> 
<dd> <pre>  $flag = $loader-&gt;subfeatures_in_table([$new_flag])
    </pre> <p>Get or set a flag that indicates that feature/subfeature relationships are stored in a table. This is deduced from the SeqFeature class and Store information.</p> </dd> 
<dt>load_fh</dt> 
<dd> <pre>  $count = $loader-&gt;load_fh($filehandle)
    </pre> <p>Load the GFF3 data at the other end of the filehandle and return true if successful. Internally, <b>load_fh()</b> invokes:</p>  <pre>  start_load();
  do_load($filehandle);
  finish_load();
    </pre> </dd> 
<dt>start_load, finish_load</dt> 
<dd>These methods are called at the start and end of a filehandle load.</dd> 
<dt>do_load</dt> 
<dd> <pre>  $count = $loader-&gt;do_load($fh)
    </pre> <p>This is called by <b>load_fh()</b> to load the GFF3 file's filehandle and return the number of lines loaded.</p> </dd> 
<dt>load_line</dt> 
<dd> <pre>    $loader-&gt;load_line($data);
    </pre> <p>Load a line of a GFF3 file. You must bracket this with calls to <b>start_load()</b> and <b>finish_load()</b>!</p>  <pre>    $loader-&gt;start_load();
    $loader-&gt;load_line($_) while &lt;FH&gt;;
    $loader-&gt;finish_load();
    </pre> </dd> 
<dt>handle_meta</dt> 
<dd> <pre>  $loader-&gt;handle_meta($meta_directive)
    </pre> <p>This method is called to handle meta-directives such as ##sequence-region. The method will receive the directive with the initial ## stripped off.</p> </dd> 
<dt>handle_feature</dt> 
<dd> <pre>  $loader-&gt;handle_feature($gff3_line)
    </pre> <p>This method is called to process a single GFF3 line. It manipulates information stored a data structure called $self-&gt;{load_data}.</p> </dd> 
<dt>allow_whitespace</dt> 
<dd> <pre>   $allow_it = $loader-&gt;allow_whitespace([$newvalue]);
    </pre> <p>Get or set the allow_whitespace flag. If true, then GFF3 files are allowed to be delimited with whitespace in addition to tabs.</p> </dd> 
<dt>store_current_feature</dt> 
<dd> <pre>  $loader-&gt;store_current_feature()
    </pre> <p>This method is called to store the currently active feature in the database. It uses a data structure stored in $self-&gt;{load_data}.</p> </dd> 
<dt>build_object_tree</dt> 
<dd> <pre> $loader-&gt;build_object_tree()
    </pre> <p>This method gathers together features and subfeatures and builds the graph that connects them.</p> </dd> 
<dt>build_object_tree_in_tables</dt> 
<dd> <pre> $loader-&gt;build_object_tree_in_tables()
    </pre> <p>This method gathers together features and subfeatures and builds the graph that connects them, assuming that parent/child relationships will be stored in a database table.</p> </dd> 
<dt>build_object_tree_in_features</dt> 
<dd> <pre> $loader-&gt;build_object_tree_in_features()
    </pre> <p>This method gathers together features and subfeatures and builds the graph that connects them, assuming that parent/child relationships are stored in the seqfeature objects themselves.</p> </dd> 
<dt>attach_children</dt> 
<dd> <pre> $loader-&gt;attach_children($store,$load_data,$load_id,$feature)
    </pre> <p>This recursively adds children to features and their subfeatures. It is called when subfeatures are directly contained within other features, rather than stored in a relational table.</p> </dd> 
<dt>fetch</dt> 
<dd> <pre> my $feature = $loader-&gt;fetch($load_id)
    </pre> <p>Given a load ID (from the ID= attribute) this method returns the feature from the temporary database or the permanent one, depending on where it is stored.</p> </dd> 
<dt>add_segment</dt> 
<dd> <pre> $loader-&gt;add_segment($parent,$child)
    </pre> <p>This method is used to add a split location to the parent.</p> </dd> 
<dt>parse_attributes</dt> 
<dd> <pre> ($reserved,$unreserved) = $loader-&gt;parse_attributes($attribute_line)
    </pre> <p>This method parses the information contained in the $attribute_line into two hashrefs, one containing the values of reserved attribute tags (e.g. ID) and the other containing the values of unreserved ones.</p> </dd> 
<dt>start_or_finish_sequence</dt> 
<dd> <pre>  $loader-&gt;start_or_finish_sequence('Chr9')
    </pre> <p>This method is called at the beginning and end of a fasta section.</p> </dd> 
<dt>load_sequence</dt> 
<dd> <pre>  $loader-&gt;load_sequence('gatttcccaaa')
    </pre> <p>This method is called to load some amount of sequence after <b>start_or_finish_sequence()</b> is first called.</p> </dd> 
<dt>open_fh</dt> 
<dd> <pre> my $io_file = $loader-&gt;open_fh($filehandle_or_path)
    </pre> <p>This method opens up the indicated file or pipe, using some intelligence to recognized compressed files and URLs and doing the right thing.</p> </dd> 
<dt>time</dt> 
<dd> <pre> my $time = $loader-&gt;time
    </pre> <p>This method returns the current time in seconds, using Time::HiRes if available.</p> </dd> 
<dt>unescape</dt> 
<dd> <pre> my $unescaped = GFF3Loader::unescape($escaped)
    </pre> <p>This is an internal utility. It is the same as CGI::Util::unescape, but doesn't change pluses into spaces and ignores unicode escapes.</p> </dd> 
<dt>local_ids</dt> 
<dd> <pre> my $ids    = $self-&gt;local_ids;
 my $id_cnt = @$ids;
    </pre> <p>After performing a load, this returns an array ref containing all the load file IDs that were contained within the file just loaded.</p> </dd> 
<dt>loaded_ids</dt> 
<dd> <pre> my $ids    = $loader-&gt;loaded_ids;
 my $id_cnt = @$ids;
    </pre> <p>After performing a load, this returns an array ref containing all the feature primary ids that were created during the load.</p> </dd>
</dl> <h2>BUGS</h2>
<p>This is an early version, so there are certainly some bugs. Please use the BioPerl bug tracking system to report bugs.</p> <h2>SEE ALSO</h2>
<p>Bio::DB::SeqFeature::Store, Bio::DB::SeqFeature::Segment, Bio::DB::SeqFeature::NormalizedFeature, Bio::DB::SeqFeature::GFF2Loader, Bio::DB::SeqFeature::Store::DBI::mysql, Bio::DB::SeqFeature::Store::berkeleydb</p> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lstein@cshl.org&gt;.</p>
<p>Copyright (c) 2006 Cold Spring Harbor Laboratory.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
