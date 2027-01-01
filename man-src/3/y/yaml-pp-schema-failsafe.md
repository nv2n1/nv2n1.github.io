---
title: "YAML::PP::Schema::Failsafe(3)"
name: "yaml-pp-schema-failsafe"
section: "3"
letter: "y"
url: "/docs/linux/man/3-yaml-pp-schema-failsafe/"
description: "YAML::PP::Schema::Failsafe – YAML 1.2 Failsafe Schema"
---

<p>YAML::PP::Schema::Failsafe – YAML 1.2 Failsafe Schema</p> <h2>SYNOPSIS</h2>
<pre><code>    my $yp = YAML::PP-&gt;new( schema =&gt; ['Failsafe'] );</code></pre><h2>DESCRIPTION</h2>
<p>With this schema, everything will be treated as a string. There are no booleans, integers, floats or undefined values.</p>
<p>Here you can see all Schemas and examples implemented by YAML::PP: &lt;https://perlpunk.github.io/YAML-PP-p5/schemas.html&gt;</p>
<p>Official Schema: &lt;https://yaml.org/spec/1.2/spec.html#id2802346&gt;</p> <h2>METHODS</h2>
<dl> 
<dt>register</dt> 
<dd>Called by YAML::PP::Schema</dd>
</dl>
