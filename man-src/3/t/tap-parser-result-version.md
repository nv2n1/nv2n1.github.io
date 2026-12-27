---
title: "TAP::Parser::Result::Version(3)"
name: "tap-parser-result-version"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tap-parser-result-version/"
description: "TAP::Parser::Result::Version – TAP syntax version token."
---

<p>TAP::Parser::Result::Version – TAP syntax version token.</p> <h2>VERSION</h2>
<p>Version 3.50</p> <h2>DESCRIPTION</h2>
<p>This is a subclass of TAP::Parser::Result. A token of this class will be returned if a version line is encountered.</p>

<pre> TAP version 13
 ok 1
 not ok 2
</pre>
<p>The first version of TAP to include an explicit version number is 13.</p> <h2>OVERRIDDEN METHODS</h2>
<p>Mainly listed here to shut up the pitiful screams of the pod coverage tests. They keep me awake at night.</p>
<ul> <li>&quot;as_string&quot;</li> <li>&quot;raw&quot;</li>
</ul> <h3>Instance Methods</h3>
<p><i>&quot;version&quot;</i><i></i></p>

<pre>  if ( $result-&gt;is_version ) {
     print $result-&gt;version;
  }
</pre>
<p>This is merely a synonym for &quot;as_string&quot;.</p>
