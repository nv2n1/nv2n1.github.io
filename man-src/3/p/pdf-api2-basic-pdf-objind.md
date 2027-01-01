---
title: "PDF::API2::Basic::PDF::Objind(3)"
name: "pdf-api2-basic-pdf-objind"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdf-api2-basic-pdf-objind/"
description: "PDF::API2::Basic::PDF::Objind – Low-level PDF indirect object"
---

<p>PDF::API2::Basic::PDF::Objind – Low-level PDF indirect object</p> <h2>INSTANCE VARIABLES</h2>
<p>Instance variables differ from content variables in that they all start with a space.</p>
<dl> 
<dt>parent</dt> 
<dd>For an object which is a reference to an object in some source, this holds the reference to the source object, so that should the reference have to be de-referenced, then we know where to go and get the info.</dd> 
<dt>objnum (R)</dt> 
<dd>The object number in the source (only for object references)</dd> 
<dt>objgen (R)</dt> 
<dd>The object generation in the source <p>There are other instance variables which are used by the parent for file control.</p> </dd> 
<dt>isfree</dt> 
<dd>This marks whether the object is in the free list and available for re-use as another object elsewhere in the file.</dd> 
<dt>nextfree</dt> 
<dd>Holds a direct reference to the next free object in the free list.</dd>
</dl> <h2>METHODS</h2> <h3>PDF::API2::Basic::PDF::Objind-&gt;<b>new()</b></h3>
<p>Creates a new indirect object</p> <h3>uid</h3>
<p>Returns a Unique id for this object, creating one if it didn't have one before</p> <h3>$r-&gt;release</h3>
<p>Releases ALL of the memory used by this indirect object, and all of its component/child objects. This method is called automatically by '&quot;PDF::API2::Basic::PDF::File-&gt;release&quot;' (so you don't have to call it yourself).</p>
<p><b>Note:</b> it is important that this method get called at some point prior to the actual destruction of the object. Internally, PDF files have an enormous amount of cross-references and this causes circular references within our own internal data structures. Calling 'release()' forces these circular references to be cleaned up and the entire internal data structure purged.</p> <h3>$r-&gt;val</h3>
<p>Returns the value of this object or reads the object and then returns its value.</p>
<p>Note that all direct subclasses *must* make their own versions of this subroutine otherwise we could be in for a very deep loop!</p> <h3>$r-&gt;realise</h3>
<p>Makes sure that the object is fully read in, etc.</p> <h3>$r-&gt;outobjdeep($fh, $pdf)</h3>
<p>If you really want to output this object, then you must need to read it first. This also means that all direct subclasses must subclass this method or loop forever!</p> <h3>$r-&gt;outobj($fh)</h3>
<p>If this is a full object then outputs a reference to the object, otherwise calls outobjdeep to output the contents of the object at this point.</p> <h3>$r-&gt;elements</h3>
<p>Abstract superclass function filler. Returns self here but should return something more useful if an array.</p> <h3>$r-&gt;empty</h3>
<p>Empties all content from this object to free up memory or to be read to pass the object into the free list. Simplistically undefs all instance variables other than object number and generation.</p> <h3>$r-&gt;merge($objind)</h3>
<p>This merges content information into an object reference place-holder. This occurs when an object reference is read before the object definition and the information in the read data needs to be merged into the object place-holder</p> <h3>$r-&gt;is_obj($pdf)</h3>
<p>Returns whether this object is a full object with its own object number or whether it is purely a sub-object. $pdf indicates which output file we are concerned that the object is an object in.</p> <h3>$r-&gt;copy($pdf, $res)</h3>
<p>Returns a new copy of this object. The object is assumed to be some kind of associative array and the copy is a deep copy for elements which are not PDF objects, according to $pdf, and shallow copy for those that are. Notice that calling &quot;copy&quot; on an object forces at least a one level copy even if it is a PDF object. The returned object loses its PDF object status though.</p>
<p>If $res is defined then the copy goes into that object rather than creating a new one. It is up to the caller to bless $res, etc. Notice that elements from $self are not copied into $res if there is already an entry for them existing in $res.</p>
