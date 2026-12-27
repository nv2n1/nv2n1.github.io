---
title: "TAP::Parser::Result::Pragma(3)"
name: "tap-parser-result-pragma"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tap-parser-result-pragma/"
description: "TAP::Parser::Result::Pragma – TAP pragma token."
---

<p>TAP::Parser::Result::Pragma – TAP pragma token.</p> <h2>VERSION</h2>
<p>Version 3.50</p> <h2>DESCRIPTION</h2>
<p>This is a subclass of TAP::Parser::Result. A token of this class will be returned if a pragma is encountered.</p>

<pre> TAP version 13
 pragma +strict, -foo
</pre>
<p>Pragmas are only supported from TAP version 13 onwards.</p> <h2>OVERRIDDEN METHODS</h2>
<p>Mainly listed here to shut up the pitiful screams of the pod coverage tests. They keep me awake at night.</p>
<ul> <li>&quot;as_string&quot;</li> <li>&quot;raw&quot;</li>
</ul> <h3>Instance Methods</h3>
<p><i>&quot;pragmas&quot;</i><i></i></p>
<p>if ( $result-&gt;is_pragma ) { <br/> @pragmas = $result-&gt;pragmas; }</p>
