---
title: "Config::Any::XML(3)"
name: "config-any-xml"
section: "3"
letter: "c"
url: "/docs/linux/man/3-config-any-xml/"
description: "Config::Any::XML – Load XML config files"
---

<p>Config::Any::XML – Load XML config files</p> <h2>DESCRIPTION</h2>
<p>Loads XML files. Example:</p>

<pre>    &lt;config&gt;
        &lt;name&gt;TestApp&lt;/name&gt;
        &lt;component name=&quot;Controller::Foo&quot;&gt;
            &lt;foo&gt;bar&lt;/foo&gt;
        &lt;/component&gt;
        &lt;model name=&quot;Baz&quot;&gt;
            &lt;qux&gt;xyzzy&lt;/qux&gt;
        &lt;/model&gt;
    &lt;/config&gt;
</pre> <h2>METHODS</h2> <h3>extensions( )</h3>
<p>return an array of valid extensions (&quot;xml&quot;).</p> <h3>load( $file )</h3>
<p>Attempts to load $file as an XML file.</p> <h3>requires_all_of( )</h3>
<p>Specifies that this module requires XML::Simple and XML::NamespaceSupport in order to work.</p> <h2>CAVEATS</h2> <h3>Strict Mode</h3>
<p>If, by some chance, XML::Simple has already been loaded with the strict flag turned on, then you will likely get errors as warnings will become fatal exceptions and certain arguments to <b>XMLin()</b> will no longer be optional.</p>
<p>See XML::Simple's strict mode documentation for more information.</p> <h2>AUTHORS</h2>
<p>Brian Cassidy &lt;bricas@cpan.org&gt;</p>
<p>Joel Bernstein &lt;rataxis@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2006-2016 by Brian Cassidy</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<ul> <li>Catalyst</li> <li>Config::Any</li> <li>XML::Simple</li>
</ul>
