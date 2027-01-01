---
title: "Win::Hivex(3)"
name: "win-hivex"
section: "3"
letter: "w"
url: "/docs/linux/man/3-win-hivex/"
description: "Win::Hivex – Perl bindings for reading and writing Windows Registry hive files"
---

<p>Win::Hivex – Perl bindings for reading and writing Windows Registry hive files</p> <h2>SYNOPSIS</h2>
<pre><code> use Win::Hivex;
 $h = Win::Hivex-&gt;open ('SOFTWARE');
 $root_node = $h-&gt;root ();
 print $h-&gt;node_name ($root_node);</code></pre><h2>DESCRIPTION</h2>
<p>The &quot;Win::Hivex&quot; module provides a Perl XS binding to the <b><a href="/docs/linux/man/3-hivex/">hivex</a></b>(3) API for reading and writing Windows Registry binary hive files.</p> <h2>ERRORS</h2>
<p>All errors turn into calls to &quot;croak&quot; (see <b><a href="/docs/linux/man/3-carp/">Carp</a></b>(3)).</p> <h2>METHODS</h2>
<dl> 
<dt>open</dt> 
<dd> <pre> $h = Win::Hivex-&gt;open ($filename,
                        [verbose =&gt; 1,]
                        [debug =&gt; 1,]
                        [write =&gt; 1,]
                        [unsafe =&gt; 1,])
    </pre> <p>Open a Windows Registry binary hive file.</p> <p>The &quot;verbose&quot; and &quot;debug&quot; flags enable different levels of debugging messages.</p> <p>The &quot;write&quot; flag is required if you will be modifying the hive file (see &quot;WRITING TO HIVE FILES&quot; in <b><a href="/docs/linux/man/3-hivex/">hivex</a></b>(3)).</p> <p>This function returns a hive handle. The hive handle is closed automatically when its reference count drops to 0.</p> </dd> 
<dt>root</dt> 
<dd> <pre> $node = $h-&gt;root ()
    </pre> <p>Return root node of the hive. All valid hives must contain a root node.</p> <p>This returns a node handle.</p> </dd> 
<dt>last_modified</dt> 
<dd> <pre> $int64 = $h-&gt;last_modified ()
    </pre> <p>Return the modification time from the header of the hive.</p> <p>The returned value is a Windows filetime. To convert this to a Unix &quot;time_t&quot; see: &lt;http://stackoverflow.com/questions/6161776/convert-windows-filetime-to-second-in-unix-linux/6161842#6161842&gt;</p> </dd> 
<dt>node_name</dt> 
<dd> <pre> $string = $h-&gt;node_name ($node)
    </pre> <p>Return the name of the node.</p> <p>Note that the name of the root node is a dummy, such as &quot;$$$PROTO.HIV&quot; (other names are possible: it seems to depend on the tool or program that created the hive in the first place). You can only know the &quot;real&quot; name of the root node by knowing which registry file this hive originally comes from, which is knowledge that is outside the scope of this library.</p> <p>The name is recoded to UTF-8 and may contain embedded NUL characters.</p> </dd> 
<dt>node_name_len</dt> 
<dd> <pre> $size = $h-&gt;node_name_len ($node)
    </pre> <p>Return the length of the node name as produced by &quot;node_name&quot;.</p> <p>This returns a size.</p> </dd> 
<dt>node_timestamp</dt> 
<dd> <pre> $int64 = $h-&gt;node_timestamp ($node)
    </pre> <p>Return the modification time of the node.</p> <p>The returned value is a Windows filetime. To convert this to a Unix &quot;time_t&quot; see: &lt;http://stackoverflow.com/questions/6161776/convert-windows-filetime-to-second-in-unix-linux/6161842#6161842&gt;</p> </dd> 
<dt>node_children</dt> 
<dd> <pre> @nodes = $h-&gt;node_children ($node)
    </pre> <p>Return an array of nodes which are the subkeys (children) of &quot;node&quot;.</p> <p>This returns a list of node handles.</p> </dd> 
<dt>node_get_child</dt> 
<dd> <pre> $node = $h-&gt;node_get_child ($node, $name)
    </pre> <p>Return the child of node with the name &quot;name&quot;, if it exists.</p> <p>The name is matched case insensitively.</p> <p>This returns a node handle, or &quot;undef&quot; if the node was not found.</p> </dd> 
<dt>node_nr_children</dt> 
<dd> <pre> $size = $h-&gt;node_nr_children ($node)
    </pre> <p>Return the number of nodes as produced by &quot;node_children&quot;.</p> <p>This returns a size.</p> </dd> 
<dt>node_parent</dt> 
<dd> <pre> $node = $h-&gt;node_parent ($node)
    </pre> <p>Return the parent of &quot;node&quot;.</p> <p>The parent pointer of the root node in registry files that we have examined seems to be invalid, and so this function will return an error if called on the root node.</p> <p>This returns a node handle.</p> </dd> 
<dt>node_values</dt> 
<dd> <pre> @values = $h-&gt;node_values ($node)
    </pre> <p>Return the array of (key, value) pairs attached to this node.</p> <p>This returns a list of value handles.</p> </dd> 
<dt>node_get_value</dt> 
<dd> <pre> $value = $h-&gt;node_get_value ($node, $key)
    </pre> <p>Return the value attached to this node which has the name &quot;key&quot;, if it exists.</p> <p>The key name is matched case insensitively.</p> <p>Note that to get the default key, you should pass the empty string &quot;&quot; here. The default key is often written &quot;@&quot;, but inside hives that has no meaning and won't give you the default key.</p> <p>This returns a value handle.</p> </dd> 
<dt>node_nr_values</dt> 
<dd> <pre> $size = $h-&gt;node_nr_values ($node)
    </pre> <p>Return the number of (key, value) pairs attached to this node as produced by &quot;node_values&quot;.</p> <p>This returns a size.</p> </dd> 
<dt>value_key_len</dt> 
<dd> <pre> $size = $h-&gt;value_key_len ($val)
    </pre> <p>Return the length of the key (name) of a (key, value) pair as produced by &quot;value_key&quot;. The length can legitimately be 0, so errno is the necessary mechanism to check for errors.</p> <p>In the context of Windows Registries, a zero-length name means that this value is the default key for this node in the tree. This is usually written as &quot;@&quot;.</p> <p>The key is recoded to UTF-8 and may contain embedded NUL characters.</p> <p>This returns a size.</p> </dd> 
<dt>value_key</dt> 
<dd> <pre> $string = $h-&gt;value_key ($val)
    </pre> <p>Return the key (name) of a (key, value) pair. The name is reencoded as UTF-8 and returned as a string.</p> <p>The string should be freed by the caller when it is no longer needed.</p> <p>Note that this function can return a zero-length string. In the context of Windows Registries, this means that this value is the default key for this node in the tree. This is usually written as &quot;@&quot;.</p> </dd> 
<dt>value_type</dt> 
<dd> <pre> ($type, $len) = $h-&gt;value_type ($val)
    </pre> <p>Return the data length and data type of the value in this (key, value) pair. See also &quot;value_value&quot; which returns all this information, and the value itself. Also, &quot;value_*&quot; functions below which can be used to return the value in a more useful form when you know the type in advance.</p> </dd> 
<dt>node_struct_length</dt> 
<dd> <pre> $size = $h-&gt;node_struct_length ($node)
    </pre> <p>Return the length of the node data structure.</p> <p>This returns a size.</p> </dd> 
<dt>value_struct_length</dt> 
<dd> <pre> $size = $h-&gt;value_struct_length ($val)
    </pre> <p>Return the length of the value data structure.</p> <p>This returns a size.</p> </dd> 
<dt>value_data_cell_offset</dt> 
<dd> <pre> ($len, $value) = $h-&gt;value_data_cell_offset ($val)
    </pre> <p>Return the offset and length of the value's data cell.</p> <p>The data cell is a registry structure that contains the length (a 4 byte, little endian integer) followed by the data.</p> <p>If the length of the value is less than or equal to 4 bytes then the offset and length returned by this function is zero as the data is inlined in the value.</p> <p>Returns 0 and sets errno on error.</p> </dd> 
<dt>value_value</dt> 
<dd> <pre> ($type, $data) = $h-&gt;value_value ($val)
    </pre> <p>Return the value of this (key, value) pair. The value should be interpreted according to its type (see &quot;hive_type&quot;).</p> </dd> 
<dt>value_string</dt> 
<dd> <pre> $string = $h-&gt;value_string ($val)
    </pre> <p>If this value is a string, return the string reencoded as UTF-8 (as a C string). This only works for values which have type &quot;hive_t_string&quot;, &quot;hive_t_expand_string&quot; or &quot;hive_t_link&quot;.</p> </dd> 
<dt>value_multiple_strings</dt> 
<dd> <pre> @strings = $h-&gt;value_multiple_strings ($val)
    </pre> <p>If this value is a multiple-string, return the strings reencoded as UTF-8 (in C, as a NULL-terminated array of C strings, in other language bindings, as a list of strings). This only works for values which have type &quot;hive_t_multiple_strings&quot;.</p> </dd> 
<dt>value_dword</dt> 
<dd> <pre> $int32 = $h-&gt;value_dword ($val)
    </pre> <p>If this value is a DWORD (Windows int32), return it. This only works for values which have type &quot;hive_t_dword&quot; or &quot;hive_t_dword_be&quot;.</p> </dd> 
<dt>value_qword</dt> 
<dd> <pre> $int64 = $h-&gt;value_qword ($val)
    </pre> <p>If this value is a QWORD (Windows int64), return it. This only works for values which have type &quot;hive_t_qword&quot;.</p> </dd> 
<dt>commit</dt> 
<dd> <pre> $h-&gt;commit ([$filename|undef])
    </pre> <p>Commit (write) any changes which have been made.</p> <p>&quot;filename&quot; is the new file to write. If &quot;filename&quot; is null/undefined then we overwrite the original file (ie. the file name that was passed to &quot;open&quot;).</p> <p>Note this does not close the hive handle. You can perform further operations on the hive after committing, including making more modifications. If you no longer wish to use the hive, then you should close the handle after committing.</p> </dd> 
<dt>node_add_child</dt> 
<dd> <pre> $node = $h-&gt;node_add_child ($parent, $name)
    </pre> <p>Add a new child node named &quot;name&quot; to the existing node &quot;parent&quot;. The new child initially has no subnodes and contains no keys or values. The sk-record (security descriptor) is inherited from the parent.</p> <p>The parent must not have an existing child called &quot;name&quot;, so if you want to overwrite an existing child, call &quot;node_delete_child&quot; first.</p> <p>This returns a node handle.</p> </dd> 
<dt>node_delete_child</dt> 
<dd> <pre> $h-&gt;node_delete_child ($node)
    </pre> <p>Delete the node &quot;node&quot;. All values at the node and all subnodes are deleted (recursively). The &quot;node&quot; handle and the handles of all subnodes become invalid. You cannot delete the root node.</p> </dd> 
<dt>node_set_values</dt> 
<dd> <pre> $h-&gt;node_set_values ($node, \@values)
    </pre> <p>This call can be used to set all the (key, value) pairs stored in &quot;node&quot;.</p> <p>&quot;node&quot; is the node to modify.</p> <p>@values is an array of (keys, value) pairs. Each element should be a hashref containing &quot;key&quot;, &quot;t&quot; (type) and &quot;data&quot;.</p> <p>Any existing values stored at the node are discarded, and their &quot;value&quot; handles become invalid. Thus you can remove all values stored at &quot;node&quot; by passing &quot;@values = []&quot;.</p> </dd> 
<dt>node_set_value</dt> 
<dd> <pre> $h-&gt;node_set_value ($node, $val)
    </pre> <p>This call can be used to replace a single &quot;(key, value)&quot; pair stored in &quot;node&quot;. If the key does not already exist, then a new key is added. Key matching is case insensitive.</p> <p>&quot;node&quot; is the node to modify.</p> </dd>
</dl> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2009-2022 Red Hat Inc.</p> <h2>LICENSE</h2>
<p>Please see the file COPYING.LIB for the full license.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-hivex/">hivex</a></b>(3), <b><a href="/docs/linux/man/1-hivexsh/">hivexsh</a></b>(1), &lt;http://libguestfs.org&gt;, <b>Sys::Guestfs</b>(3).</p>
