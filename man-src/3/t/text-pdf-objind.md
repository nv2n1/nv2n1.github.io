---
title: "Text::PDF::Objind(3)"
name: "text-pdf-objind"
section: "3"
letter: "t"
url: "/docs/linux/man/3-text-pdf-objind/"
description: "Text::PDF::Objind – PDF indirect object reference. Also acts as an abstract superclass for all elements in a PDF file."
---

<p>Text::PDF::Objind – PDF indirect object reference. Also acts as an abstract superclass for all elements in a PDF file.</p> <h2>INSTANCE VARIABLES</h2>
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
</dl> <h2>METHODS</h2> <h3>Text::PDF::Objind-&gt;<b>new()</b></h3>
<p>Creates a new indirect object</p> <h3>uid</h3>
<p>Returns a Unique id for this object, creating one if it didn't have one before</p> <h3>$r-&gt;release</h3>
<p>Releases ALL of the memory used by this indirect object, and all of its component/child objects. This method is called automatically by '&quot;Text::PDF::File-&gt;release&quot;' (so you don't have to call it yourself).</p>
<p><b>NOTE</b>, that it is important that this method get called at some point prior to the actual destruction of the object. Internally, PDF files have an enormous amount of cross-references and this causes circular references within our own internal data structures. Calling '&quot;release()&quot;' forces these circular references to be cleaned up and the entire internal data structure purged.</p>
<p><b>Developer note:</b> As part of the brute-force cleanup done here, this method will throw a warning message whenever unexpected key values are found within the &quot;Text::PDF::Objind&quot; object. This is done to help ensure that unexpected and unfreed values are brought to your attention, so you can bug us to keep the module updated properly; otherwise the potential for memory leaks due to dangling circular references will exist.</p> <h3>$r-&gt;val</h3>
<p>Returns the val of this object or reads the object and then returns its value.</p>
<p>Note that all direct subclasses *must* make their own versions of this subroutine otherwise we could be in for a very deep loop!</p> <h3>$r-&gt;realise</h3>
<p>Makes sure that the object is fully read in, etc.</p> <h3>$r-&gt;outobjdeep($fh, $pdf)</h3>
<p>If you really want to output this object, then you must need to read it first. This also means that all direct subclasses must subclass this method or loop forever!</p> <h3>$r-&gt;outobj($fh)</h3>
<p>If this is a full object then outputs a reference to the object, otherwise calls outobjdeep to output the contents of the object at this point.</p> <h3>$r-&gt;elementsof</h3>
<p>Abstract superclass function filler. Returns self here but should return something more useful if an array.</p> <h3>$r-&gt;empty</h3>
<p>Empties all content from this object to free up memory or to be read to pass the object into the free list. Simplistically undefs all instance variables other than object number and generation.</p> <h3>$r-&gt;merge($objind)</h3>
<p>This merges content information into an object reference place-holder. This occurs when an object reference is read before the object definition and the information in the read data needs to be merged into the object place-holder</p> <h3>$r-&gt;is_obj($pdf)</h3>
<p>Returns whether this object is a full object with its own object number or whether it is purely a sub-object. $pdf indicates which output file we are concerned that the object is an object in.</p> <h3>$r-&gt;copy($inpdf, $res, $unique, $outpdf, %opts)</h3>
<p>Returns a new copy of this object.</p>
<p>$inpdf gives the source pdf object for the object to be copied. $outpdf gives the target pdf for the object to be copied into. $outpdf may be undefined. $res may be defined in which case the object is copied into that object. $unique controls recursion. if $unique is non zero then new objects are always created and recursion always occurs. But each time recursion occurs, $unique is incremented. Thus is $unique starts with a negative value it is possible to stop the recursion at a certain depth. Of course for a positive value of $unique, recursion always occurs.</p>
<p>If $unique is 0 then recursion only occurs if $outpdf is not the same as $inpdf. In this case, a cache is held in $outpdf to see whether a previous copy of the same object has been made. If so, then that previous copy is returned otherwise a new object is made and added to the cache and recursed into.</p>
<p>Objects that are full objects with their own id numbers are correspondingly full objects in the output pdf.</p>
