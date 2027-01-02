---
title: "JavaScript::QuickJS::Function(3)"
name: "javascript-quickjs-function"
section: "3"
letter: "j"
url: "/docs/linux/man/3-javascript-quickjs-function/"
description: "JavaScript::QuickJS::Function – JavaScript `Function` in Perl"
---

<p>JavaScript::QuickJS::Function – JavaScript `Function` in Perl</p> <h2>SYNOPSIS</h2>
<pre><code>    my $func = JavaScript::QuickJS-&gt;new()-&gt;eval("() =&gt; 123");
    print $func-&gt;();    # prints “123”; note overloading :)</code></pre><h2>DESCRIPTION</h2>
<p>This class represents a JavaScript Function &lt;https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Function&gt; instance in Perl.</p>
<p>This class is not instantiated directly.</p> <h2>OVERLOADING</h2>
<p>For convenience, instances of this class are callable as Perl code references. This is equivalent to a call() with $this_sv (see below) set to undef.</p>
<p>See the &quot;SYNOPSIS&quot; above for an example.</p> <h2>INVOCATION METHODS</h2> <h3>$ret = <i>OBJ</i>-&gt;call( $this_sv, @arguments )</h3>
<p>Like JavaScript’s method of the same name.</p> <h2>ACCESSOR METHODS</h2>
<p>The following methods return their corresponding JS property:</p>
<ul> <li>length()</li> <li>name()</li>
</ul>
