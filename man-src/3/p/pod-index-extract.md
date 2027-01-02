---
title: "Pod::Index::Extract(3)"
name: "pod-index-extract"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pod-index-extract/"
description: "Pod::Index::Extract – Extracts a \"pod scope\""
---

<p>Pod::Index::Extract – Extracts a &quot;pod scope&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>    use Pod::Index::Extract;
    my $parser = Pod::Index::Extract-&gt;new;
    # [...] get $fh_in to the desired position
    $parser-&gt;parse_from_filehandle($fh_in, $fh_out);</code></pre><h2>DESCRIPTION</h2>
<p>This module is a subclass of Pod::Parser. It outputs POD without any transformation; however, it only outputs the POD that is &quot;in scope&quot; as defined in Pod::Index.</p>
<p>To use this module, you first need to position a filehandle at the beginning of the desired scope, and then call &quot;parse_from_filehandle&quot; with that filehandle for input. It will just print the POD until it reaches the end of the scope, after which it will jump to the end of the file.</p>
<p>If the scope starts with an &quot;=item&quot;, it will wrap it with an &quot;=over&quot; and a &quot;=back&quot;, so it can be used as valid POD in isolation.</p> <h2>VERSION</h2>
<p>0.14</p> <h2>SEE ALSO</h2>
<p>Pod::Index, Pod::Index::Entry, Pod::Parser</p> <h2>AUTHOR</h2>
<p>Ivan Tubert-Brohman &lt;itub@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2005 Ivan Tubert-Brohman. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
