---
title: "XML::Parser::Style::Subs(3)"
name: "xml-parser-style-subs"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-parser-style-subs/"
description: "XML::Parser::Style::Subs – glue for handling element callbacks"
---

<p>XML::Parser::Style::Subs – glue for handling element callbacks</p> <h2>SYNOPSIS</h2>
<pre><code>  use XML::Parser;
  my $p = XML::Parser-&gt;new(Style =&gt; 'Subs', Pkg =&gt; 'MySubs');
  $p-&gt;parsefile('foo.xml');
  
  {
    package MySubs;
    
    sub foo {
      # start of foo tag
    }
    
    sub foo_ {
      # end of foo tag
    }
  }</code></pre><h2>DESCRIPTION</h2>
<p>Each time an element starts, a sub by that name in the package specified by the Pkg option is called with the same parameters that the Start handler gets called with.</p>
<p>Each time an element ends, a sub with that name appended with an underscore (&quot;_&quot;), is called with the same parameters that the End handler gets called with.</p>
<p>Nothing special is returned by parse.</p>
