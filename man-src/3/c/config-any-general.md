---
title: "Config::Any::General(3)"
name: "config-any-general"
section: "3"
letter: "c"
url: "/docs/linux/man/3-config-any-general/"
description: "Config::Any::General – Load Config::General files"
---

<p>Config::Any::General – Load Config::General files</p> <h2>DESCRIPTION</h2>
<p>Loads Config::General files. Example:</p>

<pre>    name = TestApp
    &lt;Component Controller::Foo&gt;
        foo bar
        bar [ arrayref-value ]
    &lt;/Component&gt;
    &lt;Model Baz&gt;
        qux xyzzy
    &lt;/Model&gt;
</pre> <h2>METHODS</h2> <h3>extensions( )</h3>
<p>return an array of valid extensions (&quot;cnf&quot;, &quot;conf&quot;).</p> <h3>load( $file )</h3>
<p>Attempts to load $file via Config::General.</p> <h3>requires_all_of( )</h3>
<p>Specifies that this module requires Config::General in order to work.</p> <h2>AUTHOR</h2>
<p>Brian Cassidy &lt;bricas@cpan.org&gt;</p> <h2>CONTRIBUTORS</h2>
<p>Joel Bernstein &lt;rataxis@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2006-2016 by Brian Cassidy</p>
<p>Portions Copyright 2006 Portugal Telecom</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<ul> <li>Catalyst</li> <li>Config::Any</li> <li>Config::General</li>
</ul>
