---
title: "Config::Merge::Perl(3)"
name: "config-merge-perl"
section: "3"
letter: "c"
url: "/docs/linux/man/3-config-merge-perl/"
description: "Config::Merge::Perl – Load Perl config files"
---

<p>Config::Merge::Perl – Load Perl config files</p> <h2>DESCRIPTION</h2>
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
</pre>
<p>Any error/warning in the file will throw a fatal error.</p> <h2>METHODS</h2> <h3>extensions( )</h3>
<p>return an array of valid extensions (&quot;pl&quot;, &quot;perl&quot;).</p> <h3>load( $file )</h3>
<p>Attempts to load $file as a Perl file.</p> <h2>SEE ALSO</h2>
<p>Config::Merge</p> <h2>THANKS</h2>
<p>Thanks to Joel Bernstein and Brian Cassidy for the original Config::Any::Perl module</p> <h2>BUGS</h2>
<p>None known</p> <h2>AUTHOR</h2>
<p>Clinton Gormley, &lt;clinton@traveljury.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2007 by Clinton Gormley</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.7 or, at your option, any later version of Perl 5 you may have available.</p>
