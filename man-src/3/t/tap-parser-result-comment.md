---
title: "TAP::Parser::Result::Comment(3)"
name: "tap-parser-result-comment"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tap-parser-result-comment/"
description: "TAP::Parser::Result::Comment – Comment result token."
---

<p>TAP::Parser::Result::Comment – Comment result token.</p> <h2>VERSION</h2>
<p>Version 3.50</p> <h2>DESCRIPTION</h2>
<p>This is a subclass of TAP::Parser::Result. A token of this class will be returned if a comment line is encountered.</p>

<pre> 1..1
 ok 1 - woo hooo!
 # this is a comment
</pre> <h2>OVERRIDDEN METHODS</h2>
<p>Mainly listed here to shut up the pitiful screams of the pod coverage tests. They keep me awake at night.</p>
<dl> 
<dt>•</dt> 
<dd>&quot;as_string&quot; <p>Note that this method merely returns the comment preceded by a '# '.</p> </dd>
</dl> <h3>Instance Methods</h3>
<p><i>&quot;comment&quot;</i><i></i></p>

<pre>  if ( $result-&gt;is_comment ) {
      my $comment = $result-&gt;comment;
      print &quot;I have something to say:  $comment&quot;;
  }
</pre>
