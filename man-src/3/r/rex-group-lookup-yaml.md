---
title: "Rex::Group::Lookup::YAML(3)"
name: "rex-group-lookup-yaml"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rex-group-lookup-yaml/"
description: "Rex::Group::Lookup::YAML – read hostnames and groups from a YAML file"
---

<p>Rex::Group::Lookup::YAML – read hostnames and groups from a YAML file</p> <h2>DESCRIPTION</h2>
<p>With this module you can define hostgroups out of an yaml file.</p> <h2>SYNOPSIS</h2>
<pre><code> use Rex::Group::Lookup::YAML;
 groups_yaml "file.yml";</code></pre><h2>EXPORTED FUNCTIONS</h2> <h3>groups_yaml($file, create_all_group =&gt; $boolean )</h3>
<p>With this function you can read groups from yaml files. The optional &quot;create_all_group&quot; option can be passed. If it is set to &quot;true&quot;, the group <i>all</i>, including all hosts, will also be created.</p>

<pre>  # in my_groups.yml
  webserver:
   - fe01
   - fe02
   - f03
  backends:
   - be01
   - be02
   - f03
  # in Rexfile
  groups_yaml('my_groups.yml');
  # or
  groups_yaml('my_groups.yml', create_all_group =&gt; TRUE);
</pre>
