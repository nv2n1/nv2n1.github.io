---
title: "SQL::SplitStatement(3)"
name: "sql-splitstatement"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sql-splitstatement/"
description: "SQL::SplitStatement – Split any SQL code into atomic statements"
---

<p>SQL::SplitStatement – Split any SQL code into atomic statements</p> <h2>SYNOPSIS</h2>
<pre><code>    # Multiple SQL statements in a single string
    my $sql_code = &lt;&lt;'SQL';
    CREATE TABLE parent(a, b, c   , d    );
    CREATE TABLE child (x, y, "w;", "z;z");
    /* C-style comment; */
    CREATE TRIGGER "check;delete;parent;" BEFORE DELETE ON parent WHEN
        EXISTS (SELECT 1 FROM child WHERE old.a = x AND old.b = y)
    BEGIN
        SELECT RAISE(ABORT, 'constraint failed;'); -- Inline SQL comment
    END;
    -- Standalone SQL; comment; with semicolons;
    INSERT INTO parent (a, b, c, d) VALUES ('pippo;', 'pluto;', NULL, NULL);
    SQL
        
    use SQL::SplitStatement;
        
    my $sql_splitter = SQL::SplitStatement-&gt;new;
    my @statements = $sql_splitter-&gt;split($sql_code);
        
    # @statements now is:
    #
    # (
    #     'CREATE TABLE parent(a, b, c   , d    )',
    #     'CREATE TABLE child (x, y, "w;", "z;z")',
    #     'CREATE TRIGGER "check;delete;parent;" BEFORE DELETE ON parent WHEN
    #     EXISTS (SELECT 1 FROM child WHERE old.a = x AND old.b = y)
    # BEGIN
    #     SELECT RAISE(ABORT, \'constraint failed;\');
    # END',
    #     'INSERT INTO parent (a, b, c, d) VALUES (\'pippo;\', \'pluto;\', NULL, NULL)'
    # )</code></pre><h2>DESCRIPTION</h2>
<p>This is a simple module which tries to split any SQL code, even including non-standard extensions (for the details see the &quot;SUPPORTED DBMSs&quot; section below), into the atomic statements it is composed of.</p>
<p>The logic used to split the SQL code is more sophisticated than a raw &quot;split&quot; on the &quot;;&quot; (semicolon) character: first, various different statement terminator <i>tokens</i> are recognized (see below for the list), then this module is able to correctly handle the presence of said tokens inside identifiers, values, comments, &quot;BEGIN ... END&quot; blocks (even nested), <i>dollar-quoted</i> strings, MySQL custom &quot;DELIMITER&quot;s, procedural code etc., as (partially) exemplified in the &quot;SYNOPSIS&quot; above.</p>
<p>Consider however that this is by no means a validating parser (technically speaking, it's just a <i>context-sensitive tokenizer</i>). It should rather be seen as an in-progress <i>heuristic</i> approach, which will gradually improve as test cases will be reported. This also means that, except for the &quot;LIMITATIONS&quot; detailed below, there is no known (to the author) SQL code the most current release of this module can't correctly split.</p>
<p>The test suite bundled with the distribution (which now includes the popular <i>Sakila</i> and <i>Pagila</i> sample db schemata, as detailed in the &quot;SHOWCASE&quot; section below) should give you an idea of the capabilities of this module</p>
<p>If your atomic statements are to be fed to a DBMS, you are encouraged to use DBIx::MultiStatementDo instead, which uses this module and also (optionally) offers automatic transactions support, so that you'll have the <i>all-or-nothing</i> behavior you would probably want.</p> <h2>METHODS</h2> <h3>&quot;new&quot;</h3>
<ul> <li>&quot;SQL::SplitStatement-&gt;new( %options )&quot;</li> <li>&quot;SQL::SplitStatement-&gt;new( \%options )&quot;</li>
</ul>
<p>It creates and returns a new SQL::SplitStatement object. It accepts its options either as a hash or a hashref.</p>
<p>&quot;new&quot; takes the following Boolean options, which for documentation purposes can be grouped in two sets: &quot;Formatting Options&quot; and &quot;DBMSs Specific Options&quot;.</p>
<p><i>Formatting Options</i></p>
<dl> 
<dt>•</dt> 
<dd>&quot;keep_terminators&quot; <p>A Boolean option which causes, when set to a false value (which is the default), the trailing terminator token to be discarded in the returned atomic statements. When set to a true value, the terminators are kept instead.</p> <p>The possible terminators (which are treated as such depending on the context) are:</p> </dd>
</dl> <ul> <li>&quot;;&quot; (the <i>semicolon</i> character);</li> <li>any string defined by the MySQL &quot;DELIMITER&quot; command;</li> <li>an &quot;;&quot; followed by an &quot;/&quot; (<i>forward-slash</i> character) on its own line;</li> <li>an &quot;;&quot; followed by an &quot;.&quot; (<i>dot</i> character) on its own line, followed by an &quot;/&quot; on its own line;</li> <li>an &quot;/&quot; on its own line regardless of the preceding characters (only if the &quot;slash_terminates&quot; option, explained below, is set).</li>
</ul> <p>The multi-line terminators above are always treated as a single token, that is they are discarded (or returned) as a whole (regardless of the &quot;slash_terminates&quot; option value).</p>
<p>If your statements are to be fed to a DBMS, you are advised to keep this option to its default (false) value, since some drivers/DBMSs don't want the terminator to be present at the end of the (single) statement.</p>
<p>(Note that the last, possibly empty, statement of a given SQL text, never has a trailing terminator. See below for an example.)</p> <ul> <li>&quot;keep_terminator&quot; <p>An alias for the the &quot;keep_terminators&quot; option explained above. Note that if &quot;keep_terminators&quot; and &quot;keep_terminator&quot; are both passed to &quot;new&quot;, an exception is thrown.</p> </li> <li>&quot;keep_extra_spaces&quot; <p>A Boolean option which causes, when set to a false value (which is the default), the spaces (&quot;\s&quot;) around the statements to be trimmed. When set to a true value, these spaces are kept instead.</p> <p>When &quot;keep_terminators&quot; is set to false as well, the terminator is discarded first (regardless of the spaces around it) and the trailing spaces are trimmed then. This ensures that if &quot;keep_extra_spaces&quot; is set to false, the returned statements will never have trailing (nor leading) spaces, regardless of the &quot;keep_terminators&quot; value.</p> </li> <li>&quot;keep_comments&quot; <p>A Boolean option which causes, when set to a false value (which is the default), the comments to be discarded in the returned statements. When set to a true value, they are kept with the statements instead.</p> <p>Both SQL and multi-line C-style comments are recognized.</p> <p>When kept, each comment is returned in the same string with the atomic statement it belongs to. A comment belongs to a statement if it appears, in the original SQL code, before the end of that statement and after the terminator of the previous statement (if it exists), as shown in this pseudo-SQL snippet:</p>  <pre>    /* This comment
    will be returned
    together with statement1 */
    
    &lt;statement1&gt;; -- This will go with statement2
                  -- (note the semicolon which closes statement1)
    
    &lt;statement2&gt;
    -- This with statement2 as well
    </pre> </li> <li>&quot;keep_empty_statements&quot; <p>A Boolean option which causes, when set to a false value (which is the default), the empty statements to be discarded. When set to a true value, the empty statements are returned instead.</p> <p>A statement is considered empty when it contains no characters other than the terminator and space characters (&quot;\s&quot;).</p> <p>A statement composed solely of comments is not recognized as empty and may therefore be returned even when &quot;keep_empty_statements&quot; is false. To avoid this, it is sufficient to leave &quot;keep_comments&quot; to false as well.</p> <p>Note instead that an empty statement is recognized as such regardless of the value of the options &quot;keep_terminators&quot; and &quot;keep_extra_spaces&quot;.</p> </li>
</ul>
<p>These options are basically to be kept to their default (false) values, especially if the atomic statements are to be given to a DBMS.</p>
<p>They are intended mainly for <i>cosmetic</i> reasons, or if you want to count by how many atomic statements, including the empty ones, your original SQL code was composed of.</p>
<p>Another situation where they are useful (in the general case necessary, really), is when you want to retain the ability to verbatim rebuild the original SQL string from the returned statements:</p>

<pre>    my $verbatim_splitter = SQL::SplitStatement-&gt;new(
        keep_terminators      =&gt; 1,
        keep_extra_spaces     =&gt; 1,
        keep_comments         =&gt; 1,
        keep_empty_statements =&gt; 1
    );
    
    my @verbatim_statements = $verbatim_splitter-&gt;split($sql_string);
    
    $sql_string eq join '', @verbatim_statements; # Always true, given the constructor above.
</pre>
<p>Other than this, again, you are recommended to stick with the defaults.</p>
<p><i>DBMSs Specific Options</i></p>
<p>The same syntactic structure can have different semantics across different SQL dialects, so sometimes it is necessary to help the parser to make the right decision. This is the function of these options.</p>
<dl> 
<dt>•</dt> 
<dd>&quot;slash_terminates&quot; <p>A Boolean option which causes, when set to a true value (which is the default), a &quot;/&quot; (<i>forward-slash</i>) on its own line, even without a preceding semicolon, to be admitted as a (possible) terminator.</p> <p>If set to false, a forward-slash on its own line is treated as a statement terminator only if preceded by a semicolon or by a dot and a semicolon.</p> <p>If you are dealing with Oracle's SQL, you should let this option set, since a slash (alone, without a preceding semicolon) is sometimes used as a terminator, as it is permitted by SQL*Plus (on non-<i>block</i> statements).</p> <p>With SQL dialects other than Oracle, there is the (theoretical) possibility that a slash on its own line can pass the additional checks and be considered a terminator (while it shouldn't). This chance should be really tiny (it has never been observed in real world code indeed). Though negligible, by setting this option to false that risk can anyway be ruled out.</p> </dd>
</dl> <h3>&quot;split&quot;</h3>
<dl> 
<dt>•</dt> 
<dd>&quot;$sql_splitter-&gt;split( $sql_string )&quot;</dd>
</dl>
<p>This is the method which actually splits the SQL code into its atomic components.</p>
<p>It returns a list containing the atomic statements, in the same order they appear in the original SQL code. The atomic statements are returned according to the options explained above.</p>
<p>Note that, as mentioned above, an SQL string which terminates with a terminator token (for example a semicolon), contains a trailing empty statement: this is correct and it is treated accordingly (if &quot;keep_empty_statements&quot; is set to a true value):</p>

<pre>    my $sql_splitter = SQL::SplitStatement-&gt;new(
        keep_empty_statements =&gt; 1
    );
    
    my @statements = $sql_splitter-&gt;split( 'SELECT 1;' );
    
    print 'The SQL code contains ' . scalar(@statements) . ' statements.';
    # The SQL code contains 2 statements.
</pre> <h3>&quot;split_with_placeholders&quot;</h3>
<dl> 
<dt>•</dt> 
<dd>&quot;$sql_splitter-&gt;split_with_placeholders( $sql_string )&quot;</dd>
</dl>
<p>It works exactly as the &quot;split&quot; method explained above, except that it returns also a list of integers, each of which is the number of the <i>placeholders</i> contained in the corresponding atomic statement.</p>
<p>More precisely, its return value is a list of two elements, the first of which is a reference to the list of the atomic statements exactly as returned by the &quot;split&quot; method, while the second is a reference to the list of the number of placeholders as explained above.</p>
<p>Here is an example:</p>

<pre>    # 4 statements (valid SQLite SQL)
    my $sql_code = &lt;&lt;'SQL';
    CREATE TABLE state (id, name);
    INSERT INTO  state (id, name) VALUES (?, ?);
    CREATE TABLE city  (id, name, state_id);
    INSERT INTO  city  (id, name, state_id) VALUES (?, ?, ?)
    SQL
        
    my $splitter = SQL::SplitStatement-&gt;new;
        
    my ( $statements, $placeholders )
        = $splitter-&gt;split_with_placeholders( $sql_code );
        
    # $placeholders now is: [0, 2, 0, 3]
</pre>
<p>where the returned $placeholders list(ref) is to be read as follows: the first statement contains 0 placeholders, the second 2, the third 0 and the fourth 3.</p>
<p>The recognized placeholders are:</p>
<ul> <li><i>question mark</i> placeholders, represented by the &quot;?&quot; character;</li> <li><i>dollar sign numbered</i> placeholders, represented by the &quot;$1, $2, ..., $n&quot; strings;</li> <li><i>named parameters</i>, such as &quot;:foo&quot;, &quot;:bar&quot;, &quot;:baz&quot; etc.</li>
</ul> <h3>&quot;keep_terminators&quot;</h3>
<ul> <li>&quot;$sql_splitter-&gt;keep_terminators&quot;</li> <li>&quot;$sql_splitter-&gt;keep_terminators( $boolean )&quot; <p>Getter/setter method for the &quot;keep_terminators&quot; option explained above.</p> </li>
</ul> <h3>&quot;keep_terminator&quot;</h3>
<p>An alias for the &quot;keep_terminators&quot; method explained above.</p> <h3>&quot;keep_extra_spaces&quot;</h3>
<ul> <li>&quot;$sql_splitter-&gt;keep_extra_spaces&quot;</li> <li>&quot;$sql_splitter-&gt;keep_extra_spaces( $boolean )&quot; <p>Getter/setter method for the &quot;keep_extra_spaces&quot; option explained above.</p> </li>
</ul> <h3>&quot;keep_comments&quot;</h3>
<ul> <li>&quot;$sql_splitter-&gt;keep_comments&quot;</li> <li>&quot;$sql_splitter-&gt;keep_comments( $boolean )&quot; <p>Getter/setter method for the &quot;keep_comments&quot; option explained above.</p> </li>
</ul> <h3>&quot;keep_empty_statements&quot;</h3>
<ul> <li>&quot;$sql_splitter-&gt;keep_empty_statements&quot;</li> <li>&quot;$sql_splitter-&gt;keep_empty_statements( $boolean )&quot; <p>Getter/setter method for the &quot;keep_empty_statements&quot; option explained above.</p> </li>
</ul> <h3>&quot;slash_terminates&quot;</h3>
<ul> <li>&quot;$sql_splitter-&gt;slash_terminates&quot;</li> <li>&quot;$sql_splitter-&gt;slash_terminates( $boolean )&quot; <p>Getter/setter method for the &quot;slash_terminates&quot; option explained above.</p> </li>
</ul> <h2>SUPPORTED DBMSs</h2>
<p>SQL::SplitStatement aims to cover the widest possible range of DBMSs, SQL dialects and extensions (even proprietary), in a (nearly) fully transparent way for the user.</p>
<p>Currently it has been tested mainly on SQLite, PostgreSQL, MySQL and Oracle.</p> <h3>Procedural Extensions</h3>
<p>Procedural code is by far the most complex to handle.</p>
<p>Currently any block of code which start with &quot;FUNCTION&quot;, &quot;PROCEDURE&quot;, &quot;DECLARE&quot;, &quot;CREATE&quot; or &quot;CALL&quot; is correctly recognized, as well as <i>anonymous</i> &quot;BEGIN ... END&quot; blocks, <i>dollar quoted</i> blocks and blocks delimited by a &quot;DELIMITER&quot;-defined <i>custom terminator</i>, therefore a wide range of procedural extensions should be handled correctly. However, only PL/SQL, PL/PgSQL and MySQL code has been tested so far.</p>
<p>If you need also other procedural languages to be recognized, please let me know (possibly with some test cases).</p> <h2>LIMITATIONS</h2>
<p>Bound to be plenty, given the heuristic nature of this module (and its ambitious goals). However, no limitations are currently known.</p>
<p>Please report any problematic test case.</p> <h3>Non-limitations</h3>
<p>To be split correctly, the given input must, in general, be syntactically valid SQL. For example, an unbalanced &quot;BEGIN&quot; or a misspelled keyword could, under certain circumstances, confuse the parser and make it trip over the next statement terminator, thus returning non-split statements. This should not be seen as a limitation though, as the original (invalid) SQL code would have been unusable anyway (remember that this is NOT a validating parser!)</p> <h2>SHOWCASE</h2>
<p>To test the capabilities of this module, you can run it (or rather run sql-split) on the files <i>t/data/sakila-schema.sql</i> and <i>t/data/pagila-schema.sql</i> included in the distribution, which contain two quite large and complex <i>real world</i> db schemata, for MySQL and PostgreSQL respectively.</p>
<p>For more information:</p>
<ul> <li>Sakila db: &lt;http://dev.mysql.com/doc/sakila/en/sakila.html&gt;</li> <li>Pagila db: &lt;http://pgfoundry.org/projects/dbsamples&gt;</li>
</ul> <h2>DEPENDENCIES</h2>
<p>SQL::SplitStatement depends on the following modules:</p>
<ul> <li>Carp</li> <li>Class::Accessor::Fast</li> <li>List::MoreUtils</li> <li>Regexp::Common</li> <li>SQL::Tokenizer 0.22 or newer</li>
</ul> <h2>AUTHOR</h2>
<p>Emanuele Zeppieri, &quot;&lt;emazep@cpan.org&gt;&quot;</p> <h2>BUGS</h2>
<p>No known bugs.</p>
<p>Please report any bugs or feature requests to &quot;bug-sql-SplitStatement at rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=SQL-SplitStatement&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>SUPPORT</h2>
<p>You can find documentation for this module with the perldoc command:</p>

<pre>    perldoc SQL::SplitStatement
</pre>
<p>You can also look for information at:</p>
<ul> <li>AnnoCPAN: Annotated CPAN documentation <p>&lt;http://annocpan.org/dist/SQL-SplitStatement&gt;</p> </li> <li>CPAN Ratings <p>&lt;http://cpanratings.perl.org/d/SQL-SplitStatement&gt;</p> </li> <li>On MetaCPAN <p>&lt;https://metacpan.org/pod/SQL::SplitStatement/&gt;</p> </li>
</ul> <h2>ACKNOWLEDGEMENTS</h2>
<p>Igor Sutton for his excellent SQL::Tokenizer, which made writing this module a joke.</p> <h2>SEE ALSO</h2>
<ul> <li>DBIx::MultiStatementDo</li> <li>sql-split</li>
</ul> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2010-2011 Emanuele Zeppieri.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either: the GNU General Public License as published by the Free Software Foundation, or the Artistic License.</p>
<p>See http://dev.perl.org/licenses/ for more information.</p>
