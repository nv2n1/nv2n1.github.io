---
title: "MooseX::App::Cmd(3)"
name: "moosex-app-cmd"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-app-cmd/"
description: "MooseX::App::Cmd – Mashes up MooseX::Getopt and App::Cmd"
---

<p>MooseX::App::Cmd – Mashes up MooseX::Getopt and App::Cmd</p> <h2>VERSION</h2>
<p>version 0.34</p> <h2>SYNOPSIS</h2>
<pre><code>    package YourApp::Cmd;
    use Moose;
    extends qw(MooseX::App::Cmd);
    package YourApp::Cmd::Command::blort;
    use Moose;
    extends qw(MooseX::App::Cmd::Command);
    has blortex =&gt; (
        traits =&gt; [qw(Getopt)],
        isa =&gt; 'Bool',
        is  =&gt; 'rw',
        cmd_aliases   =&gt; 'X',
        documentation =&gt; 'use the blortext algorithm',
    );
    has recheck =&gt; (
        traits =&gt; [qw(Getopt)],
        isa =&gt; 'Bool',
        is  =&gt; 'rw',
        cmd_aliases =&gt; 'r',
        documentation =&gt; 'recheck all results',
    );
    sub execute {
        my ( $self, $opt, $args ) = @_;
        # you may ignore $opt, it's in the attributes anyway
        my $result = $self-&gt;blortex ? blortex() : blort();
        recheck($result) if $self-&gt;recheck;
        print $result;
    }</code></pre><h2>DESCRIPTION</h2>
<p>This module marries App::Cmd with MooseX::Getopt.</p>
<p>Use it like App::Cmd advises (especially see App::Cmd::Tutorial), swapping App::Cmd::Command for MooseX::App::Cmd::Command.</p>
<p>Then you can write your moose commands as Moose classes, with MooseX::Getopt defining the options for you instead of &quot;opt_spec&quot; returning a Getopt::Long::Descriptive spec.</p> <h2>METHODS</h2> <h3>BUILD</h3>
<p>After calling &quot;new&quot; this method is automatically run, setting underlying App::Cmd attributes as per its documentation.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>App::Cmd</dt> 
 
<dt>App::Cmd::Tutorial</dt> 
 
<dt>MooseX::Getopt</dt> 
 
<dt>MooseX::App::Cmd::Command</dt> 

</dl> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=MooseX-App-Cmd&gt; (or bug-MooseX-App-Cmd@rt.cpan.org &lt;mailto:bug-MooseX-App-Cmd@rt.cpan.org&gt;).</p>
<p>There is also a mailing list available for users of this distribution, at &lt;http://lists.perl.org/list/moose.html&gt;.</p>
<p>There is also an irc channel available for users of this distribution, at &quot;#moose&quot; on &quot;irc.perl.org&quot; &lt;irc://irc.perl.org/#moose&gt;.</p> <h2>AUTHOR</h2>
<p>XXXX XXX'XX (Yuval Kogman) &lt;nothingmuch@woobling.org&gt;</p> <h2>CONTRIBUTORS</h2>
<ul> <li>Mark Gardner &lt;mjgardner@cpan.org&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Graham Knop &lt;haarg@haarg.org&gt;</li> <li>Daisuke Maki &lt;dmaki@cpan.org&gt;</li> <li>Offer Kaye &lt;offer.kaye@gmail.com&gt;</li> <li>brunov &lt;vecchi.b@gmail.com&gt;</li> <li>Ken Crowell &lt;oeuftete@gmail.com&gt;</li> <li>vovkasm &lt;vovkasm@gmail.com&gt;</li> <li>Dann &lt;techmemo@gmail.com&gt;</li> <li>Guillermo Roditi &lt;groditi@gmail.com&gt;</li> <li>Michael Joyce &lt;ubermichael@gmail.com&gt;</li>
</ul> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2008 by Infinity Interactive, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
