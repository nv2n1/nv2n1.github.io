---
title: "Tickit::Console(3)"
name: "tickit-console"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit-console/"
description: "\"Tickit::Console\" – build full-screen console-style applications"
---

<p>&quot;Tickit::Console&quot; – build full-screen console-style applications</p> <h2>SYNOPSIS</h2>
<pre><code>   my $console = Tickit::Console-&gt;new;
   Tickit-&gt;new( root =&gt; $console )-&gt;run;</code></pre><h2>DESCRIPTION</h2>
<p>A &quot;Tickit::Console&quot; instance is a subclass of Tickit::Widget::VBox intended to help building a full-screen console-style application which presents the user with one or more scrollable text areas, selectable as tabs on a ribbon, with a text entry area at the bottom of the screen for entering commands or other data. As a Tickit::Widget subclass it can be added anywhere within a widget tree, though normally it would be used as the root widget for a Tickit instance.</p> <h2>CONSTRUCTOR</h2> <h3>new</h3>
<pre>   $console = Tickit::Console-&gt;new( %args );
</pre>
<p>Returns a new instance of a &quot;Tickit::Console&quot;. Takes the following named arguments:</p>
<dl> 
<dt>on_line =&gt; CODE</dt> 
<dd>Callback to invoke when a line of text is entered in the entry widget.  <pre>   $on_line-&gt;( $active_tab, $text );
    </pre> </dd> 
<dt>tab_class =&gt; STRING</dt> 
<dd>Optional. If set, gives a class name (which should be a subclass of Tickit::Console::Tab) to construct newly-added tabs with. This setting allows an application to provide new methods in tabs to change behaviours.</dd> 
<dt>timestamp_format, datestamp_format</dt> 
<dd>Optional. If supplied, these will be stored as default values to pass to the tab constructor in the &quot;add_tab&quot; method.</dd>
</dl> <h2>METHODS</h2> <h3>add_tab</h3>
<pre>   $tab = $console-&gt;add_tab( %args );
</pre>
<p>Adds a new tab to the console, and returns a Tickit::Console::Tab object representing it.</p>
<p>Takes the following named arguments:</p>
<dl> 
<dt>name =&gt; STRING</dt> 
<dd>Name for the tab.</dd> 
<dt>on_line =&gt; CODE</dt> 
<dd>Optional. Provides a different callback to invoke when a line of text is entered while this tab is active. Invoked the same way as above.</dd> 
<dt>make_widget =&gt; CODE</dt> 
<dd>Optional. Gives a piece of code used to construct the actual Tickit::Widget used as this tab's child in the ribbon. A &quot;Tickit::Widget::Scroller&quot; to hold the tab's content will be passed in to this code, which should construct some sort of widget tree with that inside it, and return it. This can be used to apply a decorative frame, place the scroller in a split box or other layout along with other widgets, or various other effects.  <pre>   $tab_widget = $make_widget-&gt;( $scroller );
    </pre> </dd>
</dl>
<p>Any other named arguments are passed to the tab's constructor.</p> <h3>active_tab_index</h3>
<pre>   $index = $console-&gt;active_tab_index;
</pre> <h3>active_tab</h3>
<pre>   $tab = $console-&gt;active_tab;
</pre> <h3>remove_tab</h3>
<pre>   $console-&gt;remove_tab( $tab_or_index );
</pre> <h3>move_tab</h3>
<pre>   $console-&gt;move_tab( $tab_or_index, $delta );
</pre> <h3>activate_tab</h3>
<pre>   $console-&gt;activate_tab( $tab_or_index );
</pre> <h3>next_tab</h3>
<pre>   $console-&gt;next_tab;
</pre> <h3>prev_tab</h3>
<pre>   $console-&gt;prev_tab;
</pre>
<p>These methods are all passed through to the underlying Tickit::Widget::Tabbed object.</p> <h3>bind_key</h3>
<pre>   $console-&gt;bind_key( $key, $code );
</pre>
<p>Installs a callback to invoke if the given key is pressed, overwriting any previous callback for the same key. The code block is invoked as</p>

<pre>   $code-&gt;( $console, $key );
</pre>
<p>If $code is missing or &quot;undef&quot;, any existing callback is removed.</p> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
