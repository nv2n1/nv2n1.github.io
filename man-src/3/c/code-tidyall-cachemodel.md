---
title: "Code::TidyAll::CacheModel(3)"
name: "code-tidyall-cachemodel"
section: "3"
letter: "c"
url: "/docs/linux/man/3-code-tidyall-cachemodel/"
description: "Code::TidyAll::CacheModel – Caching model for Code::TidyAll"
---

<p>Code::TidyAll::CacheModel – Caching model for Code::TidyAll</p> <h2>VERSION</h2>
<p>version 0.85</p> <h2>SYNOPSIS</h2>
<pre><code>  my $cache_model = Cody::TidyAll::CacheModel-&gt;new(
      cache_engine =&gt; Code::TidyAll::Cache-&gt;new(...),
      path         =&gt; '/path/to/file/to/cache',
  );
  # check cache
  print 'Yes!' if $cache_model-&gt;is_cached;
  # update cache
  $cache_model-&gt;clear_file_contents;
  $cache_model-&gt;update;
  # update the cache when you know the file contents
  $cache_model-&gt;file_contents($new_content);
  $cache_model-&gt;update;
  # force removal from cache
  $cache_model-&gt;remove;</code></pre><h2>DESCRIPTION</h2>
<p>A cache model for Code::TidyAll. Different subclasses can employ different caching techniques.</p>
<p>The basic model implemented here is simple; It stores a hash key of the file contents keyed by a hash key of the file's path.</p> <h2>METHODS</h2>
<p>This class has the following methods:</p> <h3>Code::TidyAll::CacheModel-&gt;new(%params)</h3>
<p>The constructor accepts the following attributes:</p>
<ul> <li>full_path <p>The full path to the cache file on disk. This is required.</p> </li> <li>path <p>The local path to the file (i.e. what the cache system will consider the canonical name of the file).</p> </li> <li>cache_engine <p>A &quot;Code::TidyAll::Cache&quot; compatible instance. This can be omitted if no caching is actually being done.</p> </li> <li>base_sig <p>A base signature. This defaults to an empty string.</p> </li> <li>file_contents <p>The contents of the file being cached. This can be omitted, in which case it will be loaded as needed.</p> </li> <li>is_cached <p>A boolean indicating if this file is cached. By default this is computed by checking that the cache key and cache value match what is in the cache.</p> </li>
</ul> <h3>$model-&gt;full_path</h3>
<p>The value passed to the constructor.</p> <h3>$model-&gt;path</h3>
<p>The value passed to the constructor.</p> <h3>$model-&gt;cache_engine</h3>
<p>The value passed to the constructor.</p> <h3>$model-&gt;base_sig</h3>
<p>The value passed to the constructor or the default value, an empty string.</p> <h3>$model-&gt;file_contents</h3>
<p>The file contents, which will be loaded from the file system if needed.</p> <h3>$model-&gt;is_cached</h3>
<p>A boolean indicating whether the path is currently in the cache.</p> <h3>$model-&gt;cache_key</h3>
<p>The computed cache key for the file.</p> <h3>$model-&gt;cache_value</h3>
<p>The computed cache value for the file.</p> <h3>$model-&gt;update</h3>
<p>Updates the cache.</p> <h3>$model-&gt;remove</h3>
<p>Attempts to remove the value from the cache.</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted at &lt;https://github.com/houseabsolute/perl-code-tidyall/issues&gt;.</p> <h2>SOURCE</h2>
<p>The source code repository for Code-TidyAll can be found at &lt;https://github.com/houseabsolute/perl-code-tidyall&gt;.</p> <h2>AUTHORS</h2>
<ul> <li>Jonathan Swartz &lt;swartz@pobox.com&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2011 - 2025 by Jonathan Swartz.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
<p>The full text of the license can be found in the <i>LICENSE</i> file included with this distribution.</p>
