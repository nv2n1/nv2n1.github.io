---
title: "Tickit::Widget::CheckButton(3)"
name: "tickit-widget-checkbutton"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit-widget-checkbutton/"
description: "\"Tickit::Widget::CheckButton\" – a widget allowing a toggle true/false option"
---

<p>&quot;Tickit::Widget::CheckButton&quot; – a widget allowing a toggle true/false option</p> <h2>SYNOPSIS</h2>
<pre><code>   use Tickit;
   use Tickit::Widget::CheckButton;
   use Tickit::Widget::VBox;
   my $vbox = Tickit::Widget::VBox-&gt;new;
   $vbox-&gt;add( Tickit::Widget::CheckButton-&gt;new(
         label =&gt; "Check button $_",
   ) ) for 1 .. 5;
   Tickit-&gt;new( root =&gt; $vbox )-&gt;run;</code></pre><h2>DESCRIPTION</h2>
<p>This class provides a widget which allows a true/false selection. It displays a clickable indication of status and a caption. Clicking on the status or caption inverts the status of the widget.</p>
<p>This widget is part of an experiment in evolving the design of the Tickit::Style widget integration code, and such is subject to change of details.</p> <h2>STYLE</h2>
<p>The default style pen is used as the widget pen. The following style pen prefixes are also used:</p>
<dl> 
<dt>check =&gt; PEN</dt> 
<dd>The pen used to render the check marker</dd>
</dl>
<p>The following style keys are used:</p>
<dl> 
<dt>check =&gt; STRING</dt> 
<dd>The text used to indicate the active status</dd> 
<dt>spacing =&gt; INT</dt> 
<dd>Number of columns of spacing between the check mark and the caption text</dd>
</dl>
<p>The following style tags are used:</p>
<dl> 
<dt>:active</dt> 
<dd>Set when this button's status is true</dd>
</dl>
<p>The following style actions are used:</p>
<dl> 
<dt>toggle</dt> 
<dd>The main action to activate the &quot;on_click&quot; handler.</dd>
</dl> <h2>CONSTRUCTOR</h2> <h3>new</h3>
<pre>   $checkbutton = Tickit::Widget::CheckButton-&gt;new( %args );
</pre>
<p>Constructs a new &quot;Tickit::Widget::CheckButton&quot; object.</p>
<p>Takes the following named argmuents</p>
<dl> 
<dt>label =&gt; STRING</dt> 
<dd>The label text to display alongside this button.</dd> 
<dt>on_toggle =&gt; CODE</dt> 
<dd>Optional. Callback function to invoke when the check state is changed.</dd>
</dl> <h2>ACCESSORS</h2> <h3>label</h3> <h3>set_label</h3>
<pre>   $label = $checkbutton-&gt;label;
   $checkbutton-&gt;set_label( $label );
</pre>
<p>Returns or sets the label text of the button.</p> <h3>on_toggle</h3>
<pre>   $on_toggle = $checkbutton-&gt;on_toggle;
</pre> <h3>set_on_toggle</h3>
<pre>   $checkbutton-&gt;set_on_toggle( $on_toggle );
</pre>
<p>Return or set the CODE reference to be called when the button state is changed.</p>

<pre>   $on_toggle-&gt;( $checkbutton, $active );
</pre> <h2>METHODS</h2> <h3>activate</h3>
<pre>   $checkbutton-&gt;activate;
</pre>
<p>Sets this button's active state to true.</p> <h3>deactivate</h3>
<pre>   $checkbutton-&gt;deactivate;
</pre>
<p>Sets this button's active state to false.</p> <h3>is_active</h3>
<pre>   $active = $checkbutton-&gt;is_active;
</pre>
<p>Returns this button's active state.</p> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
