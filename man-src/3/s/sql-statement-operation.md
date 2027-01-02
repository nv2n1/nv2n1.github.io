---
title: "SQL::Statement::Operation(3)"
name: "sql-statement-operation"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sql-statement-operation/"
description: "SQL::Statement::Operation::Neg – negate operation"
---

<p>SQL::Statement::Operation – base class for all operation terms</p> <h2>SYNOPSIS</h2>
<pre><code>  # create an operation with an SQL::Statement object as owner, specifying
  # the operation name (for error purposes), the left and the right
  # operand
  my $term = SQL::Statement::Operation-&gt;new( $owner, $op, $left, $right );
  # access the result of that operation
  $term-&gt;value( $eval );</code></pre><h2>DESCRIPTION</h2>
<p>SQL::Statement::Operation is an abstract base class providing the interface for all operation terms.</p> <h2>INHERITANCE</h2>
<pre>  SQL::Statement::Operation
  ISA SQL::Statement::Term
</pre> <h2>METHODS</h2> <h3>new</h3>
<p>Instantiates new operation term.</p> <h3>value</h3>
<p>Return the result of the operation of the term by calling operate</p> <h3>operate</h3>
<p><i>Abstract</i> method which will do the operation of the term. Must be overridden by derived classes.</p> <h3>op</h3>
<p>Returns the name of the executed operation.</p> <h3>left</h3>
<p>Returns the left operand (if any).</p> <h3>right</h3>
<p>Returns the right operand (if any).</p> <h3>DESTROY</h3>
<p>Destroys the term and undefines the weak reference to the owner as well as the stored operation, the left and the right operand.</p> <h2>NAME</h2>
<p>SQL::Statement::Operation::Neg - negate operation</p> <h2>SYNOPSIS</h2>
<pre>  # create an &lt;not&gt; operation with an SQL::Statement object as owner,
  # specifying the operation name, the left and B&lt;no&gt; right operand
  my $term = SQL::Statement::Neg-&gt;new( $owner, $op, $left, undef );
  # access the result of that operation
  $term-&gt;value( $eval );
</pre> <h2>DESCRIPTION</h2>
<p>SQL::Statement::Operation::Neg</p> <h2>INHERITANCE</h2>
<pre>  SQL::Statement::Operation::Neg
  ISA SQL::Statement::Operation
    ISA SQL::Statement::Term
</pre> <h2>METHODS</h2> <h3>operate</h3>
<p>Return the logical negated value of the left operand.</p> <h2>NAME</h2>
<p>SQL::Statement::Operation::And - and operation</p> <h2>SYNOPSIS</h2>
<pre>  # create an C&lt;and&gt; operation with an SQL::Statement object as owner,
  # specifying the operation name, the left and the right operand
  my $term = SQL::Statement::And-&gt;new( $owner, $op, $left, $right );
  # access the result of that operation
  $term-&gt;value( $eval );
</pre> <h2>DESCRIPTION</h2>
<p>SQL::Statement::Operation::And implements the logical &quot;and&quot; operation between two terms.</p> <h2>INHERITANCE</h2>
<pre>  SQL::Statement::Operation::And
  ISA SQL::Statement::Operation
    ISA SQL::Statement::Term
</pre> <h2>METHODS</h2> <h3>operate</h3>
<p>Return the result of the logical &quot;and&quot; operation for the values of the left and right operand.</p> <h2>NAME</h2>
<p>SQL::Statement::Operation::Or - or operation</p> <h2>SYNOPSIS</h2>
<pre>  # create an C&lt;or&gt; operation with an SQL::Statement object as owner,
  # specifying the operation name, the left and the right operand
  my $term = SQL::Statement::Or-&gt;new( $owner, $op, $left, $right );
  # access the result of that operation
  $term-&gt;value( $eval );
</pre> <h2>DESCRIPTION</h2>
<p>SQL::Statement::Operation::Or implements the logical &quot;or&quot; operation between two terms.</p> <h2>INHERITANCE</h2>
<pre>  SQL::Statement::Operation::Or
  ISA SQL::Statement::Operation
    ISA SQL::Statement::Term
</pre> <h2>METHODS</h2> <h3>operate</h3>
<p>Return the result of the logical &quot;or&quot; operation for the values of the left and right operand.</p> <h2>NAME</h2>
<p>SQL::Statement::Operation::Is - is operation</p> <h2>SYNOPSIS</h2>
<pre>  # create an C&lt;is&gt; operation with an SQL::Statement object as owner,
  # specifying the operation name, the left and the right operand
  my $term = SQL::Statement::Is-&gt;new( $owner, $op, $left, $right );
  # access the result of that operation
  $term-&gt;value( $eval );
</pre> <h2>DESCRIPTION</h2>
<p>SQL::Statement::Operation::Is supports: &quot;IS NULL&quot;, &quot;IS TRUE&quot; and &quot;IS FALSE&quot;. The right operand is always evaluated in boolean context in case of &quot;IS TRUE&quot; and &quot;IS FALSE&quot;. &quot;IS NULL&quot; returns <i>true</i> even if the left term is an empty string ('').</p> <h2>INHERITANCE</h2>
<pre>  SQL::Statement::Operation::Is
  ISA SQL::Statement::Operation
    ISA SQL::Statement::Term
</pre> <h2>METHODS</h2> <h3>operate</h3>
<p>Returns true when the left term is null, true or false - based on the requested right value.</p> <h2>NAME</h2>
<p>SQL::Statement::Operation::ANSI::Is - is operation</p> <h2>SYNOPSIS</h2>
<pre>  # create an C&lt;is&gt; operation with an SQL::Statement object as owner,
  # specifying the operation name, the left and the right operand
  my $term = SQL::Statement::Is-&gt;new( $owner, $op, $left, $right );
  # access the result of that operation
  $term-&gt;value( $eval );
</pre> <h2>DESCRIPTION</h2>
<p>SQL::Statement::Operation::ANSI::Is supports: &quot;IS NULL&quot;, &quot;IS TRUE&quot; and &quot;IS FALSE&quot;. The right operand is always evaluated in boolean context in case of &quot;IS TRUE&quot; and &quot;IS FALSE&quot;. &quot;IS NULL&quot; returns <i>true</i> if the right term is not defined, <i>false</i> otherwise.</p> <h2>INHERITANCE</h2>
<pre>  SQL::Statement::Operation::Is
  ISA SQL::Statement::Operation
    ISA SQL::Statement::Term
</pre> <h2>METHODS</h2> <h3>operate</h3>
<p>Returns true when the left term is null, true or false - based on the requested right value.</p> <h2>NAME</h2>
<p>SQL::Statement::Operation::Contains - in operation</p> <h2>SYNOPSIS</h2>
<pre>  # create an C&lt;in&gt; operation with an SQL::Statement object as owner,
  # specifying the operation name, the left and the right operand
  my $term = SQL::Statement::Contains-&gt;new( $owner, $op, $left, $right );
  # access the result of that operation
  $term-&gt;value( $eval );
</pre> <h2>DESCRIPTION</h2>
<p>SQL::Statement::Operation::Contains expects the right operand is an array of SQL::Statement::Term instances. It checks whether the left operand is in the list of the right operands or not like:</p>

<pre>  $left-&gt;value($eval) ~~ map { $_-&gt;value($eval) } @{$right}
</pre> <h2>INHERITANCE</h2>
<pre>  SQL::Statement::Operation::Contains
  ISA SQL::Statement::Operation
    ISA SQL::Statement::Term
</pre> <h2>METHODS</h2> <h3>operate</h3>
<p>Returns true when the left term is equal to any of the right terms</p> <h2>NAME</h2>
<p>SQL::Statement::Operation::Between - between operation</p> <h2>SYNOPSIS</h2>
<pre>  # create an C&lt;between&gt; operation with an SQL::Statement object as owner,
  # specifying the operation name, the left and the right operand
  my $term = SQL::Statement::Between-&gt;new( $owner, $op, $left, $right );
  # access the result of that operation
  $term-&gt;value( $eval );
</pre> <h2>DESCRIPTION</h2>
<p>SQL::Statement::Operation::Between expects the right operand is an array of 2 SQL::Statement::Term instances. It checks whether the left operand is between the right operands like:</p>

<pre>     ( $left-&gt;value($eval) &gt;= $right[0]-&gt;value($eval) )
  &amp;&amp; ( $left-&gt;value($eval) &lt;= $right[1]-&gt;value($eval) )
</pre> <h2>INHERITANCE</h2>
<pre>  SQL::Statement::Operation::Between
  ISA SQL::Statement::Operation
    ISA SQL::Statement::Term
</pre> <h2>METHODS</h2> <h3>operate</h3>
<p>Returns true when the left term is between both right terms</p> <h2>NAME</h2>
<p>SQL::Statement::Operation::Equality - abstract base class for comparisons</p> <h2>SYNOPSIS</h2>
<pre>  # create an C&lt;equality&gt; operation with an SQL::Statement object as owner,
  # specifying the operation name, the left and the right operand
  my $term = SQL::Statement::Equality-&gt;new( $owner, $op, $left, $right );
  # access the result of that operation
  $term-&gt;value( $eval );
</pre> <h2>DESCRIPTION</h2>
<p>SQL::Statement::Operation::Equality implements compare operations between two terms - choosing either numerical comparison or string comparison, depending whether both operands are numeric or not.</p> <h2>INHERITANCE</h2>
<pre>  SQL::Statement::Operation::Equality
  ISA SQL::Statement::Operation
    ISA SQL::Statement::Term
</pre> <h2>METHODS</h2> <h3>operate</h3>
<p>Return the result of the comparison.</p> <h3>numcmp</h3>
<p><i>Abstract</i> method which will do the numeric comparison of both terms. Must be overridden by derived classes.</p> <h3>strcmp</h3>
<p><i>Abstract</i> method which will do the string comparison of both terms. Must be overridden by derived classes.</p> <h2>NAME</h2>
<p>SQL::Statement::Operation::Equal - implements equal operation</p> <h2>SYNOPSIS</h2>
<pre>  # create an C&lt;equal&gt; operation with an SQL::Statement object as owner,
  # specifying the operation name, the left and the right operand
  my $term = SQL::Statement::Equal-&gt;new( $owner, $op, $left, $right );
  # access the result of that operation
  $term-&gt;value( $eval );
</pre> <h2>DESCRIPTION</h2>
<p>SQL::Statement::Operation::Equal implements compare operations between two numbers and two strings.</p> <h2>INHERITANCE</h2>
<pre>  SQL::Statement::Operation::Equal
  ISA SQL::Statement::Operation::Equality
    ISA SQL::Statement::Operation
      ISA SQL::Statement::Term
</pre> <h2>METHODS</h2> <h3>numcmp</h3>
<p>Return true when &quot;$left == $right&quot;</p> <h3>strcmp</h3>
<p>Return true when &quot;$left eq $right&quot;</p> <h2>NAME</h2>
<p>SQL::Statement::Operation::NotEqual - implements not equal operation</p> <h2>SYNOPSIS</h2>
<pre>  # create an C&lt;not equal&gt; operation with an SQL::Statement object as owner,
  # specifying the operation name, the left and the right operand
  my $term = SQL::Statement::NotEqual-&gt;new( $owner, $op, $left, $right );
  # access the result of that operation
  $term-&gt;value( $eval );
</pre> <h2>DESCRIPTION</h2>
<p>SQL::Statement::Operation::NotEqual implements negated compare operations between two numbers and two strings.</p> <h2>INHERITANCE</h2>
<pre>  SQL::Statement::Operation::NotEqual
  ISA SQL::Statement::Operation::Equality
    ISA SQL::Statement::Operation
      ISA SQL::Statement::Term
</pre> <h2>METHODS</h2> <h3>numcmp</h3>
<p>Return true when &quot;$left != $right&quot;</p> <h3>strcmp</h3>
<p>Return true when &quot;$left ne $right&quot;</p> <h2>NAME</h2>
<p>SQL::Statement::Operation::Lower - implements lower than operation</p> <h2>SYNOPSIS</h2>
<pre>  # create an C&lt;lower than&gt; operation with an SQL::Statement object as owner,
  # specifying the operation name, the left and the right operand
  my $term = SQL::Statement::Lower-&gt;new( $owner, $op, $left, $right );
  # access the result of that operation
  $term-&gt;value( $eval );
</pre> <h2>DESCRIPTION</h2>
<p>SQL::Statement::Operation::Lower implements lower than compare operations between two numbers and two strings.</p> <h2>INHERITANCE</h2>
<pre>  SQL::Statement::Operation::Lower
  ISA SQL::Statement::Operation::Equality
    ISA SQL::Statement::Operation
      ISA SQL::Statement::Term
</pre> <h2>METHODS</h2> <h3>numcmp</h3>
<p>Return true when &quot;$left &lt; $right&quot;</p> <h3>strcmp</h3>
<p>Return true when &quot;$left lt $right&quot;</p> <h2>NAME</h2>
<p>SQL::Statement::Operation::Greater - implements greater than operation</p> <h2>SYNOPSIS</h2>
<pre>  # create an C&lt;greater than&gt; operation with an SQL::Statement object as owner,
  # specifying the operation name, the left and the right operand
  my $term = SQL::Statement::Greater-&gt;new( $owner, $op, $left, $right );
  # access the result of that operation
  $term-&gt;value( $eval );
</pre> <h2>DESCRIPTION</h2>
<p>SQL::Statement::Operation::Greater implements greater than compare operations between two numbers and two strings.</p> <h2>INHERITANCE</h2>
<pre>  SQL::Statement::Operation::Greater
  ISA SQL::Statement::Operation::Equality
    ISA SQL::Statement::Operation
      ISA SQL::Statement::Term
</pre> <h2>METHODS</h2> <h3>numcmp</h3>
<p>Return true when $left  $right&gt;</p> <h3>strcmp</h3>
<p>Return true when &quot;$left gt $right&quot;</p> <h2>NAME</h2>
<p>SQL::Statement::Operation::LowerEqual - implements lower equal operation</p> <h2>SYNOPSIS</h2>
<pre>  # create an C&lt;lower equal&gt; operation with an SQL::Statement object as owner,
  # specifying the operation name, the left and the right operand
  my $term = SQL::Statement::LowerEqual-&gt;new( $owner, $op, $left, $right );
  # access the result of that operation
  $term-&gt;value( $eval );
</pre> <h2>DESCRIPTION</h2>
<p>SQL::Statement::Operation::LowerEqual implements lower equal compare operations between two numbers and two strings.</p> <h2>INHERITANCE</h2>
<pre>  SQL::Statement::Operation::LowerEqual
  ISA SQL::Statement::Operation::Equality
    ISA SQL::Statement::Operation
      ISA SQL::Statement::Term
</pre> <h2>METHODS</h2> <h3>numcmp</h3>
<p>Return true when &quot;$left &lt;= $right&quot;</p> <h3>strcmp</h3>
<p>Return true when &quot;$left le $right&quot;</p> <h2>NAME</h2>
<p>SQL::Statement::Operation::GreaterEqual - implements greater equal operation</p> <h2>SYNOPSIS</h2>
<pre>  # create an C&lt;greater equal&gt; operation with an SQL::Statement object as owner,
  # specifying the operation name, the left and the right operand
  my $term = SQL::Statement::GreaterEqual-&gt;new( $owner, $op, $left, $right );
  # access the result of that operation
  $term-&gt;value( $eval );
</pre> <h2>DESCRIPTION</h2>
<p>SQL::Statement::Operation::GreaterEqual implements greater equal compare operations between two numbers and two strings.</p> <h2>INHERITANCE</h2>
<pre>  SQL::Statement::Operation::GreaterEqual
  ISA SQL::Statement::Operation::Equality
    ISA SQL::Statement::Operation
      ISA SQL::Statement::Term
</pre> <h2>METHODS</h2> <h3>numcmp</h3>
<p>Return true when $left = $right&gt;</p> <h3>strcmp</h3>
<p>Return true when &quot;$left ge $right&quot;</p> <h2>NAME</h2>
<p>SQL::Statement::Operation::Regexp - abstract base class for comparisons based on regular expressions</p> <h2>SYNOPSIS</h2>
<pre>  # create an C&lt;regexp&gt; operation with an SQL::Statement object as owner,
  # specifying the operation name, the left and the right operand
  my $term = SQL::Statement::Regexp-&gt;new( $owner, $op, $left, $right );
  # access the result of that operation
  $term-&gt;value( $eval );
</pre> <h2>DESCRIPTION</h2>
<p>SQL::Statement::Operation::Regexp implements the comparisons for the &quot;LIKE&quot; operation family.</p> <h2>INHERITANCE</h2>
<pre>  SQL::Statement::Operation::Regexp
  ISA SQL::Statement::Operation
    ISA SQL::Statement::Term
</pre> <h2>METHODS</h2> <h3>operate</h3>
<p>Return the result of the comparison.</p> <h3>right</h3>
<p>Returns the regular expression based on the right term. The right term is expected to be constant - so &quot;a LIKE b&quot; in not supported.</p> <h3>regexp</h3>
<p><i>Abstract</i> method which must return a regular expression (&quot;qr//&quot;) from the given string. Must be overridden by derived classes.</p> <h2>NAME</h2>
<p>SQL::Statement::Operation::Like - implements the like operation</p> <h2>SYNOPSIS</h2>
<pre>  # create an C&lt;like&gt; operation with an SQL::Statement object as owner,
  # specifying the operation name, the left and the right operand
  my $term = SQL::Statement::Like-&gt;new( $owner, $op, $left, $right );
  # access the result of that operation
  $term-&gt;value( $eval );
</pre> <h2>DESCRIPTION</h2>
<p>SQL::Statement::Operation::Like is used to the comparisons for the &quot;LIKE&quot; operation.</p> <h2>INHERITANCE</h2>
<pre>  SQL::Statement::Operation::Like
  ISA SQL::Statement::Operation::Regexp
    ISA SQL::Statement::Operation
      ISA SQL::Statement::Term
</pre> <h2>METHODS</h2> <h3>regexp</h3>
<p>Returns &quot;qr/^$right$/s&quot;</p> <h2>NAME</h2>
<p>SQL::Statement::Operation::Clike - implements the clike operation</p> <h2>SYNOPSIS</h2>
<pre>  # create an C&lt;clike&gt; operation with an SQL::Statement object as owner,
  # specifying the operation name, the left and the right operand
  my $term = SQL::Statement::Clike-&gt;new( $owner, $op, $left, $right );
  # access the result of that operation
  $term-&gt;value( $eval );
</pre> <h2>DESCRIPTION</h2>
<p>SQL::Statement::Operation::Clike is used to the comparisons for the &quot;CLIKE&quot; operation.</p> <h2>INHERITANCE</h2>
<pre>  SQL::Statement::Operation::Clike
  ISA SQL::Statement::Operation::Regexp
    ISA SQL::Statement::Operation
      ISA SQL::Statement::Term
</pre> <h2>METHODS</h2> <h3>regexp</h3>
<p>Returns &quot;qr/^$right$/si&quot;</p> <h2>NAME</h2>
<p>SQL::Statement::Operation::RLike - implements the rlike operation</p> <h2>SYNOPSIS</h2>
<pre>  # create an C&lt;rlike&gt; operation with an SQL::Statement object as owner,
  # specifying the operation name, the left and the right operand
  my $term = SQL::Statement::RLike-&gt;new( $owner, $op, $left, $right );
  # access the result of that operation
  $term-&gt;value( $eval );
</pre> <h2>DESCRIPTION</h2>
<p>SQL::Statement::Operation::RLike is used to the comparisons for the &quot;RLIKE&quot; operation.</p> <h2>INHERITANCE</h2>
<pre>  SQL::Statement::Operation::RLike
  ISA SQL::Statement::Operation::Regexp
    ISA SQL::Statement::Operation
      ISA SQL::Statement::Term
</pre> <h2>METHODS</h2> <h3>regexp</h3>
<p>Returns &quot;qr/$right$/s&quot;</p> <h2>AUTHOR AND COPYRIGHT</h2>
<p>Copyright (c) 2009-2020 by Jens Rehsack: rehsackATcpan.org</p>
<p>All rights reserved.</p>
<p>You may distribute this module under the terms of either the GNU General Public License or the Artistic License, as specified in the Perl README file.</p>
