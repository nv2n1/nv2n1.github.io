---
title: "Catmandu::Env(3)"
name: "catmandu-env"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-env/"
description: "Catmandu::Env – A catmandu configuration file loader"
---

<p>Catmandu::Env – A catmandu configuration file loader</p> <h2>SYNOPSIS</h2>
<pre><code>    use Catmandu::Env;
    my $env = Catmandu::Env-&gt;new(load_paths =&gt; [ '/etc/catmandu '] );
    my $env = Catmandu::Env-&gt;new(load_paths =&gt; [ ':up'] );
    my $store    = $env-&gt;store('mongodb');
    my $importer = $env-&gt;importer('loc');
    my $exporter = $env-&gt;exporter('europeana');
    my $fixer    = $env-&gt;fixer('my_fixes');
    my $conf     = $env-&gt;config;</code></pre><h2>DESCRIPTION</h2>
<p>This class loads the catmandu.*.pl, catmandu.*.json, catmandu.*.yml and catmandu.*.yaml file from all provided load_paths. Programmers are advised <i>not</i> to use this class directly but use the equivalent functionality provided in the Catmandu package:</p>

<pre>     Catmandu-&gt;load('/etc/catmandu');
     Catmandu-&gt;load(':up');
     my $store    = Catmandu-&gt;store('mongodb');
     my $importer = Catmandu-&gt;importer('loc');
     my $exporter = Catmandu-&gt;exporter('europeana');
     my $fixer    = Catmandu-&gt;fixer('my_fixes');
     my $conf     = Catmandu-&gt;config;
</pre> <h2>SEE ALSO</h2>
<p>Catmandu</p>
