---
title: "Config::Any::Perl(3)"
name: "config-any-perl"
section: "3"
letter: "c"
url: "/docs/linux/man/3-config-any-perl/"
description: "Config::Any::Perl – Load Perl config files"
---

<p>Config::Any::Perl – Load Perl config files</p> <h2>DESCRIPTION</h2>
<p>Loads Perl files. Example:</p>

<pre>    {
        name =&gt; 'TestApp',
        'Controller::Foo' =&gt; {
            foo =&gt; 'bar'
        },
        'Model::Baz' =&gt; {
            qux =&gt; 'xyzzy'
        }
    }
</pre> <h2>METHODS</h2> <h3>extensions( )</h3>
<p>return an array of valid extensions (&quot;pl&quot;, &quot;perl&quot;).</p> <h3>load( $file )</h3>
<p>Attempts to load $file as a Perl file.</p> <h2>AUTHOR</h2>
<p>Brian Cassidy &lt;bricas@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2006-2016 by Brian Cassidy</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<ul> <li>Catalyst</li> <li>Config::Any</li>
</ul>
