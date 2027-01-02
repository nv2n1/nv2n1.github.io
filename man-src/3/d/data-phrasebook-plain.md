---
title: "Data::Phrasebook::Plain(3)"
name: "data-phrasebook-plain"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-phrasebook-plain/"
description: "Data::Phrasebook::Plain – The Simple Phrasebook Model."
---

<p>Data::Phrasebook::Plain – The Simple Phrasebook Model.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Data::Phrasebook;
    my $q = Data::Phrasebook-&gt;new(
        class  =&gt; 'Plain',
        loader =&gt; 'Text',
        file   =&gt; 'phrases.txt',
    );
    my $r = Data::Phrasebook-&gt;new( file =&gt; 'phrases.txt' );
    # simple keyword to phrase mapping
    my $phrase = $q-&gt;fetch($keyword);
    # keyword to phrase mapping with parameters
    $q-&gt;delimiters( qr{ \[% \s* (\w+) \s* %\] }x );
    my $phrase = $q-&gt;fetch($keyword,{this =&gt; 'that'});</code></pre><h2>DESCRIPTION</h2>
<p>This module is the fallback or default phrasebook class. It doesn't do much except act as a very simple templating facility.</p> <h2>METHODS</h2> <h3>fetch</h3>
<p>Retrieves the specified &quot;template&quot; and substitutes any &quot;keywords&quot; for &quot;values&quot;.</p>
<p>Thus, given:</p>

<pre>    hello=Hello [% where %]!
</pre>
<p>And code:</p>

<pre>    my $text = $q-&gt;fetch( 'hello', {
        where =&gt; 'world'
    } );
</pre>
<p>Return value is:</p>

<pre>    Hello world!
</pre>
<p>The delimiters are deliberately taken from Template Toolkit.</p> <h2>SEE ALSO</h2>
<p>Data::Phrasebook, Data::Phrasebook::Generic.</p> <h2>SUPPORT</h2>
<p>Please see the README file.</p> <h2>AUTHOR</h2>
<pre>  Original author: Iain Campbell Truskett (16.07.1979 - 29.12.2003)
  Maintainer: Barbie &lt;barbie@cpan.org&gt; since January 2004.
  for Miss Barbell Productions &lt;http://www.missbarbell.co.uk&gt;.
</pre> <h2>COPYRIGHT AND LICENSE</h2>
<pre>  Copyright (C) 2003 Iain Truskett.
  Copyright (C) 2004-2013 Barbie for Miss Barbell Productions.
  This distribution is free software; you can redistribute it and/or
  modify it under the Artistic License v2.
</pre>
