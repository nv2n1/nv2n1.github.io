---
title: "Config::Any::YAML(3)"
name: "config-any-yaml"
section: "3"
letter: "c"
url: "/docs/linux/man/3-config-any-yaml/"
description: "Config::Any::YAML – Load YAML config files"
---

<p>Config::Any::YAML – Load YAML config files</p> <h2>DESCRIPTION</h2>
<p>Loads YAML files. Example:</p>

<pre>    ---
    name: TestApp
    Controller::Foo:
        foo: bar
    Model::Baz:
        qux: xyzzy
</pre> <h2>METHODS</h2> <h3>extensions( )</h3>
<p>return an array of valid extensions (&quot;yml&quot;, &quot;yaml&quot;).</p> <h3>load( $file )</h3>
<p>Attempts to load $file as a YAML file.</p> <h3>requires_any_of( )</h3>
<p>Specifies that this modules requires one of YAML::XS, YAML::Syck (0.70) or YAML in order to work.</p> <h2>AUTHOR</h2>
<p>Brian Cassidy &lt;bricas@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2006-2016 by Brian Cassidy</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<ul> <li>Catalyst</li> <li>Config::Any</li> <li>YAML::XS</li> <li>YAML</li> <li>YAML::Syck</li>
</ul>
