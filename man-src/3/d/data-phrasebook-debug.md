---
title: "Data::Phrasebook::Debug(3)"
name: "data-phrasebook-debug"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-phrasebook-debug/"
description: "Data::Phrasebook::Debug – Phrasebook debugging."
---

<p>Data::Phrasebook::Debug – Phrasebook debugging.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Data::Phrasebook;
    my $q = Data::Phrasebook-&gt;new(
        class  =&gt; 'Plain',
        loader =&gt; 'Text',
        file   =&gt; 'phrases.txt',
        debug  =&gt; 2,
    );
    my $r = Phrasebook-&gt;new( file  =&gt; 'phrases.txt', debug =&gt; 3 );
    $r-&gt;debug(4);
    $r-&gt;store(3,"Start");
    my @log = $r-&gt;retrieve(2);
    $r-&gt;clear();</code></pre><h2>DESCRIPTION</h2>
<p>This module enables debug logging for phrasebook classes. It simply stores all interaction with the phrasebook, which can then be interrogated. Do not call directly, but via the class object.</p>
<p>There is a single storage for all levels of the Data::Phrasebook heirarchy. This then enables storage and retrieval to be performed by the user. There are several different levels of debugging, detailed as follows:</p>

<pre>  1 - Errors
  2 - Warnings
  3 - Information
  4 - Variable Debugging
</pre>
<p>The first three are simple strings that are recorded during the processing. However, the latter is specifically for dumping the contents of significant variables.</p>
<p>Through the use of the <b>debug()</b> method, the debugging can be switched on and off at significant points. The <b>clear()</b> method will clear the current trail of debugging information.</p> <h2>METHODS</h2> <h3>debug</h3>
<p>Accessor to debugging flag.</p> <h3>clear</h3>
<p>Clear the currently stored debugging information.</p> <h3>store</h3>
<p>Store debugging information.</p> <h3>retrieve</h3>
<p>Retrieve debugging information.</p> <h3>dumper</h3>
<p>Uses 'on demand' call to <b>Data::Dumper::Dumper()</b>.</p> <h2>SEE ALSO</h2>
<p>Data::Phrasebook.</p> <h2>SUPPORT</h2>
<p>Please see the README file.</p> <h2>AUTHOR</h2>
<pre>  Barbie, &lt;barbie@cpan.org&gt;
  for Miss Barbell Productions &lt;http://www.missbarbell.co.uk&gt;.
</pre> <h2>COPYRIGHT AND LICENSE</h2>
<pre>  Copyright (C) 2004-2013 Barbie for Miss Barbell Productions.
  This distribution is free software; you can redistribute it and/or
  modify it under the Artistic License v2.
</pre>
