---
title: "Tickit::ContainerWidget(3)"
name: "tickit-containerwidget"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit-containerwidget/"
description: "\"Tickit::ContainerWidget\" – abstract base class for widgets that contain other widgets"
---

<p>&quot;Tickit::ContainerWidget&quot; – abstract base class for widgets that contain other widgets</p> <h2>SYNOPSIS</h2>
<pre><code> TODO</code></pre><h2>DESCRIPTION</h2>
<p>This class acts as an abstract base class for widgets that contain at leaast one other widget object. It provides storage for a hash of &quot;options&quot; associated with each child widget.</p> <h2>STYLE</h2>
<p>The following style tags are used:</p>
<dl> 
<dt>:focus-child</dt> 
<dd>Set whenever a child widget within the container has the input focus.</dd>
</dl> <h2>CONSTRUCTOR</h2> <h3>new</h3>
<pre>   $widget = Tickit::ContainerWidget-&gt;new( %args );
</pre>
<p>Constructs a new &quot;Tickit::ContainerWidget&quot; object. Must be called on a subclass that implements the required methods; see the <b>SUBCLASS METHODS</b> section below.</p> <h2>METHODS</h2> <h3>add</h3>
<pre>   $widget-&gt;add( $child, %opts );
</pre>
<p>Sets the child widget's parent, stores the options for the child, and calls the &quot;children_changed&quot; method. The concrete implementation will have to implement storage of this child widget.</p>
<p>Returns the container $widget itself, for easy chaining.</p> <h3>remove</h3>
<pre>   $widget-&gt;remove( $child_or_index );
</pre>
<p>Removes the child widget's parent, and calls the &quot;children_changed&quot; method. The concrete implementation will have to remove this child from its storage.</p>
<p>Returns the container $widget itself, for easy chaining.</p> <h3>child_opts</h3>
<pre>   %opts = $widget-&gt;child_opts( $child );
   $opts = $widget-&gt;child_opts( $child );
</pre>
<p>Returns the options currently set for the given child as a key/value list in list context, or as a HASH reference in scalar context. The HASH reference in scalar context is the actual hash used to store the options - modifications to it will be preserved.</p> <h3>set_child_opts</h3>
<pre>   $widget-&gt;set_child_opts( $child, %newopts );
</pre>
<p>Sets new options on the given child. Any options whose value is given as &quot;undef&quot; are deleted.</p> <h3>find_child</h3>
<pre>   $child = $widget-&gt;find_child( $how, $other, %args );
</pre>
<p>Returns a child widget. The $how argument determines how this is done, relative to the child widget given by $other:</p>
<dl> 
<dt>first</dt> 
<dd>The first child returned by &quot;children&quot; ($other is ignored)</dd> 
<dt>last</dt> 
<dd>The last child returned by &quot;children&quot; ($other is ignored)</dd> 
<dt>before</dt> 
<dd>The child widget just before $other in the order given by &quot;children&quot;</dd> 
<dt>after</dt> 
<dd>The child widget just after $other in the order given by &quot;children&quot;</dd>
</dl>
<p>Takes the following named arguments:</p>
<dl> 
<dt>where =&gt; CODE</dt> 
<dd>Optional. If defined, gives a filter function to filter the list of children before searching for the required one. Will be invoked once per child, with the child widget set as $_; it should return a boolean value to indicate if that child should be included in the search.</dd>
</dl> <h3>focus_next</h3>
<pre>   $widget-&gt;focus_next( $how, $other );
</pre>
<p>Moves the input focus to the next widget in the widget tree, by searching in the direction given by $how relative to the widget given by $other (which must be an immediate child of $widget).</p>
<p>The direction $how must be one of the following four values:</p>
<dl> 
<dt>first</dt> 
 
<dt>last</dt> 
<dd>Moves focus to the first or last child widget that can take focus. Recurses into child widgets that are themselves containers. $other is ignored.</dd> 
<dt>after</dt> 
 
<dt>before</dt> 
<dd>Moves focus to the next or previous child widget in tree order from the one given by $other. Recurses into child widgets that are themselves containers, and out into parent containers. <p>These searches will wrap around the widget tree; moving &quot;after&quot; the last node in the widget tree will move to the first, and vice versa.</p> </dd>
</dl>
<p>This differs from &quot;find_child&quot; in that it performs a full tree search through the widget tree, considering parents and children. If a &quot;before&quot; or &quot;after&quot; search falls off the end of one node, it will recurse up to its parent and search within the next child, and so on.</p>
<p>Usually this would be used via the widget itself:</p>

<pre>   $self-&gt;parent-&gt;focus_next( $how =&gt; $self );
</pre> <h2>SUBCLASS METHODS</h2> <h3>children</h3>
<pre>   @children = $widget-&gt;children;
</pre>
<p>Required. Should return a list of all the contained child widgets. The order is not specified, but should be in some stable order that makes sense given the layout of the widget's children.</p>
<p>This method is used by &quot;window_lost&quot; to remove the windows from all the child widgets automatically, and by &quot;find_child&quot; to obtain a child relative to another given one.</p> <h3>children_for_focus</h3>
<pre>   @children = $widget-&gt;children_for_focus;
</pre>
<p>Optional. If implemented, this method is called to obtain a list of child widgets to perform a child search on when changing focus using the &quot;focus_next&quot; method. If it is not implemented, the regular &quot;children&quot; method is called instead.</p>
<p>Normally this method shouldn't be used, but it may be useful on container widgets that also display &quot;helper&quot; widgets that should not be considered as part of the main focus set. This method can then exclude them.</p> <h3>children_changed</h3>
<pre>   $widget-&gt;children_changed;
</pre>
<p>Optional. If implemented, this method will be called after any change of the contained child widgets or their options. Typically this will be used to set windows on them by sub-dividing the window of the parent.</p>
<p>If not overridden, the base implementation will call &quot;reshape&quot;.</p> <h3>child_resized</h3>
<pre>   $widget-&gt;child_resized( $child );
</pre>
<p>Optional. If implemented, this method will be called after a child widget changes or may have changed its size requirements. Typically this will be used to adjusts the windows allocated to children.</p>
<p>If not overridden, the base implementation will call &quot;reshape&quot;.</p> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
