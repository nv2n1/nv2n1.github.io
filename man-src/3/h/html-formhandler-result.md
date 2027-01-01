---
title: "HTML::FormHandler::Result(3)"
name: "html-formhandler-result"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-formhandler-result/"
description: "HTML::FormHandler::Result – form result object"
---

<p>HTML::FormHandler::Result – form result object</p> <h2>VERSION</h2>
<p>version 0.40068</p> <h2>SYNOPSIS</h2>
<p>This is the Result object that maps to the Form.</p><pre><code>    my $result = $self-&gt;form-&gt;run( $params );
    my $result2 = $self-&gt;form-&gt;run( $other_params );
    my $value = $result-&gt;field('title')-&gt;value;
    my $fif = $result-&gt;fif;
    my $field_fid = $result-&gt;field('title')-&gt;fif;</code></pre><h3>DESCRIPTION</h3><p>Although not experimental, the 'results' have not been exercised as much as the other parts of the code. If there is missing functionality or things that don't work, please ask or report bugs.</p><p>The original FormHandler 'process' method, when used with persistent forms, leaves behind state data for a particular execution of 'process'. This is not optimal or clean from an architectural point of view. The intention with the 'result' object is to separate dynamic data from static. The 'form' object is treated as a kind of result factory, which will spit out results and leave the form in a consistent state.</p><p>In the current state of implementation, the result object can be used to render a form:</p><pre><code>   $result-&gt;render;</code></pre><p>However there are still open questions about how much of the form/field should be forwarded to the result. At this point, the number of forwarded methods is minimal. Mechanisms to make this more customizable are being considered.</p><p>Dynamic select lists are not supported yet. Static select lists (that are the same for every form execution) should work fine, but lists that are different depending on some field value will not.</p><p>Most of this object is implemented in HTML::FormHandler::Result::Role, because it is shared with HTML::FormHandler::Field::Result.</p><h2>AUTHOR</h2>
<p>FormHandler Contributors - see HTML::FormHandler</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017 by Gerda Shank.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
