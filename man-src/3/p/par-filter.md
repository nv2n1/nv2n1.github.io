---
title: "PAR::Filter(3)"
name: "par-filter"
section: "3"
letter: "p"
url: "/docs/linux/man/3-par-filter/"
description: "PAR::Filter – Input filter for PAR"
---

<p>PAR::Filter – Input filter for PAR</p> <h2>SYNOPSIS</h2>
<pre><code>    $code = 'use strict; print "Hello, World!\n";';
    $ref = PAR::Filter-&gt;new('PodStrip', 'Bleach')-&gt;apply(\$code);
    print $code;    # pod-stripped and obfuscated code
    print $$ref;    # same thing
    $ref = PAR::Filter-&gt;new('PodStrip', 'Bleach')-&gt;apply('file.pl');
    print $$ref;    # same thing, applied to file.pl</code></pre><h2>DESCRIPTION</h2>
<p>Starting with PAR 0.76, &quot;pp -f&quot; takes a filter name, like &quot;Bleach&quot;, and invokes this module to transform the programs with PAR::Filter::Bleach. Similarly, &quot;pp -F Bleach&quot; applies the <b>Bleach</b> filter to all included modules.</p>
<p>It is possible to pass in multiple such filters, which are applied in turn.</p>
<p>The output of each such filter is expected be semantically equivalent to the input, although possibly obfuscated.</p>
<p>The default list of filters include:</p>
<ul> <li>PAR::Filter::Bleach <p>The archetypical obfuscating filter.</p> </li> <li>PAR::Filter::Obfuscate <p>Use B::Deobfuscate to strip away indents and comments, as well as mangling variable names.</p> </li> <li>PAR::Filter::PatchContent <p>Fix PAR-incompatible modules, applied to modules by default.</p> </li> <li>PAR::Filter::PodStrip <p>Strip away POD sections, applied to modules by default.</p> </li> <li>PAR::Filter::Bytecode <p>Use B::Bytecode to strip away indents and comments. <b>This filter is deprecated!</b> For source hiding, have a look at PAR::Filter::Crypto instead and make sure to read about its caveats.</p> </li>
</ul> <h2>AUTHORS</h2>
<p>Audrey Tang &lt;cpan@audreyt.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2003-2009 by Audrey Tang &lt;cpan@audreyt.org&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See <i>LICENSE</i>.</p>
