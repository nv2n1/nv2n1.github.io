---
title: "Rose::DB::Object::Std::Metadata(3)"
name: "rose-db-object-std-metadata"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rose-db-object-std-metadata/"
description: "Rose::DB::Object::Std::Metadata – Standardized database object metadata."
---

<p>Rose::DB::Object::Std::Metadata – Standardized database object metadata.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Rose::DB::Object::Std::Metadata;
  $meta = Rose::DB::Object::Std::Metadata-&gt;new(class =&gt; 'Product');
  # ...or...
  # $meta = Rose::DB::Object::Std::Metadata-&gt;for_class('Product');
  $meta-&gt;table('products');
  $meta-&gt;columns
  (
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
  );
  $meta-&gt;add_unique_key('name');
  $meta-&gt;foreign_keys
  (
    category =&gt;
    {
      class       =&gt; 'Category',
      key_columns =&gt;
      {
        category_id =&gt; 'id',
      }
    },
  );
  ...</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Rose::DB::Object::Std::Metadata&quot; is a subclass of Rose::DB::Object::Metadata that is designed to serve the needs of Rose::DB::Object::Std objects. See the Rose::DB::Object::Std documentations for information on what differentiates it from Rose::DB::Object.</p>
<p>Only the methods that are overridden are documented here. See the Rose::DB::Object::Metadata documentation for the rest.</p> <h2>OBJECT METHODS</h2>
<dl> 
<dt><b>add_primary_key_column COLUMN</b></dt> 
<dd>This method is an alias for the add_primary_key_columns() method.</dd> 
<dt><b>add_primary_key_columns COLUMNS</b></dt> 
<dd>Since Rose::DB::Object::Std objects must have a single primary key column named &quot;id&quot;, calling this method with a COLUMNS argument of anything other than the column name &quot;id&quot; or a reference to an array containing the column name &quot;id&quot; will cause a fatal error. <p>In general, you do not need to use this method at all since the primary_key_columns() method is hard-coded to always return &quot;id&quot;.</p> </dd> 
<dt><b>initialize [ARGS]</b></dt> 
<dd>This method does the same thing as the Rose::DB::Object::Metadata method of the same name, with one exception. If there is no column named &quot;id&quot; in the list of columns, a scalar primary key column named &quot;id&quot; is added to the column list. Then initialization proceeds as usual.</dd> 
<dt><b>primary_key_columns</b></dt> 
<dd>Always returns the column name &quot;id&quot; (in list context) or a reference to an array containing the column name &quot;id&quot; (in scalar context).</dd>
</dl> <h2>AUTHOR</h2>
<p>John C. Siracusa (siracusa@gmail.com)</p> <h2>LICENSE</h2>
<p>Copyright (c) 2010 by John C. Siracusa. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
