---
title: "Bio::DB::Biblio::soap(3)"
name: "bio-db-biblio-soap"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-db-biblio-soap/"
description: "Bio::DB::Biblio::soap – a SOAP-based access to a bibliographic query service"
---

<p>Bio::DB::Biblio::soap – a SOAP-based access to a bibliographic query service</p> <h2>VERSION</h2>
<p>version 1.70</p> <h2>SYNOPSIS</h2>
<p>Do not use this object directly, it is recommended to access it and use it through the Bio::Biblio module:</p><pre><code>  use Bio::Biblio;
  my $biblio = Bio::Biblio-&gt;new (-access =&gt; 'soap');</code></pre><h2>DESCRIPTION</h2>
<p>This object contains the real implementation of a Bibliographic Query Service as defined in Bio::DB::BiblioI - using a SOAP protocol to access a WebService (a remote server) that represents a bibliographic repository.</p>
<p>The main documentation details are to be found in Bio::DB::BiblioI.</p> <h2>ATTRIBUTES</h2> <h3>Defaults</h3>
<pre> Usage   : print $Bio::DB::Biblio::soap::DEFAULT_SERVICE;
           print $Bio::DB::Biblio::soap::DEFAULT_NAMESPACE;
</pre> <h2>INTERNAL METHODS</h2> <h3>_initialize</h3>
<pre> Usage   : my $obj = Bio::Biblio-&gt;new(-access =&gt; 'soap' ...);
           (_initialize is internally called from this constructor)
 Returns : nothing interesting
 Args    : This module recognises and uses following arguments:
             -namespace =&gt; 'urn'
               The namespace used by the WebService that is being
               accessed. It is a string which guarantees its world-wide
               uniqueness - therefore it often has a style of a URL -
               but it does not mean that such pseudo-URL really exists.
               ## TODO: This namespace is no longer valid (check for deprecation
               ## or update)
               Default is 'http://industry.ebi.ac.uk/openBQS'.
             -destroy_on_exit =&gt; '0'
                Default value is '1' which means that all Bio::Biblio
                objects - when being finalised - will send a request
                to the remote WebService to forget the query collections
                they represent.
                If you change it to '0' make sure that you know the
                query collection identification - otherwise you will
                not be able to re-established connection with it.
                This can be done by calling method get_collection_id.
              -collection_id =&gt; '...'
                It defines what query collection will this object work
                with. Use this argument when you know a collection ID
                of an existing query collection and when you wish to
                re-established connection with it.
                By default, the collection IDs are set automatically
                by the query methods - they return Bio::Biblio objects
                already having a collection ID.
                A missing or undefined collection ID means that the
                object represents the whole bibliographic repository
                (which again means that some methods, like get_all,
                will be probably refused).
              -soap =&gt; a SOAP::Lite object
                Usually all Bio::Biblio objects share an instance of
                the underlying SOAP::Lite module. But you are free
                to have more - perhaps with different characteristics.
                See the code for attributes of the default SOAP::Lite
                object.
              -httpproxy =&gt; 'http://server:port'
                 In addition to the 'location' parameter, you may need
                 to specify also a location/URL of a HTTP proxy server
                 (if your site requires one).
           Additionally, the main module Bio::Biblio recognises
           also:
              -access =&gt; '...'
              -location =&gt; '...'
</pre>
<p>It populates calling object with the given arguments, and then - for some attributes and only if they are not yet populated - it assigns some default values.</p>
<p>This is an actual <b>new()</b> method (except for the real object creation and its blessing which is done in the parent class Bio::Root::Root in method _create_object).</p>
<p>Note that this method is called always as an <i>object</i> method (never as a <i>class</i> method) - and that the object who calls this method may already be partly initiated (from Bio::Biblio::new method); so if you need to do some tricks with the 'class invocation' you need to change Bio::Biblio::new method, not this one.</p> <h2>BUGS AND LIMITATIONS</h2>
<p>* Methods returning a boolean value (<i>has_next</i>, <i>exists</i> and <i>contains</i>) can be used only with SOAP::Lite version 0.52 and newer (probably due to a bug in the older SOAP::Lite). * It does not use WSDL. * More testing and debugging needed to ensure that returned citations are properly transferred even if they contain foreign characters.</p> <h2>FEEDBACK</h2> <h3>Mailing lists</h3>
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
