---
title: "Alzabo::Exceptions(3)"
name: "alzabo-exceptions"
section: "3"
letter: "a"
url: "/docs/linux/man/3-alzabo-exceptions/"
description: "Alzabo::Exceptions – Creates all exception subclasses used in Alzabo."
---

<p>Alzabo::Exceptions – Creates all exception subclasses used in Alzabo.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Alzabo::Exceptions;</code></pre><h2>DESCRIPTION</h2>
<p>Using this class creates all the exceptions classes used by Alzabo (via the &quot;Exception::Class&quot; class).</p>
<p>See &quot;Exception::Class&quot; for more information on how this is done.</p> <h2>EXCEPTION CLASSES</h2>
<ul> <li>Alzabo::Exception <p>This is the base class for all exceptions generated within Alzabo (all exceptions should return true for &quot;$@-&gt;isa('Alzabo::Exception')&quot; except those that are generated via internal Perl errors).</p> </li> <li>Alzabo::Exception::Driver <p>An error occured while accessing a database. See &quot;Alzabo::Driver&quot; for more details.</p> </li> <li>Alzabo::Exception::Eval <p>An attempt to eval something returned an error.</p> </li> <li>Alzabo::Exception::Logic <p>Alzabo was asked to do something logically impossible, like retrieve rows for a table without a primary key.</p> </li> <li>Alzabo::Exception::NoSuchRow <p>An attempt was made to fetch data from the database with a primary key that does not actually exist in the specified table.</p> </li> <li>Alzabo::Exception::NotNullable <p>An attempt was made to set a non-nullable column to &quot;NULL&quot;. The &quot;column_name&quot;, &quot;table_name&quot;, and &quot;schema_name&quot; fields can be used to identify the exact column.</p> </li> <li>Alzabo::Exception::Panic <p>This exception is thrown when something completely unexpected happens (think Monty Python).</p> </li> <li>Alzabo::Exception::Params <p>This exception is thrown when there is a problem with the parameters passed to a method or function. These problems can include missing parameters, invalid values, etc.</p> </li> <li>Alzabo::Exception::RDBMSRules <p>A rule for the relevant RDBMS was violated (bad schema name, table name, column attribute, etc.)</p> </li> <li>Alzabo::Exception::ReferentialIntegrity <p>An insert/update/delete was attempted that would violate referential integrity constraints.</p> </li> <li>Alzabo::Exception::SQL <p>An error thrown when there is an attempt to generate invalid SQL via the Alzabo::SQLMaker module.</p> </li> <li>Alzabo::Exception::Storable <p>A error when trying to freeze, thaw, or clone an object using Storable.</p> </li> <li>Alzabo::Exception::System <p>Some sort of system call (file read/write, stat, etc.) failed.</p> </li> <li>Alzabo::Exception::VirtualMethod <p>A virtual method was called. This indicates that this method should be subclassed.</p> </li>
</ul> <h2>AUTHOR</h2>
<p>Dave Rolsky, &lt;autarch@urth.org&gt;</p>
