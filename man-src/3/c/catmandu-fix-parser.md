---
title: "Catmandu::Fix::Parser(3)"
name: "catmandu-fix-parser"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-fix-parser/"
description: "Catmandu::Fix::Parser – the parser of the Catmandu::Fix language"
---

<p>Catmandu::Fix::Parser – the parser of the Catmandu::Fix language</p> <h2>SYNOPSIS</h2>
<pre><code>    use Catmandu::Sane;
    use Catmandu::Fix::Parser;
    use Catmandu::Fix;
    use Data::Dumper;
    my $parser = Catmandu::Fix::Parser-&gt;new;
    my $fixes;
    try {
        $fixes = $parser-&gt;parse(&lt;&lt;EOF);
    add_field(test,123)
    EOF
    }
    catch {
        printf "[%s]\nscript:\n%s\nerror: %s\n"
                , ref($_)
                , $_-&gt;source
                , $_-&gt;message;
    };
    my $fixer = Catmandu::Fix-&gt;new(fixes =&gt; $fixes);
    print Dumper($fixer-&gt;fix({}));</code></pre><h2>DESCRIPTION</h2>
<p>Programmers are discouraged to use the Catmandu::Parser directly in code but use the Catmandu package that provides the same functionality:</p>

<pre>    use Catmandu;
    my $fixer = Catmandu-&gt;fixer(&lt;&lt;EOF);
    add_field(test,123)
    EOF
    print Dumper($fixer-&gt;fix({}));
</pre> <h2>METHODS</h2> <h3><b>new()</b></h3>
<p>Create a new Catmandu::Fix parser</p> <h3>parse($string)</h3>
<p>Reads a string and returns a blessed object with parsed Catmandu::Fixes. Throws an Catmandu::ParseError on failure.</p> <h2>SEE ALSO</h2>
<p>Catmandu::Fix</p>
<p>Or consult the webpages below for more information on the Catmandu::Fix language</p>
<p>http://librecat.org/Catmandu/#fixes http://librecat.org/Catmandu/#fix-language</p>
