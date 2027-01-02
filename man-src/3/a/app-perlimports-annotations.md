---
title: "App::perlimports::Annotations(3)"
name: "app-perlimports-annotations"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-perlimports-annotations/"
description: "App::perlimports::Annotations – Find line ranges where perlimports has been disabled"
---

<p>App::perlimports::Annotations – Find line ranges where perlimports has been disabled</p> <h2>VERSION</h2>
<p>version 0.000060</p> <h2>SYNOPSIS</h2>
<pre><code>    my $anno = App::perlimports::Annotations-&gt;new(
        ppi_document =&gt; $ppi_doc
    );
    print 'skip include' if $anno-&gt;is_ignored( $ppi_element );</code></pre><h3>is_ignored( $ppi_element )</h3><p>Returns true if the provided PPI::Element is in an ignored line range.</p><h2>AUTHOR</h2>
<p>Olaf Alders &lt;olaf@wundercounter.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2020 by Olaf Alders.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
