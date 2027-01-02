---
title: "JavaScript::QuickJS::Promise(3)"
name: "javascript-quickjs-promise"
section: "3"
letter: "j"
url: "/docs/linux/man/3-javascript-quickjs-promise/"
description: "JavaScript::QuickJS::Promise – JavaScript `Promise` in Perl"
---

<p>JavaScript::QuickJS::Promise – JavaScript `Promise` in Perl</p> <h2>SYNOPSIS</h2>
<pre><code>    my $js = JavaScript::QuickJS-&gt;new();
    $js-&gt;eval("Promise.resolve(123)")-&gt;then( sub { CORE::say "resolved: @_" } );
    CORE::say "before await";
    $js-&gt;await();
    CORE::say "after await";</code></pre><h2>DESCRIPTION</h2>
<p>This class represents a JavaScript Promise &lt;https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Promise&gt; instance in Perl.</p>
<p>This class is not instantiated directly.</p> <h2>METHODS</h2>
<p>This exposes then(), catch(), and finally() methods that wrap the JavaScript methods of the same names.</p>
