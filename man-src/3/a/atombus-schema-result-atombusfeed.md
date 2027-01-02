---
title: "AtomBus::Schema::Result::AtomBusFeed(3)"
name: "atombus-schema-result-atombusfeed"
section: "3"
letter: "a"
url: "/docs/linux/man/3-atombus-schema-result-atombusfeed/"
description: "AtomBus::Schema::Result::AtomBusFeed"
---

<p>AtomBus::Schema::Result::AtomBusFeed</p> <h2>VERSION</h2>
<p>version 1.0405</p> <h2>NAME</h2>
<p>AtomBus::Schema::Result::AtomBusFeed</p> <h2>ACCESSORS</h2> <h3>id</h3>
<pre>  data_type: 'varchar'
  is_nullable: 0
  size: 100
</pre> <h3>title</h3>
<pre>  data_type: 'varchar'
  is_nullable: 0
  size: 255
</pre> <h3>author_name</h3>
<pre>  data_type: 'varchar'
  is_nullable: 1
  size: 255
</pre> <h3>author_email</h3>
<pre>  data_type: 'varchar'
  is_nullable: 1
  size: 255
</pre> <h3>updated</h3>
<pre>  data_type: 'varchar'
  is_nullable: 0
  size: 100
</pre> <h2>RELATIONS</h2> <h3>atombus_entries</h3>
<p>Type: has_many</p>
<p>Related object: AtomBus::Schema::Result::AtomBusEntry</p> <h2>AUTHOR</h2>
<p>Naveed Massjouni &lt;naveedm9@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2010 by Naveed Massjouni.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
