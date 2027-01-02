---
title: "Code::TidyAll::Plugin::JSON(3)"
name: "code-tidyall-plugin-json"
section: "3"
letter: "c"
url: "/docs/linux/man/3-code-tidyall-plugin-json/"
description: "Code::TidyAll::Plugin::JSON – Use the JSON::MaybeXS module to tidy JSON documents with tidyall"
---

<p>Code::TidyAll::Plugin::JSON – Use the JSON::MaybeXS module to tidy JSON documents with tidyall</p> <h2>VERSION</h2>
<p>version 0.85</p> <h2>SYNOPSIS</h2>
<pre><code>   In configuration:
   [JSON]
   select = **/*.json
   ascii = 1</code></pre><h2>DESCRIPTION</h2>
<p>Uses JSON::MaybeXS to format JSON files. Files are put into a canonical format with the keys of objects sorted.</p> <h2>CONFIGURATION</h2>
<p>This plugin accepts the following configuration options:</p> <h3>ascii</h3>
<p>Escape non-ASCII characters. The output file will be valid ASCII.</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted at &lt;https://github.com/houseabsolute/perl-code-tidyall/issues&gt;.</p> <h2>SOURCE</h2>
<p>The source code repository for Code-TidyAll can be found at &lt;https://github.com/houseabsolute/perl-code-tidyall&gt;.</p> <h2>AUTHORS</h2>
<ul> <li>Jonathan Swartz &lt;swartz@pobox.com&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2011 - 2025 by Jonathan Swartz.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
<p>The full text of the license can be found in the <i>LICENSE</i> file included with this distribution.</p>
