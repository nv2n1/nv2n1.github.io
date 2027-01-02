---
title: "MooseX::App::Cmd::Command(3)"
name: "moosex-app-cmd-command"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-app-cmd-command/"
description: "MooseX::App::Cmd::Command – Base class for MooseX::Getopt based App::Cmd::Commands"
---

<p>MooseX::App::Cmd::Command – Base class for MooseX::Getopt based App::Cmd::Commands</p> <h2>VERSION</h2>
<p>version 0.34</p> <h2>SYNOPSIS</h2>
<pre><code>    use Moose;
    extends qw(MooseX::App::Cmd::Command);
    # no need to set opt_spec
    # see MooseX::Getopt for documentation on how to specify options
    has option_field =&gt; (
        isa =&gt; 'Str',
        is  =&gt; 'rw',
        required =&gt; 1,
    );
    sub execute {
        my ( $self, $opts, $args ) = @_;
        print $self-&gt;option_field; # also available in $opts-&gt;{option_field}
    }</code></pre><h2>DESCRIPTION</h2>
<p>This is a replacement base class for App::Cmd::Command classes that includes MooseX::Getopt and the glue to combine the two.</p> <h2>METHODS</h2> <h3>_process_args</h3>
<p>Replaces App::Cmd::Command's argument processing in favor of MooseX::Getopt based processing.</p>
<p>If your class does the MooseX::ConfigFromFile role (or any of its consuming roles like MooseX::SimpleConfig), this will provide an additional &quot;--configfile&quot; command line option for loading options from a configuration file.</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=MooseX-App-Cmd&gt; (or bug-MooseX-App-Cmd@rt.cpan.org &lt;mailto:bug-MooseX-App-Cmd@rt.cpan.org&gt;).</p>
<p>There is also a mailing list available for users of this distribution, at &lt;http://lists.perl.org/list/moose.html&gt;.</p>
<p>There is also an irc channel available for users of this distribution, at &quot;#moose&quot; on &quot;irc.perl.org&quot; &lt;irc://irc.perl.org/#moose&gt;.</p> <h2>AUTHOR</h2>
<p>XXXX XXX'XX (Yuval Kogman) &lt;nothingmuch@woobling.org&gt;</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2008 by Infinity Interactive, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
