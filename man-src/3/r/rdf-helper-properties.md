---
title: "RDF::Helper::Properties(3)"
name: "rdf-helper-properties"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-helper-properties/"
description: "RDF::Helper::Properties – Module that provides shortcuts to retrieve certain information"
---

<p>RDF::Helper::Properties – Module that provides shortcuts to retrieve certain information</p> <h2>VERSION</h2>
<p>Version 0.22</p> <h2>SYNOPSIS</h2>
<pre><code> my $helper = RDF::Helper::Properties-&gt;new($model);
 print $helper-&gt;title($node);</code></pre><h2>DESCRIPTION</h2> <h3>Constructor</h3>
<dl> 
<dt>&quot;new(model =&gt; $model, %attributes)&quot;</dt> 
<dd>Moose-style constructor.</dd>
</dl> <h3>Attributes</h3>
<dl> 
<dt>&quot;model&quot;</dt> 
<dd>The RDF::Trine::Model which data will be extracted from. The only attribute which the constructor requires.</dd> 
<dt>&quot;page_properties&quot;</dt> 
<dd>An arrayref of RDF::Trine::Node::Resource objects, each of which are taken to mean &quot;something a bit like foaf:homepage&quot;. There is a sensible default.</dd> 
<dt>&quot;title_properties&quot;</dt> 
<dd>An arrayref of RDF::Trine::Node::Resource objects, each of which are taken to mean &quot;something a bit like foaf:name&quot;. There is a sensible default.</dd> 
<dt>&quot;cache&quot;</dt> 
<dd>A hashref for caching data into, or a blessed object which supports &quot;get&quot; and &quot;set&quot; methods compatible with CHI and Cache::Cache. If you do not supply a cache, then a hashref will be used by default.</dd>
</dl> <h3>Methods</h3>
<dl> 
<dt>page($node)</dt> 
<dd>A suitable page to redirect to, based on foaf:page or foaf:homepage.</dd> 
<dt>title($node)</dt> 
<dd>A suitable title for the document will be returned, based on document contents. <p>Called in list context, returns a ($value, $lang, $datatype) tuple.</p> </dd> 
<dt>description($node)</dt> 
<dd>A suitable description for the document will be returned, based on document contents</dd> 
<dt>html_node_value($node)</dt> 
<dd>Formats the nodes for HTML output.</dd>
</dl> <h2>AUTHOR</h2>
<p>Most of the code was written by Gregory Todd Williams &quot;&lt;gwilliams@cpan.org&gt;&quot; for RDF::LinkedData::Apache, but refactored into this class for use by other modules by Kjetil Kjernsmo, &quot;&lt;kjetilk at cpan.org&gt;&quot;, then refactored again by Toby Inkster, &quot;&lt;tobyink at cpan.org&gt;&quot;.</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2010 Gregory Todd Williams and ABC Startsiden AS.</p>
<p>Copyright 2012 Toby Inkster.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
