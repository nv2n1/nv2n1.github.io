---
title: "Pinto::Schema::Result::Revision(3)"
name: "pinto-schema-result-revision"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pinto-schema-result-revision/"
description: "Pinto::Schema::Result::Revision"
---

<p>Pinto::Schema::Result::Revision – Represents a set of changes to a stack</p> <h2>VERSION</h2>
<p>version 0.14</p> <h2>NAME</h2>
<p>Pinto::Schema::Result::Revision</p>  <h2>ACCESSORS</h2> <h3>id</h3>
<pre>  data_type: 'integer'
  is_auto_increment: 1
  is_nullable: 0
</pre> <h3>uuid</h3>
<pre>  data_type: 'text'
  is_nullable: 0
</pre> <h3>message</h3>
<pre>  data_type: 'text'
  is_nullable: 0
</pre> <h3>username</h3>
<pre>  data_type: 'text'
  is_nullable: 0
</pre> <h3>utc_time</h3>
<pre>  data_type: 'integer'
  is_nullable: 0
</pre> <h3>time_offset</h3>
<pre>  data_type: 'integer'
  is_nullable: 0
</pre> <h3>is_committed</h3>
<pre>  data_type: 'boolean'
  is_nullable: 0
</pre> <h3>has_changes</h3>
<pre>  data_type: 'boolean'
  is_nullable: 0
</pre> <h2>PRIMARY KEY</h2>
<dl> 
<dt>•</dt> 
<dd>&quot;id&quot;</dd>
</dl> <h2>UNIQUE CONSTRAINTS</h2> <h3>&quot;uuid_unique&quot;</h3>
<dl> 
<dt>•</dt> 
<dd>&quot;uuid&quot;</dd>
</dl> <h2>RELATIONS</h2> <h3>ancestry_children</h3>
<p>Type: has_many</p>
<p>Related object: Pinto::Schema::Result::Ancestry</p> <h3>ancestry_parents</h3>
<p>Type: has_many</p>
<p>Related object: Pinto::Schema::Result::Ancestry</p> <h3>registrations</h3>
<p>Type: has_many</p>
<p>Related object: Pinto::Schema::Result::Registration</p> <h3>stacks</h3>
<p>Type: has_many</p>
<p>Related object: Pinto::Schema::Result::Stack</p> <h2>Moose ROLES APPLIED</h2>
<dl> 
<dt>•</dt> 
<dd>Pinto::Role::Schema::Result</dd>
</dl> <h2>AUTHOR</h2>
<p>Jeffrey Ryan Thalhammer &lt;jeff@stratopan.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2015 by Jeffrey Ryan Thalhammer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
