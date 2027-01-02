---
title: "Tickit::Widget::RadioButton(3)"
name: "tickit-widget-radiobutton"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit-widget-radiobutton/"
description: "\"Tickit::Widget::RadioButton\" – a widget allowing a selection from multiple options"
---

<p>&quot;Tickit::Widget::RadioButton&quot; – a widget allowing a selection from multiple options</p> <h2>SYNOPSIS</h2>
<pre><code>   use Tickit;
   use Tickit::Widget::RadioButton;
   use Tickit::Widget::VBox;
   my $group = Tickit::Widget::RadioButton::Group-&gt;new;
   my $vbox = Tickit::Widget::VBox-&gt;new;
   $vbox-&gt;add( Tickit::Widget::RadioButton-&gt;new(
         caption =&gt; "Radio button $_",
         group   =&gt; $group,
   ) ) for 1 .. 5;
   Tickit-&gt;new( root =&gt; $vbox )-&gt;run;</code></pre><h2>DESCRIPTION</h2>
<p>This class provides a widget which allows a selection of one value from a group of related options. It provides a clickable area and a visual indication of which button in the group is the one currently active. Selecting a new button within a group will unselect the previously-selected one.</p>
<p>This widget is part of an experiment in evolving the design of the Tickit::Style widget integration code, and such is subject to change of details.</p> <h2>STYLE</h2>
<p>The default style pen is used as the widget pen. The following style pen prefixes are also used:</p>
<dl> 
<dt>tick =&gt; PEN</dt> 
<dd>The pen used to render the tick marker</dd>
</dl>
<p>The following style keys are used:</p>
<dl> 
<dt>tick =&gt; STRING</dt> 
<dd>The text used to indicate the active button</dd> 
<dt>spacing =&gt; INT</dt> 
<dd>Number of columns of spacing between the tick mark and the caption text</dd>
</dl>
<p>The following style tags are used:</p>
<dl> 
<dt>:active</dt> 
<dd>Set when this button is the active one of the group.</dd>
</dl>
<p>The following style actions are used:</p>
<dl> 
<dt>activate</dt> 
<dd>The main action to activate the &quot;on_click&quot; handler.</dd>
</dl> <h2>CONSTRUCTOR</h2> <h3>new</h3>
<pre>   $radiobutton = Tickit::Widget::RadioButton-&gt;new( %args );
</pre>
<p>Constructs a new &quot;Tickit::Widget::RadioButton&quot; object.</p>
<p>Takes the following named argmuents</p>
<dl> 
<dt>label =&gt; STRING</dt> 
<dd>The label text to display alongside this button.</dd> 
<dt>group =&gt; Tickit::Widget::RadioButton::Group</dt> 
<dd>Optional. If supplied, the group that the button should belong to. If not supplied, a new group will be constructed that can be accessed using the &quot;group&quot; accessor.</dd> 
<dt>value =&gt; SCALAR</dt> 
<dd>Optional. If supplied, used to set the button's identification value, which is passed to the group's &quot;on_changed&quot; callback.</dd>
</dl> <h2>ACCESSORS</h2> <h3>group</h3>
<pre>   $group = $radiobutton-&gt;group;
</pre>
<p>Returns the &quot;Tickit::Widget::RadioButton::Group&quot; this button belongs to.</p> <h3>label</h3> <h3>set_label</h3>
<pre>   $label = $radiobutton-&gt;label;
   $radiobutton-&gt;set_label( $label );
</pre>
<p>Returns or sets the label text of the button.</p> <h3>on_toggle</h3>
<pre>   $on_toggle = $radiobutton-&gt;on_toggle;
</pre> <h3>set_on_toggle</h3>
<pre>   $radiobutton-&gt;set_on_toggle( $on_toggle );
</pre>
<p>Return or set the CODE reference to be called when the button state is changed.</p>

<pre>   $on_toggle-&gt;( $radiobutton, $active );
</pre>
<p>When the radio tick mark moves from one button to another, the old button is marked unactive before the new one is marked active.</p> <h3>value</h3>
<pre>   $value = $radiobutton-&gt;value;
</pre> <h3>set_value</h3>
<pre>   $radiobutton-&gt;set_value( $value );
</pre>
<p>Return or set the scalar value used to identify the radio button to the group's &quot;on_changed&quot; callback. This can be any scalar value; it is simply stored by the button and not otherwise used.</p> <h2>METHODS</h2> <h3>activate</h3>
<pre>   $radiobutton-&gt;activate;
</pre>
<p>Sets this button as the active member of the group, deactivating the previous one.</p> <h3>is_active</h3>
<pre>   $active = $radiobutton-&gt;is_active;
</pre>
<p>Returns true if this button is the active button of the group.</p> <h2>GROUPS</h2>
<p>Every &quot;Tickit::Widget::RadioButton&quot; belongs to a group. Only one button can be active in a group at any one time. The &quot;group&quot; accessor returns the group the button is a member of. The following methods are available on it.</p>
<p>A group can be explicitly created to pass to a button's constructor, or one will be implicitly created for a button if none is passed.</p> <h3>new</h3>
<pre>   $group = Tickit::Widget::RadioButton::Group-&gt;new;
</pre>
<p>Returns a new group.</p> <h3>active</h3>
<pre>   $radiobutton = $group-&gt;active;
</pre>
<p>Returns the button which is currently active in the group</p> <h3>on_changed</h3>
<pre>   $on_changed = $group-&gt;on_changed;
</pre> <h3>set_on_changed</h3>
<pre>   $group-&gt;set_on_changed( $on_changed );
</pre>
<p>Return or set the CODE reference to be called when the active member of the group changes. This may be more convenient than setting the &quot;on_toggle&quot; callback of each button in the group.</p>
<p>The callback is passed the currently-active button, and its &quot;value&quot;.</p>

<pre>   $on_changed-&gt;( $active, $value );
</pre> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
