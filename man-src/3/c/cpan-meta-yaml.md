---
title: "CPAN::Meta::YAML(3)"
name: "cpan-meta-yaml"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cpan-meta-yaml/"
description: "CPAN::Meta::YAML – Read and write a subset of YAML for CPAN Meta files"
---

<p>CPAN::Meta::YAML – Read and write a subset of YAML for CPAN Meta files</p> <h2>VERSION</h2>
<p>version 0.020</p> <h2>SYNOPSIS</h2>
<pre><code>    use CPAN::Meta::YAML;
    # reading a META file
    open $fh, "&lt;:utf8", "META.yml";
    $yaml_text = do { local $/; &lt;$fh&gt; };
    $yaml = CPAN::Meta::YAML-&gt;read_string($yaml_text)
      or die CPAN::Meta::YAML-&gt;errstr;
    # finding the metadata
    $meta = $yaml-&gt;[0];
    # writing a META file
    $yaml_text = $yaml-&gt;write_string
      or die CPAN::Meta::YAML-&gt;errstr;
    open $fh, "&gt;:utf8", "META.yml";
    print $fh $yaml_text;</code></pre><h2>DESCRIPTION</h2>
<p>This module implements a subset of the YAML specification for use in reading and writing CPAN metadata files like <i>META.yml</i> and <i>MYMETA.yml</i>. It should not be used for any other general YAML parsing or generation task.</p>
<p>NOTE: <i>META.yml</i> (and <i>MYMETA.yml</i>) files should be UTF-8 encoded. Users are responsible for proper encoding and decoding. In particular, the &quot;read&quot; and &quot;write&quot; methods do <b>not</b> support UTF-8 and should not be used.</p> <h2>SUPPORT</h2>
<p>This module is currently derived from YAML::Tiny by Adam Kennedy. If there are bugs in how it parses a particular META.yml file, please file a bug report in the YAML::Tiny bugtracker: &lt;https://github.com/Perl-Toolchain-Gang/YAML-Tiny/issues&gt;</p> <h2>SEE ALSO</h2>
<p>YAML::Tiny, YAML, YAML::XS</p> <h2>AUTHORS</h2>
<ul> <li>Adam Kennedy &lt;adamk@cpan.org&gt;</li> <li>David Golden &lt;dagolden@cpan.org&gt;</li>
</ul> <h2>CONTRIBUTOR</h2>
<p>Karen Etheridge &lt;ether@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2010 by Adam Kennedy.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
