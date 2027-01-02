---
title: "DBIx::Class::Factory::Fields(3)"
name: "dbix-class-factory-fields"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-factory-fields/"
description: "DBIx::Class::Factory::Fields – fields for DBIx::Class::Factory class"
---

<p>DBIx::Class::Factory::Fields – fields for DBIx::Class::Factory class</p> <h2>DESCRIPTION</h2>
<p>Every callback used in DBIx::Class::Factory gets a &quot;DBIx::Class::Factory::Fields&quot; instance as an argument.</p> <h2>METHODS</h2>
<dl> 
<dt><b>new</b></dt> 
<dd>Constructor. You shouldn't call it explicitly.</dd> 
<dt><b>all</b></dt> 
<dd>Returns hashref with all fields that are not excluded</dd> 
<dt><b>get</b></dt> 
<dd>Get the value of the field.  <pre>    $fields-&gt;get('name');
    </pre> </dd>
</dl> <h2>AUTHOR</h2>
<p>Vadim Pushtaev, &quot;pushtaev@cpan.org&quot;</p> <h2>BUGS AND FEATURES</h2>
<p>Bugs are possible, feature requests are welcome. Write me as soon as possible.</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2015 Vadim Pushtaev.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
