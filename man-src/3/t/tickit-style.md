---
title: "Tickit::Style(3)"
name: "tickit-style"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit-style/"
description: "\"Tickit::Style\" – declare customisable style information on widgets"
---

<p>&quot;Tickit::Style&quot; – declare customisable style information on widgets</p> <h2>SYNOPSIS</h2>
<pre><code>   package My::Widget::Class
   use base qw( Tickit::Widget );
   use Tickit::Style;
   style_definition base =&gt;
      fg =&gt; "red";
   style_definition ':active' =&gt;
      b =&gt; 1;
   ...
   sub render_to_rb
   {
      my $self = shift;
      my ( $rb, $rect ) = @_;
      $rb-&gt;text_at( 0, 0, "Here is my text", $self-&gt;get_style_pen );
   }
   use My::Widget::Class;
   my $w = My::Widget::Class-&gt;new(
      class =&gt; "another-class",
   );
   ...</code></pre><h2>DESCRIPTION</h2>
<p>This module adds the ability to a Tickit::Widget class to declare a set of named keys that take values, and provides convenient accessors for the widget to determine what the values are at any given moment in time. The values currently in effect are determined by the widget class code, and any stylesheet files loaded by the application.</p>
<p>The widget itself can store a set of tags; named entities that may be present or absent. The set of tags currently active on a widget helps to determine which definitions style are to be used.</p>
<p>Finally, the widget itself stores a list of style class names. These classes also help determine which style definitions from a loaded stylesheet file are applied.</p> <h3>Stylesheet Files</h3>
<p>A stylesheet file contains a list of definitions of styles. Each definition gives a &quot;Tickit::Widget&quot; class name, optionally a style class name prefixed by a period (&quot;.&quot;), optionally a set of tags prefixed with colons (&quot;:&quot;), and a body definition in a brace-delimited (&quot;{}&quot;) block. Comments can appear anywhere that whitespace is allowed, starting with a hash symbol (&quot;#&quot;) and continuing to the end of the line.</p>

<pre>   WidgetClass {
     # basic style goes here
   }
   WidgetClass.styleclass {
     # style to apply for this class goes here
   }
   WidgetClass:tag {
     # style to apply when this tag is active goes here
   }
</pre>
<p>Each style definition contains a set semicolon-delimited (&quot;;&quot;) assignments of values to keys. Each key is suffixed by a colon (&quot;:&quot;), and the values may be integers, quoted strings (&quot;...&quot;), or the special identifiers &quot;true&quot; or &quot;false&quot;.</p>

<pre>   WidgetClass.styleclass {
     key1: &quot;value 1&quot;;
     key2: 123;
     key3: true;
   }
</pre>
<p>While it is more traditional for keys in stylesheet files to contain hyphens (&quot;-&quot;), it is more convenient in Perl code to use underscores (&quot;_&quot;) instead. The parser will convert hyphens in key names into underscores.</p>
<p>As well as giving visual styling information, stylesheets can also associate behavioural actions with keypresses. These are given by a keypress key name in angle brackets (&quot;&lt;NAME&gt;&quot;) and an action name, which is a bareword identifier.</p>

<pre>   WidgetClass {
     &lt;Enter&gt;: activate;
   }
</pre>
<p>A special widget type name of &quot;*&quot; can also be used to provide style blocks that will apply (at lower priority) to any type of widget. Typically these would be used along with classes or tags, to set application-wide styles.</p>

<pre>   *:error {
     bg: &quot;red&quot;;
     fg: &quot;hi-white&quot;;
   }
</pre> <h3>How Style is Determined</h3>
<p>The full set of style definitions applied to one named class of one widget type for all its style tags is called a &quot;tagset&quot;. Each tagset consists of a partially-ordered list of entities called &quot;keysets&quot;, which give a mapping from style keys to values for one particular set of active style tags. The widget may also have a special tagset containing the &quot;direct-applied&quot; style definition given to the constructor.</p>
<p>The style at any given moment is determined by taking into account the style classes and tags that are in effect. The value of each key is determined by a first-match-wins search along the &quot;direct applied&quot; tagset (if present), then the tagset for each of the style classes, in order, followed finally by the base tagset for the widget type without class.</p>
<p>Within each tagset, only the keysets that do not depend on a style tag that is inactive are considered. That is, a keyset that depends on no tags will always be considered, and any keyset that only depends on active keys will be considered, even if there are other active tags that the keyset does not consider. Tags are always additive, in this regard.</p>
<p>While the order of the tagsets is exactly defined by the order of the style classes applied to the widget, the order of keysets within each tagset is not fully specified. Tagsets are stored partially ordered, sorted by the number of style tags that each keyset depends on. This ensures that more specific keysets are found before, and therefore override, less specific ones. However, it is not defined the ordering of keysets with equal numbers of (distinct) tags.</p>
<p>For instance, if both &quot;tag1&quot; and &quot;tag2&quot; are active, the following stylesheet does not precisely determine the foreground colour:</p>

<pre>   WidgetClass      { fg: &quot;red&quot;; }
   WidgetClass:tag1 { fg: &quot;blue&quot;; }
   WidgetClass:tag2 { fg: &quot;green&quot;; }
</pre>
<p>While it is not specified which tagged definition takes precedence, and therefore whether it shall be blue or green, it is specified that both of the tagged definitions take precedence over the untagged definition, so the colour will not be red.</p> <h2>SUBCLASSING</h2>
<p>If a Widget class is subclassed and the subclass does not declare &quot;use Tickit::Style&quot; again, the subclass will be transparent from the point of view of style. Any style applied to the base class will apply equally to the subclass, and the name of the subclass does not take part in style decisions.</p>
<p>If the subclass does &quot;use Tickit::Style&quot; again then the new subclass has a distinct widget type for style purposes. It can optionally copy the style information from its base class, but thereafter the stored information is distinct, and changes in the base class (such as loading style files) will not affect it.</p>
<p>To copy the style information from the base, apply the &quot;-copy&quot; keyword:</p>

<pre>   use Tickit::Style -copy;
</pre>
<p>Alternatively, to start with a new blank state, use the &quot;-blank&quot; keyword:</p>

<pre>   use Tickit::Style -blank;
</pre>
<p>Currently, &quot;-blank&quot; is the default behaviour, but this may change in a future version, with a deprecation warning if no keyword is specified.</p> <h2>FUNCTIONS</h2> <h3>style_definition</h3>
<pre>   style_definition( $tags, %definition );
</pre>
<p>In addition to any loaded stylesheets, the widget class itself can provide style information, via the &quot;style_definition&quot; function. It provides a definition equivalent to a stylesheet definition with no style class, optionally with a single set of tags. To supply no tags, use the special string &quot;base&quot;.</p>

<pre>   style_definition base =&gt;
      key1 =&gt; &quot;value&quot;,
      key2 =&gt; 123;
</pre>
<p>To provide definitions with tags, use the colon-prefixed notation.</p>

<pre>   style_definition ':active' =&gt;
      key3 =&gt; &quot;value&quot;;
</pre> <h3>style_reshape_keys</h3>
<pre>   style_reshape_keys( @keys );
</pre>
<p>Declares that the given list of keys are somehow responsible for determining the shape of the widget. If their values are changed, the &quot;reshape&quot; method is called.</p> <h3>style_reshape_textwidth_keys</h3>
<pre>   style_reshape_textwidth_keys( @keys );
</pre>
<p>Declares that the given list of keys contain text, the textwidth() of which is used to determine the shape of the widget. If their values are changed such that the textwidth() differs, the &quot;reshape&quot; method is called.</p> <h3>style_redraw_keys</h3>
<pre>   style_redraw_keys( @keys );
</pre>
<p>Declares that the given list of keys are somehow responsible for determining the look of the widget, but in a way that does not determine the size. If their values are changed, the &quot;redraw&quot; method is called.</p>
<p>Between them these three methods may help avoid &quot;Tickit::Widget&quot; classes from needing to override the &quot;on_style_changed_values&quot; method.</p> <h2>ADDITIONAL FUNCTIONS/METHODS</h2>
<p>These functions are not exported, but may be called directly.</p> <h3>load_style</h3>
<pre>   Tickit::Style-&gt;load_style( $string );
</pre>
<p>Loads definitions from a stylesheet given in a string.</p>
<p>Definitions will be merged with existing definitions in memory, with new values overwriting existing values.</p> <h3>load_style_file</h3>
<pre>   Tickit::Style-&gt;load_style_file( $path );
</pre>
<p>Loads definitions from a stylesheet file given by the path.</p>
<p>Definitions will be merged the same way as &quot;load_style&quot;.</p> <h3>load_style_from_DATA</h3>
<pre>   Tickit::Style-&gt;load_style_from_DATA;
</pre>
<p>A convenient shortcut for loading style definitions from the caller's &quot;DATA&quot; filehandle.</p> <h3>on_style_load</h3>
<pre>   Tickit::Style::on_style_load( \&amp;code );
</pre>
<p>Adds a CODE reference to be invoked after either &quot;load_style&quot; or &quot;load_style_file&quot; are called. This may be useful to flush any caches or invalidate any state that depends on style information.</p> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
