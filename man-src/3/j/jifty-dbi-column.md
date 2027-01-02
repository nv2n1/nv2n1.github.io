---
title: "Jifty::DBI::Column(3)"
name: "jifty-dbi-column"
section: "3"
letter: "j"
url: "/docs/linux/man/3-jifty-dbi-column/"
description: "Jifty::DBI::Column – Encapsulates a single column in a Jifty::DBI::Record table"
---

<p>Jifty::DBI::Column – Encapsulates a single column in a Jifty::DBI::Record table</p> <h2>DESCRIPTION</h2>
<p>This class encapsulates a single column in a Jifty::DBI::Record table description. It replaces the _accessible method in Jifty::DBI::Record.</p>
<p>It has the following accessors: &quot;name type default validator boolean refers_to readable writable length&quot;.</p> <h3>new</h3> <h3>is_numeric</h3>
<p>Returns true if the column is of some numeric type, otherwise returns false.</p> <h3>is_string</h3>
<p>Returns true if this column is a text field</p> <h3>is_boolean</h3>
<p>Returns true if this column is a boolean</p> <h3>serialize_metadata</h3>
<p>Returns a hash describing this column object with enough detail to fully describe it in the database. Intentionally skips &quot;record_class&quot;, all column attributes starting with &quot;_&quot;, and all column attributes which are undefined. The &quot;known&quot; attributes in the &quot;attributes&quot; hash are flattened and returned as well. The list of known attributes are:</p>
<dl> 
<dt>container</dt> 
 
<dt>label hints render_as</dt> 
 
<dt>display_length</dt> 
 
<dt>valid_values</dt> 
 
<dt>available_values</dt> 
 
<dt>autocompleted</dt> 
 
<dt>documentation</dt> 
 
<dt>no_placeholder</dt> 
<dd>Setting this to a true value causes &quot;load_by_cols&quot; in Jifty::DBI::record to not use a placeholder when loading the column. This can allow the database to come up with better query plans in some cases.</dd>
</dl> <h3>serialize_metadata2</h3>
<p>Returns a hash describing this column object with enough detail to fully describe it in the database. Intentionally skips &quot;record_class&quot;, all column attributes starting with &quot;_&quot;, and all column attributes which are undefined.</p> <h3>validator</h3>
<p>Gets/sets the validator coderef for the column.</p> <h3>read</h3>
<p>DEPRECATED. Use &quot;$column-&gt;readable&quot; instead.</p> <h3>write</h3>
<p>DEPRECATED. Use &quot;$column-&gt;writable&quot; instead.</p> <h3>length</h3>
<p>DEPRECATED. Use &quot;$column-&gt;max_length&quot; instead.</p> <h3>until</h3>
<p>DEPRECATED. Use &quot;$column-&gt;till&quot; instead.</p> <h3>active</h3>
<p>Returns the a true value if the column method exists for the current application version. The current application version is determined by checking the &quot;schema_version&quot; in Jifty::DBI::Record of the column's &quot;record_class&quot;. This method returns a false value if the column is not yet been added or has been dropped.</p>
<p>This method returns a false value under these circumstances:</p>
<ul> <li>Both the &quot;since&quot; trait and &quot;schema_version&quot; method are defined and &quot;schema_version&quot; is less than the version set on &quot;since&quot;.</li> <li>Both the &quot;till&quot; trait and &quot;schema_version&quot; method are defined and &quot;schema_version&quot; is greater than or equal to the version set on &quot;till&quot;.</li>
</ul>
<p>Otherwise, this method returns true.</p>
