---
title: "Pinto::Schema::Result::Distribution(3)"
name: "pinto-schema-result-distribution"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pinto-schema-result-distribution/"
description: "Pinto::Schema::Result::Distribution"
---

<p>Pinto::Schema::Result::Distribution – Represents a distribution archive</p> <h2>VERSION</h2>
<p>version 0.14</p> <h2>NAME</h2>
<p>Pinto::Schema::Result::Distribution</p>  <h2>ACCESSORS</h2> <h3>id</h3>
<pre>  data_type: 'integer'
  is_auto_increment: 1
  is_nullable: 0
</pre> <h3>author</h3>
<pre>  data_type: 'text'
  is_nullable: 0
</pre> <h3>archive</h3>
<pre>  data_type: 'text'
  is_nullable: 0
</pre> <h3>source</h3>
<pre>  data_type: 'text'
  is_nullable: 0
</pre> <h3>mtime</h3>
<pre>  data_type: 'integer'
  is_nullable: 0
</pre> <h3>sha256</h3>
<pre>  data_type: 'text'
  is_nullable: 0
</pre> <h3>md5</h3>
<pre>  data_type: 'text'
  is_nullable: 0
</pre> <h3>metadata</h3>
<pre>  data_type: 'text'
  is_nullable: 0
</pre> <h2>PRIMARY KEY</h2>
<dl> 
<dt>•</dt> 
<dd>&quot;id&quot;</dd>
</dl> <h2>UNIQUE CONSTRAINTS</h2> <h3>&quot;author_archive_unique&quot;</h3>
<ul> <li>&quot;author&quot;</li> <li>&quot;archive&quot;</li>
</ul> <h2>RELATIONS</h2> <h3>packages</h3>
<p>Type: has_many</p>
<p>Related object: Pinto::Schema::Result::Package</p> <h3>prerequisites</h3>
<p>Type: has_many</p>
<p>Related object: Pinto::Schema::Result::Prerequisite</p> <h3>registrations</h3>
<p>Type: has_many</p>
<p>Related object: Pinto::Schema::Result::Registration</p> <h2>Moose ROLES APPLIED</h2>
<dl> 
<dt>•</dt> 
<dd>Pinto::Role::Schema::Result</dd>
</dl> <h2>AUTHOR</h2>
<p>Jeffrey Ryan Thalhammer &lt;jeff@stratopan.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2015 by Jeffrey Ryan Thalhammer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
