---
title: "Bio::OntologyIO::dagflat(3)"
name: "bio-ontologyio-dagflat"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-ontologyio-dagflat/"
description: "Bio::OntologyIO::dagflat – a base class parser for GO flat-file type formats"
---

<p>Bio::OntologyIO::dagflat – a base class parser for GO flat-file type formats</p> <h2>SYNOPSIS</h2>
<pre><code>  use Bio::OntologyIO;
  # do not use directly -- use via Bio::OntologyIO
  # e.g., the GO parser is a simple extension of this class
  my $parser = Bio::OntologyIO-&gt;new
        ( -format       =&gt; "go",
     -defs_file    =&gt; "/home/czmasek/GO/GO.defs",
          -files        =&gt; ["/home/czmasek/GO/component.ontology",
                            "/home/czmasek/GO/function.ontology",
                            "/home/czmasek/GO/process.ontology"] );
  my $go_ontology = $parser-&gt;next_ontology();
  my $IS_A       = Bio::Ontology::RelationshipType-&gt;get_instance( "IS_A" );
  my $PART_OF    = Bio::Ontology::RelationshipType-&gt;get_instance( "PART_OF" );
  my $RELATED_TO = Bio::Ontology::RelationshipType-&gt;get_instance( "RELATED_TO" );</code></pre><h2>DESCRIPTION</h2>
<p>Needs Graph.pm from CPAN.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to the Bioperl mailing lists Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR</h2>
<p>Christian M. Zmasek</p>
<p>Email: czmasek-at-burnham.org or cmzmasek@yahoo.com</p>
<p>WWW: http://monochrome-effect.net/</p>
<p>Address:</p>

<pre>  Genomics Institute of the Novartis Research Foundation
  10675 John Jay Hopkins Drive
  San Diego, CA 92121
</pre> <h3>CONTRIBUTOR</h3>
<pre> Hilmar Lapp, hlapp at gmx.net
</pre> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>new</h3>
<pre> Title   : new
 Usage   : $parser = Bio::OntologyIO-&gt;new(
                             -format =&gt; &quot;go&quot;,
                             -defs_file =&gt; &quot;/path/to/GO.defs&quot;,
                             -files =&gt; [&quot;/path/to/component.ontology&quot;,
                                        &quot;/path/to/function.ontology&quot;,
                                        &quot;/path/to/process.ontology&quot;] );
 Function: Creates a new dagflat parser.
 Returns : A new dagflat parser object, implementing Bio::OntologyIO.
 Args    : -defs_file  =&gt; the name of the file holding the term
                          definitions
           -files      =&gt; a single ontology flat file holding the
                          term relationships, or an array ref holding
                          the file names (for GO, there will usually be
                          3 files: component.ontology, function.ontology,
                          process.ontology)
           -file       =&gt; if there is only a single flat file, it may
                          also be specified via the -file parameter
           -ontology_name =&gt; the name of the ontology; if not specified the
                          parser will auto-discover it by using the term
                          that starts with a $, and converting underscores
                          to spaces
           -engine     =&gt; the Bio::Ontology::OntologyEngineI object
                          to be reused (will be created otherwise); note
                          that every Bio::Ontology::OntologyI will
                          qualify as well since that one inherits from the
                          former.
</pre>
<p>See Bio::OntologyIO.</p> <h3>ontology_name</h3>
<pre> Title   : ontology_name
 Usage   : $obj-&gt;ontology_name($newval)
 Function: Get/set the name of the ontology parsed by this module.
 Example :
 Returns : value of ontology_name (a scalar)
 Args    : on set, new value (a scalar or undef, optional)
</pre> <h3>parse</h3>
<pre> Title   : parse()
 Usage   : $parser-&gt;parse();
 Function: Parses the files set with &quot;new&quot; or with methods
           defs_file and _flat_files.
           Normally you should not need to call this method as it will
           be called automatically upon the first call to
           next_ontology().
 Returns : [Bio::Ontology::OntologyEngineI]
 Args    :
</pre> <h3>next_ontology</h3>
<pre> Title   : next_ontology
 Usage   :
 Function: Get the next available ontology from the parser. This is the
           method prescribed by Bio::OntologyIO.
 Example :
 Returns : An object implementing Bio::Ontology::OntologyI, and undef if
           there is no more ontology in the input.
 Args    :
</pre> <h3>defs_file</h3>
<pre> Title   : defs_file
 Usage   : $parser-&gt;defs_file( &quot;GO.defs&quot; );
 Function: Set/get for the term definitions filename.
 Returns : The term definitions file name [string].
 Args    : On set, the term definitions file name [string] (optional).
</pre> <h3>close</h3>
<pre> Title   : close
 Usage   :
 Function: Closes this ontology stream and associated file handles.
           Clients should call this method especially when they write
           ontologies.
           We need to override this here in order to close the file
           handle for the term definitions file.
 Example :
 Returns : none
 Args    : none
</pre> <h3>_flat_files</h3>
<pre> Title   : _flat_files
 Usage   : $files_to_parse = $parser-&gt;_flat_files();
 Function: Get the array of ontology flat files that need to be parsed.
           Note that this array will decrease in elements over the
           parsing process. Therefore, it\'s value outside of this
           module will be limited. Also, be careful not to alter the
           array unless you know what you are doing.
 Returns : a reference to an array of zero or more strings
 Args    : none
</pre> <h3>_defs_io</h3>
<pre> Title   : _defs_io
 Usage   : $obj-&gt;_defs_io($newval)
 Function: Get/set the Bio::Root::IO instance representing the
           definition file, if provided (see defs_file()).
 Example :
 Returns : value of _defs_io (a Bio::Root::IO object)
 Args    : on set, new value (a Bio::Root::IO object or undef, optional)
</pre>
