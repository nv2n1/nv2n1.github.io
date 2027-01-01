---
title: "Config::Any::INI(3)"
name: "config-any-ini"
section: "3"
letter: "c"
url: "/docs/linux/man/3-config-any-ini/"
description: "Config::Any::INI – Load INI config files"
---

<p>Config::Any::INI – Load INI config files</p> <h2>DESCRIPTION</h2>
<p>Loads INI files. Example:</p>

<pre>    name=TestApp
    [Controller::Foo]
    foo=bar
    [Model::Baz]
    qux=xyzzy
</pre> <h2>METHODS</h2> <h3>extensions( )</h3>
<p>return an array of valid extensions (&quot;ini&quot;).</p> <h3>load( $file )</h3>
<p>Attempts to load $file as an INI file.</p> <h3>requires_all_of( )</h3>
<p>Specifies that this module requires Config::Tiny in order to work.</p> <h2>PACKAGE VARIABLES</h2>
<dl> 
<dt>$MAP_SECTION_SPACE_TO_NESTED_KEY (boolean)</dt> 
<dd>This variable controls whether spaces in INI section headings will be expanded into nested hash keys. e.g. it controls whether [Full Power] maps to $config-&gt;{'Full Power'} or $config-&gt;{'Full'}-&gt;{'Power'} <p>By default it is set to 1 (i.e. true).</p> <p>Set it to 0 to preserve literal spaces in section headings:</p>  <pre>    use Config::Any;
    use Config::Any::INI;
    $Config::Any::INI::MAP_SECTION_SPACE_TO_NESTED_KEY = 0;
    </pre> </dd>
</dl> <h2>AUTHORS</h2>
<p>Brian Cassidy &lt;bricas@cpan.org&gt;</p>
<p>Joel Bernstein &lt;rataxis@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2006-2016 by Brian Cassidy, portions copyright 2006, 2007 by Joel Bernstein</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<ul> <li>Catalyst</li> <li>Config::Any</li> <li>Config::Tiny</li>
</ul>
