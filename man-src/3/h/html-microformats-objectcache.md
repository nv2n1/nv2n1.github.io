---
title: "HTML::Microformats::ObjectCache(3)"
name: "html-microformats-objectcache"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-microformats-objectcache/"
description: "HTML::Microformats::ObjectCache – cache for microformat objects"
---

<p>HTML::Microformats::ObjectCache – cache for microformat objects</p> <h2>DESCRIPTION</h2>
<p>Prevents microformats from being parsed twice within the same context.</p>
<p>This is not just for saving time. It also prevents the occasional infinite loop, and makes sure identifiers are used consistently.</p> <h3>Constructor</h3>
<dl> 
<dt>&quot;$cache = HTML::Microformats::ObjectCache-&gt;new&quot;</dt> 
<dd>Creates a new, empty cache.</dd>
</dl> <h3>Public Methods</h3>
<dl> 
<dt>&quot;$cache-&gt;set($context, $package, $element, $object);&quot;</dt> 
<dd>For a given context, package (e.g. 'HTML::Microformats::Format::hCard') and DOM element node, stores an object in the cache.</dd> 
<dt>&quot;$object = $cache-&gt;get($context, $package, $element);&quot;</dt> 
<dd>For a given context, package (e.g. 'HTML::Microformats::Format::hCard') and DOM element node, retrieves an object from the cache.</dd> 
<dt>&quot;@objects = $cache-&gt;get_all($context, [$package]);&quot;</dt> 
<dd>For a given context and package (e.g. 'HTML::Microformats::Format::hCard'), retrieves a list of objects from within the cache.</dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs to &lt;http://rt.cpan.org/&gt;.</p> <h2>SEE ALSO</h2>
<p>HTML::Microformats</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>Copyright 2008-2012 Toby Inkster</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
