---
title: "MooseX::AttributeTags(3)"
name: "moosex-attributetags"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-attributetags/"
description: "MooseX::AttributeTags – tag your Moose attributes"
---

<p>MooseX::AttributeTags – tag your Moose attributes</p> <h2>SYNOPSIS</h2>
<pre><code>   package User;
   
   use Moose;
   use MooseX::Types::Moose 'Bool';
   use MooseX::AttributeTags (
      SerializationStyle =&gt; [
         hidden =&gt; Bool,
      ],
   );
   
   has username =&gt; (
      traits =&gt; [ SerializationStyle ],
      is     =&gt; 'ro',
      hidden =&gt; 0,
   );
   
   has password =&gt; (
      traits =&gt; [ SerializationStyle ],
      is     =&gt; 'rw',
      hidden =&gt; 1,
   );</code></pre><h2>DESCRIPTION</h2>
<p>MooseX::AttributeTags is a factory for attribute traits. All the work is done in the import method.</p> <h3>Methods</h3>
<dl> 
<dt>&quot;import(@optlist)&quot;</dt> 
<dd>The option list is a list of trait names to create (which will be exported to the caller package as constants). <p>Each trait name may be optionally followed by an arrayref of attributes to be created within the trait. (In the SYNOPSIS, the &quot;SerializationStyle&quot; trait gets an attribute called &quot;hidden&quot;.)</p> <p>Each attribute may be optionally followed by <i>one</i> of:</p> </dd>
</dl> <ul> <li>A coderef which provides a default value for the attribute.</li> <li>A type constraint object (such as those provided by Types::Standard or MooseX::Types; not a type constraint string) to validate the attribute.</li> <li>An arrayref or hashref providing options similar to those given to Moose's &quot;has&quot; keyword.</li>
</ul> 
<p>Note that in the SYNOPSIS example, a constant &quot;User::SerializationStyle&quot; is defined.</p>

<pre>   my $attr = User-&gt;meta-&gt;get_attribute('username');
   $attr-&gt;does(User::SerializationStyle);    # true
   $attr-&gt;hidden;                            # false
</pre> <h2>BUGS</h2>
<p>Please report any bugs to &lt;http://rt.cpan.org/Dist/Display.html?Queue=MooseX-AttributeTags&gt;.</p> <h2>SEE ALSO</h2>
<p>Moose.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2013, 2017, 2019 by Toby Inkster.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
