---
title: "MooseX::Util::Meta::Class(3)"
name: "moosex-util-meta-class"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-util-meta-class/"
description: "MooseX::Util::Meta::Class – A helper metaclass"
---

<p>MooseX::Util::Meta::Class – A helper metaclass</p> <h2>VERSION</h2>
<p>This document describes version 0.006 of MooseX::Util::Meta::Class - released June 26, 2015 as part of MooseX-Util.</p> <h2>SYNOPSIS</h2>
<pre><code>    # create a new type of Zombie catcher equipped with machete and car
    my $meta = MooseX::Util::Meta::Class-&gt;create_anon_class(
        'Zombie::Catcher' =&gt; qw{
            Zombie::Catcher::Tools::Machete
            Zombie::Catcher::Tools::TracyChapmansFastCar
         },
     );
    # created anon classname is: Zombie::Catcher::__ANON__::SERIAL::42</code></pre><h2>DESCRIPTION</h2>
<p>This is a trivial extension of Moose::Meta::Class that consumes the BetterAnonClassNames trait.</p> <h2>SEE ALSO</h2>
<p>Please see those modules/websites for more information related to this module.</p>
<dl> 
<dt>•</dt> 
<dd>MooseX::Util</dd>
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
