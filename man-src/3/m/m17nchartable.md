---
title: "m17nChartable(3)"
name: "m17nchartable"
section: "3"
letter: "m"
url: "/docs/linux/man/3-m17nchartable/"
description: "m17nChartable_-_Chart – – Chartable objects and API for them."
---

<p>m17nChartable_-_Chart – - Chartable objects and API for them.</p>
 <h2>SYNOPSIS</h2>
<h3>Typedefs</h3><pre><code>typedef struct MCharTable MCharTable
Type of chartables.</code></pre><h3>Functions</h3><p>MCharTable * mchartable (MSymbol key, void *default_value) Create a new chartable. int mchartable_min_char (MCharTable *table) Return the minimum character whose value is set in a chartabe. int mchartable_max_char (MCharTable *table) Return the maximum character whose value is set in a chartabe. void * mchartable_lookup (MCharTable *table, int c) Return the assigned value of a character in a chartable. int mchartable_set (MCharTable *table, int c, void *val) Assign a value to a character in a chartable. int mchartable_set_range (MCharTable *table, int from, int to, void *val) Assign a value to the characters in the specified range. void mchartable_range (MCharTable *table, int *from, int *to) Search for characters that have non-default value. int mchartable_map (MCharTable *table, void *ignore, void(*func)(int, int, void *, void *), void *func_arg) Call a function for characters in a chartable.</p><h3>Variables</h3><p>MSymbol Mchar_table</p><h2>Detailed Description</h2>
<p>Chartable objects and API for them.</p>
<p>Symbol whose name is 'char-table'.</p>
<p>The m17n library supports enormous number of characters. Thus, if attributes of each character are to be stored in a simple array, such an array would be impractically big. The attributes usually used, however, are often assigned only to a range of characters. Even when all characters have attributes, characters of consecutive character code tend to have the same attribute values.</p>
<p>The m17n library utilizes this tendency to store characters and their attribute values efficiently in an object called <i>Chartable</i>. Although a chartable object is not a simple array, application programs can handle a chartable as if it is an array. Attribute values of a character can be obtained by accessing a Chartable for the attribute with the character code of the specified character.</p>
<p>A chartable is a managed object. <br/>
</p>
<p>The symbol Mchar_table<i> has the name 'char-table'</i>.</p>
 <h2>Typedef Documentation</h2> <h3>typedef struct <b>MCharTable</b> <b>MCharTable</b></h3>
<p>Type of chartables. &lt;&gt;</p>
<p>The type <b>MCharTable</b> is for a <i>chartable</i> objects. Its internal structure is concealed from application programs.</p>
 <h2>Variable Documentation</h2> <h3>MSymbol Mchar_table</h3> <h2>Author</h2>
<p>Generated automatically by Doxygen for The m17n Library from the source code.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
