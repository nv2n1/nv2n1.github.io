---
title: "Stone::Cursor(3)"
name: "stone-cursor"
section: "3"
letter: "s"
url: "/docs/linux/man/3-stone-cursor/"
description: "Stone::Cursor – Traverse tags and values of a Stone"
---

<p>Stone::Cursor – Traverse tags and values of a Stone</p> <h2>SYNOPSIS</h2>
<pre><code> use Boulder::Store;
$store = Boulder::Store-&gt;new('./soccer_teams');
 my $stone = $store-&gt;get(28);
 $cursor = $stone-&gt;cursor;
 while (my ($key,$value) = $cursor-&gt;each) {
   print "$value: Go Bluejays!\n" if $key eq 'State' and $value eq 'Katonah';
 }</code></pre><h2>DESCRIPTION</h2>
<p>Boulder::Cursor is a utility class that allows you to create one or more iterators across a Stone object. This is used for traversing large Stone objects in order to identify or modify portions of the record.</p> <h3>CLASS METHODS</h3>
<dl> 
<dt>Boulder::Cursor-&gt;new($stone)</dt> 
<dd>Return a new Boulder::Cursor over the specified Stone object. This will return an error if the object is not a Stone or a descendent. This method is usually not called directly, but rather indirectly via the Stone <b>cursor()</b> method:  <pre>  my $cursor = $stone-&gt;cursor;
    </pre> </dd>
</dl> <h3>OBJECT METHODS</h3>
<dl> 
<dt>$cursor-&gt;<b>each()</b></dt> 
<dd>Iterate over the attached <b>Stone</b>. Each iteration will return a two-valued list consisting of a tag path and a value. The tag path is of a form that can be used with <b></b><b>Stone::index()</b><b></b> (in fact, a cursor is used internally to implement the <b></b><b>Stone::dump()</b><b></b> method. When the end of the <b>Stone</b> is reached, &quot;each()&quot; will return an empty list, after which it will start over again from the beginning. If you attempt to insert or delete from the stone while iterating over it, all attached cursors will reset to the beginnning. <p>For example:</p>  <pre>        $cursor = $s-&gt;cursor;
        while (($key,$value) = $cursor-&gt;each) {
           print &quot;$value: BOW WOW!\n&quot; if $key=~/pet/;           
        }
    </pre> </dd> 
<dt>$cursor-&gt;<b>reset()</b></dt> 
<dd>This resets the cursor back to the beginning of the associated <b>Stone</b>.</dd>
</dl> <h2>AUTHOR</h2>
<p>Lincoln D. Stein &lt;lstein@cshl.org&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright 1997-1999, Cold Spring Harbor Laboratory, Cold Spring Harbor NY. This module can be used and distributed on the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Boulder, Stone</p>
