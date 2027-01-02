---
title: "Pinto::Schema::Result::Prerequisite(3)"
name: "pinto-schema-result-prerequisite"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pinto-schema-result-prerequisite/"
description: "Pinto::Schema::Result::Prerequisite"
---

<p>Pinto::Schema::Result::Prerequisite – Represents a Distribution -&gt; Package dependency</p> <h2>VERSION</h2>
<p>version 0.14</p> <h2>NAME</h2>
<p>Pinto::Schema::Result::Prerequisite</p>  <h2>ACCESSORS</h2> <h3>id</h3>
<pre>  data_type: 'integer'
  is_auto_increment: 1
  is_nullable: 0
</pre> <h3>phase</h3>
<pre>  data_type: 'text'
  is_nullable: 0
</pre> <h3>distribution</h3>
<pre>  data_type: 'integer'
  is_foreign_key: 1
  is_nullable: 0
</pre> <h3>package_name</h3>
<pre>  data_type: 'text'
  is_nullable: 0
</pre> <h3>package_version</h3>
<pre>  data_type: 'text'
  is_nullable: 0
</pre> <h2>PRIMARY KEY</h2>
<dl> 
<dt>•</dt> 
<dd>&quot;id&quot;</dd>
</dl> <h2>UNIQUE CONSTRAINTS</h2> <h3>&quot;distribution_phase_package_name_unique&quot;</h3>
<ul> <li>&quot;distribution&quot;</li> <li>&quot;phase&quot;</li> <li>&quot;package_name&quot;</li>
</ul> <h2>RELATIONS</h2> <h3>distribution</h3>
<p>Type: belongs_to</p>
<p>Related object: Pinto::Schema::Result::Distribution</p> <h2>Moose ROLES APPLIED</h2>
<dl> 
<dt>•</dt> 
<dd>Pinto::Role::Schema::Result</dd>
</dl> <h2>AUTHOR</h2>
<p>Jeffrey Ryan Thalhammer &lt;jeff@stratopan.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2015 by Jeffrey Ryan Thalhammer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
