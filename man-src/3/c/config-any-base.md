---
title: "Config::Any::Base(3)"
name: "config-any-base"
section: "3"
letter: "c"
url: "/docs/linux/man/3-config-any-base/"
description: "Config::Any::Base – Base class for loaders"
---

<p>Config::Any::Base – Base class for loaders</p> <h2>DESCRIPTION</h2>
<p>This is a base class for all loaders. It currently handles the specification of dependencies in order to ensure the subclass can load the config file format.</p> <h2>METHODS</h2> <h3>is_supported( )</h3>
<p>Allows us to determine if the file format can be loaded. The can be done via one of two subclass methods:</p>
<ul> <li>&quot;requires_all_of()&quot; - returns an array of items that must all be present in order to work</li> <li>&quot;requires_any_of()&quot; - returns an array of items in which at least one must be present</li>
</ul>
<p>You can specify a module version by passing an array reference in the return.</p>

<pre>    sub requires_all_of { [ 'My::Module', '1.1' ], 'My::OtherModule' }
</pre>
<p>Lack of specifying these subs will assume you require no extra modules to function.</p> <h2>AUTHOR</h2>
<p>Brian Cassidy &lt;bricas@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2008-2009 by Brian Cassidy</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd>Config::Any</dd>
</dl>
