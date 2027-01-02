---
title: "MooseX::Runnable(3)"
name: "moosex-runnable"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-runnable/"
description: "MooseX::Runnable – Tag a class as a runnable application"
---

<p>MooseX::Runnable – Tag a class as a runnable application</p> <h2>VERSION</h2>
<p>version 0.10</p> <h2>SYNOPSIS</h2>
<p>Create a class, tag it runnable, and provide a "run" method:</p><pre><code>    package App::HelloWorld;
    use feature 'say';
    use Moose;
    with 'MooseX::Runnable';
    sub run {
       my ($self,$name) = @_;
       say "Hello, $name.";
       return 0; # success
    }</code></pre><p>Then you can run this class as an application with the included "mx-run" script:</p><pre><code>    $ mx-run App::HelloWorld jrockway
    Hello, jrockway.
    $</code></pre><p>"MooseX::Runnable" supports MooseX::Getopt, and other similar systems (and is extensible, in case you have written such a system).</p><h2>DESCRIPTION</h2>
<p>MooseX::Runnable is a framework for making classes runnable applications. This role doesn't do anything other than tell the rest of the framework that your class is a runnable application that has a &quot;run&quot; method which accepts arguments and returns the process' exit code.</p>
<p>This is a convention that the community has been using for a while. This role tells the computer that your class uses this convention, and let's the computer abstract away some of the tedium this entails.</p> <h2>REQUIRED METHODS</h2> <h3>run</h3>
<p>Your class must implement &quot;run&quot;. It accepts the command-line args (that were not consumed by another parser, if applicable) and returns an integer representing the UNIX exit value. &quot;return 0&quot; means success.</p> <h2>THINGS YOU GET</h2> <h3>&quot;mx-run&quot;</h3>
<p>This is a script that accepts a &quot;MooseX::Runnable&quot; class and tries to run it, using &quot;MooseX::Runnable::Run&quot;.</p>
<p>The syntax is:</p>

<pre>  mx-run Class::Name
  mx-run &lt;args for mx-run&gt; -- Class::Name &lt;args for Class::Name&gt;
</pre>
<p>for example:</p>

<pre>  mx-run -Ilib App::HelloWorld --args --go --here
</pre>
<p>or:</p>

<pre>  mx-run -Ilib +Persistent --port 8080 -- App::HelloWorld --args --go --here
</pre> <h3>&quot;MooseX::Runnable::Run&quot;</h3>
<p>If you don't want to invoke your app with &quot;mx-run&quot;, you can write a custom version using MooseX::Runnable::Run.</p> <h2>ARCHITECTURE</h2>
<p>&quot;MX::Runnable&quot; is designed to be extensible; users can run plugins from the command-line, and application developers can add roles to their class to control behavior.</p>
<p>For example, if you consume MooseX::Getopt, the command-line will be parsed with &quot;MooseX::Getopt&quot;. Any recognized args will be used to instantiate your class, and any extra args will be passed to &quot;run&quot;.</p> <h2>CAVEATS</h2>
<p>Many of the plugins shipped are unstable; they may go away, change, break, etc. If there is no documentation for a plugin, it is probably just a prototype.</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=MooseX-Runnable&gt; (or bug-MooseX-Runnable@rt.cpan.org &lt;mailto:bug-MooseX-Runnable@rt.cpan.org&gt;).</p>
<p>There is also a mailing list available for users of this distribution, at &lt;http://lists.perl.org/list/moose.html&gt;.</p>
<p>There is also an irc channel available for users of this distribution, at &quot;#moose&quot; on &quot;irc.perl.org&quot; &lt;irc://irc.perl.org/#moose&gt;.</p> <h2>AUTHOR</h2>
<p>Jonathan Rockway &lt;jrockway@cpan.org&gt;</p> <h2>CONTRIBUTORS</h2>
<ul> <li>Jonathan Rockway &lt;jon@jrock.us&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Doug Bell &lt;doug.bell@baml.com&gt;</li> <li>Duke Leto &lt;jonathan@leto.net&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2009 by Jonathan Rockway.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
