---
title: "Pinto::Schema::Result::Registration(3)"
name: "pinto-schema-result-registration"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pinto-schema-result-registration/"
description: "Pinto::Schema::Result::Registration"
---

<p>Pinto::Schema::Result::Registration – Represents the relationship between a Package and a Stack</p> <h2>VERSION</h2>
<p>version 0.14</p> <h2>NAME</h2>
<p>Pinto::Schema::Result::Registration</p>  <h2>ACCESSORS</h2> <h3>id</h3>
<pre>  data_type: 'integer'
  is_auto_increment: 1
  is_nullable: 0
</pre> <h3>revision</h3>
<pre>  data_type: 'integer'
  is_foreign_key: 1
  is_nullable: 0
</pre> <h3>package_name</h3>
<pre>  data_type: 'text'
  is_nullable: 0
</pre> <h3>package</h3>
<pre>  data_type: 'integer'
  is_foreign_key: 1
  is_nullable: 0
</pre> <h3>distribution</h3>
<pre>  data_type: 'integer'
  is_foreign_key: 1
  is_nullable: 0
</pre> <h3>is_pinned</h3>
<pre>  data_type: 'boolean'
  is_nullable: 0
</pre> <h2>PRIMARY KEY</h2>
<dl> 
<dt>•</dt> 
<dd>&quot;id&quot;</dd>
</dl> <h2>UNIQUE CONSTRAINTS</h2> <h3>&quot;revision_package_name_unique&quot;</h3>
<ul> <li>&quot;revision&quot;</li> <li>&quot;package_name&quot;</li>
</ul> <h2>RELATIONS</h2> <h3>distribution</h3>
<p>Type: belongs_to</p>
<p>Related object: Pinto::Schema::Result::Distribution</p> <h3>package</h3>
<p>Type: belongs_to</p>
<p>Related object: Pinto::Schema::Result::Package</p> <h3>revision</h3>
<p>Type: belongs_to</p>
<p>Related object: Pinto::Schema::Result::Revision</p> <h2>Moose ROLES APPLIED</h2>
<dl> 
<dt>•</dt> 
<dd>Pinto::Role::Schema::Result</dd>
</dl> <h2>AUTHOR</h2>
<p>Jeffrey Ryan Thalhammer &lt;jeff@stratopan.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2015 by Jeffrey Ryan Thalhammer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
