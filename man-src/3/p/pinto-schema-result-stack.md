---
title: "Pinto::Schema::Result::Stack(3)"
name: "pinto-schema-result-stack"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pinto-schema-result-stack/"
description: "Pinto::Schema::Result::Stack"
---

<p>Pinto::Schema::Result::Stack – Represents a named set of Packages</p> <h2>VERSION</h2>
<p>version 0.14</p> <h2>METHODS</h2> <h3>get_distribution( target =&gt; $target )</h3>
<p>Given a Pinto::Target::Package, returns the Pinto::Schema::Result::Distribution which contains the package with the same name as the target <b>and the same or higher</b> <b>version as the target</b>. Returns nothing if no such distribution is found in this stack.</p>
<p>Given a Pinto::Target::Distribution, returns the Pinto::Schema::Result::Distribution from this stack with the same author id and archive attributes as the target. Returns nothing if no such distribution is found in this stack.</p>
<p>You can also pass a &quot;cache&quot; argument that must be a reference to a hash. It will be used to cache results so that repeated calls to &quot;get_distribution&quot; require fewer trips to the database. It is up to you to decide when to expire the cache.</p> <h2>NAME</h2>
<p>Pinto::Schema::Result::Stack</p>  <h2>ACCESSORS</h2> <h3>id</h3>
<pre>  data_type: 'integer'
  is_auto_increment: 1
  is_nullable: 0
</pre> <h3>name</h3>
<pre>  data_type: 'text'
  is_nullable: 0
</pre> <h3>is_default</h3>
<pre>  data_type: 'boolean'
  is_nullable: 0
</pre> <h3>is_locked</h3>
<pre>  data_type: 'boolean'
  is_nullable: 0
</pre> <h3>properties</h3>
<pre>  data_type: 'text'
  is_nullable: 0
</pre> <h3>head</h3>
<pre>  data_type: 'integer'
  is_foreign_key: 1
  is_nullable: 0
</pre> <h2>PRIMARY KEY</h2>
<dl> 
<dt>•</dt> 
<dd>&quot;id&quot;</dd>
</dl> <h2>UNIQUE CONSTRAINTS</h2> <h3>&quot;name_unique&quot;</h3>
<dl> 
<dt>•</dt> 
<dd>&quot;name&quot;</dd>
</dl> <h2>RELATIONS</h2> <h3>head</h3>
<p>Type: belongs_to</p>
<p>Related object: Pinto::Schema::Result::Revision</p> <h2>Moose ROLES APPLIED</h2>
<dl> 
<dt>•</dt> 
<dd>Pinto::Role::Schema::Result</dd>
</dl> <h2>AUTHOR</h2>
<p>Jeffrey Ryan Thalhammer &lt;jeff@stratopan.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2015 by Jeffrey Ryan Thalhammer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
