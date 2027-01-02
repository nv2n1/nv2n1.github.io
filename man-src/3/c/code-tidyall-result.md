---
title: "Code::TidyAll::Result(3)"
name: "code-tidyall-result"
section: "3"
letter: "c"
url: "/docs/linux/man/3-code-tidyall-result/"
description: "Code::TidyAll::Result – Result returned from processing a file/source"
---

<p>Code::TidyAll::Result – Result returned from processing a file/source</p> <h2>VERSION</h2>
<p>version 0.85</p> <h2>SYNOPSIS</h2>
<pre><code>    my $ct = Code::TidyAll-&gt;new(...);
    my $result = $ct-&gt;process_file($file);
    if ($result-&gt;error) {
       ...
    }</code></pre><h2>DESCRIPTION</h2>
<p>Represents the result of &quot;Code::TidyAll-&gt;process_file&quot; and &quot;Code::TidyAll-&gt;process_file&quot;. A list of these is returned from &quot; Code::TidyAll-&quot;process_paths &gt;&gt;.</p> <h2>METHODS</h2>
<p>This class provides the following methods:</p> <h3>$result-&gt;path</h3>
<p>The path that was processed, relative to the root (e.g. &quot;lib/Foo.pm&quot;)</p> <h3>$result-&gt;state</h3>
<p>A string, one of</p>
<ul> <li>&quot;no_match&quot; - No plugins matched this file</li> <li>&quot;cached&quot; - Cache hit (file had not changed since last processed)</li> <li>&quot;error&quot; - An error occurred while applying one of the plugins</li> <li>&quot;checked&quot; - File was successfully checked and did not change</li> <li>&quot;tidied&quot; - File was successfully checked and changed</li>
</ul> <h3>$result-&gt;orig_contents</h3>
<p>Contains the original contents if state is 'tidied' and with some errors (like when a file needs tidying in check-only mode)</p> <h3>$result-&gt;new_contents</h3>
<p>Contains the new contents if state is 'tidied'</p> <h3>$result-&gt;error</h3>
<p>Contains the error message if state is 'error'</p> <h3>$result-&gt;ok</h3>
<p>Returns true iff state is not 'error'</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted at &lt;https://github.com/houseabsolute/perl-code-tidyall/issues&gt;.</p> <h2>SOURCE</h2>
<p>The source code repository for Code-TidyAll can be found at &lt;https://github.com/houseabsolute/perl-code-tidyall&gt;.</p> <h2>AUTHORS</h2>
<ul> <li>Jonathan Swartz &lt;swartz@pobox.com&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2011 - 2025 by Jonathan Swartz.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
<p>The full text of the license can be found in the <i>LICENSE</i> file included with this distribution.</p>
