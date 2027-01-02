---
title: "MooX::Options::Manual::NamespaceClean(3)"
name: "moox-options-manual-namespaceclean"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moox-options-manual-namespaceclean/"
description: "MooX::Options::Manual::NamespaceClean – Use namespace::clean with MooX::Options"
---

<p>MooX::Options::Manual::NamespaceClean – Use namespace::clean with MooX::Options</p> <h2>DESCRIPTION</h2>
<p>MooX::Options export private methods to keep track of all your options. You need to keep some of them to make it work. In addition to the advises of Moo, some of the imported methods needs to be visible ...</p> <h2>USAGE</h2>
<pre>  use MooX::Options;
  use namespace::clean -except =&gt; [qw/_options_data _options_config/];
</pre> <h2>SEE ALSO</h2>
<p>&quot;CLEANING UP IMPORTS&quot; in Moo</p>
<p>MooX::Options</p> <h2>AUTHOR</h2>
<p>celogeek &lt;me@celogeek.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2013 by celogeek &lt;me@celogeek.com&gt;.</p>
<p>This software is copyright (c) 2017 by Jens Rehsack.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
