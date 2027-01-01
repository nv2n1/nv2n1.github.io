---
title: "PPI::Cache(3)"
name: "ppi-cache"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ppi-cache/"
description: "PPI::Cache – The PPI Document Caching Layer"
---

<p>PPI::Cache – The PPI Document Caching Layer</p> <h2>SYNOPSIS</h2>
<pre><code>  # Set the cache
  use PPI::Cache path =&gt; '/var/cache/ppi-cache';
  
  # Manually create a cache
  my $Cache = PPI::Cache-&gt;new(
      path     =&gt; '/var/cache/perl/class-PPI',
      readonly =&gt; 1,
  );</code></pre><h2>DESCRIPTION</h2>
<p>&quot;PPI::Cache&quot; provides the default caching functionality for PPI.</p>
<p>It integrates automatically with PPI itself. Once enabled, any attempt to load a document from the filesystem will be cached via cache.</p>
<p>Please note that creating a PPI::Document from raw source or something other object will <b>not</b> be cached.</p> <h3>Using PPI::Cache</h3>
<p>The most common way of using &quot;PPI::Cache&quot; is to provide parameters to the &quot;use&quot; statement at the beginning of your program.</p>

<pre>  # Load the class but do not set a cache
  use PPI::Cache;
  
  # Use a fairly normal cache location
  use PPI::Cache path =&gt; '/var/cache/ppi-cache';
</pre>
<p>Any of the arguments that can be provided to the &quot;new&quot; constructor can also be provided to &quot;use&quot;.</p> <h2>METHODS</h2> <h3>new param =&gt; $value, ...</h3>
<p>The &quot;new&quot; constructor creates a new standalone cache object.</p>
<p>It takes a number of parameters to control the cache.</p>
<dl> 
<dt>path</dt> 
<dd>The &quot;path&quot; param sets the base directory for the cache. It must already exist, and must be writable.</dd> 
<dt>readonly</dt> 
<dd>The &quot;readonly&quot; param is a true/false flag that allows the use of an existing cache by a less-privileged user (such as the web user). <p>Existing documents will be retrieved from the cache, but new documents will not be written to it.</p> </dd>
</dl>
<p>Returns a new &quot;PPI::Cache&quot; object, or dies on error.</p> <h3>path</h3>
<p>The &quot;path&quot; accessor returns the path on the local filesystem that is the root of the cache.</p> <h3>readonly</h3>
<p>The &quot;readonly&quot; accessor returns true if documents should not be written to the cache.</p> <h3>get_document $md5sum | \$source</h3>
<p>The &quot;get_document&quot; method checks to see if a Document is stored in the cache and retrieves it if so.</p> <h3>store_document $Document</h3>
<p>The &quot;store_document&quot; method takes a PPI::Document as argument and explicitly adds it to the cache.</p>
<p>Returns true if saved, or &quot;undef&quot; (or dies) on error.</p>
<p>FIXME (make this return either one or the other, not both)</p> <h2>TO DO</h2>
<p>- Finish the basic functionality</p>
<p>- Add support for use PPI::Cache auto-setting $PPI::Document::CACHE</p> <h2>SUPPORT</h2>
<p>See the support section in the main module.</p> <h2>AUTHOR</h2>
<p>Adam Kennedy &lt;adamk@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2005 - 2011 Adam Kennedy.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p>
