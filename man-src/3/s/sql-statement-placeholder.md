---
title: "SQL::Statement::Placeholder(3)"
name: "sql-statement-placeholder"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sql-statement-placeholder/"
description: "SQL::Statement::Placeholder – implements getting the next placeholder value"
---

<p>SQL::Statement::Placeholder – implements getting the next placeholder value</p> <h2>SYNOPSIS</h2>
<pre><code>  # create an placeholder term with an SQL::Statement object as owner
  # and the $argnum of the placeholder.
  my $term = SQL::Statement::Placeholder-&gt;new( $owner, $argnum );
  # access the result of that operation
  $term-&gt;value( $eval );</code></pre><h2>DESCRIPTION</h2>
<p>SQL::Statement::Placeholder implements getting the next placeholder value. Accessing a specific placeholder is currently unimplemented and not tested.</p> <h2>INHERITANCE</h2>
<pre>  SQL::Statement::Placeholder
  ISA SQL::Statement::Term
</pre> <h2>METHODS</h2> <h3>new</h3>
<p>Instantiates a new &quot;SQL::Statement::Placeholder&quot; instance.</p> <h3>value</h3>
<p>Returns the value of the next placeholder.</p> <h2>AUTHOR AND COPYRIGHT</h2>
<p>Copyright (c) 2009-2020 by Jens Rehsack: rehsackATcpan.org</p>
<p>All rights reserved.</p>
<p>You may distribute this module under the terms of either the GNU General Public License or the Artistic License, as specified in the Perl README file.</p>
