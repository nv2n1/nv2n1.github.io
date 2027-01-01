---
title: "YAML::Dumper(3)"
name: "yaml-dumper"
section: "3"
letter: "y"
url: "/docs/linux/man/3-yaml-dumper/"
description: "YAML::Dumper – YAML class for dumping Perl objects to YAML"
---

<p>YAML::Dumper – YAML class for dumping Perl objects to YAML</p> <h2>SYNOPSIS</h2>
<pre><code>    use YAML::Dumper;
    my $dumper = YAML::Dumper-&gt;new;
    $dumper-&gt;indent_width(4);
    print $dumper-&gt;dump({foo =&gt; 'bar'});</code></pre><h2>DESCRIPTION</h2>
<p>YAML::Dumper is the module that YAML.pm used to serialize Perl objects to YAML. It is fully object oriented and usable on its own.</p> <h2>AUTHOR</h2>
<p>Ingy döt Net &lt;ingy@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2001-2014. Ingy döt Net</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See &lt;http://www.perl.com/perl/misc/Artistic.html&gt;</p>
