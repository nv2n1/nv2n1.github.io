---
title: "Tangram::Cursor(3)"
name: "tangram-cursor"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tangram-cursor/"
description: "Tangram::Cursor – traverse a result set"
---

<p>Tangram::Cursor – traverse a result set</p> <h2>SYNOPSIS</h2>
<pre><code>   $cursor = $storage-&gt;cursor($remote, $filter);
   while (my $obj = $cursor-&gt;current())
   {
      # process $obj
      $cursor-&gt;next();
   }
   $cursor-&gt;execute();
   while (my $obj = $cursor-&gt;current())
   {
      # process $obj
      $cursor-&gt;next();
   }</code></pre><h2>DESCRIPTION</h2>
<p>A Cursor makes it possible to iterate over a result set without loading all the objects in memory.</p>
<p>See also the &quot;limit&quot; option to the select method of the Tangram::Storage class.</p> <h2>INSTANCE METHODS</h2> <h3>current</h3>
<pre>   $obj = $cursor-&gt;current();
</pre>
<p>Returns the current object, or <b>undef()</b> if the result set is exhausted.</p> <h3>next</h3>
<pre>   $obj = $cursor-&gt;next();
   @obj = $cursor-&gt;next();
</pre>
<p>Moves to the next object in the result set, if any. Returns the new current object, or <b>undef()</b> if the result set is exhausted. In list context, return all the remaining objects.</p> <h3>execute</h3>
<pre>   $cursor-&gt;execute();
</pre>
<p>Moves the cursor to the first object in the result set, and return it. Note that preparing Cursors is an expensive operation, you should reuse them if possible. <b>execute()</b> allows just that.</p>
<p><b>execute()</b> may be called several times in a row, or on a Cursor that has just been obtained from a Storage, without ill effects.</p> <h3>residue</h3>
<pre>   my @vals = $cursor-&gt;residue();
</pre>
<p>Returns the values of the Expr that were passed to the &quot;retrieve&quot; directive of the <b>Storage::select()</b> or <b>Storage::cursor()</b> statement.</p> <h2>CURSORS AND CONNECTIONS</h2>
<p>Each Cursor opens its own connection to the database.</p> <h2>SEE ALSO</h2>
<p>Tangram::Storage</p>
