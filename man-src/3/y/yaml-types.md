---
title: "YAML::Types(3)"
name: "yaml-types"
section: "3"
letter: "y"
url: "/docs/linux/man/3-yaml-types/"
description: "YAML::Types – Marshall Perl internal data types to/from YAML"
---

<p>YAML::Types – Marshall Perl internal data types to/from YAML</p> <h2>SYNOPSIS</h2>
<pre><code>    $::foo = 42;
    print YAML::Dump(*::foo);
    print YAML::Dump(qr{match me});</code></pre><h2>DESCRIPTION</h2>
<p>This module has the helper classes for transferring objects, subroutines, references, globs, regexps and file handles to and from YAML.</p> <h2>AUTHOR</h2>
<p>ingy döt Net &lt;ingy@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2001-2014. Ingy döt Net</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See &lt;http://www.perl.com/perl/misc/Artistic.html&gt;</p>
