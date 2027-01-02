---
title: "MooseX::Util(3)"
name: "moosex-util"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-util/"
description: "MooseX::Util – Moose::Util extensions"
---

<p>MooseX::Util – Moose::Util extensions</p> <h2>VERSION</h2>
<p>This document describes version 0.006 of MooseX::Util - released June 26, 2015 as part of MooseX-Util.</p> <h2>SYNOPSIS</h2>
<pre><code>    use MooseX::Util qw{ ensure_all_roles with_traits };
    # profit!</code></pre><h2>DESCRIPTION</h2>
<p>This is a utility module that handles all of the same functions that Moose::Util handles. In fact, most of the functions exported by this package are simply re-exports from Moose::Util, so you're recommended to read the documentation of that module for a comprehensive view.</p>
<p>However.</p>
<p>We've re-implemented a number of the functions our parent provides, for a variety of reasons. Those functions are documented here.</p> <h2>FUNCTIONS</h2> <h3>with_traits(&lt;classname&gt; =&gt; (&lt;trait1&gt;, ... ))</h3>
<p>Given a class and one or more traits, we construct an anonymous class that is a subclass of the given class and consumes the traits given. This is exactly the same as &quot;with_traits&quot; in Moose::Util, except that we use &quot;create_anon_class&quot; in MooseX::Util::Meta::Class to construct the anonymous class, rather than &quot;create_anon_class&quot; in Moose::Meta::Class directly.</p>
<p>Essentially, this means that when we do:</p>

<pre>    my $anon_class_name = with_traits('Zombie::Catcher', 'SomeTrait');
</pre>
<p>For $anon_class_name we get:</p>

<pre>    Zombie::Catcher::__ANON__::SERIAL::1
</pre>
<p>Rather than:</p>

<pre>    Moose::Meta::Class::__ANON__::SERIAL::1
</pre>
<p>This is nice because we have an idea of where the first anonymous class came from, whereas the second one could could be from anywhere.</p> <h3>is_private</h3>
<pre>    # true if &quot;private&quot;
    ... if is_private('_some_name');
</pre>
<p>Ofttimes we need to determine if a name is considered &quot;private&quot; or not. By convention, method, attribute, and other names are considered private if their first character is an underscore.</p>
<p>While trivial to test for, this allows us to centralize the tests in one place.</p> <h2>SEE ALSO</h2>
<p>Please see those modules/websites for more information related to this module.</p>
<dl> 
<dt>•</dt> 
<dd>Moose::Util</dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website https://github.com/RsrchBoy/moosex-util/issues</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>AUTHOR</h2>
<p>Chris Weyl &lt;cweyl@alumni.drew.edu&gt;</p> <h3>I'm a material boy in a material world</h3>
<p>Please note <b>I do not expect to be gittip'ed or flattr'ed for this work</b>, rather <b>it is simply a very pleasant surprise</b>. I largely create and release works like this because I need them or I find it enjoyable; however, don't let that stop you if you feel like it ;)</p>
<p>Flattr &lt;https://flattr.com/submit/auto?user_id=RsrchBoy&amp;url=https%3A%2F%2Fgithub.com%2FRsrchBoy%2Fmoosex-util&amp;title=RsrchBoy's%20CPAN%20MooseX-Util&amp;tags=%22RsrchBoy's%20MooseX-Util%20in%20the%20CPAN%22&gt;, Gratipay &lt;https://gratipay.com/RsrchBoy/&gt;, or indulge my Amazon Wishlist &lt;http://bit.ly/rsrchboys-wishlist&gt;... If and *only* if you so desire.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2012 by Chris Weyl.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU Lesser General Public License, Version 2.1, February 1999
</pre>
