---
title: "m17nDatabase(3)"
name: "m17ndatabase"
section: "3"
letter: "m"
url: "/docs/linux/man/3-m17ndatabase/"
description: "m17nDatabase_-_Data – – The m17n database and API for it."
---

<p>m17nDatabase_-_Data – - The m17n database and API for it.</p>
 <h2>SYNOPSIS</h2>
<h3>Typedefs</h3><pre><code>typedef struct MDatabase MDatabase
Type of database.</code></pre><h3>Functions</h3><p>MDatabase * mdatabase_find (MSymbol tag0, MSymbol tag1, MSymbol tag2, MSymbol tag3) Look for a data in the database. MPlist * mdatabase_list (MSymbol tag0, MSymbol tag1, MSymbol tag2, MSymbol tag3) Return a data list of the m17n database. MDatabase * mdatabase_define (MSymbol tag0, MSymbol tag1, MSymbol tag2, MSymbol tag3, void *(*loader)(MSymbol *, void *), void *extra_info) Define a data of the m17n database. void * mdatabase_load (MDatabase *mdb) Load a data from the database. MSymbol * mdatabase_tag (MDatabase *mdb) Get tags of a data.</p><h3>Variables</h3><p>char * mdatabase_dir</p><h2>Detailed Description</h2>
<p>The m17n database and API for it.</p>
<p>Directory for application specific data.</p>
<p>The m17n library acquires various kinds of information from data in the <i> m17n database</i> on demand. Application programs can also add/load their original data to/from the m17n database by setting the variable <b>mdatabase_dir</b> to an application-specific directory and storing data in it. Users can overwrite those data by storing preferable data in the directory specified by the environment variable 'M17NDIR', or if it is not set, in the directory '~/.m17n.d'.</p>
<p>The m17n database contains multiple heterogeneous data, and each data is identified by four tags; TAG0, TAG1, TAG2, TAG3. Each tag must be a symbol.</p>
<p>TAG0 specifies the type of data stored in the database as below.</p>

<dl> 
<dt>•</dt> 
<dd>If TAG0 is <b>Mchar_table</b>, the data is of the <i>chartable</i> <i>type</i> and provides information about each character. In this case, TAG1 specifies the type of the information and must be <b>Msymbol</b>, <b>Minteger</b>, <b>Mstring</b>, <b>Mtext</b>, or <b>Mplist</b>. TAG2 and TAG3 can be any symbols.</dd>
</dl>

<dl> 
<dt>•</dt> 
<dd>If TAG0 is <b>Mcharset</b>, the data is of the <i>charset</i> <i>type</i> and provides a decode/encode mapping table for a charset. In this case, TAG1 must be a symbol representing a charset. TAG2 and TAG3 can be any symbols.</dd>
</dl>

<dl> 
<dt>•</dt> 
<dd>If TAG0 is neither <b>Mchar_table</b> nor <b>Mcharset</b>, the data is of the <i>plist</i> <i>type</i>. See the documentation of the <b>mdatabase_load()</b> function for the details. <br/> In this case, TAG1, TAG2, and TAG3 can be any symbols.</dd>
</dl>
<p>The notation &lt;TAG0, TAG1, TAG2, TAG3&gt; means a data with those tags.</p>
<p>Application programs first calls the <b>mdatabase_find()</b> function to get a pointer to an object of the type <b>MDatabase</b>. That object holds information about the specified data. When it is successfully returned, the <b>mdatabase_load()</b> function loads the data. The implementation of the structure <b>MDatabase</b> is concealed from application programs.</p>
<p>If an application program wants to provide a data specific to the program or a data overriding what supplied by the m17n database, it must set this variable to a name of directory that contains the data files before it calls the macro <b>M17N_INIT()</b>. The directory may contain a file 'mdb.dir' which contains a list of data definitions in the format described in <b>mdbDir(5)</b>.</p>
<p>The default value is NULL.</p>
 <h2>Typedef Documentation</h2> <h3>typedef struct <b>MDatabase</b> <b>MDatabase</b></h3>
<p>Type of database. &lt;&gt;</p>
<p>The type <b>MDatabase</b> is for a database object. Its internal structure is concealed from an application program.</p>
 <h2>Variable Documentation</h2> <h3>char* mdatabase_dir</h3> <h2>Author</h2>
<p>Generated automatically by Doxygen for The m17n Library from the source code.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
