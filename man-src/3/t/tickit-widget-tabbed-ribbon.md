---
title: "Tickit::Widget::Tabbed::Ribbon(3)"
name: "tickit-widget-tabbed-ribbon"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit-widget-tabbed-ribbon/"
description: "\"Tickit::Widget::Tabbed::Ribbon\" – base class for \"Tickit::Widget::Tabbed\" control ribbon"
---

<p>&quot;Tickit::Widget::Tabbed::Ribbon&quot; – base class for &quot;Tickit::Widget::Tabbed&quot; control ribbon</p> <h2>DESCRIPTION</h2>
<p>This class contains the default implementation for the control ribbon used by Tickit::Widget::Tabbed, and also acts as a base class to assist in the creation of a custom ribbon. Details of this class and its operation are useful to know when implenting a custom control ribbon.</p>
<p>It is not necessary to consider this class if simply using the &quot;Tickit::Widget::Tabbed&quot; with its default control ribbon.</p> <h2>CUSTOM RIBBON CLASS</h2>
<p>To create a custom ribbon class, create a subclass of &quot;Tickit::Widget::Tabbed::Ribbon&quot; with a constructor having the following behaviour:</p>

<pre> use Object::Pad;
 class Custom::Ribbon::Class :isa(Tickit::Widget::Tabbed::Ribbon);
 sub new_for_orientation   # note: Not a method
 {
         my $class = shift;
         my ( $orientation, %args ) = @_;
         ...
  }
</pre>
<p>Alternatively if this is not done, then one of two subclasses will be used for the constructor, by appending &quot;::horizontal&quot; or &quot;::vertical&quot; to the class name. In this case, the custom class should provide these as well.</p>

<pre> use Object::Pad;
 class Custom::Ribbon::Class
        :isa(Tickit::Widget::Tabbed::Ribbon);
 class Custom::Ribbon::Class::horizontal
        :isa(Custom::Ribbon::Class);
 ...
 class Custom::Ribbon::Class::vertical
        :isa(Custom::Ribbon::Class);
 ...
</pre>
<p>Arrange for this class to be used by the tabbed widget either by passing its name as a constructor argument called &quot;ribbon_class&quot;, or by overriding a method called &quot;RIBBON_CLASS&quot;.</p>

<pre> my $tabbed = Tickit::Widget::Tabbed-&gt;new(
         ribbon_class =&gt; &quot;Ribbon::Class::Name&quot;
 );
</pre>
<p>or</p>

<pre> use constant RIBBON_CLASS =&gt; &quot;Ribbon::Class::Name&quot;;
</pre> <h2>METHODS</h2> <h3>tabs</h3>
<pre> @tabs = $ribbon-&gt;tabs
 $count = $ribbon-&gt;tabs
</pre>
<p>Returns a list of the contained Tickit::Widget::Tabbed tab objects in list context, or the count of them in scalar context.</p> <h3>active_tab_index</h3>
<pre> $index = $ribbon-&gt;active_tab_index
</pre>
<p>Returns the index of the currently-active tab</p> <h3>active_tab</h3>
<pre> $tab = $ribbon-&gt;active_tab
</pre>
<p>Returns the currently-active tab as a &quot;Tickit::Widget::Tabbed&quot; tab object.</p> <h2>SUBCLASS METHODS</h2>
<p>The subclass will need to provide implementations of the following methods.</p> <h3>render</h3>
<pre> $ribbon-&gt;render( %args )
</pre> <h3>lines</h3>
<pre> $lines = $ribbon-&gt;lines
</pre> <h3>cols</h3>
<pre> $cols = $ribbon-&gt;cols
</pre>
<p>As per the Tickit::Widget methods.</p> <h3>on_key</h3>
<pre> $handled = $ribbon-&gt;on_key( $ev )
</pre> <h3>on_mouse</h3>
<pre> $handled = $ribbon-&gt;on_mouse( $ev )
</pre>
<p>As per the Tickit::Widget methods. Optional. If not supplied then the ribbon will not respond to keyboard or mouse events.</p> <h3>scroll_to_visible</h3>
<pre> $ribbon-&gt;scroll_to_visible( $index )
</pre>
<p>Requests that a scrollable control ribbon scrolls itself so that the given $index tab is visible.</p> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
