---
title: "App::Cme::Command::dump(3)"
name: "app-cme-command-dump"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-cme-command-dump/"
description: "App::Cme::Command::dump – Dump the configuration of an application"
---

<p>App::Cme::Command::dump – Dump the configuration of an application</p> <h2>VERSION</h2>
<p>version 1.049</p> <h2>SYNOPSIS</h2>
<pre><code>  # dump ~/.ssh/config in cme syntax
  # (this example requires Config::Model::OpenSsh)
  $ cme dump -format cml ssh
  Host:"*" -
  Host:"*.debian.org"
    User=dod -</code></pre><h2>DESCRIPTION</h2>
<p>Dump configuration content on STDOUT with YAML format.</p>
<p>By default, dump only custom values, i.e. different from application built-in values or model default values. You can use the &quot;-dumptype&quot; option for other types of dump:</p>

<pre> -dumptype [ full | custom | non_upstream_default ]
</pre>
<p>Choose to dump every values (full), or only customized values (default)</p>
<p>&quot;non_upstream_default&quot; is like &quot;full&quot; mode, but value identical with application default are omitted. But this should seldom happen.</p>
<p>By default, dump in yaml format. This can be changed in &quot;json&quot;, &quot;perl&quot;, &quot;cml&quot; (aka Config::Model::Loader format, &quot;cds&quot; is also accepted) with &quot;-format&quot; option.</p> <h2>Common options</h2>
<p>See &quot;Global Options&quot; in cme.</p> <h2>SEE ALSO</h2>
<p>cme</p> <h2>AUTHOR</h2>
<p>Dominique Dumont</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2014-2022 by Dominique Dumont &lt;ddumont@cpan.org&gt;.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU Lesser General Public License, Version 2.1, February 1999
</pre>
