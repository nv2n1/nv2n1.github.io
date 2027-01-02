---
title: "HTML::Widget::Constraint::CallbackOnce(3)"
name: "html-widget-constraint-callbackonce"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-widget-constraint-callbackonce/"
description: "HTML::Widget::Constraint::CallbackOnce – CallbackOnce Constraint"
---

<p>HTML::Widget::Constraint::CallbackOnce – CallbackOnce Constraint</p> <h2>SYNOPSIS</h2>
<pre><code>    my $c = $widget-&gt;constraint( 'CallbackOnce', 'foo', 'bar' )-&gt;callback(
      sub { 
        my ($foo, $bar) = @_;
        return 1 if $foo == $bar * 2;
    });</code></pre><h2>DESCRIPTION</h2>
<p>A callback constraint which will only be run once for each call of &quot;process&quot; in HTML::Widget.</p> <h2>METHODS</h2> <h3>callback</h3> <h3>cb</h3>
<p>Arguments: \&amp;callback</p>
<p>Requires a subroutine reference used for validation, which will be passed a list of values corresponding to the constraint names.</p>
<p>&quot;cb&quot; is provided as an alias to &quot;callback&quot;.</p> <h3>process</h3>
<p>Overrides &quot;process&quot; in HTML::Widget::Constraint to ensure &quot;validate&quot; is only called once for each call of &quot;validate&quot;.</p> <h3>render_errors</h3>
<p>Arguments: @names</p>
<p>A list of element names for which an error should be displayed.</p>
<p>If this is not set, the default behaviour is for the error to be displayed for all of the Constraint's named elements.</p> <h3>validate</h3>
<p>perform the actual validation.</p> <h2>AUTHOR</h2>
<p>Carl Franks &quot;cfranks@cpan.org&quot;</p> <h2>LICENSE</h2>
<p>This library is free software, you can redistribute it and/or modify it under the same terms as Perl itself.</p>
