---
title: "SQL::Parser(3)"
name: "sql-parser"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sql-parser/"
description: "SQL::Parser is part of the SQL::Statement distribution and, most interaction with the parser should be done through SQL::Statement."
---

<pre> SQL::Parser -- validate and parse SQL strings
</pre> <h2>SYNOPSIS</h2>
<pre><code> use SQL::Parser;                                     # CREATE A PARSER OBJECT
 my $parser = SQL::Parser-&gt;new();
 $parser-&gt;feature( $class, $name, $value );           # SET OR FIND STATUS OF
 my $has_feature = $parser-&gt;feature( $class, $name ); # A PARSER FEATURE
 $parser-&gt;dialect( $dialect_name );                   # SET OR FIND STATUS OF
 my $current_dialect = $parser-&gt;dialect;              # A PARSER DIALECT</code></pre><h2>DESCRIPTION</h2>
<p>SQL::Parser is part of the SQL::Statement distribution and, most interaction with the parser should be done through SQL::Statement. The methods shown above create and modify a parser object. To use the parser object to parse SQL and to examine the resulting structure, you should use SQL::Statement.</p>
<p><b>Important Note</b>: Previously SQL::Parser had its own hash-based interface for parsing, but that is now deprecated and will eventually be phased out in favor of the object-oriented parsing interface of SQL::Statement. If you are unable to transition some features to the new interface or have concerns about the phase out, please contact me. See &quot;The Parse Structure&quot; for details of the now-deprecated hash method if you still need them.</p> <h2>METHODS</h2> <h3><b>new()</b></h3>
<p>Create a new parser object</p>

<pre> use SQL::Parser;
 my $parser = SQL::Parser-&gt;new();
</pre>
<p>The <b>new()</b> method creates a SQL::Parser object which can then be used to parse and validate the syntax of SQL strings. It takes two optional parameters - 1) the name of the SQL dialect that will define the syntax rules for the parser and 2) a reference to a hash which can contain additional attributes of the parser. If no dialect is specified, 'AnyData' is the default.</p>

<pre> use SQL::Parser;
 my $parser = SQL::Parser-&gt;new( $dialect_name, \%attrs );
</pre>
<p>The dialect_name parameter is a string containing any valid dialect such as 'ANSI', 'AnyData', or 'CSV'. See the section on the <b>dialect()</b> method below for details.</p>
<p>The &quot;attrs&quot; parameter is a reference to a hash that can contain error settings for the PrintError and RaiseError attributes.</p>
<p>An example:</p>

<pre>  use SQL::Parser;
  my $parser = SQL::Parser-&gt;new('AnyData', {RaiseError=&gt;1} );
  This creates a new parser that uses the grammar rules
  contained in the .../SQL/Dialects/AnyData.pm file and which
  sets the RaiseError attribute to true.
</pre> <h3><b>dialect()</b></h3>
<pre> $parser-&gt;dialect( $dialect_name );     # load a dialect configuration file
 my $dialect = $parser-&gt;dialect;        # get the name of the current dialect
 For example:
   $parser-&gt;dialect('AnyData');  # loads the AnyData config file
   print $parser-&gt;dialect;       # prints 'AnyData'
</pre>
<p>The $dialect_name parameter may be the name of any dialect configuration file on your system. Use the $parser-&gt;list('dialects') method to see a list of available dialects. At a minimum it will include &quot;ANSI&quot;, &quot;CSV&quot;, and &quot;AnyData&quot;. For backwards compatibility 'Ansi' is accepted as a synonym for 'ANSI', otherwise the names are case sensitive.</p>
<p>Loading a new dialect configuration file erases all current parser features and resets them to those defined in the configuration file.</p> <h3><b>feature()</b></h3>
<p>Features define the rules to be used by a specific parser instance. They are divided into the following classes:</p>

<pre>    * valid_commands
    * valid_options
    * valid_comparison_operators
    * valid_data_types
    * reserved_words
</pre>
<p>Within each class a feature name is either enabled or disabled. For example, under &quot;valid_data_types&quot; the name &quot;BLOB&quot; may be either disabled or enabled. If it is not enabled (either by being specifically disabled, or simply by not being specified at all) then any SQL string using &quot;BLOB&quot; as a data type will throw a syntax error &quot;Invalid data type: 'BLOB'&quot;.</p>
<p>The <b>feature()</b> method allows you to enable, disable, or check the status of any feature.</p>

<pre> $parser-&gt;feature( $class, $name, 1 );             # enable a feature
 $parser-&gt;feature( $class, $name, 0 );             # disable a feature
 my $feature = $parser-&gt;feature( $class, $name );  # return status of a feature
 For example:
 $parser-&gt;feature('reserved_words','FOO',1);       # make 'FOO' a reserved word
 $parser-&gt;feature('valid_data_types','BLOB',0);    # disallow 'BLOB' as a
                                                   # data type
                                                   # determine if the LIKE
                                                   # operator is supported
 my $LIKE = $parser-&gt;feature('valid_comparison_operators','LIKE');
</pre>
<p>See the section below on &quot;Backwards Compatibility&quot; for use of the <b>feature()</b> method with SQL::Statement 0.1x style parameters.</p> <h2>Supported SQL syntax</h2>
<p>The SQL::Statement distribution can be used to either just parse SQL statements or to execute them against actual data. A broader set of syntax is supported in the parser than in the executor. For example the parser allows you to specify column constraints like PRIMARY KEY. Currently, these are ignored by the execution engine. Likewise syntax such as RESTRICT and CASCADE on DROP statements or LOCAL GLOBAL TEMPORARY tables in CREATE are supported by the parser but ignored by the executor.</p>
<p>To see the list of Supported SQL syntax formerly kept in this pod, see SQL::Statement.</p> <h2>Subclassing SQL::Parser</h2>
<p>In the event you need to either extend or modify SQL::Parser's default behavior, the following methods may be overridden:</p>
<dl> 
<dt>&quot;$self-&quot;&gt;&quot;get_btwn($string)&quot;</dt> 
<dd>Processes the BETWEEN...AND... predicates; default converts to 2 range predicates.</dd> 
<dt>&quot;$self-&quot;&gt;&quot;get_in($string)&quot;</dt> 
<dd>Process the IN (...list...) predicates; default converts to a series of OR'd '=' predicate, or AND'd '&lt;&gt;' predicates for NOT IN.</dd> 
<dt>&quot;$self-&quot;&gt;&quot;transform_syntax($string)&quot;</dt> 
<dd>Abstract method; default simply returns the original string. Called after <b>repl_btwn()</b> and <b>repl_in()</b>, but before any further predicate processing is applied. Possible uses include converting other predicate syntax not recognized by SQL::Parser into user-defined functions.</dd>
</dl> <h2>The parse structure</h2>
<p>This section outlines the <b>now-deprecated</b> hash interface to the parsed structure. It is included <b>for backwards compatibility only</b>. You should use the SQL::Statement object interface to the structure instead. See SQL::Statement.</p>
<p><b>Parse Structures</b></p>
<p>Here are some further examples of the data structures returned by the <b>structure()</b> method after a call to <b>parse()</b>. Only specific details are shown for each SQL instance, not the entire structure.</p>
<p><b></b><b>parse()</b><b></b></p>
<p>Once a SQL::Parser object has been created with the <b>new()</b> method, the <b>parse()</b> method can be used to parse any number of SQL strings. It takes a single required parameter -- a string containing a SQL command. The SQL string may optionally be terminated by a semicolon. The <b>parse()</b> method returns a true value if the parse is successful and a false value if the parse finds SQL syntax errors.</p>
<p>Examples:</p>

<pre>  1) my $success = $parser-&gt;parse('SELECT * FROM foo');
  2) my $sql = 'SELECT * FROM foo';
     my $success = $parser-&gt;parse( $sql );
  3) my $success = $parser-&gt;parse(qq!
         SELECT id,phrase
           FROM foo
          WHERE id &lt; 7
            AND phrase &lt;&gt; 'bar'
       ORDER BY phrase;
   !);
  4) my $success = $parser-&gt;parse('SELECT * FRoOM foo ');
</pre>
<p>In examples #1,#2, and #3, the value of $success will be true because the strings passed to the <b>parse()</b> method are valid SQL strings.</p>
<p>In example #4, however, the value of $success will be false because the string contains a SQL syntax error ('FRoOM' instead of 'FROM').</p>
<p>In addition to checking the return value of <b>parse()</b> with a variable like $success, you may use the PrintError and RaiseError attributes as you would in a DBI script:</p>

<pre> * If PrintError is true, then SQL syntax errors will be sent as
   warnings to STDERR (i.e. to the screen or to a file if STDERR
   has been redirected).  This is set to true by default which
   means that unless you specifically turn it off, all errors
   will be reported.
 * If RaiseError is true, then SQL syntax errors will cause the
   script to die, (i.e. the script will terminate unless wrapped
   in an eval).  This is set to false by default which means
   that unless you specifically turn it on, scripts will
   continue to operate even if there are SQL syntax errors.
</pre>
<p>Basically, you should leave PrintError on or else you will not be warned when an error occurs. If you are simply validating a series of strings, you will want to leave RaiseError off so that the script can check all strings regardless of whether some of them contain SQL errors. However, if you are going to try to execute the SQL or need to depend that it is correct, you should set RaiseError on so that the program will only continue to operate if all SQL strings use correct syntax.</p>
<p>IMPORTANT NOTE #1: The <b>parse()</b> method only checks syntax, it does NOT verify if the objects listed actually exist. For example, given the string &quot;SELECT model FROM cars&quot;, the <b>parse()</b> method will report that the string contains valid SQL but that will not tell you whether there actually is a table called &quot;cars&quot; or whether that table contains a column called 'model'. Those kinds of verifications are performed by the SQL::Statement module, not by SQL::Parser by itself.</p>
<p>IMPORTANT NOTE #2: The <b>parse()</b> method uses rules as defined by the selected dialect configuration file and the <b>feature()</b> method. This means that a statement that is valid in one dialect may not be valid in another. For example the 'CSV' and 'AnyData' dialects define 'BLOB' as a valid data type but the 'ANSI' dialect does not. Therefore the statement 'CREATE TABLE foo (picture BLOB)' would be valid in the first two dialects but would produce a syntax error in the 'ANSI' dialect.</p>
<p><b></b><b>structure()</b><b></b></p>
<p>After a SQL::Parser object has been created and the <b>parse()</b> method used to parse a SQL string, the <b>structure()</b> method returns the data structure of that string. This data structure may be passed on to other modules (e.g. SQL::Statement) or it may be printed out using, for example, the Data::Dumper module.</p>
<p>The data structure contains all of the information in the SQL string as parsed into its various components. To take a simple example:</p>

<pre> $parser-&gt;parse('SELECT make,model FROM cars');
 use Data::Dumper;
 print Dumper $parser-&gt;structure;
</pre>
<p>Would produce:</p>

<pre> $VAR1 = {
          'column_defs' =&gt; [
                              { 'type'  =&gt; 'column',
                                'value' =&gt; 'make', },
                              { 'type'  =&gt; 'column',
                                'value' =&gt; 'model', },
                            ],
          'command' =&gt; 'SELECT',
          'table_names' =&gt; [
                             'cars'
                           ]
        };
 'SELECT make,model, FROM cars'
      command =&gt; 'SELECT',
      table_names =&gt; [ 'cars' ],
      column_names =&gt; [ 'make', 'model' ],
 'CREATE TABLE cars ( id INTEGER, model VARCHAR(40) )'
      column_defs =&gt; {
          id    =&gt; { data_type =&gt; INTEGER     },
          model =&gt; { data_type =&gt; VARCHAR(40) },
      },
 'SELECT DISTINCT make FROM cars'
      set_quantifier =&gt; 'DISTINCT',
 'SELECT MAX (model) FROM cars'
    set_function   =&gt; {
        name =&gt; 'MAX',
        arg  =&gt; 'models',
    },
 'SELECT * FROM cars LIMIT 5,10'
    limit_clause =&gt; {
        offset =&gt; 5,
        limit  =&gt; 10,
    },
 'SELECT * FROM vars ORDER BY make, model DESC'
    sort_spec_list =&gt; [
        { make  =&gt; 'ASC'  },
        { model =&gt; 'DESC' },
    ],
 &quot;INSERT INTO cars VALUES ( 7, 'Chevy', 'Impala' )&quot;
    values =&gt; [ 7, 'Chevy', 'Impala' ],
</pre> <h2>SUPPORT</h2>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>    perldoc SQL::Parser
    perldoc SQL::Statement
</pre>
<p>You can also look for information at:</p>
<ul> <li>RT: CPAN's request tracker <p>&lt;http://rt.cpan.org/NoAuth/Bugs.html?Dist=SQL-Statement&gt;</p> </li> <li>AnnoCPAN: Annotated CPAN documentation <p>&lt;http://annocpan.org/dist/SQL-Statement&gt;</p> </li> <li>CPAN Ratings <p>&lt;http://cpanratings.perl.org/s/SQL-Statement&gt;</p> </li> <li>Search CPAN <p>&lt;http://search.cpan.org/dist/SQL-Statement/&gt;</p> </li>
</ul> <h3>Where can I go for help?</h3>
<p>For questions about installation or usage, please ask on the dbi-users@perl.org mailing list or post a question on PerlMonks (&lt;http://www.perlmonks.org/&gt;, where Jeff is known as jZed). Jens does not visit PerlMonks on a regular basis.</p>
<p>If you have a bug report, a patch or a suggestion, please open a new report ticket at CPAN (but please check previous reports first in case your issue has already been addressed). You can mail any of the module maintainers, but you are more assured of an answer by posting to the dbi-users list or reporting the issue in RT.</p>
<p>Report tickets should contain a detailed description of the bug or enhancement request and at least an easily verifiable way of reproducing the issue or fix. Patches are always welcome, too.</p> <h3>Where can I go for help with a concrete version?</h3>
<p>Bugs and feature requests are accepted against the latest version only. To get patches for earlier versions, you need to get an agreement with a developer of your choice - who may or not report the the issue and a suggested fix upstream (depends on the license you have chosen).</p> <h3>Business support and maintenance</h3>
<p>For business support you can contact Jens via his CPAN email address rehsackATcpan.org. Please keep in mind that business support is neither available for free nor are you eligible to receive any support based on the license distributed with this package.</p> <h2>AUTHOR &amp; COPYRIGHT</h2>
<pre> This module is
 copyright (c) 2001,2005 by Jeff Zucker and
 copyright (c) 2007-2020 by Jens Rehsack.
 All rights reserved.
</pre>
<p>The module may be freely distributed under the same terms as Perl itself using either the &quot;GPL License&quot; or the &quot;Artistic License&quot; as specified in the Perl README file.</p>
<p>Jeff can be reached at: jzuckerATcpan.org Jens can be reached at: rehsackATcpan.org or via dbi-devATperl.org</p>
