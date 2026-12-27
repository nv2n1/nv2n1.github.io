---
title: "TAP::Parser::Result::YAML(3)"
name: "tap-parser-result-yaml"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tap-parser-result-yaml/"
description: "TAP::Parser::Result::YAML – YAML result token."
---

<p>TAP::Parser::Result::YAML – YAML result token.</p> <h2>VERSION</h2>
<p>Version 3.50</p> <h2>DESCRIPTION</h2>
<p>This is a subclass of TAP::Parser::Result. A token of this class will be returned if a YAML block is encountered.</p>

<pre> 1..1
 ok 1 - woo hooo!
</pre>
<p>1..1 is the plan. Gotta have a plan.</p> <h2>OVERRIDDEN METHODS</h2>
<p>Mainly listed here to shut up the pitiful screams of the pod coverage tests. They keep me awake at night.</p>
<ul> <li>&quot;as_string&quot;</li> <li>&quot;raw&quot;</li>
</ul> <h3>Instance Methods</h3>
<p><i>&quot;data&quot;</i><i></i></p>

<pre>  if ( $result-&gt;is_yaml ) {
     print $result-&gt;data;
  }
</pre>
<p>Return the parsed YAML data for this result</p>
