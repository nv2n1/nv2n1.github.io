---
title: "SQL::Statement::Functions(3)"
name: "sql-statement-functions"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sql-statement-functions/"
description: "SQL::Statement::Functions – built-in & user-defined SQL functions"
---

<p>SQL::Statement::Functions – built-in &amp; user-defined SQL functions</p> <h2>SYNOPSIS</h2>
<pre><code> SELECT Func(args);
 SELECT * FROM Func(args);
 SELECT * FROM x WHERE Funcs(args);
 SELECT * FROM x WHERE y &lt; Funcs(args);</code></pre><h2>DESCRIPTION</h2>
<p>This module contains the built-in functions for SQL::Parser and SQL::Statement. All of the functions are also available in any DBDs that subclass those modules (e.g. DBD::CSV, DBD::DBM, DBD::File, DBD::AnyData, DBD::Excel, etc.).</p>
<p>This documentation covers built-in functions and also explains how to create your own functions to supplement the built-in ones. It's easy. If you create one that is generally useful, see below for how to submit it to become a built-in function.</p> <h2>Function syntax</h2>
<p>When using SQL::Statement/SQL::Parser directly to parse SQL, functions (either built-in or user-defined) may occur anywhere in a SQL statement that values, column names, table names, or predicates may occur. When using the modules through a DBD or in any other context in which the SQL is both parsed and executed, functions can occur in the same places except that they can not occur in the column selection clause of a SELECT statement that contains a FROM clause.</p>

<pre> # valid for both parsing and executing
     SELECT MyFunc(args);
     SELECT * FROM MyFunc(args);
     SELECT * FROM x WHERE MyFuncs(args);
     SELECT * FROM x WHERE y &lt; MyFuncs(args);
 # valid only for parsing (won't work from a DBD)
     SELECT MyFunc(args) FROM x WHERE y;
</pre> <h2>User-Defined Functions</h2> <h3>Loading User-Defined Functions</h3>
<p>In addition to the built-in functions, you can create any number of your own user-defined functions (UDFs). In order to use a UDF in a script, you first have to create a perl subroutine (see below), then you need to make the function available to your database handle with the CREATE FUNCTION or LOAD commands:</p>

<pre> # load a single function &quot;foo&quot; from a subroutine
 # named &quot;foo&quot; in the current package
      $dbh-&gt;do(&quot; CREATE FUNCTION foo EXTERNAL &quot;);
 # load a single function &quot;foo&quot; from a subroutine
 # named &quot;bar&quot; in the current package
      $dbh-&gt;do(&quot; CREATE FUNCTION foo EXTERNAL NAME bar&quot;);
 # load a single function &quot;foo&quot; from a subroutine named &quot;foo&quot;
 # in another package
      $dbh-&gt;do(' CREATE FUNCTION foo EXTERNAL NAME &quot;Bar::Baz::foo&quot; ');
 # load all the functions in another package
      $dbh-&gt;do(' LOAD &quot;Bar::Baz&quot; ');
</pre>
<p>Functions themselves should follow SQL identifier naming rules. Subroutines loaded with CREATE FUNCTION can have any valid perl subroutine name. Subroutines loaded with LOAD must start with SQL_FUNCTION_ and then the actual function name. For example:</p>

<pre> package Qux::Quimble;
 sub SQL_FUNCTION_FOO { ... }
 sub SQL_FUNCTION_BAR { ... }
 sub some_other_perl_subroutine_not_a_function { ... }
 1;
 # in another package
 $dbh-&gt;do(&quot;LOAD Qux::Quimble&quot;);
 # This loads FOO and BAR as SQL functions.
</pre> <h3>Creating User-Defined Functions</h3>
<p>User-defined functions (UDFs) are perl subroutines that return values appropriate to the context of the function in a SQL statement. For example the built-in CURRENT_TIME returns a string value and therefore may be used anywhere in a SQL statement that a string value can. Here' the entire perl code for the function:</p>

<pre> # CURRENT_TIME
 #
 # arguments : none
 # returns   : string containing current time as hh::mm::ss
 #
 sub SQL_FUNCTION_CURRENT_TIME {
     sprintf &quot;%02s::%02s::%02s&quot;,(localtime)[2,1,0]
 }
</pre>
<p>More complex functions can make use of a number of arguments always passed to functions automatically. Functions always receive these values in @_:</p>

<pre> sub FOO {
     my($self,$sth,@params);
 }
</pre>
<p>The first argument, $self, is whatever class the function is defined in, not generally useful unless you have an entire module to support the function.</p>
<p>The second argument, $sth is the active statement handle of the current statement. Like all active statement handles it contains the current database handle in the {Database} attribute so you can have access to the database handle in any function:</p>

<pre> sub FOO {
     my($self,$sth,@params);
     my $dbh = $sth-&gt;{Database};
     # $dbh-&gt;do( ...), etc.
 }
</pre>
<p>In actual practice you probably want to use $sth-&gt;{Database} directly rather than making a local copy, so $sth-&gt;{Database}-&gt;do(...).</p>
<p>The remaining arguments, @params, are arguments passed by users to the function, either directly or with placeholders; another silly example which just returns the results of multiplying the arguments passed to it:</p>

<pre> sub MULTIPLY {
     my($self,$sth,@params);
     return $params[0] * $params[1];
 }
 # first make the function available
 #
 $dbh-&gt;do(&quot;CREATE FUNCTION MULTIPLY&quot;);
 # then multiply col3 in each row times seven
 #
 my $sth=$dbh-&gt;prepare(&quot;SELECT col1 FROM tbl1 WHERE col2 = MULTIPLY(col3,7)&quot;);
 $sth-&gt;execute;
 #
 # or
 #
 my $sth=$dbh-&gt;prepare(&quot;SELECT col1 FROM tbl1 WHERE col2 = MULTIPLY(col3,?)&quot;);
 $sth-&gt;execute(7);
</pre> <h3>Creating In-Memory Tables with functions</h3>
<p>A function can return almost anything, as long is it is an appropriate return for the context the function will be used in. In the special case of table-returning functions, the function should return a reference to an array of array references with the first row being the column names and the remaining rows the data. For example:</p>
<p><b>1. create a function that returns an AoA</b>,</p>

<pre>  sub Japh {[
      [qw( id word   )],
      [qw( 1 Hacker  )],
      [qw( 2 Perl    )],
      [qw( 3 Another )],
      [qw( 4 Just    )],
  ]}
</pre>
<p><b>2. make your database handle aware of the function</b></p>

<pre>  $dbh-&gt;do(&quot;CREATE FUNCTION 'Japh');
</pre>
<p><b>3. Access the data in the AoA from SQL</b></p>

<pre>  $sth = $dbh-&gt;prepare(&quot;SELECT word FROM Japh ORDER BY id DESC&quot;);
</pre>
<p>Or here's an example that does a join on two in-memory tables:</p>

<pre>  sub Prof  {[ [qw(pid pname)],[qw(1 Sue )],[qw(2 Bob)],[qw(3 Tom )] ]}
  sub Class {[ [qw(pid cname)],[qw(1 Chem)],[qw(2 Bio)],[qw(2 Math)] ]}
  $dbh-&gt;do(&quot;CREATE FUNCTION $_) for qw(Prof Class);
  $sth = $dbh-&gt;prepare(&quot;SELECT * FROM Prof NATURAL JOIN Class&quot;);
</pre>
<p>The &quot;Prof&quot; and &quot;Class&quot; functions return tables which can be used like any SQL table.</p>
<p>More complex functions might do something like scrape an RSS feed, or search a file system and put the results in AoA. For example, to search a directory with SQL:</p>

<pre> sub Dir {
     my($self,$sth,$dir)=@_;
     opendir D, $dir or die &quot;'$dir':$!&quot;;
     my @files = readdir D;
     my $data = [[qw(fileName fileExt)]];
     for (@files) {
         my($fn,$ext) = /^(.*)(\.[^\.]+)$/;
         push @$data, [$fn,$ext];
     }
     return $data;
 }
 $dbh-&gt;do(&quot;CREATE FUNCTION Dir&quot;);
 printf &quot;%s\n&quot;, join'   ',@{ $dbh-&gt;selectcol_arrayref(&quot;
     SELECT fileName FROM Dir('./') WHERE fileExt = '.pl'
 &quot;)};
</pre>
<p>Obviously, that function could be expanded with File::Find and/or stat to provide more information and it could be made to accept a list of directories rather than a single directory.</p>
<p>Table-Returning functions are a way to turn *anything* that can be modeled as an AoA into a DBI data source.</p> <h2>Built-in Functions</h2> <h3>SQL-92/ODBC Compatibility</h3>
<p>All ODBC 3.0 functions are available except for the following:</p>

<pre> ### SQL-92 / ODBC Functions
 
 # CONVERT / CAST - Complex to implement, but a draft is in the works.
 # DIFFERENCE     - Function is not clearly defined in spec and has very limited applications
 # EXTRACT        - Contains a FROM keyword and requires rather freeform datetime/interval expression
 
 ### ODBC 3.0 Time/Date Functions only
 
 # DAYOFMONTH, DAYOFWEEK, DAYOFYEAR, HOUR, MINUTE, MONTH, MONTHNAME, QUARTER, SECOND, TIMESTAMPDIFF, 
 #    WEEK, YEAR - Requires freeform datetime/interval expressions.  In a later release, these could
 #                    be implemented with the help of Date::Parse.
</pre>
<p>ODBC 3.0 functions that are implemented with differences include:</p>

<pre> # SOUNDEX  - Returns true/false, instead of a SOUNDEX code
 # RAND     - Seed value is a second parameter with a new first parameter for max limit
 # LOG      - Returns base X (or 10) log of number, not natural log.  LN is used for natural log, and
 #               LOG10 is still available for standards compatibility.
 # POSITION - Does not use 'IN' keyword; cannot be fixed as previous versions of SQL::Statement defined
 #               the function as such.
 # REPLACE / SUBSTITUTE - Uses a regular expression string for the second parameter, replacing the last two
 #                           parameters of the typical ODBC function
</pre> <h3>Aggregate Functions</h3>
<p><i>MIN, MAX, AVG, SUM, COUNT</i></p>
<p>Aggregate functions are handled elsewhere, see SQL::Parser for documentation.</p> <h3>Date and Time Functions</h3>
<p>These functions can be used without parentheses.</p>
<p><i>CURRENT_DATE aka CURDATE</i></p>

<pre> # purpose   : find current date
 # arguments : none
 # returns   : string containing current date as yyyy-mm-dd
</pre>
<p><i>CURRENT_TIME aka CURTIME</i></p>

<pre> # purpose   : find current time
 # arguments : optional seconds precision
 # returns   : string containing current time as hh:mm:ss (or ss.sss...)
</pre>
<p><i>CURRENT_TIMESTAMP aka NOW</i></p>

<pre> # purpose   : find current date and time
 # arguments : optional seconds precision
 # returns   : string containing current timestamp as yyyy-mm-dd hh:mm:ss (or ss.sss...)
</pre>
<p><i>UNIX_TIMESTAMP</i></p>

<pre> # purpose   : find the current time in UNIX epoch format
 # arguments : optional seconds precision (unlike the MySQL version)
 # returns   : a (64-bit) number, possibly with decimals
</pre> <h3>String Functions</h3>
<p><i>ASCII &amp; CHAR</i></p>

<pre> # purpose   : same as ord and chr, respectively (NULL for any NULL args)
 # arguments : string or character (or number for CHAR); CHAR can have any amount of numbers for a string
</pre>
<p><i>BIT_LENGTH</i></p>

<pre> # purpose   : length of the string in bits
 # arguments : string
</pre>
<p><i>CHARACTER_LENGTH aka CHAR_LENGTH</i></p>

<pre> # purpose   : find length in characters of a string
 # arguments : a string
 # returns   : a number - the length of the string in characters
</pre>
<p><i>COALESCE aka NVL aka IFNULL</i></p>

<pre> # purpose   : return the first non-NULL value from a list
 # arguments : 1 or more expressions
 # returns   : the first expression (reading left to right)
 #             which is not NULL; returns NULL if all are NULL
 #
</pre>
<p><i>CONCAT</i></p>

<pre> # purpose   : concatenate 1 or more strings into a single string;
 #                      an alternative to the '||' operator
 # arguments : 1 or more strings
 # returns   : the concatenated string
 #
 # example   : SELECT CONCAT(first_string, 'this string', ' that string')
 #              returns &quot;&lt;value-of-first-string&gt;this string that string&quot;
 # note      : if any argument evaluates to NULL, the returned value is NULL
</pre>
<p><i>CONV</i></p>

<pre> # purpose   : convert a number X from base Y to base Z (from base 2 to 64)
 # arguments : X (can by a number or string depending on the base), Y, Z (Z defaults to 10)
               Valid bases for Y and Z are: 2, 8, 10, 16 and 64
 # returns   : either a string or number, in base Z
 # notes     : Behavioral table
 #
 #      base | valuation
 #     ------+-----------
 #         2 | binary, base 2 - (0,1)
 #         8 | octal, base 8 - (0..7)
 #        10 | decimal, base 10 - (0..9)
 #        16 | hexadecimal, base 16 - (0..9,a..f)
 #        64 | 0-63 from MIME::Base64
 #
</pre>
<p><i>DECODE</i></p>

<pre> # purpose   : compare the first argument against
 #             succeeding arguments at position 1 + 2N
 #             (N = 0 to (# of arguments - 2)/2), and if equal,
 #                              return the value of the argument at 1 + 2N + 1; if no
 #             arguments are equal, the last argument value is returned
 # arguments : 4 or more expressions, must be even # of arguments
 # returns   : the value of the argument at 1 + 2N + 1 if argument 1 + 2N
 #             is equal to argument1; else the last argument value
 #
 # example   : SELECT DECODE(some_column,
 #                    'first value', 'first value matched'
 #                    '2nd value', '2nd value matched'
 #                    'no value matched'
 #                    )
</pre>
<p><i>INSERT</i></p>

<pre> # purpose   : string where L characters have been deleted from STR1, beginning at S,
 #             and where STR2 has been inserted into STR1, beginning at S.  NULL for any NULL args.
 # arguments : STR1, S, L, STR2
</pre>
<p><i>HEX &amp; OCT &amp; BIN</i></p>

<pre> # purpose   : convert number X from decimal to hex/octal/binary; equiv. to CONV(X, 10, 16/8/2)
 # arguments : X
</pre>
<p><i>LEFT &amp; RIGHT</i></p>

<pre> # purpose   : leftmost or rightmost L characters in STR, or NULL for any NULL args
 # arguments : STR1, L
</pre>
<p><i>LOCATE aka POSITION</i></p>

<pre> # purpose   : starting position (one-based) of the first occurrence of STR1
               within STR2; 0 if it doesn't occur and NULL for any NULL args
 # arguments : STR1, STR2, and an optional S (starting position to search)
</pre>
<p><i>LOWER &amp; UPPER aka LCASE &amp; UCASE</i></p>

<pre> # purpose   : lower-case or upper-case a string
 # arguments : a string
 # returns   : the sting lower or upper cased
</pre>
<p><i>LTRIM &amp; RTRIM</i></p>

<pre> # purpose   : left/right counterparts for TRIM
 # arguments : string
</pre>
<p><i>OCTET_LENGTH</i></p>

<pre> # purpose   : length of the string in bytes (not characters)
 # arguments : string
</pre>
<p><i>REGEX</i></p>

<pre> # purpose   : test if a string matches a perl regular expression
 # arguments : a string and a regex to match the string against
 # returns   : boolean value of the regex match
 #
 # example   : ... WHERE REGEX(col3,'/^fun/i') ... matches rows
 #             in which col3 starts with &quot;fun&quot;, ignoring case
</pre>
<p><i>REPEAT</i></p>

<pre> # purpose   : string composed of STR1 repeated C times, or NULL for any NULL args
 # arguments : STR1, C
</pre>
<p><i>REPLACE aka SUBSTITUTE</i></p>

<pre> # purpose   : perform perl subsitution on input string
 # arguments : a string and a substitute pattern string
 # returns   : the result of the substitute operation
 #
 # example   : ... WHERE REPLACE(col3,'s/fun(\w+)nier/$1/ig') ... replaces
 #                      all instances of /fun(\w+)nier/ in col3 with the string
 #                      between 'fun' and 'nier'
</pre>
<p><i>SOUNDEX</i></p>

<pre> # purpose   : test if two strings have matching soundex codes
 # arguments : two strings
 # returns   : true if the strings share the same soundex code
 #
 # example   : ... WHERE SOUNDEX(col3,'fun') ... matches rows
 #             in which col3 is a soundex match for &quot;fun&quot;
</pre>
<p><i>SPACE</i></p>

<pre> # purpose   : a string of spaces
 # arguments : number of spaces
</pre>
<p><i>SUBSTRING</i></p>

<pre>  SUBSTRING( string FROM start_pos [FOR length] )
</pre>
<p>Returns the substring starting at start_pos and extending for &quot;length&quot; character or until the end of the string, if no &quot;length&quot; is supplied. Examples:</p>

<pre>  SUBSTRING( 'foobar' FROM 4 )       # returns &quot;bar&quot;
  SUBSTRING( 'foobar' FROM 4 FOR 2)  # returns &quot;ba&quot;
</pre>
<p>Note: The SUBSTRING function is implemented in SQL::Parser and SQL::Statement and, at the current time, can not be over-ridden.</p>
<p><i>SUBSTR</i></p>

<pre> # purpose   : same as SUBSTRING, except with comma-delimited params, instead of
               words (NULL for any NULL args)
 # arguments : string, start_pos, [length]
</pre>
<p><i>TRANSLATE</i></p>

<pre> # purpose   : transliteration; replace a set of characters in a string with another
               set of characters (a la tr///), or NULL for any NULL args
 # arguments : string, string to replace, replacement string
</pre>
<p><i>TRIM</i></p>

<pre>  TRIM ( [ [LEADING|TRAILING|BOTH] ['trim_char'] FROM ] string )
</pre>
<p>Removes all occurrences of &lt;trim_char&gt; from the front, back, or both sides of a string.</p>

<pre> BOTH is the default if neither LEADING nor TRAILING is specified.
 Space is the default if no trim_char is specified.
 Examples:
 TRIM( string )
   trims leading and trailing spaces from string
 TRIM( LEADING FROM str )
   trims leading spaces from string
 TRIM( 'x' FROM str )
   trims leading and trailing x's from string
</pre>
<p>Note: The TRIM function is implemented in SQL::Parser and SQL::Statement and, at the current time, can not be over-ridden.</p>
<p><i>UNHEX</i></p>

<pre> # purpose   : convert each pair of hexadecimal digits to a byte (or a Unicode character)
 # arguments : string of hex digits, with an optional encoding name of the data string
</pre> <h3>Numeric Functions</h3>
<p><i>ABS</i></p>

<pre> # purpose   : find the absolute value of a given numeric expression
 # arguments : numeric expression
</pre>
<p><i>CEILING (aka CEIL) &amp; FLOOR</i></p>

<pre> # purpose   : rounds up/down to the nearest integer
 # arguments : numeric expression
</pre>
<p><i>EXP</i></p>

<pre> # purpose   : raise e to the power of a number
 # arguments : numeric expression
</pre>
<p><i>LOG</i></p>

<pre> # purpose   : base B logarithm of X
 # arguments : B, X or just one argument of X for base 10
</pre>
<p><i>LN &amp; LOG10</i></p>

<pre> # purpose   : natural logarithm (base e) or base 10 of X
 # arguments : numeric expression
</pre>
<p><i>MOD</i></p>

<pre> # purpose   : modulus, or remainder, left over from dividing X / Y
 # arguments : X, Y
</pre>
<p><i>POWER aka POW</i></p>

<pre> # purpose   : X to the power of Y
 # arguments : X, Y
</pre>
<p><i>RAND</i></p>

<pre> # purpose   : random fractional number greater than or equal to 0 and less than the value of X
 # arguments : X (with optional seed value of Y)
</pre>
<p><i>ROUND</i></p>

<pre> # purpose   : round X with Y number of decimal digits (precision)
 # arguments : X, optional Y defaults to 0
</pre>
<p><i>SIGN</i></p>

<pre> # purpose   : returns -1, 0, 1, NULL for negative, 0, positive, NULL values, respectively
 # arguments : numeric expression
</pre>
<p><i>SQRT</i></p>

<pre> # purpose   : square root of X
 # arguments : X
</pre>
<p><i>TRUNCATE aka TRUNC</i></p>

<pre> # purpose   : similar to ROUND, but removes the decimal
 # arguments : X, optional Y defaults to 0
</pre> <h3>Trigonometric Functions</h3>
<p>All of these functions work exactly like their counterparts in Math::Trig; go there for documentation.</p>
<dl> 
<dt>ACOS</dt> 
 
<dt>ACOSEC</dt> 
 
<dt>ACOSECH</dt> 
 
<dt>ACOSH</dt> 
 
<dt>ACOT</dt> 
 
<dt>ACOTAN</dt> 
 
<dt>ACOTANH</dt> 
 
<dt>ACOTH</dt> 
 
<dt>ACSC</dt> 
 
<dt>ACSCH</dt> 
 
<dt>ASEC</dt> 
 
<dt>ASECH</dt> 
 
<dt>ASIN</dt> 
 
<dt>ASINH</dt> 
 
<dt>ATAN</dt> 
 
<dt>ATANH</dt> 
 
<dt>COS</dt> 
 
<dt>COSEC</dt> 
 
<dt>COSECH</dt> 
 
<dt>COSH</dt> 
 
<dt>COT</dt> 
 
<dt>COTAN</dt> 
 
<dt>COTANH</dt> 
 
<dt>COTH</dt> 
 
<dt>CSC</dt> 
 
<dt>CSCH</dt> 
 
<dt>SEC</dt> 
 
<dt>SECH</dt> 
 
<dt>SIN</dt> 
 
<dt>SINH</dt> 
 
<dt>TAN</dt> 
 
<dt>TANH</dt> 
<dd>Takes a single parameter. All of Math::Trig's aliases are included.</dd> 
<dt>ATAN2</dt> 
<dd>The y,x version of arc tangent.</dd> 
<dt>DEG2DEG</dt> 
 
<dt>DEG2GRAD</dt> 
 
<dt>DEG2RAD</dt> 
<dd>Converts out-of-bounds values into its correct range.</dd> 
<dt>GRAD2DEG</dt> 
 
<dt>GRAD2GRAD</dt> 
 
<dt>GRAD2RAD</dt> 
 
<dt>RAD2DEG</dt> 
 
<dt>RAD2GRAD</dt> 
 
<dt>RAD2RAD</dt> 
<dd>Like their Math::Trig's counterparts, accepts an optional 2nd boolean parameter (like <b>TRUE</b>) to keep prevent range wrapping.</dd> 
<dt>DEGREES</dt> 
 
<dt>RADIANS</dt> 
<dd><b>DEGREES</b> and <b>RADIANS</b> are included for SQL-92 compatibility, and map to <b>RAD2DEG</b> and <b>DEG2RAD</b>, respectively.</dd> 
<dt>PI</dt> 
<dd><b>PI</b> can be used without parentheses.</dd>
</dl> <h3>System Functions</h3>
<p><i>DBNAME &amp; USERNAME (aka USER)</i></p>

<pre> # purpose   : name of the database / username
 # arguments : none
</pre> <h3>Special Utility Functions</h3>
<p><i>IMPORT</i></p>

<pre> CREATE TABLE foo AS IMPORT(?)    ,{},$external_executed_sth
 CREATE TABLE foo AS IMPORT(?)    ,{},$AoA
</pre>
<p><i>RUN</i></p>
<p>Takes the name of a file containing SQL statements and runs the statements; see SQL::Parser for documentation.</p> <h2>Submitting built-in functions</h2>
<p>If you make a generally useful UDF, why not submit it to me and have it (and your name) included with the built-in functions? Please follow the format shown in the module including a description of the arguments and return values for the function as well as an example. Send them to the dbi-dev@perl.org mailing list (see &lt;http://dbi.perl.org&gt;).</p>
<p>Thanks in advance :-).</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>Dean Arnold supplied DECODE, COALESCE, REPLACE, many thanks! Brendan Byrd added in the Numeric/Trig/System functions and filled in the SQL92/ODBC gaps for the date/string functions.</p> <h2>AUTHOR &amp; COPYRIGHT</h2>
<p>Copyright (c) 2005 by Jeff Zucker: jzuckerATcpan.org Copyright (c) 2009-2020 by Jens Rehsack: rehsackATcpan.org</p>
<p>All rights reserved.</p>
<p>The module may be freely distributed under the same terms as Perl itself using either the &quot;GPL License&quot; or the &quot;Artistic License&quot; as specified in the Perl README file.</p>
