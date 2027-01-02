---
title: "Tickit::Widget::Tabbed(3)"
name: "tickit-widget-tabbed"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit-widget-tabbed/"
description: "\"Tickit::Widget::Tabbed\" – provide tabbed window support"
---

<p>&quot;Tickit::Widget::Tabbed&quot; – provide tabbed window support</p> <h2>SYNOPSIS</h2>
<pre><code>   use Tickit::Widget::Tabbed;
   my $tabbed = Tickit::Widget::Tabbed-&gt;new;
   $tabbed-&gt;add_tab(Tickit::Widget::Static-&gt;new(text =&gt; 'some text'), label =&gt; 'First tab');
   $tabbed-&gt;add_tab(Tickit::Widget::Static-&gt;new(text =&gt; 'some text'), label =&gt; 'Second tab');</code></pre><h2>DESCRIPTION</h2>
<p>Provides a container that operates as a tabbed window.</p>
<p>Subclass of Tickit::ContainerWidget.</p> <h2>STYLE</h2>
<p>The default style pen is used as the widget pen. The following style pen prefixes are also used:</p>
<dl> 
<dt>ribbon =&gt; PEN</dt> 
<dd>The pen used for the ribbon</dd> 
<dt>active =&gt; PEN</dt> 
<dd>The pen attributes used for the active tab on the ribbon</dd> 
<dt>more =&gt; PEN</dt> 
<dd>The pen used for &quot;more&quot; ribbon scroll markers</dd>
</dl>
<p>The following style keys are used:</p>
<dl> 
<dt>more_left =&gt; STRING</dt> 
 
<dt>more_right =&gt; STRING</dt> 
<dd>The text used to indicate that there is more content scrolled to the left or right, respectively, in the ribbon</dd>
</dl> <h2>METHODS</h2> <h3>new</h3>
<p>Instantiate a new tabbed window.</p>
<p>Takes the following named parameters:</p>
<dl> 
<dt>•</dt> 
<dd>tab_position - (optional) location of the tabs, should be one of left, top, right, bottom.</dd>
</dl> <h3>tab_position</h3>
<p>Accessor for the tab position (top, left, right, bottom).</p> <h3>active_tab_index</h3>
<p>Returns the 0-based index of the currently-active tab.</p> <h3>active_tab</h3>
<p>Returns the currently-active tab as a tab object. See below.</p> <h3>active_tab_widget</h3>
<p>Returns the widget in the currently active tab.</p> <h3>add_tab</h3>
<p>Add a new tab to this tabbed widget. Returns an object representing the tab; see &quot;METHODS ON TAB OBJECTS&quot; below.</p>
<p>First parameter is the widget to use.</p>
<p>Remaining form a hash:</p>
<dl> 
<dt>label - label to show on the new tab</dt> 

</dl> <h3>remove_tab</h3>
<p>Remove tab given by 0-based index or tab object.</p> <h3>move_tab</h3>
<p>Move tab given by 0-based index or tab object forward the given number of positions.</p> <h3>activate_tab</h3>
<p>Switch to the given tab; by 0-based index, or object.</p> <h3>next_tab</h3>
<p>Switch to the next tab. This may be bound as a key action.</p> <h3>prev_tab</h3>
<p>Switch to the previous tab. This may be bound as a key action.</p> <h2>METHODS ON TAB OBJECTS</h2>
<p>The following methods may be called on the objects returned by &quot;add_tab&quot; or &quot;active_tab&quot;.</p> <h3>index</h3>
<p>Returns the 0-based index of this tab</p> <h3>widget</h3>
<p>Returns the &quot;Tickit::Widget&quot; contained by this tab</p> <h3>label</h3>
<p>Returns the current label text</p> <h3>set_label</h3>
<p>Set new label text for the tab</p> <h3>is_active</h3>
<p>Returns true if this tab is the currently active one</p> <h3>activate</h3>
<p>Activate this tab</p> <h3>set_on_activated</h3>
<p>Set a callback or method name to invoke when the tab is activated</p> <h3>set_on_deactivated</h3>
<p>Set a callback or method name to invoke when the tab is deactivated</p> <h3>pen</h3>
<p>Returns the &quot;Tickit::Pen&quot; used to draw the label.</p>
<p>Pen observers are no longer registered on the return value; to set a different pen on the tab, use the &quot;set_pen&quot; method instead.</p> <h2>CUSTOM TAB CLASS</h2>
<p>Rather than use the default built-in object class for tab objects, a &quot;Tickit::Widget::Tabbed&quot; or subclass thereof can return objects in another class instead. This is most useful for subclasses of the tabbed widget itself.</p>
<p>To perform this, create a subclass of &quot;Tickit::Widget::Tabbed::Tab&quot;. Since version 0.022 this module is implemented using Object::Pad, so you can rely on having that available for implementing a subclass:</p>

<pre>   use Object::Pad;
   class MyCustomTabClass :isa(Tickit::Widget::Tabbed::Tab);
</pre>
<p>Arrange for this class to be used by the tabbed widget either by passing its name as a constructor argument called &quot;tab_class&quot;, or by overriding a method called &quot;TAB_CLASS&quot;.</p>

<pre>   my $tabbed = Tickit::Widget::Tabbed-&gt;new(
           tab_class =&gt; &quot;MyCustomTabClass&quot;
   );
</pre>
<p>or</p>

<pre>   use constant TAB_CLASS =&gt; &quot;MyCustomTabClass&quot;;
</pre> <h2>CUSTOM RIBBON CLASS</h2>
<p>Rather than use the default built-in object class for the ribbon object, a &quot;Tickit::Widget::Tabbed&quot; or subclass thereof can use an object in another subclass instead. This is most useful for subclasses of the tabbed widget itself.</p>
<p>For more detail, see the documentation in Tickit::Widget::Tabbed::Ribbon.</p> <h2>SEE ALSO</h2>
<ul> <li>Tickit::Widget::Table</li> <li>Tickit::Widget::HBox</li> <li>Tickit::Widget::VBox</li> <li>Tickit::Widget::Tree</li> <li>Tickit::Window</li>
</ul> <h2>AUTHOR</h2>
<p>Tom Molesworth &lt;cpan@entitymodel.com&gt;, Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p> <h2>LICENSE</h2>
<p>Copyright Tom Molesworth 2011; Paul Evans 2014. Licensed under the same terms as Perl itself.</p>
