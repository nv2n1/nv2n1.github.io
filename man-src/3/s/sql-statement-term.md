---
title: "SQL::Statement::Term(3)"
name: "sql-statement-term"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sql-statement-term/"
description: "SQL::Statement::ConstantTerm – term for constant values"
---

<p>SQL::Statement::Term – base class for all terms</p> <h2>SYNOPSIS</h2>
<pre><code>  # create a term with an SQL::Statement object as owner
  my $term = SQL::Statement::Term-&gt;new( $owner );
  # access the value of that term
  $term-&gt;value( $eval );</code></pre><h2>DESCRIPTION</h2>
<p>SQL::Statement::Term is an abstract base class providing the interface for all terms.</p> <h2>INHERITANCE</h2>
<pre>  SQL::Statement::Term
</pre> <h2>METHODS</h2> <h3>new</h3>
<p>Instantiates new term and stores a weak reference to the owner.</p> <h3>value</h3>
<p><i>Abstract</i> method which will return the value of the term. Must be overridden by derived classes.</p> <h3>DESTROY</h3>
<p>Destroys the term and undefines the weak reference to the owner.</p> <h2>NAME</h2>
<p>SQL::Statement::ConstantTerm - term for constant values</p> <h2>SYNOPSIS</h2>
<pre>  # create a term with an SQL::Statement object as owner
  my $term = SQL::Statement::ConstantTerm-&gt;new( $owner, 'foo' );
  # access the value of that term - returns 'foo'
  $term-&gt;value( $eval );
</pre> <h2>DESCRIPTION</h2>
<p>SQL::Statement::ConstantTerm implements a term which will always return the same constant value.</p> <h2>INHERITANCE</h2>
<pre>  SQL::Statement::ConstantTerm
  ISA SQL::Statement::Term
</pre> <h2>METHODS</h2> <h3>new</h3>
<p>Instantiates new term and stores the constant to deliver and a weak reference to the owner.</p> <h3>value</h3>
<p>Returns the specified constant.</p> <h2>NAME</h2>
<p>SQL::Statement::ColumnValue - term for column values</p> <h2>SYNOPSIS</h2>
<pre>  # create a term with an SQL::Statement object as owner
  my $term = SQL::Statement::ColumnValue-&gt;new( $owner, 'id' );
  # access the value of that term - returns the value of the column 'id'
  # of the currently active row in $eval
  $term-&gt;value( $eval );
</pre> <h2>DESCRIPTION</h2>
<p>SQL::Statement::ColumnValue implements a term which will return the specified column of the active row.</p> <h2>INHERITANCE</h2>
<pre>  SQL::Statement::ColumnValue
  ISA SQL::Statement::Term
</pre> <h2>METHODS</h2> <h3>new</h3>
<p>Instantiates new term and stores the column name to deliver and a weak reference to the owner.</p> <h3>value</h3>
<p>Returns the specified column value.</p> <h2>AUTHOR AND COPYRIGHT</h2>
<p>Copyright (c) 2009-2020 by Jens Rehsack: rehsackATcpan.org</p>
<p>All rights reserved.</p>
<p>You may distribute this module under the terms of either the GNU General Public License or the Artistic License, as specified in the Perl README file.</p>
