---
title: "TAP::Parser::Result::Unknown(3)"
name: "tap-parser-result-unknown"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tap-parser-result-unknown/"
description: "TAP::Parser::Result::Unknown – Unknown result token."
---

<p>TAP::Parser::Result::Unknown – Unknown result token.</p> <h2>VERSION</h2>
<p>Version 3.50</p> <h2>DESCRIPTION</h2>
<p>This is a subclass of TAP::Parser::Result. A token of this class will be returned if the parser does not recognize the token line. For example:</p>

<pre> 1..5
 VERSION 7
 ok 1 - woo hooo!
 ... woo hooo! is cool!
</pre>
<p>In the above &quot;TAP&quot;, the second and fourth lines will generate &quot;Unknown&quot; tokens.</p> <h2>OVERRIDDEN METHODS</h2>
<p>Mainly listed here to shut up the pitiful screams of the pod coverage tests. They keep me awake at night.</p>
<ul> <li>&quot;as_string&quot;</li> <li>&quot;raw&quot;</li>
</ul>
