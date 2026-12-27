---
title: "TAP::Parser::YAMLish::Reader(3)"
name: "tap-parser-yamlish-reader"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tap-parser-yamlish-reader/"
description: "TAP::Parser::YAMLish::Reader – Read YAMLish data from iterator"
---

<p>TAP::Parser::YAMLish::Reader – Read YAMLish data from iterator</p> <h2>VERSION</h2>
<p>Version 3.50</p>  <h2>DESCRIPTION</h2>
<p>Note that parts of this code were derived from YAML::Tiny with the permission of Adam Kennedy.</p> <h2>METHODS</h2> <h3>Class Methods</h3>
<p><i>&quot;new&quot;</i><i></i></p>
<p>The constructor &quot;new&quot; creates and returns an empty &quot;TAP::Parser::YAMLish::Reader&quot; object.</p>

<pre> my $reader = TAP::Parser::YAMLish::Reader-&gt;new;
</pre> <h3>Instance Methods</h3>
<p><i>&quot;read&quot;</i><i></i></p>

<pre> my $got = $reader-&gt;read($iterator);
</pre>
<p>Read YAMLish from a TAP::Parser::Iterator and return the data structure it represents.</p>
<p><i>&quot;get_raw&quot;</i><i></i></p>

<pre> my $source = $reader-&gt;get_source;
</pre>
<p>Return the raw YAMLish source from the most recent &quot;read&quot;.</p> <h2>AUTHOR</h2>
<p>Andy Armstrong, &lt;andy@hexten.net&gt;</p>
<p>Adam Kennedy wrote YAML::Tiny which provided the template and many of the YAML matching regular expressions for this module.</p> <h2>SEE ALSO</h2>
<p>YAML::Tiny, YAML, YAML::Syck, Config::Tiny, CSS::Tiny, &lt;http://use.perl.org/~Alias/journal/29427&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2007-2011 Andy Armstrong.</p>
<p>Portions copyright 2006-2008 Adam Kennedy.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p>
