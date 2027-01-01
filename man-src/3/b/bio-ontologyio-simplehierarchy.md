---
title: "Bio::OntologyIO::simplehierarchy(3)"
name: "bio-ontologyio-simplehierarchy"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-ontologyio-simplehierarchy/"
description: "Bio::OntologyIO::simplehierarchy – a base class parser for simple hierarchy-by-indentation type formats"
---

<p>Bio::OntologyIO::simplehierarchy – a base class parser for simple hierarchy-by-indentation <br/> type formats</p> <h2>SYNOPSIS</h2>
<pre><code>  use Bio::OntologyIO;
  # do not use directly -- use via Bio::OntologyIO
  my $parser = Bio::OntologyIO-&gt;new
        ( -format        =&gt; "simplehierarchy",
          -file          =&gt; "pathology_terms.csv",
          -indent_string =&gt; ",",
          -ontology_name =&gt; "eVOC",
          -term_factory  =&gt; $fact,
        );
  my $ontology = $parser-&gt;next_ontology();</code></pre><h2>DESCRIPTION</h2>
<p>Needs Graph.pm from CPAN. This class is nearly identical to OntologyIO::dagflat, see Bio::OntologyIO::dagflat for details.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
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
<p>Allen Day</p>
<p>Email: allenday@ucla.edu</p> <h3>CONTRIBUTOR</h3>
<p>Christian Zmasek</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>new</h3>
<pre> Title   : new
 Usage   : see SYNOPSIS
 Function: Creates a new simplehierarchy parser.
 Returns : A new simplehierarchy parser object, implementing Bio::OntologyIO.
 Args    : -files         =&gt; a single ontology flat file holding the
                             term relationships, or an array ref holding
                             the file names
           -file          =&gt; if there is only a single flat file, it may
                             also be specified via the -file parameter
           -ontology_name =&gt; the name of the ontology, defaults to
                             &quot;Gene Ontology&quot;
           -file_is_root  =&gt; Boolean indicating whether a virtual root
                             term is to be added, the name of which will
                             be derived from the file name. Default is false.
                             Enabling this allows one to parse multiple input
                             files into the same ontology and still have
                             separately rooted.
           -engine        =&gt; the L&lt;Bio::Ontology::OntologyEngineI&gt; object
                             to be reused (will be created otherwise); note
                             that every L&lt;Bio::Ontology::OntologyI&gt; will
                             qualify as well since that one inherits from the
                             former.
           -indent_string =&gt; the string used to indent hierarchical
                             levels in the file.
                             For a file like this:
                             term0
                               subterm1A
                                 subterm2A
                               subterm1B
                               subterm1C
                             indent_string would be &quot;  &quot;.  Defaults to
                             one space (&quot; &quot;).
           -comment_char  =&gt; Allows specification of a regular
                             expression string to indicate a comment line.
                             Currently defaults to &quot;[\|\-]&quot;.
                             Note: this is not yet implemented.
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
</pre> <h3>indent_string</h3>
<pre> Title   : indent_string
 Usage   : $obj-&gt;indent_string($newval)
 Function:
 Example :
 Returns : value of indent_string (a scalar)
 Args    : on set, new value (a scalar or undef, optional)
</pre> <h3>file_is_root</h3>
<pre> Title   : file_is_root
 Usage   : $obj-&gt;file_is_root($newval)
 Function: Boolean indicating whether a virtual root term is to be
           added, the name of which will be derived from the file
           name.
           Enabling this allows one to parse multiple input files into the
           same ontology and still have separately rooted.
 Example :
 Returns : value of file_is_root (a scalar)
 Args    : on set, new value (a scalar or undef, optional)
</pre> <h3>_virtual_root</h3>
<pre> Title   : _virtual_root
 Usage   : $obj-&gt;_virtual_root($newval)
 Function:
 Example :
 Returns : value of _virtual_root (a scalar)
 Args    : on set, new value (a scalar or undef, optional)
</pre>
