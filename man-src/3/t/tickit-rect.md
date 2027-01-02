---
title: "Tickit::Rect(3)"
name: "tickit-rect"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit-rect/"
description: "\"Tickit::Rect\" – a lightweight data structure representing a rectangle"
---

<p>&quot;Tickit::Rect&quot; – a lightweight data structure representing a rectangle</p> <h2>SYNOPSIS</h2>
<pre><code> use Tickit::Rect;
 my $rect = Tickit::Rect-&gt;new(
    top =&gt; 0, left =&gt; 5, lines =&gt; 3, cols =&gt; 10
 );</code></pre><h2>DESCRIPTION</h2>
<p>Objects in this class represent a rectangle, by storing the top left corner coordinate and the size in lines and columns. This data structure is purely abstract and not tied to a particular window or coordinate system. It exists simply as a convenient data store containing some useful utility methods.</p> <h2>CONSTRUCTORS</h2> <h3>new</h3>
<pre>   $rect = Tickit::Rect-&gt;new( %args )
</pre>
<p>Construct a new rectangle of the given geometry, given by &quot;top&quot;, &quot;left&quot; and either &quot;lines&quot; and &quot;cols&quot;, or &quot;bottom&quot; and &quot;right&quot;.</p>

<pre>   $rect = Tickit::Rect-&gt;new( $str )
</pre>
<p>If given a single string, this will be parsed in the form</p>

<pre> (left,top)..(right,bottom)
</pre> <h3>intersect</h3>
<pre>   $rect = $existing_rect-&gt;intersect( $other_rect )
</pre>
<p>If there is an intersection between the given rectangles, return it. If not, return &quot;undef&quot;.</p> <h3>translate</h3>
<pre>   $rect = $existing_rect-&gt;translate( $downward, $rightward )
</pre>
<p>Returns a new rectangle of the same size as the given one, moved down and to the right by the given argmuents (which may be negative)</p> <h2>ACCESSORS</h2> <h3>top</h3> <h3>left</h3> <h3>bottom</h3> <h3>right</h3>
<pre>   $top = $rect-&gt;top
   $left = $rect-&gt;left
   $bottom = $rect-&gt;bottom
   $right = $rect-&gt;right
</pre>
<p>Return the edge boundaries of the rectangle.</p> <h3>lines</h3> <h3>cols</h3>
<pre>   $lines = $rect-&gt;lines
   $cols = $rect-&gt;cols
</pre>
<p>Return the size of the rectangle.</p> <h3>linerange</h3>
<pre>   @lines = $rect-&gt;linerange( $min, $max )
</pre>
<p>A convenient shortcut to generate the list of lines covered that are within the given bounds (either bound may be given as &quot;undef&quot;). Without bounds, equivalent to:</p>

<pre>   $rect-&gt;top .. $rect-&gt;bottom - 1
</pre> <h2>METHODS</h2> <h3>equals</h3>
<pre>   $bool = $rect-&gt;equals( $other )
   $bool = ( $rect == $other )
</pre>
<p>Returns true if $other represents the same area as $rect. This method overloads the numerical equality operator (&quot;==&quot;).</p> <h3>contains</h3>
<pre>   $bool = $rect-&gt;contains( $other )
</pre>
<p>Returns true if $other is entirely contained within the bounds of $rect.</p> <h3>intersects</h3>
<pre>   $bool = $rect-&gt;intersects( $other )
</pre>
<p>Returns true if $other and $rect intersect at all, even if they overlap.</p> <h3>add</h3>
<pre>   @r = $rect-&gt;add( $other )
</pre>
<p>Returns a list of the non-overlapping regions covered by either $rect or $other.</p>
<p>In the trivial case that the two given rectangles do not touch, the result will simply be a list of the two initial rectangles. Otherwise a list of newly-constructed rectangles will be returned that covers the same area as the original two. This list will contain anywhere between 1 and 3 rectangles.</p> <h3>subtract</h3>
<pre>   @r = $rect-&gt;subtract( $other )
</pre>
<p>Returns a list of the non-overlapping regions covered by $rect but not by $other.</p>
<p>In the trivial case that $other completely covers $rect then the empty list is returned. In the trivial case that $other and $rect do not intersect then a list containing $rect is returned. Otherwise, a list of newly-constructed rectangles will be returned that covers the required area. This list will contain anywhere between 1 and 4 rectangles.</p> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
