---
title: "Munin::Master::Utils(3)"
name: "munin-master-utils"
section: "3"
letter: "m"
url: "/docs/linux/man/3-munin-master-utils/"
description: "Munin::Master::Utils – Exports a lot of utility functions."
---

<p>Munin::Master::Utils – Exports a lot of utility functions.</p> <h2>SYNOPSIS</h2>
<pre><code> use Munin::Master::Utils;</code></pre><h2>SUBROUTINES</h2>
<dl> 
<dt><b>munin_category_status</b></dt> 
<dd>Gets current status of a category. <p>Parameters: <br/> - $hash: A ref to the hash node whose children to check <br/> - $limits: A ref to the root node of the limits tree <br/> - $category: The category to review <br/> - $check_draw: [optional] Ignore undrawn fields</p> <p>Returns: <br/> - Success: The status of the field <br/> - Failure: undef</p> </dd> 
<dt><b>munin_readconfig_base</b></dt> 
<dd>Read configuration file, include dir files, and initialize important default values that are optional. <p>Parameters: <br/> - $file: munin.conf filename. If omitted, default filename is used.</p> <p>Returns: <br/> - Success: The $config hash (also cached in module)</p> </dd> 
<dt><b>munin_copy_node</b></dt> 
<dd>Copy hash node. <p>Parameters: <br/> - $from: Hash node to copy <br/> - $to: Where to copy it to</p> <p>Returns: <br/> - Success: $to <br/> - Failure: undef</p> </dd> 
<dt><b>munin_copy_node_toloc</b></dt> 
<dd>Copy hash node at. <p>Parameters: <br/> - $from: Hash node to copy <br/> - $to: Where to copy it to <br/> - $loc: Path to node under $to</p> <p>Returns: <br/> - Success: $to <br/> - Failure: undef</p> </dd> 
<dt><b>munin_createlock</b></dt> 
 
<dt><b>munin_delete</b></dt> 
 
<dt><b>munin_draw_field</b></dt> 
<dd>Check whether a field will be visible in the graph or not. <p>Parameters: <br/> - $hash: A ref to the hash node for the field</p> <p>Returns: <br/> - Success: Boolean; true if field will be graphed, false if not <br/> - Failure: undef</p> </dd> 
<dt><b>munin_field_status</b></dt> 
<dd>Gets current status of a field. <p>Parameters: <br/> - $hash: A ref to the field hash node <br/> - $limits: A ref to the root node of the limits tree <br/> - $check_draw: [optional] Ignore undrawn fields</p> <p>Returns: <br/> - Success: The status of the field <br/> - Failure: undef</p> </dd> 
<dt><b>munin_find_field</b></dt> 
<dd>Search a hash to find hash nodes with $field defined. <p>Parameters: <br/> - $hash: A hash ref to search <br/> - $field: The name of the field to search for, or a regex <br/> - $avoid: [optional] Stop traversing further down if this field is found</p> <p>Returns: <br/> - Success: A ref to an array of the hash nodes containing $field. <br/> - Failure: undef</p> </dd> 
<dt><b>munin_get</b></dt> 
<dd>Get variable. <p>Parameters: <br/> - $hash: Ref to hash node <br/> - $field: Name of field to get <br/> - $default: [optional] Value to return if $field isn't set</p> <p>Returns: <br/> - Success: field contents <br/> - Failure: $default if defined, else undef</p> </dd> 
<dt><b>munin_get_bool</b></dt> 
<dd>Get boolean variable. <p>Parameters: <br/> - $hash: Ref to hash node <br/> - $field: Name of field to get <br/> - $default: [optional] Value to return if $field isn't set</p> <p>Returns: <br/> - Success: 1 or 0 (true or false) <br/> - Failure: $default if defined, else undef</p> </dd> 
<dt><b>munin_get_bool_val</b></dt> 
 
<dt><b>munin_get_children</b></dt> 
<dd>Get all child hash nodes. <p>Parameters: <br/> - $hash: A hash ref to the parent node</p> <p>Returns: <br/> - Success: A ref to an array of the child nodes <br/> - Failure: undef</p> </dd> 
<dt><b>munin_get_field_order</b></dt> 
<dd>Get the field order in a graph. <p>Parameters: <br/> - $hash: A hash ref to the service</p> <p>Returns: <br/> - Success: A ref to an array of the field names <br/> - Failure: undef</p> </dd> 
<dt><b>munin_get_filename</b></dt> 
<dd>Get rrd filename for a field, without any bells or whistles. Used by munin-update to figure out which file to update. <p>Parameters: <br/> - $hash: Ref to hash field</p> <p>Returns: <br/> - Success: Full path to rrd file <br/> - Failure: undef</p> </dd> 
<dt><b>munin_get_html_filename</b></dt> 
<dd>Get the full path-name of an html file. <p>Parameters: <br/> - $hash: A ref to the service hash node</p> <p>Returns: <br/> - Success: The file name with full path <br/> - Failure: undef</p> </dd> 
<dt><b>munin_get_max_label_length</b></dt> 
<dd>Get the length of the longest label in a graph. <p>Parameters: <br/> - $hash: the graph in question <br/> - $order: A ref to an array of fields (graph_order)</p> <p>Returns: <br/> - Success: The length of the longest label in the graph <br/> - Failure: undef</p> </dd> 
<dt><b>munin_get_node</b></dt> 
<dd>Gets a node by loc. <p>Parameters: <br/> - $hash: A ref to the hash to set the variable in <br/> - $loc: A ref to an array with the full path of the node</p> <p>Returns: <br/> - Success: The node ref found by $loc <br/> - Failure: undef</p> </dd> 
<dt><b>munin_get_node_loc</b></dt> 
<dd>Get location array for hash node. <p>Parameters: <br/> - $hash: A ref to the node</p> <p>Returns: <br/> - Success: Ref to an array with the full path of the variable <br/> - Failure: undef</p> </dd> 
<dt><b>munin_get_node_name</b></dt> 
<dd>Return the name of the hash node supplied. <p>Parameters: <br/> - $hash: A ref to the hash node</p> <p>Returns: <br/> - Success: The name of the node</p> </dd> 
<dt><b>munin_get_node_partialpath</b></dt> 
<dd>Gets a node from a partial path. <p>Parameters: <br/> - $hash: A ref to the &quot;current&quot; location in the hash tree <br/> - $var: A path string with relative location (from the $hash).</p> <p>Returns: <br/> - Success: The node <br/> - Failure: undef</p> </dd> 
<dt><b>munin_get_parent</b></dt> 
<dd>Get parent node of a hash. <p>Parameters: <br/> - $hash: A ref to the node</p> <p>Returns: <br/> - Success: Ref to an parent <br/> - Failure: undef</p> </dd> 
<dt><b>munin_get_parent_name</b></dt> 
<dd>Return the name of the parent of the hash node supplied <p>Parameters: <br/> - $hash: A ref to the hash node</p> <p>Returns: <br/> - Success: The name of the parent node <br/> - Failure: If no parent node exists, &quot;none&quot; is returned.</p> </dd> 
<dt><b>munin_get_picture_filename</b></dt> 
<dd>Get the full path+name of a picture file. <p>Parameters: <br/> - $hash: A ref to the service hash node <br/> - $scale: [optional] The scale (day, week, year, month) <br/> - $sum: [optional] Boolean value, whether it's a sum graph or not.</p> <p>Returns: <br/> - Success: The file name with full path <br/> - Failure: undef</p> </dd> 
<dt><b>munin_get_picture_loc</b></dt> 
<dd>Get location array for hash node for picture purposes. Differs from munin_get_node_loc in that it honors #%#origin metadata <p>Parameters: <br/> - $hash: A ref to the node</p> <p>Returns: <br/> - Success: Ref to an array with the full path of the variable <br/> - Failure: undef</p> </dd> 
<dt><b>munin_get_root_node</b></dt> 
<dd>Get the root node of the hash tree. <p>Parameters: <br/> - $hash: A hash node to traverse up from</p> <p>Returns: <br/> - Success: A ref to the root hash node <br/> - Failure: undef</p> </dd> 
<dt><b>munin_get_rrd_filename</b></dt> 
<dd>Get the name of the rrd file corresponding to a field. Checks for lots of bells and whistles. This function is the correct one to use when figuring out where to fetch data from. <p>Parameters: <br/> - $field: The hash object of the field <br/> - $path: [optional] The path to the field (as given in graph_order/sum/stack/et al)</p> <p>Returns: <br/> - Success: A string with the filename of the rrd file <br/> - Failure: undef</p> </dd> 
<dt><b>munin_get_separated_node</b></dt> 
<dd>Copy a node to a separate node without &quot;specials&quot;. <p>Parameters: <br/> - $hash: The node to copy</p> <p>Returns: <br/> - Success: A ref to a new node without &quot;#%#&quot;-fields <br/> - Failure: undef</p> </dd> 
<dt><b>munin_get_var_path</b></dt> 
 
<dt><b>munin_getlock</b></dt> 
 
<dt><b>munin_graph_column_headers</b></dt> 
 
<dt><b>munin_has_subservices</b></dt> 
<dd> <pre>  munin_has_subservices($hash);
    </pre> <p>Checks whether the service represented by $hash has subservices (multigraph), and returns the result.</p> <p>Parameters: <br/> - $hash: Hash reference pointing to a service</p> <p>Returns: <br/> - true: if the hash is indeed a service, and said service has got subservices <br/> - false: otherwise</p> </dd> 
<dt><b>munin_mkdir_p</b></dt> 
<dd> <pre> munin_mkdir_p('/a/path/', oct('777'));
    </pre> <p>Make a directory and recursively any nonexistent directory in the path to it.</p> </dd> 
<dt><b>munin_node_status</b></dt> 
 
<dt><b>munin_nscasend</b></dt> 
 
<dt><b>munin_overwrite</b></dt> 
<dd>Take contents of one config-namespace and replace/insert the instances needed.</dd> 
<dt><b>munin_parse_config</b></dt> 
 
<dt><b>munin_path_to_loc</b></dt> 
<dd>Returns a loc array from a path string. <p>Parameters: <br/> - $path: A path string</p> <p>Returns: <br/> - Success: A ref to an array with the loc <br/> - Failure: undef</p> </dd> 
<dt><b>munin_readconfig_part</b></dt> 
<dd>Read a partial configuration <p>Parameters: <br/> - $what: name of the part that should be loaded (datafile or limits)</p> <p>Returns: <br/> - Success: a $config with the $specified part, but overwritten by $config</p> </dd> 
<dt><b>munin_removelock</b></dt> 
 
<dt><b>munin_runlock</b></dt> 
 
<dt><b>munin_service_status</b></dt> 
<dd>Gets current status of a service. <p>Parameters: <br/> - $hash: A ref to the field hash node <br/> - $limits: A ref to the root node of the limits tree <br/> - $check_draw: [optional] Ignore undrawn fields</p> <p>Returns: <br/> - Success: The status of the field <br/> - Failure: undef</p> </dd> 
<dt><b>munin_set</b></dt> 
<dd>Sets a variable in a hash. <p>Parameters: <br/> - $hash: A ref to the hash to set the variable in <br/> - $var: The name of the variable <br/> - $val: The value to set the variable to</p> <p>Returns: <br/> - Success: The $hash we were handed <br/> - Failure: undef</p> </dd> 
<dt><b>munin_set_var_loc</b></dt> 
<dd>Sets a variable in a hash. <p>Parameters: <br/> - $hash: A ref to the hash to set the variable in <br/> - $loc: A ref to an array with the full path of the variable <br/> - $val: The value to set the variable to</p> <p>Returns: <br/> - Success: The $hash we were handed <br/> - Failure: undef</p> </dd> 
<dt><b>munin_set_var_path</b></dt> 
<dd>Sets a variable in a hash. <p>Parameters: <br/> - $hash: A ref to the hash to set the variable in <br/> - $var: A string with the full path of the variable <br/> - $val: The value to set the variable to</p> <p>Returns: <br/> - Success: The $hash we were handed <br/> - Failure: The $hash we were handed</p> </dd> 
<dt><b>munin_writeconfig</b></dt> 
 
<dt><b>munin_writeconfig_loop</b></dt> 

</dl> <h2>COPYING</h2>
<p>Copyright (C) 2003-2007 Jimmy Olsen, Audun Ytterdal</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; version 2 dated June, 1991.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA.</p>
