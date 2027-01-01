---
title: "Bio::DB::Flat(3)"
name: "bio-db-flat"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-db-flat/"
description: "Bio::DB::Flat – Interface for indexed flat files"
---

<p>Bio::DB::Flat – Interface for indexed flat files</p> <h2>SYNOPSIS</h2>
<pre><code>  $db = Bio::DB::Flat-&gt;new(-directory  =&gt; '/usr/share/embl',
                           -dbname     =&gt; 'mydb',
                           -format     =&gt; 'embl',
                           -index      =&gt; 'bdb',
                           -write_flag =&gt; 1);
  $db-&gt;build_index('/usr/share/embl/primate.embl',
                   '/usr/share/embl/protists.embl');
  $seq       = $db-&gt;get_Seq_by_id('HSFOS');
  @sequences = $db-&gt;get_Seq_by_acc('DIV' =&gt; 'primate');
  $raw       = $db-&gt;fetch_raw('HSFOS');</code></pre><h2>DESCRIPTION</h2>
<p>This object provides the basic mechanism to associate positions in files with primary and secondary name spaces. Unlike Bio::Index::Abstract (see Bio::Index::Abstract), this is specialized to work with the &quot;flat index&quot; and BerkeleyDB indexed flat file formats worked out at the 2002 BioHackathon.</p>
<p>This object is a general front end to the underlying databases.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to one of the Bioperl mailing lists. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Lincoln Stein</h2>
<p>Email - lstein@cshl.org</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with an &quot;_&quot; (underscore).</p> <h3>new</h3>
<pre> Title   : new
 Usage   : my $db = Bio::DB::Flat-&gt;new(
                     -directory  =&gt; $root_directory,
                     -dbname     =&gt; 'mydb',
                     -write_flag =&gt; 1,
                     -index      =&gt; 'bdb',
                     -verbose    =&gt; 0,
                     -out        =&gt; 'outputfile',
                     -format     =&gt; 'genbank');
 Function: create a new Bio::DB::Flat object
 Returns : new Bio::DB::Flat object
 Args    : -directory    Root directory containing &quot;config.dat&quot;
           -write_flag   If true, allows creation/updating.
           -verbose      Verbose messages
           -out          File to write to when write_seq invoked
           -index        'bdb' or 'binarysearch'
 Status  : Public
</pre>
<p>The required -directory argument indicates where the flat file indexes will be stored. The <b>build_index()</b> and <b>write_seq()</b> methods will automatically create subdirectories of this root directory. Each subdirectory will contain a human-readable configuration file named &quot;config.dat&quot; that specifies where the individual indexes are stored.</p>
<p>The required -dbname argument gives a name to the database index. The index files will actually be stored in a like-named subdirectory underneath the root directory.</p>
<p>The -write_flag enables writing new entries into the database as well as the creation of the indexes. By default the indexes will be opened read only.</p>
<p>-index is one of &quot;bdb&quot; or &quot;binarysearch&quot; and indicates the type of index to generate. &quot;bdb&quot; corresponds to Berkeley DB. You *must* be using BerkeleyDB version 2 or higher, and have the Perl BerkeleyDB extension installed (DB_File will *not* work). &quot;binarysearch&quot; corresponds to the OBDA &quot;flat&quot; indexed file.</p>
<p>The -out argument specifies the output file for writing objects created with <b>write_seq()</b>.</p>
<p>The -format argument specifies the format of the input file or files. If the file suffix is one that Bioperl can already associate with a format then this is optional.</p> <h3>new_from_registry</h3>
<pre> Title   : new_from_registry
 Usage   : $db = Bio::DB::Flat-&gt;new_from_registry(%config)
 Function: creates a new Bio::DB::Flat object in a Bio::DB::Registry-
           compatible fashion
 Returns : new Bio::DB::Flat
 Args    : provided by the registry, see below
 Status  : Public
</pre>
<p>The following registry-configuration tags are recognized:</p>

<pre>  location     Root of the indexed flat file; corresponds to the new() method's
               -directory argument.
</pre> <h3>fetch</h3>
<pre>  Title   : fetch
  Usage   : $index-&gt;fetch( $id )
  Function: Returns a Bio::Seq object from the index
  Example : $seq = $index-&gt;fetch( 'dJ67B12' )
  Returns : Bio::Seq object
  Args    : ID
</pre>
<p>Deprecated. Use get_Seq_by_id instead.</p> <h3>To Be Implemented in Subclasses</h3>
<p>The following methods MUST be implemented by subclasses.</p> <h3>May Be Overridden in Subclasses</h3>
<p>The following methods MAY be overridden by subclasses.</p>
