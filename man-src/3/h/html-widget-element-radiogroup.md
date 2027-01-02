---
title: "HTML::Widget::Element::RadioGroup(3)"
name: "html-widget-element-radiogroup"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-widget-element-radiogroup/"
description: "HTML::Widget::Element::RadioGroup – Radio Element grouping"
---

<p>HTML::Widget::Element::RadioGroup – Radio Element grouping</p> <h2>SYNOPSIS</h2>
<pre><code>    my $e = $widget-&gt;element( 'RadioGroup', 'foo' );
    $e-&gt;comment('(Required)');
    $e-&gt;label('Foo'); # label for the whole thing
    $e-&gt;values([qw/foo bar gorch/]);
    $e-&gt;labels([qw/Fu Bur Garch/]); # defaults to ucfirst of values
    $e-&gt;comments([qw/funky/]); # defaults to empty
    $e-&gt;value("foo"); # the currently selected value
    $e-&gt;constrain_values(1);</code></pre><h2>DESCRIPTION</h2>
<p>RadioGroup Element.</p>
<p>As of version 1.09, an In constraint is no longer automatically added to RadioGroup elements. Use &quot;constrain_values&quot; to provide this functionality.</p> <h2>METHODS</h2> <h3>comment</h3>
<p>Add a comment to this Element.</p> <h3>label</h3>
<p>This label will be placed next to your Element.</p> <h3>legend</h3>
<p>Because the RadioGroup is placed in a &quot;fieldset&quot; tag, you can also set a &lt;/legend&gt; value. Note, however, that if you want the RadioGroup to be styled the same as other elements, the &quot;label&quot; setting is recommended.</p> <h3>values</h3>
<p>List of form values for radio checks. Will also be used as labels if not otherwise specified via labels.</p> <h3>checked</h3> <h3>value</h3>
<p>Set which radio element will be pre-set to &quot;checked&quot;.</p>
<p>&quot;value&quot; is provided as an alias for &quot;checked&quot;.</p> <h3>labels</h3>
<p>The labels for corresponding &quot;values&quot;.</p> <h3>constrain_values</h3>
<p>If true, an In constraint will automatically be added to the widget, using the values from &quot;values&quot;.</p> <h3>retain_default</h3>
<p>If true, overrides the default behaviour, so that after a field is missing from the form submission, the xml output will contain the default value, rather than be empty.</p> <h3>new</h3> <h3>prepare</h3> <h3>containerize</h3> <h3>id</h3> <h2>CSS</h2> <h3>Horizontal Alignment</h3>
<p>To horizontally align the radio buttons with the label, use the following CSS.</p>

<pre>    .radiogroup &gt; label {
      display: inline;
    }
</pre> <h3>Changes in version 1.10</h3>
<p>A RadioGroup is now rendered using a &quot;fieldset&quot; tag, instead of a &quot;label&quot; tag. This is because the individual radio buttons also use labels, and the W3C xhtml specification forbids nested &quot;label&quot; tags.</p>
<p>To ensure RadioGroup elements are styled similar to other elements, you must change any CSS &quot;label&quot; definitions to also target the RadioGroup's class. This means changing any &quot;label { ... }&quot; definition to &quot;label, .radiogroup_fieldset { ... }&quot;. If you're using the &quot;simple.css&quot; example file, testing with firefox shows you'll also need to add &quot;margin: 0em;&quot; to that definition to get the label to line up with other elements.</p>
<p>If you find the RadioGroup &quot;fieldset&quot; picking up styles intended only for other fieldsets, you can either override those styles with your &quot;label, .radiogroup_fieldset { ... }&quot; definition, or you can change your &quot;fieldset { ... }&quot; definition to &quot;.widget_fieldset{ ... }&quot; to specifically target any Fieldset elements other than the RadioGroup's.</p>
<p>Previously, if there were any errors, the label tag was given the classname &quot;labels_with_errors&quot;. Now, if there's errors, the RadioGroup &quot;fieldset&quot; tag is wrapped in a &quot;span&quot; tag which is given the classname &quot;labels_with_errors&quot;. To ensure that any &quot;labels_with_errors&quot; styles are properly displayed around RadioGroups, you must add &quot;display: block;&quot; to your &quot;.labels_with_errros{ ... }&quot; definition.</p> <h2>SEE ALSO</h2>
<p>HTML::Widget::Element</p> <h2>AUTHOR</h2>
<p>Jess Robinson</p>
<p>Yuval Kogman</p> <h2>LICENSE</h2>
<p>This library is free software, you can redistribute it and/or modify it under the same terms as Perl itself.</p>
