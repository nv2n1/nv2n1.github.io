---
title: "HTML::FormHandler::Wizard(3)"
name: "html-formhandler-wizard"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-formhandler-wizard/"
description: "HTML::FormHandler::Wizard – create a multi-page form"
---

<p>HTML::FormHandler::Wizard – create a multi-page form</p> <h2>VERSION</h2>
<p>version 0.40068</p> <h2>SYNOPSIS</h2>
<p>This feature is EXPERIMENTAL. That means that the interface may change, and that it hasn't been fully implemented. We are actively looking for input, so if you are interested in this feature, please show up on the FormHandler mailing list or irc channel (#formhandler on irc.perl.org) to discuss.</p><pre><code>    package Test::Wizard;
    use HTML::FormHandler::Moose;
    extends 'HTML::FormHandler::Wizard';
    has_field 'foo';
    has_field 'bar';
    has_field 'zed';
    has_page 'one' =&gt; ( fields =&gt; ['foo'] );
    has_page 'two' =&gt; ( fields =&gt; ['bar'] );
    has_page 'three' =&gt; ( fields =&gt; ['zed'] );
    ...
    my $stash = {};
    my $wizard = Test::Wizard-&gt;new( stash =&gt; $stash );
    $wizard-&gt;process( params =&gt; $params );</code></pre><h2>AUTHOR</h2>
<p>FormHandler Contributors - see HTML::FormHandler</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017 by Gerda Shank.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
