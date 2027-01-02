---
title: "Parse::Dia::SQL::Utils(3)"
name: "parse-dia-sql-utils"
section: "3"
letter: "p"
url: "/docs/linux/man/3-parse-dia-sql-utils/"
description: "Parse::Dia::SQL::Utils – Helper class for Parse::Dia::SQL."
---

<p>Parse::Dia::SQL::Utils – Helper class for Parse::Dia::SQL.</p> <h2>SYNOPSIS</h2>
<pre><code>  Not to be used directly.</code></pre><h2>DESCRIPTION</h2>
<p>Utility functions for Parse::Dia::SQL.</p> <h3>set_default_pk</h3>
<p>Define primary key column names and types for automatic generation of primary keys in tables that need them, but do not have them defined.</p> <h3>new</h3>
<p>The constructor. No arguments.</p> <h3>new</h3> <h3>get_node_attribute_values</h3>
<p>Given a node with dia:attribute nodes inside it, go through the dia:attribute nodes with attribute &quot;name='...'&quot; and return the string values</p>
<p>@infosToGet is an array of strings, where the first character is the data type to get, and the remaining characters are the name to parse for. first character legal values are:</p>

<pre>   a = alpha
   9 = numeric
   b = boolean
</pre>
<p>example: aname, 9dollars, bkillOrNot</p> <h3>get_string_from_node</h3>
<p>If it looks like &lt;thingy&gt;&lt;dia:string&gt;value&lt;/dia:string&gt;&lt;/thingy&gt; then we will get the 'value' part out given the node is 'thingy'.</p> <h3>get_value_from_object</h3>
<p>Given an object, node name, attribute name, attribute value, and value to retrieve type, find the info and return it.</p> <h3>get_node_from_object</h3>
<p>Given an object, node name, attribute name, and attribute value, return the node that has all these things.</p> <h3>name_case</h3>
<p>Transform case for name comparisons to that of the database; leave unchanged if -C (preserve case) is in effect. Only sybase is known to be case sensitive.</p> <h3>get_num_from_node</h3>
<p>Return value part of &lt;dia:enum val=&quot;value&quot;&gt;&lt;/thingy&gt;.</p> <h3>get_bool_from_node</h3>
<p>Return value part of &lt;thingy&gt;&lt;dia:boolean val=&quot;value&quot;&gt;&lt;/thingy&gt;.</p> <h3>classify_multiplicity</h3>
<p>Look at a multiplicity descriptor and classify it as 'one' (1, or 1..1), 'zone' (0..1), 'many' (n..m, n..*, where n &gt; 1, m &gt;= n) and 'zmany' (0..n, 0..*, where n &gt; 1)</p> <h3>attlist_from_names</h3>
<p>Generate a list of attributes from a comma-separated list of names by looking up a class' attribute table.</p> <h3>names_from_attlist</h3>
<p>Generate a comma-separated list of attribute names from a list of attributes.</p> <h3>check_att_list_types</h3>
<p>Check that a list of primary key attributes has types corresponding to the types in a list of foreign key attributes</p> <h3>get_base_type</h3>
<p>Check that a list of primary key attributes has types corresponding to the types in a list of foreign key attributes.</p>
<p>Returns base type of some DMBS specific types (eg in PostgreSQL serial is integer).</p>
<p>AFF note: This is better implemented in each sql formatter class.</p> <h3>make_name</h3>
<p>Generate a longer name from parts supplied. Except for the first part, the first letter of each part is capitalised. If lcFirstWord is set, then any initial string of capitals in the first part is made lower case; otherwise the first part is left unchanged.</p>
<p>Dies if $self-&gt;{db} is not set.</p>
<p>The @parts_org values are save for &quot;Desperation time&quot; :)</p> <h3>name_scramble</h3>
<p>PSuda: Name scrambling helper function, for code which auto-generates names. Takes one arg, which is string to use for md5 hashing. This returns names which consist entirely of underscores and alphanumeric characters, and starts with one or more alpha characters.</p> <h3>mangle_name</h3>
<p>Get a name to mangle and mangle it to the length specified -- avoid too much manglification if the name is only slightly long, but mangle lots if it's a lot longer than the specified length.</p> <h3>add_default_pk</h3>
<p>For -p - add a default primary key to a parsed table definition</p>
<p>TODO : Add a meaningful return value.</p> <h3>add_default_fk</h3>
<p>For -f - add missing parts of a default foreign key to a parsed table definition.</p>
