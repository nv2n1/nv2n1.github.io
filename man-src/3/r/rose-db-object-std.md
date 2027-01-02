---
title: "Rose::DB::Object::Std(3)"
name: "rose-db-object-std"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rose-db-object-std/"
description: "Rose::DB::Object::Std – Standardized object representation of a single row in a database table."
---

<p>Rose::DB::Object::Std – Standardized object representation of a single row in a database table.</p> <h2>SYNOPSIS</h2>
<pre><code>  package Category;
  use base 'Rose::DB::Object::Std';
  __PACKAGE__-&gt;meta-&gt;setup
  (
    table =&gt; 'categories',
    columns =&gt;
    [
      id          =&gt; { type =&gt; 'int', primary_key =&gt; 1 },
      name        =&gt; { type =&gt; 'varchar', length =&gt; 255 },
      description =&gt; { type =&gt; 'text' },
    ],
    unique_key =&gt; 'name',
  );
  ...
  package Product;
  use base 'Rose::DB::Object::Std';
  __PACKAGE__-&gt;meta-&gt;setup
  (
    table =&gt; 'products',
    columns =&gt;
    [
      id          =&gt; { type =&gt; 'int', primary_key =&gt; 1 },
      name        =&gt; { type =&gt; 'varchar', length =&gt; 255 },
      description =&gt; { type =&gt; 'text' },
      category_id =&gt; { type =&gt; 'int' },
      status =&gt; 
      {
        type      =&gt; 'varchar', 
        check_in  =&gt; [ 'active', 'inactive' ],
        default   =&gt; 'inactive',
      },
      start_date  =&gt; { type =&gt; 'datetime' },
      end_date    =&gt; { type =&gt; 'datetime' },
      date_created     =&gt; { type =&gt; 'timestamp', default =&gt; 'now' },  
      last_modified    =&gt; { type =&gt; 'timestamp', default =&gt; 'now' },
    ],
    unique_key =&gt; 'name',
    foreign_keys =&gt;
    [
      category =&gt;
      {
        class       =&gt; 'Category',
        key_columns =&gt; { category_id =&gt; 'id' },
      },
    ],
  );
  ...
  $product = Product-&gt;new(name        =&gt; 'GameCube',
                          status      =&gt; 'active',
                          start_date  =&gt; '11/5/2001',
                          end_date    =&gt; '12/1/2007',
                          category_id =&gt; 5);
  $product-&gt;save or die $product-&gt;error;
  $id = $product-&gt;id; # auto-generated on save
  ...
  $product = Product-&gt;new(id =&gt; $id);
  $product-&gt;load or die $product-&gt;error;
  print $product-&gt;category-&gt;name;
  $product-&gt;end_date-&gt;add(days =&gt; 45);
  $product-&gt;save or die $product-&gt;error;
  ...</code></pre><h2>DESCRIPTION</h2>
<p>Rose::DB::Object::Std is a subclass of Rose::DB::Object that imposes a few more constraints on the tables it fronts. In addition to the constraints described in the Rose::DB::Object documentation, tables fronted by Rose::DB::Object::Std objects must also fulfill the following requirements:</p>
<ul> <li>The table must have a single primary key column named &quot;id&quot;</li> <li>The value of the &quot;id&quot; column must be auto-generated if absent.</li>
</ul>
<p>Different databases provide for auto-generated column values in different ways. Some provide a native &quot;auto-increment&quot; or &quot;serial&quot; data type, others use sequences behind the scenes.</p>
<p>Rose::DB::Object::Std (in cooperation with Rose::DB and Rose::DB::Object::Std::Metadata) attempts to hide these details from you. All you have to do is omit the value for the primary key entirely. After the object is save()ed, you can retrieve the auto-selected primary key by calling the id() method.</p>
<p>You do have to correctly define the &quot;id&quot; column in the database, however. Here are examples of primary key column definitions that provide auto-generated values, one for each of the databases supported by Rose::DB.</p>
<ul> <li>PostgreSQL  <pre>    CREATE TABLE mytable
    (
      id   SERIAL NOT NULL PRIMARY KEY,
      ...
    );
    </pre> </li> <li>MySQL  <pre>    CREATE TABLE mytable
    (
      id   INT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
      ...
    );
    </pre> </li> <li>Informix  <pre>    CREATE TABLE mytable
    (
      id   SERIAL NOT NULL PRIMARY KEY,
      ...
    );
    </pre> </li>
</ul>
<p>Other data definitions are possible, of course, but the three definitions above are used in the Rose::DB::Object::Std test suite and are therefore guaranteed to work. If you have success with alternative approaches, patches and/or new tests are welcome.</p>
<p>To achieve much of this functionality, Rose::DB::Object::Std uses Rose::DB::Object::Std::Metadata objects. The meta() method will create these form you. You should not need to do anything special if you use the idiomatic approach to defining metadata as shown in the synopsis.</p> <h2>METHODS</h2>
<p>Only the methods that are overridden are documented here. See the Rose::DB::Object documentation for the rest.</p>
<dl> 
<dt><b>meta</b></dt> 
<dd>Returns the Rose::DB::Object::Std::Metadata object associated with this class. This object describes the database table whose rows are fronted by this class: the name of the table, its columns, unique keys, foreign keys, etc. See the Rose::DB::Object::Std::Metadata documentation for more information. <p>This can be used as both a class method and an object method.</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>John C. Siracusa (siracusa@gmail.com)</p> <h2>LICENSE</h2>
<p>Copyright (c) 2010 by John C. Siracusa. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
