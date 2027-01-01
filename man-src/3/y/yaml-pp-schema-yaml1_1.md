---
title: "YAML::PP::Schema::YAML1_1(3)"
name: "yaml-pp-schema-yaml1_1"
section: "3"
letter: "y"
url: "/docs/linux/man/3-yaml-pp-schema-yaml1_1/"
description: "YAML::PP::Schema::YAML1_1 – YAML 1.1 Schema for YAML::PP"
---

<p>YAML::PP::Schema::YAML1_1 – YAML 1.1 Schema for YAML::PP</p> <h2>SYNOPSIS</h2>
<pre><code>    use YAML::PP;
    my $yp = YAML::PP-&gt;new( schema =&gt; ['YAML1_1'] );
    my $yaml = &lt;&lt;'EOM';
    ---
    booltrue: [ true, True, TRUE, y, Y, yes, Yes, YES, on, On, ON ]
    EOM
    my $data = $yp-&gt;load_string($yaml);</code></pre><h2>DESCRIPTION</h2>
<p>This schema allows you to load the common YAML Types from YAML 1.1.</p> <h2>METHODS</h2>
<dl> 
<dt>register</dt> 
<dd>Called by YAML::PP::Schema</dd>
</dl> <h2>SEE ALSO</h2>
<dl> 
<dt>&lt;https://yaml.org/type/null.html&gt;</dt> 
 
<dt>&lt;https://yaml.org/type/float.html&gt;</dt> 
 
<dt>&lt;https://yaml.org/type/int.html&gt;</dt> 
 
<dt>&lt;https://yaml.org/type/bool.html&gt;</dt> 

</dl>
