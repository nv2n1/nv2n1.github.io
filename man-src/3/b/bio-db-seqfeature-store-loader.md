---
title: "Bio::DB::SeqFeature::Store::Loader(3)"
name: "bio-db-seqfeature-store-loader"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-db-seqfeature-store-loader/"
description: "Bio::DB::SeqFeature::Store::Loader – Loader"
---

<p>Bio::DB::SeqFeature::Store::Loader -- Loader</p> <h2>SYNOPSIS</h2>
<pre><code> # non-instantiable base class</code></pre><h2>DESCRIPTION</h2>
<p>This is the base class for Bio::DB::SeqFeature::Loader::GFF3Loader, Bio::DB::SeqFeature::Loader::GFFLoader, and Bio::DB::SeqFeature::FeatureFileLoader. Please see the manual pages for these modules.</p> <h3>new</h3>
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
 -map_coords        A code ref that will transform a list of ($ref,[$start1,$end1]...)
                       coordinates into a list of ($newref,[$newstart1,$newend1]...)
 -index_subfeatures Indicate true if subfeatures should be indexed. Default is true.
 -summary_stats     Rebuild summary stats at the end of loading (not incremental,
                     so takes a long time)
</pre>
<p>When you call <b>new()</b>, a connection to a Bio::DB::SeqFeature::Store database should already have been established and the database initialized (if appropriate).</p>
<p>Some combinations of Bio::SeqFeatures and Bio::DB::SeqFeature::Store databases support a fast loading mode. Currently the only reliable implementation of fast loading is the combination of DBI::mysql with Bio::DB::SeqFeature. The other important restriction on fast loading is the requirement that a feature that contains subfeatures must occur in the GFF3 file before any of its subfeatures. Otherwise the subfeatures that occurred before the parent feature will not be attached to the parent correctly. This restriction does not apply to normal (slow) loading.</p>
<p>If you use an unnormalized feature class, such as Bio::SeqFeature::Generic, then the loader needs to create a temporary database in which to cache features until all their parts and subparts have been seen. This temporary databases uses the &quot;berkeleydb&quot; adaptor. The -tmp option specifies the directory in which that database will be created. If not present, it defaults to the system default tmp directory specified by File::Spec-&gt;<b>tmpdir()</b>.</p>
<p>The -chunk_size option allows you to tune the representation of DNA/Protein sequence in the Store database. By default, sequences are split into 2000 base/residue chunks and then reassembled as needed. This avoids the problem of pulling a whole chromosome into memory in order to fetch a short subsequence from somewhere in the middle. Depending on your usage patterns, you may wish to tune this parameter using a chunk size that is larger or smaller than the default.</p> <h3>load</h3>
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
<dt>build_summary</dt> 
<dd> <pre>  $loader-&gt;build_summary
    </pre> <p>Call this to rebuild the summary coverage statistics. This is done automatically if <b>new()</b> was passed a true value for -summary_stats at create time.</p> </dd> 
<dt>do_load</dt> 
<dd> <pre>  $count = $loader-&gt;do_load($fh)
    </pre> <p>This is called by <b>load_fh()</b> to load the GFF3 file's filehandle and return the number of lines loaded.</p> </dd> 
<dt>load_line</dt> 
<dd> <pre>    $loader-&gt;load_line($data);
    </pre> <p>Load a line of a GFF3 file. You must bracket this with calls to <b>start_load()</b> and <b>finish_load()</b>!</p>  <pre>    $loader-&gt;start_load();
    $loader-&gt;load_line($_) while &lt;FH&gt;;
    $loader-&gt;finish_load();
    </pre> </dd> 
<dt>handle_feature</dt> 
<dd> <pre>  $loader-&gt;handle_feature($data_line)
    </pre> <p>This method is called to process a single data line. It manipulates information stored a data structure called $self-&gt;{load_data}.</p> </dd> 
<dt>handle_meta</dt> 
<dd> <pre>  $loader-&gt;handle_meta($data_line)
    </pre> <p>This method is called to process a single data line. It manipulates information stored a data structure called $self-&gt;{load_data}.</p> </dd> 
<dt>store_current_feature</dt> 
<dd> <pre>  $loader-&gt;store_current_feature()
    </pre> <p>This method is called to store the currently active feature in the database. It uses a data structure stored in $self-&gt;{load_data}.</p> </dd> 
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
<dt>loaded_ids</dt> 
<dd> <pre> my $ids    = $loader-&gt;loaded_ids;
 my $id_cnt = @$ids;
    </pre> <p>After performing a load, this returns an array ref containing all the feature primary ids that were created during the load.</p> </dd> 
<dt>local_ids</dt> 
<dd> <pre> my $ids    = $self-&gt;local_ids;
 my $id_cnt = @$ids;
    </pre> <p>After performing a load, this returns an array ref containing all the load file IDs that were contained within the file just loaded.</p> </dd> 
<dt>time</dt> 
<dd> <pre> my $time = $loader-&gt;time
    </pre> <p>This method returns the current time in seconds, using Time::HiRes if available.</p> </dd> 
<dt>unescape</dt> 
<dd> <pre> my $unescaped = GFF3Loader::unescape($escaped)
    </pre> <p>This is an internal utility. It is the same as CGI::Util::unescape, but doesn't change pluses into spaces and ignores unicode escapes.</p> </dd>
</dl> <h2>BUGS</h2>
<p>This is an early version, so there are certainly some bugs. Please use the BioPerl bug tracking system to report bugs.</p> <h2>SEE ALSO</h2>
<p>bioperl, Bio::DB::SeqFeature::Store, Bio::DB::SeqFeature::Segment, Bio::DB::SeqFeature::NormalizedFeature, Bio::DB::SeqFeature::Store::GFF3Loader, Bio::DB::SeqFeature::Store::DBI::mysql, Bio::DB::SeqFeature::Store::berkeleydb</p> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lstein@cshl.org&gt;.</p>
<p>Copyright (c) 2006 Cold Spring Harbor Laboratory.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
