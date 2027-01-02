---
title: "minc_modify_header(1)"
name: "minc_modify_header"
section: "1"
letter: "m"
url: "/docs/linux/man/1-minc_modify_header/"
description: "minc_modify_header – modify the attributes in the header of a minc file"
---

<p>minc_modify_header – modify the attributes in the header of a minc file</p>
 <h2>SYNOPSIS</h2>
<pre><code>minc_modify_header [&lt;options&gt;] &lt;file&gt;.mnc</code></pre><h2>DESCRIPTION</h2>
<p><i>Minc_modify_header</i> allows the modification, insertion or deletion of attributes in a minc file. If possible, the file is modified in place, without copying the data. This will happen when inserting (modifying) an attribute that already exists and that ends up being the same length or shorter in the new file. If an attribute is deleted or lengthened, then a complete copy of the data is made, resulting in a completely new file that replaces the original.</p>
<p>If the file is compressed, then it is first decompressed into a file whose name is either the same as that of the original file up to the &quot;.mnc&quot; extension or the same minus the compression extension (&quot;.bz&quot;, &quot;.bz2&quot;, &quot;.gz&quot;, &quot;.Z&quot;, &quot;.z&quot; or &quot;.zip&quot;). The new file will not be re-compressed.</p>
<p>Care is taken to completely overwrite any existing attribute when inserting a new attribute so that information is guaranteed to be removed from the file.</p>
 <h2>OPTIONS</h2>
<p>Note that options can be specified in abbreviated form (as long as they are unique) and can be given anywhere on the command line.</p>
<dl> 
<dt><b>-sinsert</b> <i>var:attr=value</i></dt> 
<dd>Insert a string attribute into the header. If the attribute does not exist or the new string is longer than the existing one, then all data in the file will be copied.</dd> 
<dt><b>-sappend</b> <i>var:attr=value</i></dt> 
<dd>Similar to <b>-sinsert</b>, but appends the string to the attribute's value. If the attribute already exists it must be of string type.</dd> 
<dt><b>-dinsert</b> <i>var:attr=value(,...)</i></dt> 
<dd>Insert a double precision attribute into the header. If the attribute does not exist or the new attribute is longer than the existing one, then all data in the file will be copied. A comma-separated array of values can be specified.</dd> 
<dt><b>-dappend</b> <i>var:attr=value(,...)</i></dt> 
<dd>Similar to <b>-dinsert</b>, but appends the list of double precision values to the attribute's value. If the attribute already exists it must be of double precision type.</dd> 
<dt><b>-delete</b> <i>var:attr</i></dt> 
<dd>Delete an attribute from the header. USE OF THIS OPTION WILL FORCE A COMPLETE COPY OF ALL DATA TO BE MADE. Use <b>-sinsert</b> with an empty string to delete information without copying data (the attribute will continue to exist).</dd> 
<dt><b>-help</b></dt> 
<dd>Print summary of command-line options and exit.</dd> 
<dt><b>-version</b></dt> 
<dd>Print the program's version number and exit.  </dd>
</dl> <h2>EXAMPLES:</h2>
<p>To replace the patient name with an identifier string:</p>
<dl> 
 
<dd>minc_modify_header file.mnc -sinsert 'patient:full_name=C02-F0023'</dd>
</dl>
<p>To delete the patient name completely (forcing a copy of all data):</p>
<dl> 
 
<dd>minc_modify_header file.mnc -delete 'patient:full_name'</dd>
</dl>
<p>To hide the patient name without copying data, assuming that we know that the attribute exists (the attribute will remain in the file, but it will be empty):</p>
<dl> 
 
<dd>minc_modify_header file.mnc -sinsert 'patient:full_name='  </dd>
</dl> <h2>AUTHOR</h2>
<p>Peter Neelin</p>
 <h2>COPYRIGHTS</h2>
<p>Copyright © 1995 by Peter Neelin</p>
