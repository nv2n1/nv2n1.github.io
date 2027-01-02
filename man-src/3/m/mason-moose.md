---
title: "Mason::Moose(3)"
name: "mason-moose"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mason-moose/"
description: "Mason::Moose – Mason Moose policies"
---

<p>Mason::Moose – Mason Moose policies</p> <h2>SYNOPSIS</h2>
<pre><code>    # instead of use Moose;
    use Mason::Moose;</code></pre><h2>DESCRIPTION</h2>
<p>Sets certain Moose behaviors for Mason's internal classes. Using this module is equivalent to</p>

<pre>    use CLASS;
    use Moose;
    use MooseX::HasDefaults::RO;
    use MooseX::StrictConstructor;
    use Method::Signatures::Simple;
</pre> <h2>SEE ALSO</h2>
<p>Mason</p> <h2>AUTHOR</h2>
<p>Jonathan Swartz &lt;swartz@pobox.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2012 by Jonathan Swartz.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
