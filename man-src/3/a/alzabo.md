---
title: "Alzabo(3)"
name: "alzabo"
section: "3"
letter: "a"
url: "/docs/linux/man/3-alzabo/"
description: "Alzabo – A data modelling tool and RDBMS-OO mapper"
---

<p>Alzabo – A data modelling tool and RDBMS-OO mapper</p> <h2>SYNOPSIS</h2>
<pre><code>  Cannot be summarized here.</code></pre><h2>DESCRIPTION</h2> <h3>What is Alzabo?</h3>
<p>Alzabo is a suite of modules with two core functions. Its first use is as a data modelling tool. Through either a schema creation GUI, a perl program, or reverse engineering, you can create a set objects to represent a schema.</p>
<p>Its second function is as an RDBMS to object mapping system. Once you have created a schema, you can use the &quot;Alzabo::Runtime::Table&quot; and &quot;Alzabo::Runtime::Row&quot; classes to access its data. These classes offer a high level interface to common operations such as SQL &quot;SELECT&quot;, &quot;INSERT&quot;, &quot;DELETE&quot;, and &quot;UPDATE&quot; commands.</p>
<p>Because you can manipulate construct queries through object-oriented Perl, creating complex queries on the fly is much easier than it would be if you had to dynamically construct strings of SQL.</p>
<p>A higher level interface can be created through the use of the &quot;Alzabo::MethodMaker&quot; module. This module takes a schema object and auto-generates useful methods based on the tables, columns, and relationships it finds in the module. The code is generates can be integrated with your own code quite easily.</p>
<p>To take it a step further, you could then aggregate a set of rows from different tables into a larger container object which could understand the logical relationship between these tables.</p> <h3>What to Read?</h3>
<p>Alzabo has a lot of documentation. If you are primarily interested in using Alzabo as an RDBMS-OO wrapper, much of the documentation can be skipped. This assumes that you will create your schema via a schema creation GUI or via reverse engineering.</p>
<p>Here is the suggested reading order:</p>
<p>Introduction to Alzabo</p>
<p>The RDBMS-specific documentation:</p>

<p>Alzabo and MySQL</p><p>Alzabo and PostgreSQL</p> <p>The Alzabo::Runtime::Schema docs - The most important parts here are those related to loading a schema and connecting to a database. Also be sure to read about the &quot;join()&quot; method.</p>
<p>The Alzabo::Runtime::Table docs - This contains most of the methods used to fetch rows from the database, as well as the &quot;insert()&quot; method.</p>
<p>The Alzabo::Runtime::Row docs - The row objects contain the methods used to update, delete, and retrieve data from the database.</p>
<p>The Alzabo::Runtime::RowCursor docs - A cursor object that returns only a single row.</p>
<p>The Alzabo::Runtime::JoinCursor docs - A cursor object that returns multiple rows at once.</p>
<p>The Alzabo::MethodMaker docs - One of the most useful parts of Alzabo. This module can be used to auto-generate methods based on the structure of your schema.</p>
<p>The Alzabo::Runtime::UniqueRowCache docs - This describes the simple caching system included with Alzabo.</p>
<p>The Alzabo::Debug docs - How to turn on various kinds of debugging output.</p>
<p>The Alzabo::Exceptions docs - Describes the nature of all the exceptions used in Alzabo.</p>
<p>The FAQ.</p>
<p>The quick reference - A quick reference for the various methods of the Alzabo objects.</p> <h2>SCRIPTS</h2>
<p>Alzabo comes with a few handy scripts in the <i>eg/</i> directory of the distribution. These are:</p>
<ul> <li>alzabo_grep <p>Given a regex and a schema name, this script will print out the table and column name for all columns which match the regex.</p> </li> <li>alzabo_to_ascii <p>Given a schema name, this script will generate a set of simple ASCII tables for the schema.</p> </li>
</ul> <h2>SUPPORT</h2>
<p>The Alzabo docs are conveniently located online at http://www.alzabo.org/docs/.</p>
<p>There is also a mailing list. You can sign up at http://lists.sourceforge.net/lists/listinfo/alzabo-general.</p>
<p>Please don't email me directly. Use the list instead so others can see your questions.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2000-2003 David Rolsky. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p> <h2>AUTHOR</h2>
<p>Dave Rolsky, &lt;autarch@urth.org&gt;</p>
