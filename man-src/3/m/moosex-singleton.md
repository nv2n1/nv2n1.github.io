---
title: "MooseX::Singleton(3)"
name: "moosex-singleton"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-singleton/"
description: "MooseX::Singleton – Turn your Moose class into a singleton"
---

<p>MooseX::Singleton – Turn your Moose class into a singleton</p> <h2>VERSION</h2>
<p>version 0.30</p> <h2>SYNOPSIS</h2>
<pre><code>    package MyApp;
    use MooseX::Singleton;
    has env =&gt; (
        is      =&gt; 'rw',
        isa     =&gt; 'HashRef[Str]',
        default =&gt; sub { \%ENV },
    );
    package main;
    delete MyApp-&gt;env-&gt;{PATH};
    my $instance = MyApp-&gt;instance;
    my $same = MyApp-&gt;instance;</code></pre><h2>DESCRIPTION</h2>
<p>A singleton is a class that has only one instance in an application. &quot;MooseX::Singleton&quot; lets you easily upgrade (or downgrade, as it were) your Moose class to a singleton.</p>
<p>All you should need to do to transform your class is to change &quot;use Moose&quot; to &quot;use MooseX::Singleton&quot;. This module uses metaclass roles to do its magic, so it should cooperate with most other &quot;MooseX&quot; modules.</p> <h2>METHODS</h2>
<p>A singleton class will have the following additional methods:</p> <h3>Singleton-&gt;instance</h3>
<p>This returns the singleton instance for the given package. This method does <i>not</i> accept any arguments. If the instance does not yet exist, it is created with its defaults values. This means that if your singleton requires arguments, calling &quot;instance&quot; will die if the object has not already been initialized.</p> <h3>Singleton-&gt;initialize(%args)</h3>
<p>This method can be called <i>only once per class</i>. It explicitly initializes the singleton object with the given arguments.</p> <h3>Singleton-&gt;_clear_instance</h3>
<p>This clears the existing singleton instance for the class. Obviously, this is meant for use only inside the class itself.</p> <h3>Singleton-&gt;new</h3>
<p>This method currently works like a hybrid of &quot;initialize&quot; and &quot;instance&quot;. However, calling &quot;new&quot; directly will probably be deprecated in a future release. Instead, call &quot;initialize&quot; or &quot;instance&quot; as appropriate.</p> <h2>SOME CODE STOLEN FROM</h2>
<p>Anders Nor Berle &lt;debolaz@gmail.com&gt;</p> <h2>AND PATCHES FROM</h2>
<p>Ricardo SIGNES &lt;rjbs@cpan.org&gt;</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=MooseX-Singleton&gt; (or bug-MooseX-Singleton@rt.cpan.org &lt;mailto:bug-MooseX-Singleton@rt.cpan.org&gt;).</p>
<p>There is also a mailing list available for users of this distribution, at &lt;http://lists.perl.org/list/moose.html&gt;.</p>
<p>There is also an irc channel available for users of this distribution, at &quot;#moose&quot; on &quot;irc.perl.org&quot; &lt;irc://irc.perl.org/#moose&gt;.</p> <h2>AUTHOR</h2>
<p>Shawn M Moore &lt;code@sartak.org&gt;</p> <h2>CONTRIBUTORS</h2>
<ul> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Ricardo SIGNES &lt;rjbs@cpan.org&gt;</li> <li>Kaare Rasmussen &lt;kaare@jasonic.dk&gt;</li> <li>Anders Nor Berle &lt;berle@cpan.org&gt;</li> <li>Jonathan Rockway &lt;jon@jrock.us&gt;</li> <li>Hans Dieter Pearcey &lt;hdp@weftsoar.net&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2007 by Shawn M Moore.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
