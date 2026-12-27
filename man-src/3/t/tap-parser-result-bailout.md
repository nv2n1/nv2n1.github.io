---
title: "TAP::Parser::Result::Bailout(3)"
name: "tap-parser-result-bailout"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tap-parser-result-bailout/"
description: "TAP::Parser::Result::Bailout – Bailout result token."
---

<p>TAP::Parser::Result::Bailout – Bailout result token.</p> <h2>VERSION</h2>
<p>Version 3.50</p> <h2>DESCRIPTION</h2>
<p>This is a subclass of TAP::Parser::Result. A token of this class will be returned if a bail out line is encountered.</p>

<pre> 1..5
 ok 1 - woo hooo!
 Bail out! Well, so much for &quot;woo hooo!&quot;
</pre> <h2>OVERRIDDEN METHODS</h2>
<p>Mainly listed here to shut up the pitiful screams of the pod coverage tests. They keep me awake at night.</p>
<dl> 
<dt>•</dt> 
<dd>&quot;as_string&quot;</dd>
</dl> <h3>Instance Methods</h3>
<p><i>&quot;explanation&quot;</i><i></i></p>

<pre>  if ( $result-&gt;is_bailout ) {
      my $explanation = $result-&gt;explanation;
      print &quot;We bailed out because ($explanation)&quot;;
  }
</pre>
<p>If, and only if, a token is a bailout token, you can get an &quot;explanation&quot; via this method. The explanation is the text after the mystical &quot;Bail out!&quot; words which appear in the tap output.</p>
