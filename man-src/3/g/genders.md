---
title: "Genders(3)"
name: "genders"
section: "3"
letter: "g"
url: "/docs/linux/man/3-genders/"
description: "Genders – Perl library for querying a genders file"
---

<p>Genders – Perl library for querying a genders file</p> <h2>SYNOPSIS</h2>
<pre><code> use Genders;
 $Genders::GENDERS_DEFAULT_FILE;
 $obj = Genders-&gt;new([$filename])
 $obj-&gt;debug($num)
 $obj-&gt;getnodename()
 $obj-&gt;getnodes([$attr, [$val]])
 $obj-&gt;getattr([$node])
 $obj-&gt;getattr_all()
 $obj-&gt;getattrval($attr, [$node])
 $obj-&gt;testattr($attr, [$node])
 $obj-&gt;testattrval($attr, $val, [$node])
 $obj-&gt;isnode([$node])
 $obj-&gt;isattr($attr)
 $obj-&gt;isattrval($attr, $val)
 $obj-&gt;index_attrvals($attr)
 $obj-&gt;query($query)
 $obj-&gt;testquery($query, [$node])</code></pre><h2>DESCRIPTION</h2>
<p>This package provides a perl interface for querying a genders file.</p>
<dl> 
<dt><b>Genders-&gt;new([$filename])</b></dt> 
<dd>Creates a Genders object and load genders data from the specified file. If the genders file is not specified, the default genders file will be used. Returns undef if file cannot be read.</dd> 
<dt><b></b><b>$obj</b><b>-&gt;debug($num)</b></dt> 
<dd>Set the debug level in the genders object. By default, the debug level is 0 and all debugging is turned off. To turn it on, set the level to 1.</dd> 
<dt><b></b><b>$obj</b><b>-&gt;</b><b><i>getnodename()</i></b><b></b></dt> 
<dd>Returns the name of the current node.</dd> 
<dt><b></b><b>$obj</b><b>-&gt;getnodes([$attr, [$val]])</b></dt> 
<dd>Returns a list of nodes with the specified attribute and value. If a value is not specified only the attribute is considered. If the attribute is not specified, all nodes listed in the genders file are returned.</dd> 
<dt><b></b><b>$obj</b><b>-&gt;getattr([$node])</b></dt> 
<dd>Returns a list of attributes for the specified node. If the node is not specified, the local node's attributes returned.</dd> 
<dt><b></b><b>$obj</b><b>-&gt;</b><b><i>getattr_all()</i></b><b></b></dt> 
<dd>Returns a list of all attributes listed in the genders file.</dd> 
<dt><b></b><b>$obj</b><b>-&gt;getattrval($attr, [$node])</b></dt> 
<dd>Returns the value of the specified attribute for the specified node. If the attribute does not exist or the attribute has no value, an empty string is returned. If the node is not specified, the local node's attribute value is returned.</dd> 
<dt><b></b><b>$obj</b><b>-&gt;testattr($attr, [$node])</b></dt> 
<dd>Returns 1 if the specified node has the specified attribute, 0 if it does not. If the node is not specified, the local node is checked.</dd> 
<dt><b></b><b>$obj</b><b>-&gt;testattrval($attr, </b><b><i>$val</i></b><b>, [$node])</b></dt> 
<dd>Returns 1 if the specified node has the specified attribute and value, 0 if it does not. If the node is not specified, the local node is checked.</dd> 
<dt><b></b><b>$obj</b><b>-&gt;isnode([$node])</b></dt> 
<dd>Returns 1 if the specified node is listed in the genders file, 0 if it is not. If the node is not specified, the local node is checked.</dd> 
<dt><b></b><b>$obj</b><b>-&gt;isattr($attr)</b></dt> 
<dd>Returns 1 if the specified attribute is listed in the genders file, 0 if it is not.</dd> 
<dt><b></b><b>$obj</b><b>-&gt;isattrval($attr, </b><b><i>$val</i></b><b>)</b></dt> 
<dd>Returns 1 if the specified attribute is equal to the specified value for some node in the genders file, 0 if it is not.</dd> 
<dt><b></b><b>$obj</b><b>-&gt;index_attrvals($attr)</b></dt> 
<dd>Internally indexes genders attribute values for faster search times. Subsequent calls with a different attribute will overwrite earlier indexes.</dd> 
<dt><b></b><b>$obj</b><b>-&gt;query($query)</b></dt> 
<dd>Returns a list of nodes specified by a genders query. A genders query is based on the union, intersection, set difference, or complement between genders attributes and values. Union is represented by two pipe symbols ('||'), intersection by two ampersand symbols ('&amp;&amp;'), difference by two minus symbols ('--'), and complement by a tilde ('~') Operations are performed from left to right. Parentheses may be used to change the order of operations. For example, the following query would retrieve all nodes other than management or login nodes: &quot;~(mgmt||login)&quot;. If the query is not specified, all nodes listed in the genders file are returned.</dd> 
<dt><b></b><b>$obj</b><b>-&gt;testquery($query, [$node])</b></dt> 
<dd>Returns 1 if the specified node meets the conditions of the specified query, 0 if it does not. If the node is not specified, the local node is checked.</dd>
</dl> <h2>AUTHOR</h2>
<p>Albert Chu &lt;chu11@llnl.gov&gt;</p> <h2>SEE ALSO</h2>
<p>Libgenders.</p>
<p>libgenders.</p>
