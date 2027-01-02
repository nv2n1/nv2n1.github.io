---
title: "Catmandu::Importer::Pure(3)"
name: "catmandu-importer-pure"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-importer-pure/"
description: "Catmandu::Importer::Pure is a Catmandu package that seamlessly imports data from Elsevier's Pure system using its REST service."
---

<pre>  Catmandu::Importer::Pure - Package that imports Pure data.
</pre> <h2>SYNOPSIS</h2>
<pre><code>  # From the command line
  $ catmandu convert Pure \
        --base https://host/ws/api/... \
        --endpoint research-outputs \
        --apiKey "..."
  # In Perl
  use Catmandu;
  my %attrs = (
    base     =&gt; 'https://host/path',
    endpoint =&gt; 'research-outputs',
    apiKey   =&gt; '...',
    options  =&gt; { 'fields' =&gt; 'title,type,authors.*' } 
  );
  my $importer = Catmandu-&gt;importer('Pure', %attrs);
  my $n = $importer-&gt;each(sub {
    my $hashref = $_[0];
    # ...
  });
  # get number of validated and approved publications
  my $count = Catmandu-&gt;importer(
    'Pure',
    base         =&gt; 'https://host/path',
    endpoint     =&gt; 'research-outputs',
    apiKey       =&gt; '...',
    fullResponse =&gt; 1,
    post_xml =&gt; '&lt;?xml version="1.0" encoding="utf-8"?&gt;'
      . '&lt;researchOutputsQuery&gt;'
      . '&lt;size&gt;0&lt;/size&gt;'
      . '&lt;workflowSteps&gt;'
      . '  &lt;workflowStep&gt;approved&lt;/workflowStep&gt;'
      . '  &lt;workflowStep&gt;validated&lt;/workflowStep&gt;'
      . '&lt;/workflowSteps&gt;'
      . '&lt;/researchOutputsQuery&gt;'
  )-&gt;first-&gt;{count};</code></pre><h2>DESCRIPTION</h2>
<p>Catmandu::Importer::Pure is a Catmandu package that seamlessly imports data from Elsevier's Pure system using its REST service. In order to use the Pure Web Service you need an API key. List of all available endpoints and further documentation can currently be found under /ws on a webserver that is running Pure. Note that this version of the importer is tested with Pure API version 5.18 and might not work with later versions.</p> <h2>CONFIGURATION</h2>
<dl> 
<dt>base</dt> 
<dd>Base URL for the REST service is required, for example 'http://purehost.com/ws/api/518'</dd> 
<dt>endpoint</dt> 
<dd>Valid endpoint is required, like 'research-outputs'</dd> 
<dt>apiKey</dt> 
<dd>Valid API key is required for access</dd> 
<dt>path</dt> 
<dd>Path after the endpoint</dd> 
<dt>user</dt> 
<dd>User name if basic authentication is used</dd> 
<dt>password</dt> 
<dd>Password if basic authentication is used</dd> 
<dt>options</dt> 
<dd>Options passed as parameters to the REST service, for example: { <br/> 'size' =&gt; 20, <br/> 'fields' =&gt; 'title,type,authors.*' }</dd> 
<dt>post_xml</dt> 
<dd>xml containing a query that will be submitted with a POST request</dd> 
<dt>fullResponse</dt> 
<dd>Optional flag. If true delivers the complete results as a single item (record), corresponding to the XML response received. Only one request to the REST service is made in this case. Default is false. <p>If the flag is false then the items are set to child elements of the element 'result' or in case the 'result' element does not exist they are set to child elements of the root element for each response.</p> </dd> 
<dt>handler( sub {} | $object | 'NAME' | '+NAME' )</dt> 
<dd>Handler to transform each record from XML DOM (XML::LibXML::Element) into Perl hash. <p>Handlers can be provided as function reference, an instance of a Perl package that implements 'parse', or by a package NAME. Package names should be prepended by &quot;+&quot; or prefixed with &quot;Catmandu::Importer::Pure::Parser&quot;. E.g &quot;foobar&quot; will create a &quot;Catmandu::Importer::Pure::Parser::foobar&quot; instance.</p> <p>By default the handler Catmandu::Importer::Pure::Parser::simple is used. It provides a simple XML parsing, using XML::LibXML::Simple,</p> <p>Other possible values are Catmandu::Importer::Pure::Parser::struct for XML::Struct based structure that preserves order and Catmandu::Importer::Pure::Parser::raw that returns the XML as it is.</p> </dd> 
<dt>userAgent</dt> 
<dd>HTTP user agent string, set to &quot;Mozilla/5.0&quot; by default.</dd> 
<dt>furl</dt> 
<dd>Instance of Furl or compatible class to fetch URLs with.</dd> 
<dt>timeout</dt> 
<dd>Timeout for HTTP requests in seonds. Defaults to 50.</dd> 
<dt>trim_text</dt> 
<dd>Optional flag. If true then all text nodes in the REST response are trimmed so that any leading and trailing whitespace is removed before parsing. This is useful if you don't want to risk getting leading and trailing whitespace in your data, since Pure doesn't currently clean leading/trailing white space from user input. Note that there is a small performance penalty when using this option. Default is false.</dd> 
<dt>filter( sub {} )</dt> 
<dd>Optional reference to function that processes the XML response before it is parsed. The argument to the function is a reference to the XML text, which is then used to modify it. This option is normally not needed but can helpful if there is a problem parsing the response due to a bug in the REST service.</dd>
</dl> <h2>METHODS</h2>
<p>In addition to methods inherited from Catmandu::Iterable, this module provides the following public methods:</p>
<dl> 
<dt><b>url </b></dt> 
<dd>Return the current Pure REST request URL (useful for debugging).</dd>
</dl> <h2>SEE ALSO</h2>
<p>Catmandu</p>
<p>Catmandu::Importer</p>
<p>Catmandu::Iterable</p>
<p>Furl</p> <h2>AUTHOR</h2>
<p>Snorri Briem &lt;briem@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2017- Lund University Library</p> <h2>LICENSE</h2>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
