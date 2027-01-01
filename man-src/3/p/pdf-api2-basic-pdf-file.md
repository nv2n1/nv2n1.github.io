---
title: "PDF::API2::Basic::PDF::File(3)"
name: "pdf-api2-basic-pdf-file"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdf-api2-basic-pdf-file/"
description: "PDF::API2::Basic::PDF::File – Low-level PDF file access"
---

<p>PDF::API2::Basic::PDF::File – Low-level PDF file access</p> <h2>SYNOPSIS</h2>
<pre><code> $p = PDF::API2::Basic::PDF::File-&gt;open("filename.pdf", 1);
 $p-&gt;new_obj($obj_ref);
 $p-&gt;free_obj($obj_ref);
 $p-&gt;append_file;
 $p-&gt;close_file;
 $p-&gt;release;       # IMPORTANT!</code></pre><h2>DESCRIPTION</h2>
<p>This class keeps track of the directory aspects of a PDF file. There are two parts to the directory: the main directory object which is the parent to all other objects and a chain of cross-reference tables and corresponding trailer dictionaries starting with the main directory object.</p> <h2>INSTANCE VARIABLES</h2>
<p>Within this class hierarchy, rather than making everything visible via methods, which would be a lot of work, there are various instance variables which are accessible via associative array referencing. To distinguish instance variables from content variables (which may come from the PDF content itself), each such variable will start with a space.</p>
<p>Variables which do not start with a space directly reflect elements in a PDF dictionary. In the case of a PDF::API2::Basic::PDF::File, the elements reflect those in the trailer dictionary.</p>
<p>Since some variables are not designed for class users to access, variables are marked in the documentation with (R) to indicate that such an entry should only be used as read-only information. (P) indicates that the information is private and not designed for user use at all, but is included in the documentation for completeness and to ensure that nobody else tries to use it.</p>
<dl> 
<dt>newroot</dt> 
<dd>This variable allows the user to create a new root entry to occur in the trailer dictionary which is output when the file is written or appended. If you wish to over-ride the root element in the dictionary you have, use this entry to indicate that without losing the current Root entry. Notice that newroot should point to a PDF level object and not just to a dictionary which does not have object status.</dd> 
<dt>INFILE (R)</dt> 
<dd>Contains the filehandle used to read this information into this PDF directory. Is an IO object.</dd> 
<dt>fname (R)</dt> 
<dd>This is the filename which is reflected by INFILE, or the original IO object passed in.</dd> 
<dt>update (R)</dt> 
<dd>This indicates that the read file has been opened for update and that at some point, $p-&gt;<b>appendfile()</b> can be called to update the file with the changes that have been made to the memory representation.</dd> 
<dt>maxobj (R)</dt> 
<dd>Contains the first usable object number above any that have already appeared in the file so far.</dd> 
<dt>outlist (P)</dt> 
<dd>This is a list of Objind which are to be output when the next appendfile or outfile occurs.</dd> 
<dt>firstfree (P)</dt> 
<dd>Contains the first free object in the free object list. Free objects are removed from the front of the list and added to the end.</dd> 
<dt>lastfree (P)</dt> 
<dd>Contains the last free object in the free list. It may be the same as the firstfree if there is only one free object.</dd> 
<dt>objcache (P)</dt> 
<dd>All objects are held in the cache to ensure that a system only has one occurrence of each object. In effect, the objind class acts as a container type class to hold the PDF object structure and it would be unfortunate if there were two identical place-holders floating around a system.</dd> 
<dt>epos (P)</dt> 
<dd>The end location of the read-file.</dd>
</dl>
<p>Each trailer dictionary contains a number of private instance variables which hold the chain together.</p>
<dl> 
<dt>loc (P)</dt> 
<dd>Contains the location of the start of the cross-reference table preceding the trailer.</dd> 
<dt>xref (P)</dt> 
<dd>Contains an anonymous array of each cross-reference table entry.</dd> 
<dt>prev (P)</dt> 
<dd>A reference to the previous table. Note this differs from the Prev entry which is in PDF which contains the location of the previous cross-reference table.</dd>
</dl> <h2>METHODS</h2> <h3>PDF::API2::Basic::PDF::File-&gt;new</h3>
<p>Creates a new, empty file object which can act as the host to other PDF objects. Since there is no file associated with this object, it is assumed that the object is created in readiness for creating a new PDF file.</p> <h3>$p = PDF::API2::Basic::PDF::File-&gt;open($filename, $update)</h3>
<p>Opens the file and reads all the trailers and cross reference tables to build a complete directory of objects.</p>
<p>$update specifies whether this file is being opened for updating and editing, or simply to be read.</p>
<p>$filename may be an IO object</p> <h3>$p-&gt;version($version)</h3>
<p>Gets/sets the PDF version (e.g. 1.4)</p> <h3>$version = $p-&gt;header_version($version)</h3>
<p>Gets/sets the PDF version stored in the file header.</p> <h3>$version = $p-&gt;trailer_version($version)</h3>
<p>Gets/sets the PDF version stored in the document catalog.</p> <h3>$prev_version = $p-&gt;require_version($version)</h3>
<p>Ensures that the PDF version is at least $version.</p> <h3>$p-&gt;<b>release()</b></h3>
<p>Releases ALL of the memory used by the PDF document and all of its component objects. After calling this method, do <b>NOT</b> expect to have anything left in the &quot;PDF::API2::Basic::PDF::File&quot; object (so if you need to save, be sure to do it before calling this method).</p>
<p><b>NOTE</b>, that it is important that you call this method on any &quot;PDF::API2::Basic::PDF::File&quot; object when you wish to destruct it and free up its memory. Internally, PDF files have an enormous number of cross-references and this causes circular references within the internal data structures. Calling 'release()' forces a brute-force cleanup of the data structures, freeing up all of the memory. Once you've called this method, though, don't expect to be able to do anything else with the &quot;PDF::API2::Basic::PDF::File&quot; object; it'll have <b>no</b> internal state whatsoever.</p> <h3>$p-&gt;<b>append_file()</b></h3>
<p>Appends the objects for output to the read file and then appends the appropriate table.</p> <h3>$p-&gt;out_file($fname)</h3>
<p>Writes a PDF file to a file of the given filename based on the current list of objects to be output. It creates the trailer dictionary based on information in $self.</p>
<p>$fname may be an IO object;</p> <h3>$p-&gt;create_file($fname)</h3>
<p>Creates a new output file (no check is made of an existing open file) of the given filename or IO object. Note, make sure that $p-&gt;{' version'} is set correctly before calling this function.</p> <h3>$p-&gt;clone_file($fname)</h3>
<p>Creates a copy of the input file at the specified filename and sets it as the output file for future writes. A file handle may be passed instead of a filename.</p> <h3>$p-&gt;close_file</h3>
<p>Closes up the open file for output by outputting the trailer etc.</p> <h3>($value, $str) = $p-&gt;readval($str, %opts)</h3>
<p>Reads a PDF value from the current position in the file. If $str is too short then read some more from the current location in the file until the whole object is read. This is a recursive call which may slurp in a whole big stream (unprocessed).</p>
<p>Returns the recursive data structure read and also the current $str that has been read from the file.</p> <h3>$ref = $p-&gt;read_obj($objind, %opts)</h3>
<p>Given an indirect object reference, locate it and read the object returning the read in object.</p> <h3>$ref = $p-&gt;read_objnum($num, $gen, %opts)</h3>
<p>Returns a fully read object of given number and generation in this file</p> <h3>$objind = $p-&gt;new_obj($obj)</h3>
<p>Creates a new, free object reference based on free space in the cross reference chain. If nothing free then thinks up a new number. If $obj then turns that object into this new object rather than returning a new object.</p> <h3>$p-&gt;out_obj($objind)</h3>
<p>Indicates that the given object reference should appear in the output xref table whether with data or freed.</p> <h3>$p-&gt;free_obj($objind)</h3>
<p>Marks an object reference for output as being freed.</p> <h3>$p-&gt;remove_obj($objind)</h3>
<p>Removes the object from all places where we might remember it</p> <h3>$p-&gt;ship_out(@objects)</h3>
<p>Ships the given objects (or all objects for output if @objects is empty) to the currently open output file (assuming there is one). Freed objects are not shipped, and once an object is shipped it is switched such that this file becomes its source and it will not be shipped again unless out_obj is called again. Notice that a shipped out object can be re-output or even freed, but that it will not cause the data already output to be changed.</p> <h3>$p-&gt;copy($outpdf, \&amp;filter)</h3>
<p>Iterates over every object in the file reading the object, calling filter with the object and outputting the result. if filter is not defined, then just copies input to output.</p> <h2>PRIVATE METHODS &amp; FUNCTIONS</h2>
<p>The following methods and functions are considered private to this class. This does not mean you cannot use them if you have a need, just that they aren't really designed for users of this class.</p> <h3>$offset = $p-&gt;locate_obj($num, $gen)</h3>
<p>Returns a file offset to the object asked for by following the chain of cross reference tables until it finds the one you want.</p> <h3>update($fh, $str, $instream)</h3>
<p>Keeps reading $fh for more data to ensure that $str has at least a line full for &quot;readval&quot; to work on. At this point we also take the opportunity to ignore comments.</p> <h3>$objind = $p-&gt;test_obj($num, $gen)</h3>
<p>Tests the cache to see whether an object reference (which may or may not have been <b>getobj()</b>ed) has been cached. Returns it if it has.</p> <h3>$p-&gt;add_obj($objind)</h3>
<p>Adds the given object to the internal object cache.</p> <h3>$tdict = $p-&gt;readxrtr($xpos)</h3>
<p>Recursive function which reads each of the cross-reference and trailer tables in turn until there are no more.</p>
<p>Returns a dictionary corresponding to the trailer chain. Each trailer also includes the corresponding cross-reference table.</p>
<p>The structure of the xref private element in a trailer dictionary is of an anonymous hash of cross reference elements by object number. Each element consists of an array of 3 elements corresponding to the three elements read in [location, generation number, free or used]. See the PDF specification for details.</p> <h3>$p-&gt;out_trailer($tdict)</h3>
<p>Outputs the body and trailer for a PDF file by outputting all the objects in the ' outlist' and then outputting a xref table for those objects and any freed ones. It then outputs the trailing dictionary and the trailer code.</p> <h3>PDF::API2::Basic::PDF::File-&gt;_new</h3>
<p>Creates a very empty PDF file object (used by new and open)</p> <h2>AUTHOR</h2>
<p>Martin Hosken Martin_Hosken@sil.org</p>
<p>Copyright Martin Hosken 1999 and onwards</p>
<p>No warranty or expression of effectiveness, least of all regarding anyone's safety, is implied in this software or documentation.</p>
