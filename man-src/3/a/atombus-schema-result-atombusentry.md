---
title: "AtomBus::Schema::Result::AtomBusEntry(3)"
name: "atombus-schema-result-atombusentry"
section: "3"
letter: "a"
url: "/docs/linux/man/3-atombus-schema-result-atombusentry/"
description: "AtomBus::Schema::Result::AtomBusEntry"
---

<p>AtomBus::Schema::Result::AtomBusEntry</p> <h2>VERSION</h2>
<p>version 1.0405</p> <h2>NAME</h2>
<p>AtomBus::Schema::Result::AtomBusEntry</p> <h2>ACCESSORS</h2> <h3>order_id</h3>
<pre>  data_type: 'integer'
  is_nullable: 0
  is_auto_increment: 1
</pre> <h3>id</h3>
<pre>  data_type: 'varchar'
  is_nullable: 0
  size: 100
</pre> <h3>feed_title</h3>
<pre>  data_type: 'varchar'
  is_foreign_key: 1
  is_nullable: 0
  size: 255
</pre> <h3>title</h3>
<pre>  data_type: 'text'
  is_nullable: 0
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
</pre> <h3>content</h3>
<pre>  data_type: 'text'
  is_nullable: 0
</pre> <h2>RELATIONS</h2> <h3>feed_title</h3>
<p>Type: belongs_to</p>
<p>Related object: AtomBus::Schema::Result::AtomBusFeed</p> <h2>AUTHOR</h2>
<p>Naveed Massjouni &lt;naveedm9@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2010 by Naveed Massjouni.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
