---
title: "Config::Any::JSON(3)"
name: "config-any-json"
section: "3"
letter: "c"
url: "/docs/linux/man/3-config-any-json/"
description: "Config::Any::JSON – Load JSON config files"
---

<p>Config::Any::JSON – Load JSON config files</p> <h2>DESCRIPTION</h2>
<p>Loads JSON files. Example:</p>

<pre>    {
        &quot;name&quot;: &quot;TestApp&quot;,
        &quot;Controller::Foo&quot;: {
            &quot;foo&quot;: &quot;bar&quot;
        },
        &quot;Model::Baz&quot;: {
            &quot;qux&quot;: &quot;xyzzy&quot;
        }
    }
</pre> <h2>METHODS</h2> <h3>extensions( )</h3>
<p>return an array of valid extensions (&quot;json&quot;, &quot;jsn&quot;).</p> <h3>load( $file )</h3>
<p>Attempts to load $file as a JSON file.</p> <h3>requires_any_of( )</h3>
<p>Specifies that this modules requires one of, Cpanel::JSON::XS, JSON::MaybeXS, JSON::DWIW, JSON::XS, JSON::Syck, JSON::PP or JSON in order to work.</p> <h2>AUTHOR</h2>
<p>Brian Cassidy &lt;bricas@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2006-2016 by Brian Cassidy</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<ul> <li>Catalyst</li> <li>Config::Any</li> <li>Cpanel::JSON::XS</li> <li>JSON::MaybeXS</li> <li>JSON::DWIW</li> <li>JSON::XS</li> <li>JSON::Syck</li> <li>JSON</li>
</ul>
