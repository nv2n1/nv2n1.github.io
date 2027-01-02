---
title: "Data::Phrasebook::Loader(3)"
name: "data-phrasebook-loader"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-phrasebook-loader/"
description: "Data::Phrasebook::Loader – Plugin Loader module"
---

<p>Data::Phrasebook::Loader – Plugin Loader module</p> <h2>SYNOPSIS</h2>
<pre><code>  my $loader = Data::Phrasebook::Loader-&gt;new( class =&gt; 'Text' );</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Data::Phrasebook::Loader&quot; acts as an autoloader for phrasebook plugins.</p> <h2>CONSTRUCTOR</h2> <h3>new</h3>
<p>&quot;new&quot; takes one optional named argument: the class. It returns a new instance to the class. Any further arguments to &quot;new&quot; are given to the &quot;new&quot; method of the appropriate class.</p>
<p>If no class is specified the default class of 'Text' is used.</p>

<pre>  my $loader = Data::Phrasebook::Loader-&gt;new();
  OR
  my $loader = Data::Phrasebook::Loader-&gt;new( class =&gt; 'Text' );
</pre> <h2>SEE ALSO</h2>
<p>Data::Phrasebook.</p> <h3>Known implementations</h3>
<p>Data::Phrasebook::Loader::Text, Data::Phrasebook::Loader::YAML, Data::Phrasebook::Loader::Ini, Data::Phrasebook::Loader::XML, Data::Phrasebook::Loader::DBI.</p> <h2>SUPPORT</h2>
<p>Please see the README file.</p> <h2>AUTHOR</h2>
<pre>  Original author: Iain Campbell Truskett (16.07.1979 - 29.12.2003)
  Maintainer: Barbie &lt;barbie@cpan.org&gt; since January 2004.
  for Miss Barbell Productions &lt;http://www.missbarbell.co.uk&gt;.
</pre> <h2>COPYRIGHT AND LICENSE</h2>
<pre>  Copyright (C) 2003 Iain Truskett.
  Copyright (C) 2004-2013 Barbie for Miss Barbell Productions.
  This distribution is free software; you can redistribute it and/or
  modify it under the Artistic License v2.
</pre>
