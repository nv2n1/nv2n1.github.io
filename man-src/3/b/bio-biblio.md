---
title: "Bio::Biblio(3)"
name: "bio-biblio"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-biblio/"
description: "Bio::Biblio – a bibliographic query service module"
---

<p>Bio::Biblio – a bibliographic query service module</p> <h2>VERSION</h2>
<p>version 1.70</p> <h2>SYNOPSIS</h2>
<pre><code>  use Bio::Biblio;
  my $biblio = Bio::Biblio-&gt;new();
  print $biblio-&gt;find ('perl')-&gt;get_count . "\n";
  my $collection = $biblio-&gt;find ('brazma', 'authors');
  while ( $collection-&gt;has_next ) {
      print $collection-&gt;get_next;
  }
  # The new() method can accept parameters, for example:
  $biblio = Bio::Biblio-&gt;new
    (-access          =&gt; 'soap',
     -location        =&gt; 'http://www.ebi.ac.uk/openbqs/services/MedlineSRS',
     -destroy_on_exit =&gt; '0');
  # See below for some one-liners</code></pre><h2>DESCRIPTION</h2>
<p>This is a class whose instances can access bibliographic repositories. It allows one to query a bibliographic database (such as MEDLINE) and then to retrieve resulting citations from it. The citations are returned in an XML format which is native to the repository but there are also supporting modules for converting them into Perl objects.</p>
<p>The detailed descriptions of all query and retrieval methods are in Bio::DB::BiblioI (an interface). All those methods should be called on instances of this (Bio::Biblio) module.</p>
<p>The module complies (with some simplifications) with the specification described in the <b>OpenBQS</b> project. Its home page is at &lt;http://www.ebi.ac.uk/~senger/openbqs&gt;.</p>
<p>The module also gives an access to a set of controlled vocabularies and their values. It allows one to introspect bibliographic repositories and to find what citation resource types (such as journal and book articles, patents or technical reports) are provided, and what attributes they have, eventually what attribute values are allowed.</p>
<p>Here are some one-liners:</p>

<pre>  perl -MBio::Biblio -e 'print new Bio::Biblio-&gt;get_by_id (&quot;12368254&quot;)'
  perl -MBio::Biblio \
       -e 'print join (&quot;\n&quot;, @{ Bio::Biblio-&gt;new-&gt;find (&quot;brazma&quot;)-&gt;get_all_ids })'
  perl -MBio::Biblio \
       -e 'print Bio::Biblio-&gt;new-&gt;find (&quot;Java&quot;)-&gt;find (&quot;perl&quot;)-&gt;get_count'
</pre>
<p>The main documentation details are to be found in Bio::DB::BiblioI.</p> <h2>METHODS</h2> <h3>new</h3>
<pre> Usage   : my $obj = Bio::Biblio-&gt;new(@args);
 Returns : Bio::Biblio object on success, or undef on failure
 Args    : This module recognizes and uses:
             -access =&gt; 'soap'
               It indicates what lower-level module to load.
               Default is 'soap'.
             -location =&gt; 'http://...'
                It says where to find a bibliographic query service.
                The format and contents of this argument is dependent
                on the '-access' argument.
                For 'soap' access it is a URL of a WebService.
                Default is http://www.ebi.ac.uk/openbqs/services/MedlineSRS
           Other arguments can be given here but they are
           recognized by the lower-level module
           (e.g. see Bio::DB::Biblio::soap).
</pre>
<p>It builds, populates and returns a new <i>Bio::Biblio</i> object. This is how it is seen from the outside. But in fact, it builds, populates and returns a more specific lower-level object, for example <i>Bio::DB::Biblio::soap</i> object - which one it is depends on the parameter <i>-access</i>.</p>
<p>The real initialization is done in the method <i>_initialize</i> of the lower-level object.</p>
<p>This method can also be used for <i>cloning</i> an existing object and changing or adding new attributes to it in the same time. This is, however, not particulary useful for the casual users of this module, because the query methods (see Bio::DB::BiblioI) themselves already return cloned objects with more refined query collections. Anyway this is how the cloning can be done:</p>

<pre>  use Bio::Biblio;
  my $biblio = Bio::Biblio-&gt;new();
  # this will create a new object which will NOT send a 'destroy'
  # message to the remote server when its life ends
  my $clone = $biblio-&gt;new (-destroy-on-exit =&gt; '0');
</pre> <h2>INTERNAL METHODS</h2> <h3>_load_access_module</h3>
<pre> Usage   : $class-&gt;_load_access_module ($access)
 Returns : 1 on success, undef on failure
 Args    : 'access' should contain the last part of the
           name of a module who does the real implementation
</pre>
<p>It does (in run-time) a similar thing as</p>

<pre>   require Bio::DB::Biblio::$access
</pre>
<p>It prints an error on STDERR if it fails to find and load the module (for example, because of the compilation errors in the module).</p> <h3>_guess_access</h3>
<pre> Usage   : $class-&gt;_guess_access ($location)
 Returns : string with a guessed access protocol (e.g. 'soap')
 Args    : 'location' defines where to find a bibliographic service
           in a protocol-dependent manner (e.g. for SOAP it is
           a URL of a bibliographic WebService)
</pre>
<p>It makes an expert guess what kind of access/transport protocol should be used based on the <i>location</i> of the service (e.g. if the <i>location</i> looks like an IOR then the access protocol is probably CORBA).</p> <h2>OVERVIEW OF CLASSES AND PACKAGES</h2>
<dl> 
<dt>Bio::Biblio</dt> 
<dd>This is the main class to be used by the end users. It loads a real implementation for a particular access protocol according to the argument <i>-access</i>. At the time of writing this documentation there is only one available access module implementing all query and retrieval methods:  <pre>   -access =&gt; soap
    </pre> <p>This module implements all methods defined in the interface <i>Bio::DB::BiblioI</i> (see Bio::DB::BiblioI) by delegating calls to a loaded low-level module (e.g. see Bio::DB::Biblio::soap).</p> <p>Note that there are other modules which do not use the SOAP protocol and do not implement all query methods - nevertheless they have retrieval methods and can be used in the same way:</p>  <pre>   -access =&gt; biofetch
    </pre> <p>Lacking documentation:</p>  <pre>   -access =&gt; eutils
    </pre> </dd> 
<dt>Bio::DB::BiblioI</dt> 
<dd>This is an interface defining all methods that can be called on <i>Bio::Biblio</i> instances.</dd> 
<dt>Bio::DB::Biblio::soap</dt> 
<dd>This is a real implementation of all methods defined in Bio::DB::BiblioI using SOAP protocol (calling a WebService based on SOAP). This class should not be instantiated directly (use <i>Bio::Biblio</i> instead). See Bio::DB::BiblioI for details.</dd> 
<dt>Bio::Biblio::IO</dt> 
<dd>This module instantiates and uses a converter of the citations read by any of the access methods mentioned above. See Bio::Biblio::IO for details.</dd> 
<dt>Bio::Biblio::IO::medlinexml and Bio::Biblio::IO::medline2ref</dt> 
<dd>A converter of MEDLINE citations in XML into Perl objects.</dd> 
<dt>Bio::Biblio::IO::pubmedxml and Bio::Biblio::IO::pubmed2ref</dt> 
<dd>A converter of PUBMED citations in XML into Perl objects.</dd>
</dl> <h2>SEE ALSO</h2>
<ul> <li>OpenBQS home page <p>http://www.ebi.ac.uk/~senger/openbqs/</p> </li> <li>Comments to the Perl client <p>http://www.ebi.ac.uk/~senger/openbqs/Client_perl.html</p> </li>
</ul> <h2>FEEDBACK</h2> <h3>Mailing lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to the Bioperl mailing list. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list: <i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track of the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://redmine.open-bio.org/projects/bioperl/
</pre> <h2>LEGAL</h2> <h3>Authors</h3>
<p>Martin Senger &lt;martin.senger@gmail.com&gt;</p> <h3>Copyright and License</h3>
<p>This software is Copyright (c) by 2002 European Bioinformatics Institute and released under the license of the same terms as the perl 5 programming language system itself</p>
