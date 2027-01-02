---
title: "MooseX::Storage::Engine::Trait::OnlyWhenBuilt(3)"
name: "moosex-storage-engine-trait-onlywhenbuilt"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-storage-engine-trait-onlywhenbuilt/"
description: "MooseX::Storage::Engine::Trait::OnlyWhenBuilt – An engine trait to bypass serialization"
---

<p>MooseX::Storage::Engine::Trait::OnlyWhenBuilt – An engine trait to bypass serialization</p> <h2>VERSION</h2>
<p>version 0.53</p> <h2>SYNOPSIS</h2>
<pre><code>    {   package Point;
        use Moose;
        use MooseX::Storage;
        with Storage( traits =&gt; [qw|OnlyWhenBuilt|] );
        has 'x' =&gt; (is =&gt; 'rw', lazy_build =&gt; 1 );
        has 'y' =&gt; (is =&gt; 'rw', predicate =&gt; '_has_y' );
        has 'z' =&gt; (is =&gt; 'rw', builder =&gt; '_build_z' );
        sub _build_x { 3 }
        sub _build_y { expensive_computation() }
        sub _build_z { 3 }
    }
    my $p = Point-&gt;new( 'x' =&gt; 4 );
    # the result of -&gt;pack will contain:
    # { x =&gt; 4, z =&gt; 3 }
    $p-&gt;pack;</code></pre><h2>DESCRIPTION</h2>
<p>Sometimes you don't want a particular attribute to be part of the serialization if it has not been built yet. If you invoke &quot;Storage()&quot; as outlined in the &quot;Synopsis&quot;, only attributes that have been built (i.e., where the predicate returns 'true') will be serialized. This avoids any potentially expensive computations.</p>
<p>This trait is applied to an instance of MooseX::Storage::Engine, for the user-visible version shown in the SYNOPSIS, see MooseX::Storage::Traits::OnlyWhenBuilt</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=MooseX-Storage&gt; (or bug-MooseX-Storage@rt.cpan.org &lt;mailto:bug-MooseX-Storage@rt.cpan.org&gt;).</p>
<p>There is also a mailing list available for users of this distribution, at &lt;http://lists.perl.org/list/moose.html&gt;.</p>
<p>There is also an irc channel available for users of this distribution, at &quot;#moose&quot; on &quot;irc.perl.org&quot; &lt;irc://irc.perl.org/#moose&gt;.</p> <h2>AUTHORS</h2>
<ul> <li>Chris Prather &lt;chris.prather@iinteractive.com&gt;</li> <li>Stevan Little &lt;stevan.little@iinteractive.com&gt;</li> <li>יובל קוג'מן (Yuval Kogman) &lt;nothingmuch@woobling.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2007 by Infinity Interactive, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
