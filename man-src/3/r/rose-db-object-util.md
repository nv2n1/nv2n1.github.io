---
title: "Rose::DB::Object::Util(3)"
name: "rose-db-object-util"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rose-db-object-util/"
description: "Rose::DB::Object::Util – Utility functions for use in Rose::DB::Object subclasses and method makers."
---

<p>Rose::DB::Object::Util – Utility functions for use in Rose::DB::Object subclasses and method makers.</p> <h2>SYNOPSIS</h2>
<pre><code>  package MyDBObject;
  use Rose::DB::Object::Util qw(:all);
  use Rose::DB::Object;
  our @ISA = qw(Rose::DB::Object);
  ...
  sub whatever
  {
    my($self) = shift;
    ...
    if(is_loading($self)) 
    {
      ...
      set_state_in_db($self);
    }
    ...
  }</code></pre><h2>DESCRIPTION</h2>
<p>Rose::DB::Object::Util provides functions that are useful for developers who are subclassing Rose::DB::Object or otherwise extending or modifying its behavior.</p>
<p>Rose::DB::Objects have some awareness of their current situation. Certain optimizations rely on this awareness. For example, when loading column values directly from the database, there's no reason to validate the format of the data or immediately &quot;inflate&quot; the values. The is_loading function will tell you when these steps can safely be skipped.</p>
<p>Similarly, it may be useful to set these state characteristics in your code. The &quot;set_sate_*&quot; functions provide that ability.</p> <h2>EXPORTS</h2>
<p>&quot;Rose::DB::Object::Util&quot; does not export any function names by default.</p>
<p>The 'get_state' tag:</p>

<pre>    use Rose::DB::Object::Util qw(:get_state);
</pre>
<p>will cause the following function names to be imported:</p>

<pre>    is_in_db()
    is_loading()
    is_saving()
</pre>
<p>The 'set_state' tag:</p>

<pre>    use Rose::DB::Object::Util qw(:set_state);
</pre>
<p>will cause the following function names to be imported:</p>

<pre>    set_state_in_db()
    set_state_loading()
    set_state_saving()
</pre>
<p>The 'unset_state' tag:</p>

<pre>    use Rose::DB::Object::Util qw(:unset_state);
</pre>
<p>will cause the following function names to be imported:</p>

<pre>    unset_state_in_db()
    unset_state_loading()
    unset_state_saving()
</pre>
<p>the 'state' tag:</p>

<pre>    use Rose::DB::Object::Util qw(:unset_state);
</pre>
<p>will cause the following function names to be imported:</p>

<pre>    is_in_db()
    is_loading()
    is_saving()
    set_state_in_db()
    set_state_loading()
    set_state_saving()
    unset_state_in_db()
    unset_state_loading()
    unset_state_saving()
</pre>
<p>The 'columns' tag:</p>

<pre>    use Rose::DB::Object::Util qw(:columns);
</pre>
<p>will cause the following function names to be imported:</p>

<pre>    get_column_value_modified()
    set_column_value_modified()
    unset_column_value_modified()
    modified_column_names()
    has_modified_columns()
</pre>
<p>The 'children' tag:</p>

<pre>    use Rose::DB::Object::Util qw(:children);
</pre>
<p>will cause the following function names to be imported:</p>

<pre>    has_loaded_related()
    has_modified_children()
</pre>
<p>The 'all' tag:</p>

<pre>    use Rose::DB::Object::Util qw(:all);
</pre>
<p>will cause the following function names to be imported:</p>

<pre>    is_in_db()
    is_loading()
    is_saving()
    set_state_in_db()
    set_state_loading()
    set_state_saving()
    unset_state_in_db()
    unset_state_loading()
    unset_state_saving()
    get_column_value_modified()
    set_column_value_modified()
    unset_column_value_modified()
    modified_column_names()
    has_modified_columns()
    has_loaded_related()
    has_modified_children()
</pre> <h2>FUNCTIONS</h2>
<dl> 
<dt><b>get_column_value_modified OBJECT, COLUMN</b></dt> 
<dd>Returns true if the column named COLUMN in OBJECT is modified, false otherwise.</dd> 
<dt><b>has_loaded_related [ OBJECT, NAME | PARAMS ]</b></dt> 
<dd>Given an OBJECT and a foreign key or relationship name, return true if one or more related objects have been loaded into OBJECT, false otherwise. <p>If the name is passed as a plain string NAME, then a foreign key with that name is looked up. If no such foreign key exists, then a relationship with that name is looked up. If no such relationship or foreign key exists, a fatal error will occur. Example:</p>  <pre>    has_loaded_related($object, 'bar');
    </pre> <p>It's generally not a good idea to add a foreign key and a relationship with the same name, but it is technically possible. To specify the domain of the name, pass the name as the value of a &quot;foreign_key&quot; or &quot;relationship&quot; parameter. You must also pass the object as the value of the &quot;object&quot; parameter. Example:</p>  <pre>    has_loaded_related(object =&gt; $object, foreign_key =&gt; 'bar');
    has_loaded_related(object =&gt; $object, relationship =&gt; 'bar');
    </pre> </dd> 
<dt><b>has_modified_children OBJECT</b></dt> 
<dd>Returns true if OBJECT has_loaded_related objects, at least one of which has_modified_columns or has_modified_children, false otherwise.</dd> 
<dt><b>has_modified_columns OBJECT</b></dt> 
<dd>Returns true if OBJECT has any modified columns, false otherwise.</dd> 
<dt><b>is_in_db OBJECT</b></dt> 
<dd>Given the Rose::DB::Object-derived object OBJECT, returns true if the object was loaded from, or has ever been saved into, the database, or false if it has not.</dd> 
<dt><b>is_loading OBJECT</b></dt> 
<dd>Given the Rose::DB::Object-derived object OBJECT, returns true if the object is currently being loaded, false otherwise.</dd> 
<dt><b>is_saving OBJECT</b></dt> 
<dd>Given the Rose::DB::Object-derived object OBJECT, returns true if the object is currently being saved, false otherwise.</dd> 
<dt><b>modified_column_names OBJECT</b></dt> 
<dd>Returns a list containing the names of all the modified columns in OBJECT.</dd> 
<dt><b>set_column_value_modified OBJECT, COLUMN</b></dt> 
<dd>Mark the column named COLUMN in OBJECT as modified.</dd> 
<dt><b>unset_column_value_modified OBJECT, COLUMN</b></dt> 
<dd>Clear the modified mark, if any, on the column named COLUMN in OBJECT.</dd> 
<dt><b>set_state_in_db OBJECT</b></dt> 
<dd>Mark the Rose::DB::Object-derived object OBJECT as having been loaded from or saved into the database at some point in the past.</dd> 
<dt><b>set_state_loading OBJECT</b></dt> 
<dd>Indicate that the Rose::DB::Object-derived object OBJECT is currently being loaded from the database.</dd> 
<dt><b>set_state_saving OBJECT</b></dt> 
<dd>Indicate that the Rose::DB::Object-derived object OBJECT is currently being saved into the database.</dd> 
<dt><b>unset_state_in_db OBJECT</b></dt> 
<dd>Mark the Rose::DB::Object-derived object OBJECT as <b>not</b> having been loaded from or saved into the database at some point in the past.</dd> 
<dt><b>unset_state_loading OBJECT</b></dt> 
<dd>Indicate that the Rose::DB::Object-derived object OBJECT is <b>not</b> currently being loaded from the database.</dd> 
<dt><b>unset_state_saving OBJECT</b></dt> 
<dd>Indicate that the Rose::DB::Object-derived object OBJECT is <b>not</b> currently being saved into the database.</dd>
</dl> <h2>AUTHOR</h2>
<p>John C. Siracusa (siracusa@gmail.com)</p> <h2>LICENSE</h2>
<p>Copyright (c) 2010 by John C. Siracusa. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
