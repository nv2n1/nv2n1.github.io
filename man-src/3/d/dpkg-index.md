---
title: "Dpkg::Index(3)"
name: "dpkg-index"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dpkg-index/"
description: "Dpkg::Index – generic index of control information"
---

<p>Dpkg::Index – generic index of control information</p> <h2>DESCRIPTION</h2>
<p>This class represent a set of Dpkg::Control objects.</p> <h2>METHODS</h2>
<dl> 
<dt>$index = Dpkg::Index-&gt;new(%opts)</dt> 
<dd>Creates a new empty index. See <b>set_options()</b> for more details.</dd> 
<dt>$index-&gt;set_options(%opts)</dt> 
<dd>Change the value of some options. <p>Options:</p> </dd>
</dl> <dl> 
<dt><b>type</b></dt> 
<dd>Set the deb822 control type, used to setup default values for other options.</dd> 
<dt><b>item_opts</b></dt> 
<dd>Set a hash reference that will be passed to the item constructor in the $index-&gt;<b>new_item()</b> method. The index can only contain one item with a given key.</dd> 
<dt><b>unique_tuple_key</b></dt> 
<dd>Set a boolean requesting whether the default key should be the unique tuple (default to true).</dd> 
<dt><b>get_key_func</b></dt> 
<dd>Set a function returning a key for the item passed in parameters. <p>The default depends on the type:</p> </dd>
</dl> <ul> <li>for CTRL_TMPL_SRC, it is the Source field;</li> <li>for CTRL_REPO_SRC and CTRL_DSC it is the Package and Version fields (concatenated with &quot;_&quot;) when <b>unique_tuple_key</b> is true (the default), or otherwise the Package field;</li> <li>for CTRL_TMPL_PKG it is simply the Package field;</li> <li>for CTRL_REPO_PKG and CTRL_DEB it is the Package, Version and Architecture fields (concatenated with &quot;_&quot;) when <b>unique_tuple_key</b> is true (the default) or otherwise the Package field;</li> <li>for CTRL_CHANGELOG it is the Source and the Version fields (concatenated with an intermediary &quot;_&quot;);</li> <li>for CTRL_TESTS is an integer index (0-based) corresponding to the Tests or Test-Command field stanza;</li> <li>for CTRL_FILE_CHANGES it is the Source, Version and Architecture fields (concatenated with &quot;_&quot;);</li> <li>for CTRL_FILE_VENDOR it is the Vendor field;</li> <li>for CTRL_FILE_STATUS it is the Package and Architecture fields (concatenated with &quot;_&quot;);</li> <li>otherwise it is the Package field by default.</li>
</ul>  
<dl> 
<dt>$index-&gt;<b>get_type()</b></dt> 
<dd>Returns the type of control information stored. See the type parameter set during <b>new()</b>.</dd> 
<dt>$index-&gt;add($item, [$key])</dt> 
<dd>Add a new item in the index. If the $key parameter is omitted, the key will be generated with the get_key_func function (see <b>set_options()</b> for details).</dd> 
<dt>$index-&gt;parse($fh, $desc)</dt> 
<dd>Reads the filehandle and creates all items parsed. When called multiple times, the parsed stanzas are accumulated. <p>Returns the number of items parsed.</p> </dd> 
<dt>$index-&gt;load($file)</dt> 
<dd>Reads the file and creates all items parsed. Returns the number of items parsed. Handles compressed files transparently based on their extensions.</dd> 
<dt>$item = $index-&gt;<b>new_item()</b></dt> 
<dd>Creates a new item. Mainly useful for derived objects that would want to override this method to return something else than a Dpkg::Control object.</dd> 
<dt>$item = $index-&gt;get_by_key($key)</dt> 
<dd>Returns the item identified by $key or undef.</dd> 
<dt>@keys = $index-&gt;get_keys(%criteria)</dt> 
<dd>Returns the keys of items that matches all the criteria. The key of the %criteria hash is a field name and the value is either a regex that needs to match the field value, or a reference to a function that must return true and that receives the field value as single parameter, or a scalar that must be equal to the field value.</dd> 
<dt>@items = $index-&gt;get(%criteria)</dt> 
<dd>Returns all the items that matches all the criteria.</dd> 
<dt>$index-&gt;remove_by_key($key)</dt> 
<dd>Remove the item identified by the given key.</dd> 
<dt>@items = $index-&gt;remove(%criteria)</dt> 
<dd>Returns and removes all the items that matches all the criteria.</dd> 
<dt>$index-&gt;merge($other_index, %opts)</dt> 
<dd>Merge the entries of the other index. While merging, the keys of the merged index are used, they are not re-computed. It's your responsibility to ensure that they have been computed with the same function. <p>Options:</p> </dd>
</dl> <dl> 
<dt><b>keep_keys</b></dt> 
<dd>Set whether to re-compute the keys from the other index. Defaults to 1.</dd>
</dl> 
<dl> 
<dt>$index-&gt;sort(\&amp;sortfunc)</dt> 
<dd>Sort the index with the given sort function. If no function is given, an alphabetic sort is done based on the keys. The sort function receives the items themselves as parameters and not the keys.</dd> 
<dt>$str = $index-&gt;output([$fh])</dt> 
 
<dt>&quot;$index&quot;</dt> 
<dd>Get a string representation of the index. The Dpkg::Control objects are output in the order which they have been read or added except if the order have been changed with <b>sort()</b>. <p>Print the string representation of the index to a filehandle if $fh has been passed.</p> </dd> 
<dt>$index-&gt;save($file)</dt> 
<dd>Writes the content of the index in a file. Auto-compresses files based on their extensions.</dd>
</dl> <h2>CHANGES</h2> <h3>Version 3.00 (dpkg 1.21.2)</h3>
<p>Change behavior: The CTRL_TESTS key now defaults to a stanza index.</p> <h3>Version 2.01 (dpkg 1.20.6)</h3>
<p>New option: Add new &quot;item_opts&quot; option.</p> <h3>Version 2.00 (dpkg 1.20.0)</h3>
<p>Change behavior: The &quot;unique_tuple_key&quot; option now defaults to true.</p> <h3>Version 1.01 (dpkg 1.19.0)</h3>
<p>New option: Add new &quot;unique_tuple_key&quot; option to $index-&gt;<b>set_options()</b> to set better default &quot;get_key_func&quot; options, which will become the default behavior in 1.20.x.</p> <h3>Version 1.00 (dpkg 1.15.6)</h3>
<p>Mark the module as public.</p>
