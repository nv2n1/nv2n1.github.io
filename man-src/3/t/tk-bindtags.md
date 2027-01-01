---
title: "Tk::bindtags(3)"
name: "tk-bindtags"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk-bindtags/"
description: "Tk::bindtags – Determine which bindings apply to a window, and order of evaluation"
---

<p>Tk::bindtags – Determine which bindings apply to a window, and order of evaluation</p> <h2>SYNOPSIS</h2>
<pre><code>$widget-&gt;bindtags([tagList]);
@tags = $widget-&gt;bindtags;</code></pre><h2>DESCRIPTION</h2>
<p>When a binding is created with the <b>bind</b> command, it is associated either with a particular window such as <i>$widget</i><i></i>, a class name such as <b>Tk::Button</b>, the keyword <b>all</b>, or any other string. All of these forms are called <i>binding tags</i>. Each window has a list of binding tags that determine how events are processed for the window. When an event occurs in a window, it is applied to each of the window's tags in order: for each tag, the most specific binding that matches the given tag and event is executed. See the Tk::bind documentation for more information on the matching process.</p>
<p>By default, each window has four binding tags consisting of the the window's class name, name of the window, the name of the window's nearest toplevel ancestor, and <b>all</b>, in that order. Toplevel windows have only three tags by default, since the toplevel name is the same as that of the window.</p>
<p>Note that this order is <i>different</i> from order used by Tcl/Tk. Tcl/Tk has the window ahead of the class name in the binding order. This is because Tcl is procedural rather than object oriented and the normal way for Tcl/Tk applications to override class bindings is with an instance binding. However, with perl/Tk the normal way to override a class binding is to derive a class. The perl/Tk order causes instance bindings to execute after the class binding, and so instance bind callbacks can make use of state changes (e.g. changes to the selection) than the class bindings have made.</p>
<p>The <b>bindtags</b> command allows the binding tags for a window to be read and modified.</p>
<p>If <i>$widget</i><i></i>-&gt;<b>bindtags</b> is invoked without an argument, then the current set of binding tags for $widget is returned as a list. If the <i>tagList</i> argument is specified to <b>bindtags</b>, then it must be a reference to and array; the tags for $widget are changed to the elements of the array. (A reference to an anonymous array can be created by enclosin the elements in <b>[ ]</b>.) The elements of <i>tagList</i> may be arbitrary strings or widget objects, if no window exists for an object at the time an event is processed, then the tag is ignored for that event. The order of the elements in <i>tagList</i> determines the order in which binding callbacks are executed in response to events. For example, the command</p>

<pre> $b-&gt;bindtags([$b,ref($b),$b-&gt;toplevel,'all'])
</pre>
<p>applies the Tcl/Tk binding order which binding callbacks will be evaluated for a button (say) <b>$b</b><b></b> so that <b></b><b>$b</b><b></b>'s instance bindings are invoked first, following by bindings for <b></b><b>$b</b><b></b>'s class, followed by bindings for <b></b><b>$b</b><b></b>'s toplevel, followed by '<b>all</b>' bindings.</p>
<p>If <i>tagList</i> is an empty list i.e. <b>[]</b>, then the binding tags for $widget are returned to the perl/Tk default state described above.</p>
<p>The <b>bindtags</b> command may be used to introduce arbitrary additional binding tags for a window, or to remove standard tags. For example, the command</p>

<pre> $b-&gt;bindtags(['TrickyButton',$b-&gt;toplevel,'all'])
</pre>
<p>replaces the (say) <b>Tk::Button</b> tag for <b>$b</b><b></b> with <b>TrickyButton</b>. This means that the default widget bindings for buttons, which are associated with the <b>Tk::Button</b> tag, will no longer apply to <b></b><b>$b</b><b></b>, but any bindings associated with <b>TrickyButton</b> (perhaps some new button behavior) will apply.</p> <h2>BUGS</h2>
<p>The current mapping of the 'native' Tk behaviour of this method i.e. returning a list but only accepting a reference to an array is counter intuitive. The perl/Tk interface may be tidied up, returning a list is sensible so, most likely fix will be to allow a list to be passed to <i>set</i> the bindtags.</p> <h2>SEE ALSO</h2>
<p>Tk::bind Tk::callbacks</p> <h2>KEYWORDS</h2>
<p>binding, event, tag</p>
