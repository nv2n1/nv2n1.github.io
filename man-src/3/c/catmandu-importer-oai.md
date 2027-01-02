---
title: "Catmandu::Importer::OAI(3)"
name: "catmandu-importer-oai"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-importer-oai/"
description: "Catmandu::Importer::OAI – Package that imports OAI-PMH feeds"
---

<p>Catmandu::Importer::OAI – Package that imports OAI-PMH feeds</p> <h2>SYNOPSIS</h2>
<pre><code>    # From the command line
    # Harvest records
    $ catmandu convert OAI --url http://myrepo.org/oai
    $ catmandu convert OAI --url http://myrepo.org/oai --metadataPrefix didl --handler raw
    # Harvest repository description
    $ catmandu convert OAI --url http://myrepo.org/oai --identify 1
    # Harvest identifiers
    $ catmandu convert OAI --url http://myrepo.org/oai --listIdentifiers 1
    # Harvest sets
    $ catmandu convert OAI --url http://myrepo.org/oai --listSets 1
    # Harvest metadataFormats
    $ catmandu convert OAI --url http://myrepo.org/oai --listMetadataFormats 1
    # Harvest one record
    $ catmandu convert OAI --url http://myrepo.org/oai --getRecord 1 --identifier oai:myrepo:1234</code></pre><h2>DESCRIPTION</h2>
<p>Catmandu::Importer::OAI is an Catmandu importer to harvest metadata records from an OAI-PMH endpoint.</p> <h2>CONFIGURATION</h2>
<dl> 
<dt>url</dt> 
<dd>OAI-PMH Base URL.</dd> 
<dt>metadataPrefix</dt> 
<dd>Metadata prefix to specify the metadata format. Set to &quot;oai_dc&quot; by default.</dd> 
<dt>handler( sub {} | $object | 'NAME' | '+NAME' )</dt> 
<dd>Handler to transform each record from XML DOM (XML::LibXML::Element) into Perl hash. <p>Handlers can be provided as function reference, an instance of a Perl package that implements 'parse', or by a package NAME. Package names should be prepended by &quot;+&quot; or prefixed with &quot;Catmandu::Importer::OAI::Parser&quot;. E.g &quot;foobar&quot; will create a &quot;Catmandu::Importer::OAI::Parser::foobar&quot; instance.</p> <p>By default the handler Catmandu::Importer::OAI::Parser::oai_dc is used for metadataPrefix &quot;oai_dc&quot;, Catmandu::Importer::OAI::Parser::marcxml for &quot;marcxml&quot;, Catmandu::Importer::OAI::Parser::mods for &quot;mods&quot;, and Catmandu::Importer::OAI::Parser::struct for other formats. In addition there is Catmandu::Importer::OAI::Parser::raw to return the XML as it is.</p> </dd> 
<dt>identifier</dt> 
<dd>Option return only results for this particular identifier</dd> 
<dt>set</dt> 
<dd>An optional set for selective harvesting.</dd> 
<dt>from</dt> 
<dd>An optional datetime value (YYYY-MM-DD or YYYY-MM-DDThh:mm:ssZ) as lower bound for datestamp-based selective harvesting.</dd> 
<dt>until</dt> 
<dd>An optional datetime value (YYYY-MM-DD or YYYY-MM-DDThh:mm:ssZ) as upper bound for datestamp-based selective harvesting.</dd> 
<dt>identify</dt> 
<dd>Harvest the repository description instead of all records.</dd> 
<dt>getRecord</dt> 
<dd>Harvest one record instead of all records.</dd> 
<dt>listIdentifiers</dt> 
<dd>Harvest identifiers instead of full records.</dd> 
<dt>listRecords</dt> 
<dd>Harvest full records. Default operation.</dd> 
<dt>listSets</dt> 
<dd>Harvest sets instead of records.</dd> 
<dt>listMetadataFormats</dt> 
<dd>Harvest metadata formats of records</dd> 
<dt>resumptionToken</dt> 
<dd>An optional resumptionToken to start harvesting from.</dd> 
<dt>dry</dt> 
<dd>Don't do any HTTP requests but return URLs that data would be queried from.</dd> 
<dt>strict</dt> 
<dd>Optional validate all parameters first against the OAI 2 specifications before sending it to an OAI server. Default: undef.</dd> 
<dt>xslt</dt> 
<dd>Preprocess XML records with XSLT script(s) given as comma separated list or array reference. Requires Catmandu::XML.</dd> 
<dt>max_retries</dt> 
<dd>When an oai request fails, the importer will retry this number of times. Set to '0' by default. <p>Internally the exponential backoff algorithm is used for this. This means that after every failed request the importer will choose a random number between 0 and 2^collision (excluded), and wait that number of seconds. So the actual amount of time before the importer stops can differ:</p>  <pre> first retry:
    wait [ 0..2^1 [ seconds
 second retry:
    wait [ 0..2^2 [ seconds
 third retry:
    wait [ 0..2^3 [ seconds
 ..
    </pre> </dd> 
<dt>sleep</dt> 
<dd>Sleep a number of seconds between OAI-PMH calls to the endpoint (default 0).</dd> 
<dt>realm</dt> 
<dd>An optional realm value. This value is used when the importer harvests from a repository which is secured with basic authentication through Integrated Windows Authentication (NTLM or Kerberos).</dd> 
<dt>username</dt> 
<dd>An optional username value. This value is used when the importer harvests from a repository which is secured with basic authentication.</dd> 
<dt>password</dt> 
<dd>An optional password value. This value is used when the importer harvests from a repository which is secured with basic authentication.</dd>
</dl> <h2>METHOD</h2>
<p>Every Catmandu::Importer is a Catmandu::Iterable all its methods are inherited. The Catmandu::Importer::OAI methods are not idempotent: OAI-PMH feeds can only be read once.</p>
<p>In addition to methods inherited from Catmandu::Iterable, this module provides the following public methods:</p> <h3>handle_record( $dom )</h3>
<p>Process an XML DOM as with xslt and handler as configured and return the result.</p> <h2>ENVIRONMENT</h2>
<p>If you are connected to the internet via a proxy server you need to set the coordinates to this proxy in your environment:</p>

<pre>    export http_proxy=&quot;http://localhost:8080&quot;
</pre>
<p>If you are connecting to a HTTPS server and don't want to verify the validity of certificates of the peer you can set the PERL_LWP_SSL_VERIFY_HOSTNAME to false in your environment. This maybe required to connect to broken SSL servers:</p>

<pre>    export PERL_LWP_SSL_VERIFY_HOSTNAME=0
</pre> <h2>SEE ALSO</h2>
<p>Catmandu , Catmandu::Importer</p> <h2>AUTHOR</h2>
<p>Nicolas Steenlant, &quot;&lt;nicolas.steenlant at ugent.be&gt;&quot;</p> <h2>CONTRIBUTOR</h2>
<p>Patrick Hochstenbach, &quot;&lt;patrick.hochstenbach at ugent.be&gt;&quot;</p>
<p>Jakob Voss, &quot;&lt;nichtich at cpan.org&gt;&quot;</p>
<p>Nicolas Franck, &quot;&lt;nicolas.franck at ugent.be&gt;&quot;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2016 Ghent University Library</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either: the GNU General Public License as published by the Free Software Foundation; or the Artistic License.</p>
<p>See http://dev.perl.org/licenses/ for more information.</p>
