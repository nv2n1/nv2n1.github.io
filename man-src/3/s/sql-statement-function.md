---
title: "SQL::Statement::Function(3)"
name: "sql-statement-function"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sql-statement-function/"
description: "SQL::Statement::Function::UserFunc – implements executing a perl subroutine"
---

<p>SQL::Statement::Function – abstract base class for all function executing terms</p> <h2>SYNOPSIS</h2>
<pre><code>  # this class does not have a common constructor, because all derived classes
  # have their special requirements</code></pre><h2>DESCRIPTION</h2>
<p>SQL::Statement::Function is an abstract base class providing the interface for all function executing terms.</p> <h2>INHERITANCE</h2>
<pre>  SQL::Statement::Function
  ISA SQL::Statement::Term
</pre> <h2>METHODS</h2> <h3>DESTROY</h3>
<p>Destroys the term and undefines the weak reference to the owner as well as the reference to the parameter list.</p> <h2>NAME</h2>
<p>SQL::Statement::Function::UserFunc - implements executing a perl subroutine</p> <h2>SYNOPSIS</h2>
<pre>  # create an user function term with an SQL::Statement object as owner,
  # specifying the function name, the subroutine name (full qualified)
  # and the parameters to the subroutine
  my $term = SQL::Statement::Function::UserFunc-&gt;new( $owner, $name, $sub, \@params );
  # access the result of that operation
  $term-&gt;value( $eval );
</pre> <h2>DESCRIPTION</h2>
<p>SQL::Statement::Function::UserFunc implements a term which returns the result of the specified subroutine.</p> <h2>INHERITANCE</h2>
<pre>  SQL::Statement::Function
  ISA SQL::Statement::Term
</pre> <h2>METHODS</h2> <h3>new</h3>
<p>Instantiates a new &quot;SQL::Statement::Function::UserFunc&quot; instance.</p> <h3>value</h3>
<p>Invokes the given subroutine with the values of the params and return it's result:</p>

<pre>    my @params = map { $_-&gt;value($eval); } @{ $self-&gt;{PARAMS} };
    return $subpkg-&gt;$subname( $self-&gt;{OWNER}, @params );
</pre> <h2>NAME</h2>
<p>SQL::Statement::Function::NumericEval - implements numeric evaluation of a term</p> <h2>SYNOPSIS</h2>
<pre>  # create an user function term with an SQL::Statement object as owner,
  # specifying the expression to evaluate and the parameters to the subroutine
  my $term = SQL::Statement::NumericEval-&gt;new( $owner, $expr, \@params );
  # access the result of that operation
  $term-&gt;value( $eval );
</pre> <h2>DESCRIPTION</h2>
<p>SQL::Statement::Function::NumericEval implements the numeric evaluation of a term. All parameters are expected to be numeric.</p> <h2>INHERITANCE</h2>
<pre>  SQL::Statement::Function::NumericEval
  ISA SQL::Statement::Function
    ISA SQL::Statement::Term
</pre> <h2>METHODS</h2> <h3>new</h3>
<p>Instantiates a new &quot;SQL::Statement::Function::NumericEval&quot; instance. Takes <i></i><i>$owner</i><i></i>, <i></i><i>$expr</i><i></i> and <i>\@params</i> as arguments (in specified order).</p> <h3>value</h3>
<p>Returns the result of the evaluated expression.</p> <h2>NAME</h2>
<p>SQL::Statement::Function::Trim - implements the built-in trim function support</p> <h2>SYNOPSIS</h2>
<pre>  # create an trim function term with an SQL::Statement object as owner,
  # specifying the spec, char and the parameters to the subroutine
  my $term = SQL::Statement::Trim-&gt;new( $owner, $spec, $char, \@params );
  # access the result of that operation
  $term-&gt;value( $eval );
</pre> <h2>DESCRIPTION</h2>
<p>SQL::Statement::Function::Trim implements string trimming.</p> <h2>INHERITANCE</h2>
<pre>  SQL::Statement::Function::Trim
  ISA SQL::Statement::Function
    ISA SQL::Statement::Term
</pre> <h2>METHODS</h2> <h3>new</h3>
<p>Instantiates a new &quot;SQL::Statement::Function::Trim&quot; instance. Takes <i></i><i>$owner</i><i></i>, <i></i><i>$spec</i><i></i>, <i></i><i>$char</i><i></i> and <i>\@params</i> as arguments (in specified order).</p>
<p>Meaning of the parameters:</p>
<dl> 
<dt><i></i><i>$spec</i><i></i></dt> 
<dd>Can be on of 'LEADING', 'TRAILING' 'BOTH'. Trims the leading chars, trailing chars or at both ends, respectively. <p>Defaults to 'BOTH'.</p> </dd> 
<dt><i></i><i>$char</i><i></i></dt> 
<dd>The character to trim - defaults to ' '</dd> 
<dt><i>\@params</i></dt> 
<dd>Expected to be an array with exact 1 element (more are not evaluated).</dd>
</dl> <h3>value</h3>
<p>Returns the trimmed value of first parameter argument.</p> <h2>NAME</h2>
<p>SQL::Statement::Function::SubString - implements the built-in sub-string function support</p> <h2>SYNOPSIS</h2>
<pre>  # create an substr function term with an SQL::Statement object as owner,
  # specifying the start and length of the sub string to extract from the
  # first element of \@params
  my $term = SQL::Statement::SubString-&gt;new( $owner, $start, $length, \@params );
  # access the result of that operation
  $term-&gt;value( $eval );
</pre> <h2>DESCRIPTION</h2>
<p>SQL::Statement::Function::SubString implements a sub-string extraction term.</p> <h2>INHERITANCE</h2>
<pre>  SQL::Statement::Function::SubString
  ISA SQL::Statement::Function
    ISA SQL::Statement::Term
</pre> <h2>METHODS</h2> <h3>new</h3>
<p>Instantiates a new &quot;SQL::Statement::Function::SubString&quot; instance. Takes <i></i><i>$owner</i><i></i>, <i></i><i>$start</i><i></i>, <i></i><i>$length</i><i></i> and <i>\@params</i> as arguments (in specified order).</p>
<p>Meaning of the parameters:</p>
<dl> 
<dt><i></i><i>$start</i><i></i></dt> 
<dd>Specifies the start position to extract the sub-string. This is expected to be a SQL::Statement::Term instance. The first character in a string has the position 1.</dd> 
<dt><i></i><i>$length</i><i></i></dt> 
<dd>Specifies the length of the extracted sub-string. This is expected to be a SQL::Statement::Term instance. <p>If omitted, everything to the end of the string is returned.</p> </dd> 
<dt><i>\@params</i></dt> 
<dd>Expected to be an array with exact 1 element (more are not evaluated).</dd>
</dl> <h3>value</h3>
<p>Returns the extracted sub-string value from first parameter argument.</p> <h2>NAME</h2>
<p>SQL::Statement::Function::StrConcat - implements the built-in string concatenation</p> <h2>SYNOPSIS</h2>
<pre>  # create an substr function term with an SQL::Statement object as owner
  # and \@params to concatenate
  my $term = SQL::Statement::StrConcat-&gt;new( $owner, \@params );
  # access the result of that operation
  $term-&gt;value( $eval );
</pre> <h2>DESCRIPTION</h2>
<p>SQL::Statement::Function::StrConcat implements a string concatenation term.</p> <h2>INHERITANCE</h2>
<pre>  SQL::Statement::Function::StrConcat
  ISA SQL::Statement::Function
    ISA SQL::Statement::Term
</pre> <h2>METHODS</h2> <h3>new</h3>
<p>Instantiates a new &quot;SQL::Statement::Function::StrConcat&quot; instance.</p> <h3>value</h3>
<p>Returns the concatenated string composed of the parameter values.</p> <h2>AUTHOR AND COPYRIGHT</h2>
<p>Copyright (c) 2009-2020 by Jens Rehsack: rehsackATcpan.org</p>
<p>All rights reserved.</p>
<p>You may distribute this module under the terms of either the GNU General Public License or the Artistic License, as specified in the Perl README file.</p>
