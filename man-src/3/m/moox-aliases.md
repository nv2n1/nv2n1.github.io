---
title: "MooX::Aliases(3)"
name: "moox-aliases"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moox-aliases/"
description: "MooX::Aliases – easy aliasing of methods and attributes in Moo"
---

<p>MooX::Aliases – easy aliasing of methods and attributes in Moo</p> <h2>SYNOPSIS</h2>
<pre><code>  package MyClass;
  use Moo;
  use MooX::Aliases;
  has this =&gt; (
      is    =&gt; 'rw',
      alias =&gt; 'that',
  );
  sub foo { my $self = shift; print $self-&gt;that }
  alias bar =&gt; 'foo';
  my $o = MyApp-&gt;new();
  $o-&gt;this('Hello World');
  $o-&gt;bar; # prints 'Hello World'</code></pre><p>or</p><pre><code>  package MyRole;
  use Moo::Role;
  use MooX::Aliases;
  has this =&gt; (
      is    =&gt; 'rw',
      alias =&gt; 'that',
  );
  sub foo { my $self = shift; print $self-&gt;that }
  alias bar =&gt; 'foo';</code></pre><h2>DESCRIPTION</h2>
<p>The MooX::Aliases module will allow you to quickly alias methods in Moo. It provides an alias parameter for <b>has()</b> to generate aliased accessors as well as the standard ones. Attributes can also be initialized in the constructor via their aliased names.</p>
<p>You can create more than one alias at once by passing a listref:</p>

<pre>  has ip_addr =&gt; (
    alias =&gt; [ qw(ipAddr ip) ],
  );
</pre> <h2>FUNCTIONS</h2>
<dl> 
<dt>alias $alias, $method</dt> 
<dd>Creates $alias as a method that is aliased to $method.</dd>
</dl> <h2>CAVEATS</h2>
<p>This module uses the &quot;BUILDARGS&quot; to map the attributes. If a class uses a custom &quot;BUILDARGS&quot;, this module may not behave properly.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>MooseX::Aliases</dt> 

</dl> <h2>AUTHOR</h2>
<p>haarg - Graham Knop (cpan:HAARG) &lt;haarg@haarg.org&gt;</p> <h3>CONTRIBUTORS</h3>
<ul> <li>Chris Prather &lt;chris@prather.org&gt;</li> <li>Jesse Luehrs &lt;doy@tozt.net&gt;</li> <li>Justin Hunter &lt;justin.d.hunter@gmail.com&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Yuval Kogman &lt;nothingmuch@woobling.org&gt;</li> <li>Daniel Gempesaw &lt;gempesaw@gmail.com&gt;</li> <li>Denis Ibaev &lt;dionys@gmail.com&gt;</li>
</ul> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2013 the MooX::Alises &quot;AUTHOR&quot; and &quot;CONTRIBUTORS&quot; as listed above.</p> <h2>LICENSE</h2>
<p>This library is free software and may be distributed under the same terms as perl itself.</p>
