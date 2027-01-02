---
title: "Badger::Factory::Class(3)"
name: "badger-factory-class"
section: "3"
letter: "b"
url: "/docs/linux/man/3-badger-factory-class/"
description: "Badger::Factory::Class – class module for Badger::Factory sub-classes"
---

<p>Badger::Factory::Class – class module for Badger::Factory sub-classes</p> <h2>SYNOPSIS</h2>
<p>This module can be used to create subclasses of Badger::Factory.</p><pre><code>    package My::Widgets;
    
    use Badger::Factory::Class
        version =&gt; 0.01,
        item    =&gt; 'widget',
        path    =&gt; 'My::Widget Your::Widget',
        widgets =&gt; {
            extra =&gt; 'Another::Widget::Module',
            super =&gt; 'Golly::Gosh',
        },
        names   =&gt; {
            html  =&gt; 'HTML',
            color =&gt; 'Colour',
        };
    package main;
    
    # class method
    my $widget = My::Widgets-&gt;widget( foo =&gt; @args );
    
    # object method
    my $widgets = My::Widgets-&gt;new;
    my $widget  = $widgets-&gt;widget( foo =&gt; @args );</code></pre><h2>DESCRIPTION</h2>
<p>This module is a subclass of Badger::Class specialised for the purpose of creating Badger::Factory subclasses. It is used by the Badger::Codecs module among others.</p> <h2>METHODS</h2>
<p>The following methods are provided in addition to those inherited from the Badger::Class base class.</p> <h3>item($name)</h3>
<p>The singular name of the item that the factory manages. This is used to set the $ITEM package variable for Badger::Factory to use.</p> <h3>items($name)</h3>
<p>The plural name of the item that the factory manages. This is used to set the $ITEMS package variable for Badger::Factory to use.</p> <h3>path($name)</h3>
<p>A list of module names that form the search path when loading modules. This will set the relevant package variable depending on the value of $ITEMS (or the regular plural form of $ITEM if $ITEMS is undefined). For example, is $ITEMS is set to &quot;widgets&quot; then this method will set $WIDGETS_PATH.</p>
<p>You can specify the path as a reference to a list of module bases, e.g.</p>

<pre>    use Badger::Factory::Class
        item =&gt; 'widget',
        path =&gt; ['My::Widget', 'Your::Widget'];
</pre>
<p>Or as a single string containing multiple values separated by whitespace.</p>

<pre>    use Badger::Factory::Class
        item =&gt; 'widget',
        path =&gt; 'My::Widget Your::Widget';
</pre>
<p>If you specify it as a single string then you can also include optional and/or alternate parts in parentheses. For example the above can be written more concisely as:</p>

<pre>    use Badger::Factory::Class
        item =&gt; 'widget',
        path =&gt; '(My|Your)::Widget';
</pre>
<p>If the parentheses don't contain a vertical bar then then enclosed fragment is treated as being optional. So instead of writing something like:</p>

<pre>    use Badger::Factory::Class
        item =&gt; 'widget',
        path =&gt; 'Badger::Widget BadgerX::Widget';
</pre>
<p>You can write:</p>

<pre>    use Badger::Factory::Class
        item =&gt; 'widget',
        path =&gt; 'Badger(X)::Widget';
</pre>
<p>See the <b>permute_fragments()</b> function in Badger::Utils for further details on how fragments are expanded.</p> <h3>names($names)</h3>
<p>A reference to a hash array of name mappings. This can be used to handle any unusual spellings or capitalisations. See Badger::Factory for further details.</p> <h3>default($name)</h3>
<p>The default name to use when none is specified in a request for a module.</p> <h2>AUTHOR</h2>
<p>Andy Wardley &lt;http://wardley.org/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2006-2009 Andy Wardley. All Rights Reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Badger::Factory, Badger::Codecs</p>
