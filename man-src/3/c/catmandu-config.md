---
title: "Catmandu::Config(3)"
name: "catmandu-config"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-config/"
description: "Catmandu::Config – Configuration settings of Catmandu"
---

<p>Catmandu::Config – Configuration settings of Catmandu</p> <h2>CONFIG</h2>
<p>Catmandu configuration options can be stored in files in the root directory of your programming project. The file can be YAML, JSON or Perl and is called &quot;catmandu.yml&quot;, &quot;catmandu.json&quot; or &quot;catmandu.pl&quot;. In this file you can set the default Catmandu stores and exporters to be used. Here is an example of a &quot;catmandu.yml&quot; file:</p>

<pre>    store:
      default:
        package: ElasticSearch
        options:
          index_name: myrepository
    exporter:
      default:
        package: YAML
</pre> <h3>Split config</h3>
<p>For large configs it's more convenient to split the config into several files. You can do so by having multiple config files starting with catmandu*.</p>

<pre>    catmandu.general.yml
    catmandu.db.yml
    ...
</pre>
<p>Split config files are processed and merged by Config::Onion.</p> <h3>Deeply nested config structures</h3>
<p>Config files can indicate a path under which their keys will be nested. This makes your configuration more readable by keeping indentation to a minimum.</p>
<p>A config file containing</p>

<pre>    _prefix:
        foo:
            bar:
    baz: 1
</pre>
<p>will be loaded as</p>

<pre>    foo:
      bar:
        baz: 1
</pre>
<p>See Config::Onion for more information on how this works.</p>
