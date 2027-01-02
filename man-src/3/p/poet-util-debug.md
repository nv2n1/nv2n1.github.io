---
title: "Poet::Util::Debug(3)"
name: "poet-util-debug"
section: "3"
letter: "p"
url: "/docs/linux/man/3-poet-util-debug/"
description: "Poet::Util::Debug – Debug utilities"
---

<p>Poet::Util::Debug – Debug utilities</p> <h2>SYNOPSIS</h2>
<pre><code>    # In a script...
    use Poet::Script;
    # In a module...
    use Poet;
    # Automatically available in Mason components
    # then...
    # die with value
    dd $data;
    # print value to STDERR
    dp $data;
    # print value to logs/console.log
    dc $data;
    # return value prepped for HTML
    dh $data;
    # same as above with full stacktraces
    dds $data;
    dps $data;
    dcs $data;
    dhs $data;</code></pre><h2>DESCRIPTION</h2>
<p>These debug utilities are automatically imported wherever &quot;use Poet&quot; or &quot;use Poet::Script&quot; appear, and in all components. Because let's face it, debugging is something you always want at your fingertips.</p>
<p>However, for safety, the short named versions of these utilities are no-ops outside of development mode, in case debug statements accidentally leak into production (we've all done it). You have to use longer, less convenient names outside of development for them to work.</p> <h2>UTILITIES</h2>
<p>Each of these utilities takes a single scalar value. The value is serialized with Data::Dumper and prefixed with a file name, line number, and pid. e.g.</p>

<pre>    dp { a =&gt; 5, b =&gt; 6 };
</pre>
<p>prints to STDERR</p>

<pre>    [dp at ./d.pl line 6.] [1436] {
      a =&gt; 5,
      b =&gt; 6
    }
</pre>
<p>The variants suffixed with 's' additionally output a full stack trace.</p>
<dl> 
<dt>dd ($val), dds ($val)</dt> 
<dd>Die with the serialized <i></i><i>$val</i><i></i>.</dd> 
<dt>dp ($val), dps ($val)</dt> 
<dd>Print the serialized <i></i><i>$val</i><i></i> to STDERR. Useful in scripts.</dd> 
<dt>dc ($val), dcs ($val)</dt> 
<dd>Append the serialized <i></i><i>$val</i><i></i> to &quot;console.log&quot; in the &quot;logs&quot; subdirectory of the environment. Useful as a quick alternative to full-bore logging.</dd> 
<dt>dh ($val), dhs ($val)</dt> 
<dd>Returns the serialized <i></i><i>$val</i><i></i>, surrounded by &quot;&lt;pre&gt; &lt;/pre&gt;&quot; tags. Useful for embedding in Mason components, e.g.  <pre>    &lt;% dh($data) %&gt;
    </pre> </dd>
</dl> <h3>Live variants</h3>
<p>Each of the functions above must be appended with &quot;_live&quot; in order to work in live mode. e.g.</p>

<pre>    # This is a no-op in live mode
    dp [$foo];
    # but this will work
    dp_live [$foo];
</pre> <h2>SEE ALSO</h2>
<p>Poet</p> <h2>AUTHOR</h2>
<p>Jonathan Swartz &lt;swartz@pobox.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2012 by Jonathan Swartz.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
