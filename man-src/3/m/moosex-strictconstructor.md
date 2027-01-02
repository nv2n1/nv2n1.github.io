---
title: "MooseX::StrictConstructor(3)"
name: "moosex-strictconstructor"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-strictconstructor/"
description: "MooseX::StrictConstructor – Make your object constructors blow up on unknown attributes"
---

<p>MooseX::StrictConstructor – Make your object constructors blow up on unknown attributes</p> <h2>VERSION</h2>
<p>version 0.21</p> <h2>SYNOPSIS</h2>
<pre><code>    package My::Class;
    use Moose;
    use MooseX::StrictConstructor;
    has 'size' =&gt; ( is =&gt; 'ro' );
    # then later ...
    # this blows up because color is not a known attribute
    My::Class-&gt;new( size =&gt; 5, color =&gt; 'blue' );</code></pre><h2>DESCRIPTION</h2>
<p>Simply loading this module makes your constructors &quot;strict&quot;. If your constructor is called with an attribute init argument that your class does not declare, then it calls &quot;Moose-&gt;throw_error()&quot;. This is a great way to catch small typos.</p> <h3>Subverting Strictness</h3>
<p>You may find yourself wanting to have your constructor accept a parameter which does not correspond to an attribute.</p>
<p>In that case, you'll probably also be writing a &quot;BUILD()&quot; or &quot;BUILDARGS()&quot; method to deal with that parameter. In a &quot;BUILDARGS()&quot; method, you can simply make sure that this parameter is not included in the hash reference you return. Otherwise, in a &quot;BUILD()&quot; method, you can delete it from the hash reference of parameters.</p>

<pre>  sub BUILD {
      my $self   = shift;
      my $params = shift;
      if ( delete $params-&gt;{do_something} ) {
          ...
      }
  }
</pre> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-moosex-strictconstructor@rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p>
<p>Bugs may be submitted at &lt;https://github.com/moose/MooseX-StrictConstructor/issues&gt;.</p>
<p>I am also usually active on IRC as 'autarch' on &quot;irc://irc.perl.org&quot;.</p> <h2>SOURCE</h2>
<p>The source code repository for MooseX-StrictConstructor can be found at &lt;https://github.com/moose/MooseX-StrictConstructor&gt;.</p> <h2>DONATIONS</h2>
<p>If you'd like to thank me for the work I've done on this module, please consider making a &quot;donation&quot; to me via PayPal. I spend a lot of free time creating free software, and would appreciate any support you'd care to offer.</p>
<p>Please note that <b>I am not suggesting that you must do this</b> in order for me to continue working on this particular software. I will continue to do so, inasmuch as I have in the past, for as long as it interests me.</p>
<p>Similarly, a donation made in this way will probably not make me work on this software much more, unless I get so many donations that I can consider working on free software full time (let's all have a chuckle at that together).</p>
<p>To donate, log into PayPal and send money to autarch@urth.org, or use the button at &lt;http://www.urth.org/~autarch/fs-donation.html&gt;.</p> <h2>AUTHOR</h2>
<p>Dave Rolsky &lt;autarch@urth.org&gt;</p> <h2>CONTRIBUTORS</h2>
<ul> <li>Jesse Luehrs &lt;doy@tozt.net&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Ricardo Signes &lt;rjbs@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2007 - 2017 by Dave Rolsky.</p>
<p>This is free software, licensed under:</p>

<pre>  The Artistic License 2.0 (GPL Compatible)
</pre>
<p>The full text of the license can be found in the <i>LICENSE</i> file included with this distribution.</p>
