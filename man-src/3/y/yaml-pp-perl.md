---
title: "YAML::PP::Perl(3)"
name: "yaml-pp-perl"
section: "3"
letter: "y"
url: "/docs/linux/man/3-yaml-pp-perl/"
description: "YAML::PP::Perl – Convenience module for loading and dumping Perl objects"
---

<p>YAML::PP::Perl – Convenience module for loading and dumping Perl objects</p> <h2>SYNOPSIS</h2>
<pre><code>    use YAML::PP::Perl;
    my @docs = YAML::PP::Perl-&gt;new-&gt;load_string($yaml);
    my @docs = YAML::PP::Perl::Load($yaml);
    # same as
    use YAML::PP;
    my $yp = YAML::PP-&gt;new( schema =&gt; [qw/ Core Perl /] );
    my @docs = $yp-&gt;load_string($yaml);</code></pre><h2>DESCRIPTION</h2>
<p>This is just for convenience. It will create a YAML::PP object using the default schema (&quot;Core&quot;) and the YAML::PP::Schema::Perl schema.</p>
<p>See YAML::PP::Schema::Perl for documentation.</p> <h2>METHODS</h2>
<dl> 
<dt>Load, Dump, LoadFile, DumpFile</dt> 
<dd>These work like the functions in YAML::PP, just adding the &quot;Perl&quot; schema.</dd> 
<dt>new</dt> 
<dd>Constructor, works like in YAML::PP, just adds the &quot;Perl&quot; schema to the list of arguments.</dd>
</dl>
