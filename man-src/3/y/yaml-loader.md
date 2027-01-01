---
title: "YAML::Loader(3)"
name: "yaml-loader"
section: "3"
letter: "y"
url: "/docs/linux/man/3-yaml-loader/"
description: "YAML::Loader – YAML class for loading Perl objects to YAML"
---

<p>YAML::Loader – YAML class for loading Perl objects to YAML</p> <h2>SYNOPSIS</h2>
<pre><code>    use YAML::Loader;
    my $loader = YAML::Loader-&gt;new;
    my $hash = $loader-&gt;load(&lt;&lt;'...');
    foo: bar
    ...</code></pre><h2>DESCRIPTION</h2>
<p>YAML::Loader is the module that YAML.pm used to deserialize YAML to Perl objects. It is fully object oriented and usable on its own.</p> <h2>AUTHOR</h2>
<p>Ingy döt Net &lt;ingy@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2001-2014. Ingy döt Net</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See &lt;http://www.perl.com/perl/misc/Artistic.html&gt;</p>
