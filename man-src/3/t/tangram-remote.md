---
title: "Tangram::Remote(3)"
name: "tangram-remote"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tangram-remote/"
description: "Tangram::Remote – represent persistent objects in client space"
---

<p>Tangram::Remote – represent persistent objects in client space</p> <h2>SYNOPSIS</h2>
<pre><code>   use Tangram;
   $remote = $storage-&gt;remote( $class );
   @remotes = $storage-&gt;remote( @classes );
   ... $remote-&gt;{$field} ...</code></pre><h2>DESCRIPTION</h2>
<p>A Remote object is a client-side representation of an object that resides in a database. It has the same fields as a normal object of the same class - as declared in the Schema associated to the database the Remote was obtained from. The values of the fields are not normal Perl values, but Tangram::Exprs that will be evaluated on the database server side.</p>
<p>Remote objects are somewhat similar to SQL table aliases.</p>
<p>Note that there are no objects which are actually &quot;Tangram::Remote&quot; instances; the objects will be called Tangram::Expr::QueryObject et al.</p>
