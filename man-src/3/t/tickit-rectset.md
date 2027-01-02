---
title: "Tickit::RectSet(3)"
name: "tickit-rectset"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit-rectset/"
description: "\"Tickit::RectSet\" – store a set of rectangular regions"
---

<p>&quot;Tickit::RectSet&quot; – store a set of rectangular regions</p> <h2>DESCRIPTION</h2>
<p>Objects in this class store a set of rectangular regions. The object tracks which areas are covered, to ensure that overlaps are avoided, and that neighbouring regions are merged where possible. The order in which they are added is not important.</p>
<p>New regions can be added using the &quot;add&quot; method. The &quot;rects&quot; method returns a list of non-overlapping Tickit::Rect regions, in top-to-bottom, left-to-right order.</p> <h2>CONSTRUCTOR</h2> <h3>new</h3>
<pre>   $rectset = Tickit::RectSet-&gt;new
</pre>
<p>Returns a new &quot;Tickit::RectSet&quot; instance, initially empty.</p> <h2>METHODS</h2> <h3>rects</h3>
<pre>   @rects = $rectset-&gt;rects
</pre>
<p>Returns a list of the covered regions, in order first top to bottom, then left to right.</p> <h3>add</h3>
<pre>   $rectset-&gt;add( $rect )
</pre>
<p>Adds the region covered by $rect to the stored region list.</p> <h3>subtract</h3>
<pre>   $rectset-&gt;subtract( $rect )
</pre>
<p>Removes any covered region that intersects with $rect from the stored region list.</p> <h3>clear</h3>
<pre>   $rectset-&gt;clear
</pre>
<p>Remove all the regions from the set.</p> <h3>intersects</h3>
<pre>   $bool = $rectset-&gt;intersects( $rect )
</pre>
<p>Returns true if $rect intersects with any region in the set.</p> <h3>contains</h3>
<pre>   $bool = $rectset-&gt;contains( $rect )
</pre>
<p>Returns true if $rect is entirely covered by the regions in the set. Note that it may be that the rect requires two or more regions in the set to completely cover it.</p> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
