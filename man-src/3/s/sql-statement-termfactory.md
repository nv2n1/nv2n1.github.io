---
title: "SQL::Statement::TermFactory(3)"
name: "sql-statement-termfactory"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sql-statement-termfactory/"
description: "SQL::Statement::TermFactory – Factory for SQL::Statement::Term instances"
---

<p>SQL::Statement::TermFactory – Factory for SQL::Statement::Term instances</p> <h2>SYNOPSIS</h2>
<pre><code>  my $termFactory = SQL::Statement::TermFactory-&gt;new($stmt);
  my $whereTerms = $termFactory-&gt;buildCondition( $stmt-&gt;{where_clause} );
  my $col = $termFactory-&gt;buildCondition( $stmt-&gt;{col_obj}-&gt;{$name}-&gt;{content} );</code></pre><h2>DESCRIPTION</h2>
<p>This package implements a factory to create type and operation based terms. Those terms are used to access data from the table(s) - either when evaluating the where clause or returning column data.</p>
<p>The concept of a factory can be studied in <i>Design Patterns</i> by the Gang of Four. The concept of using polymorphism instead of conditions is suggested by Martin Fowler in his book <i>Refactoring</i>.</p> <h2>METHODS</h2> <h3>buildCondition</h3>
<p>Builds a condition object from a given (part of a) where clause. This method calls itself recursively for <i>predicates</i>.</p> <h2>AUTHOR AND COPYRIGHT</h2>
<p>Copyright (c) 2001,2005 by Jeff Zucker: jzuckerATcpan.org Copyright (c) 2009-2020 by Jens Rehsack: rehsackATcpan.org</p>
<p>All rights reserved.</p>
<p>You may distribute this module under the terms of either the GNU General Public License or the Artistic License, as specified in the Perl README file.</p>
