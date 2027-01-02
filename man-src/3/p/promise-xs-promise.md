---
title: "Promise::XS::Promise(3)"
name: "promise-xs-promise"
section: "3"
letter: "p"
url: "/docs/linux/man/3-promise-xs-promise/"
description: "Promise::XS::Promise – promise object"
---

<p>Promise::XS::Promise – promise object</p> <h2>SYNOPSIS</h2>
<pre><code>See Promise::XS.</code></pre><h2>DESCRIPTION</h2>
<p>This is Promise::XS’s actual promise object class. It implements these methods:</p>
<ul> <li>then()</li> <li>catch()</li> <li>finally()</li>
</ul>
<p>… which behave as they normally do in promise implementations.</p>
<p>Additionally, all() and race() may be used, thus:</p>

<pre>    my $p3 = Promise::XS::Promise-&gt;all( $p1, $p2, .. );
    my $p3 = Promise::XS::Promise-&gt;race( $p1, $p2, .. );
</pre>
<p>… or, just:</p>

<pre>    my $p3 = ref($p1)-&gt;all( $p1, $p2, .. );
    my $p3 = ref($p1)-&gt;race( $p1, $p2, .. );
</pre>
<p>… or even:</p>

<pre>    my $p3 = $p1-&gt;all( $p1, $p2, .. );
    my $p3 = $p1-&gt;race( $p1, $p2, .. );
</pre>
<p>(Note the repetition of $p1 in these last examples!)</p> <h2>NOTES</h2>
<p>Subclassing this class won’t work because the above-named methods always return instances of (exactly) this class. That may change eventually, but for now this is what’s what.</p>
