---
title: "Rose::DB::Object::Iterator(3)"
name: "rose-db-object-iterator"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rose-db-object-iterator/"
description: "Rose::DB::Object::Iterator – Iterate over a series of Rose::DB::Objects."
---

<p>Rose::DB::Object::Iterator – Iterate over a series of Rose::DB::Objects.</p> <h2>SYNOPSIS</h2>
<pre><code>    $iterator = Rose::DB::Object::Manager-&gt;get_objects_iterator(...);
    while($object = $iterator-&gt;next)
    {
      # do stuff with $object...
      if(...) # bail out early
      {
        $iterator-&gt;finish;
        last;
      }
    }
    if($iterator-&gt;error)
    {
      print "There was an error: ", $iterator-&gt;error;
    }
    else
    {
      print "Total: ", $iterator-&gt;total;
    }</code></pre><h2>DESCRIPTION</h2>
<p>Rose::DB::Object::Iterator is an iterator object that traverses a database query, returning Rose::DB::Object-derived objects for each row. Rose::DB::Object::Iterator objects are created by calls to the get_objects_iterator method of Rose::DB::Object::Manager or one of its subclasses.</p> <h2>OBJECT METHODS</h2>
<dl> 
<dt><b>error</b></dt> 
<dd>Returns the text message associated with the last error, or false if there was no error.</dd> 
<dt><b>finish</b></dt> 
<dd>Prematurely stop the iteration (i.e., before iterating over all of the available objects).</dd> 
<dt><b>next</b></dt> 
<dd>Return the next Rose::DB::Object-derived object. Returns false (but defined) if there are no more objects to iterate over, or undef if there was an error.</dd> 
<dt><b>total</b></dt> 
<dd>Returns the total number of objects iterated over so far.</dd>
</dl> <h2>AUTHOR</h2>
<p>John C. Siracusa (siracusa@gmail.com)</p> <h2>LICENSE</h2>
<p>Copyright (c) 2010 by John C. Siracusa. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
