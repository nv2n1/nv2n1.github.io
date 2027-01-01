---
title: "YAML::PP::Schema::Core(3)"
name: "yaml-pp-schema-core"
section: "3"
letter: "y"
url: "/docs/linux/man/3-yaml-pp-schema-core/"
description: "YAML::PP::Schema::Core – YAML 1.2 Core Schema"
---

<p>YAML::PP::Schema::Core – YAML 1.2 Core Schema</p> <h2>SYNOPSIS</h2>
<pre><code>    my $yp = YAML::PP-&gt;new( schema =&gt; ['Core'] );</code></pre><h2>DESCRIPTION</h2>
<p>This schema is the official recommended Core Schema for YAML 1.2. It loads additional values to the JSON schema as special types, for example &quot;TRUE&quot; and &quot;True&quot; additional to &quot;true&quot;.</p>
<p>Official Schema: &lt;https://yaml.org/spec/1.2/spec.html#id2804923&gt;</p>
<p>Here you can see all Schemas and examples implemented by YAML::PP: &lt;https://perlpunk.github.io/YAML-PP-p5/schemas.html&gt;</p> <h2>METHODS</h2>
<dl> 
<dt>register</dt> 
<dd>Called by YAML::PP::Schema</dd>
</dl>
