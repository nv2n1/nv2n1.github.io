---
title: "pgFormatter::Beautify(3)"
name: "pgformatter-beautify"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pgformatter-beautify/"
description: "pgFormatter::Beautify – Library for pretty-printing SQL queries"
---

<p>pgFormatter::Beautify – Library for pretty-printing SQL queries</p> <h2>VERSION</h2>
<p>Version 5.10</p> <h2>SYNOPSIS</h2>
<p>This module can be used to reformat given SQL query, optionally anonymizing parameters.</p><p>Output can be either plain text, or it can be HTML with appropriate styles so that it can be displayed on a web page.</p><p>Example usage:</p><pre><code>    my $beautifier = pgFormatter::Beautify-&gt;new();
    $beautifier-&gt;query( 'select a,b,c from d where e = f' );
    $beautifier-&gt;beautify();
    my $nice_txt = $beautifier-&gt;content();
    $beautifier-&gt;format('html');
    $beautifier-&gt;beautify();
    my $nice_html = $beautifier-&gt;content();
    $beautifier-&gt;format('html');
    $beautifier-&gt;anonymize();
    $beautifier-&gt;beautify();
    my $nice_anonymized_html = $beautifier-&gt;content();
    $beautifier-&gt;format();
    $beautifier-&gt;beautify();
    $beautifier-&gt;wrap_lines()
    my $wrapped_txt = $beautifier-&gt;content();</code></pre><h2>FUNCTIONS</h2> <h3>new</h3>
<p>Generic constructor - creates object, sets defaults, and reads config from given hash with options.</p>
<p>Takes options as hash. Following options are recognized:</p>
<ul> <li>break - String that is used for linebreaks. Default is &quot;\n&quot;.</li> <li>colorize - if set to false CSS style will not be applied to html output. Used internally to display errors in CGI mode withour style.</li> <li>comma - set comma at beginning or end of a line in a parameter list</li>
</ul> <dl> 
<dt>end - put comma at end of the list (default)</dt> 
 
<dt>start - put comma at beginning of the list</dt> 

</dl> 
<ul> <li>comma_break - add new-line after each comma in INSERT statements</li> <li>format - set beautify format to apply to the content (default: text)</li>
</ul> <dl> 
<dt>text - output content as plain/text (command line mode default)</dt> 
 
<dt>html - output text/html with CSS style applied to content (CGI mode default)</dt> 

</dl> 
<ul> <li>functions - list (arrayref) of strings that are function names</li> <li>keywords - list (arrayref) of strings that are keywords</li> <li>multiline - use multi-line search for placeholder regex, see placeholder.</li> <li>no_comments - if set to true comments will be removed from query</li> <li>no_grouping - if set to true statements will not be grouped in a transaction, an extra newline character will be added between statements like outside a transaction.</li> <li>placeholder - use the specified regex to find code that must not be changed in the query.</li> <li>query - query to beautify</li> <li>rules - hash of rules - uses rule semantics from SQL::Beautify</li> <li>space - character(s) to be used as space for indentation</li> <li>spaces - how many spaces to use for indentation</li> <li>uc_functions - what to do with function names:</li>
</ul> <dl> 
<dt>0 - do not change</dt> 
 
<dt>1 - change to lower case</dt> 
 
<dt>2 - change to upper case</dt> 
 
<dt>3 - change to Capitalized</dt> 

</dl> 
<ul> <li>separator - string used as dynamic code separator, default is single quote</li> <li>uc_keywords - what to do with keywords - meaning of value like with uc_functions</li> <li>uc_types - what to do with data types - meaning of value like with uc_functions</li> <li>wrap - wraps given keywords in pre- and post- markup. Specific docs in SQL::Beautify</li> <li>format_type - try an other formatting</li> <li>wrap_limit - wrap queries at a certain length</li> <li>wrap_after - number of column after which lists must be wrapped</li> <li>wrap_comment - apply wrapping to comments starting with --</li> <li>numbering - statement numbering as a comment before each query</li> <li>redshift - add Redshift keywords (obsolete, use --extra-keyword)</li> <li>no_extra_line - do not add an extra empty line at end of the output</li> <li>keep_newline - preserve empty line in plpgsql code</li> <li>no_space_function - remove space before function call and open parenthesis</li> <li>redundant_parenthesis - do not eliminate redundant parenthesis in DML queries</li>
</ul>
<p>For defaults, please check function set_defaults.</p> <h3>query</h3>
<p>Accessor to query string. Both reads:</p>

<pre>    $object-&gt;query()
</pre>
<p>, and writes</p>

<pre>    $object-&gt;query( $something )
</pre> <h3>content</h3>
<p>Accessor to content of results. Must be called after $object-&gt;<b>beautify()</b>.</p>
<p>This can be either plain text or html following the format asked by the client with the $object-&gt;<b>format()</b> method.</p> <h3>highlight_code</h3>
<p>Makes result html with styles set for highlighting.</p> <h3>tokenize_sql</h3>
<p>Splits input SQL into tokens</p>
<p>Code lifted from SQL::Beautify</p> <h3>beautify</h3>
<p>Beautify SQL.</p>
<p>After calling this function, $object-&gt;<b>content()</b> will contain nicely indented result.</p>
<p>Code lifted from SQL::Beautify</p> <h3>_add_token</h3>
<p>Add a token to the beautified string.</p>
<p>Code lifted from SQL::Beautify</p> <h3>_over</h3>
<p>Increase the indentation level.</p>
<p>Code lifted from SQL::Beautify</p> <h3>_back</h3>
<p>Decrease the indentation level.</p>
<p>Code lifted from SQL::Beautify</p> <h3>_indent</h3>
<p>Return a string of spaces according to the current indentation level and the spaces setting for indenting.</p>
<p>Code lifted from SQL::Beautify</p> <h3>_new_line</h3>
<p>Add a line break, but make sure there are no empty lines.</p>
<p>Code lifted from SQL::Beautify</p> <h3>_next_token</h3>
<p>Have a look at the token that's coming up next.</p>
<p>Code lifted from SQL::Beautify</p> <h3>_next_token_skip_comment</h3>
<p>Have a look at the token that's coming up next omitting comments.</p>
<p>Code lifted from SQL::Beautify</p> <h3>_token</h3>
<p>Get the next token, removing it from the list of remaining tokens.</p>
<p>Code lifted from SQL::Beautify</p> <h3>_is_keyword</h3>
<p>Check if a token is a known SQL keyword.</p>
<p>Code lifted from SQL::Beautify</p> <h3>_is_type</h3>
<p>Check if a token is a known SQL type</p> <h3>_is_comment</h3>
<p>Check if a token is a SQL or C style comment</p> <h3>_is_function</h3>
<p>Check if a token is a known SQL function.</p>
<p>Code lifted from SQL::Beautify and rewritten to check one long regexp instead of a lot of small ones.</p> <h3>add_keywords</h3>
<p>Add new keywords to highlight.</p>
<p>Code lifted from SQL::Beautify</p> <h3>_re_from_list</h3>
<p>Create compiled regexp from prefix, suffix and and a list of values to match.</p> <h3>_refresh_functions_re</h3>
<p>Refresh compiled regexp for functions.</p> <h3>add_functions</h3>
<p>Add new functions to highlight.</p>
<p>Code lifted from SQL::Beautify</p> <h3>add_rule</h3>
<p>Add new rules.</p>
<p>Code lifted from SQL::Beautify</p> <h3>_get_rule</h3>
<p>Find custom rule for a token.</p>
<p>Code lifted from SQL::Beautify</p> <h3>_process_rule</h3>
<p>Applies defined rule.</p>
<p>Code lifted from SQL::Beautify</p> <h3>_is_constant</h3>
<p>Check if a token is a constant.</p>
<p>Code lifted from SQL::Beautify</p> <h3>_is_punctuation</h3>
<p>Check if a token is punctuation.</p>
<p>Code lifted from SQL::Beautify</p> <h3>_generate_anonymized_string</h3>
<p>Simply generate a random string, thanks to Perlmonks.</p>
<p>Returns original in certain cases which don't require anonymization, like timestamps, or intervals.</p> <h3>anonymize</h3>
<p>Anonymize litteral in SQL queries by replacing parameters with fake values</p> <h3>set_defaults</h3>
<p>Sets defaults for newly created objects.</p>
<p>Currently defined defaults:</p>
<dl> 
<dt>spaces =&gt; 4</dt> 
 
<dt>space =&gt; ' '</dt> 
 
<dt>break =&gt; &quot;\n&quot;</dt> 
 
<dt>uc_keywords =&gt; 2</dt> 
 
<dt>uc_functions =&gt; 0</dt> 
 
<dt>uc_types =&gt; 1</dt> 
 
<dt>no_comments =&gt; 0</dt> 
 
<dt>no_grouping =&gt; 0</dt> 
 
<dt>placeholder =&gt; ''</dt> 
 
<dt>multiline =&gt; 0</dt> 
 
<dt>separator =&gt; ''</dt> 
 
<dt>comma =&gt; 'end'</dt> 
 
<dt>format =&gt; 'text'</dt> 
 
<dt>colorize =&gt; 1</dt> 
 
<dt>format_type =&gt; 0</dt> 
 
<dt>wrap_limit =&gt; 0</dt> 
 
<dt>wrap_after =&gt; 0</dt> 
 
<dt>wrap_comment =&gt; 0</dt> 
 
<dt>no_extra_line =&gt; 0</dt> 
 
<dt>keep_newline =&gt; 0</dt> 
 
<dt>no_space_function =&gt; 0</dt> 
 
<dt>redundant_parenthesis =&gt; 0</dt> 

</dl> <h3>format</h3>
<p>Set output format - possible values: 'text' and 'html'</p>
<p>Default is text output. Returns 0 in case or wrong format and use default.</p> <h3>set_dicts</h3>
<p>Sets various dictionaries (lists of keywords, functions, symbols, and the like)</p>
<p>This was moved to separate function, so it can be put at the very end of module so it will be easier to read the rest of the code.</p> <h3>_remove_dynamic_code</h3>
<p>Internal function used to hide dynamic code in plpgsql to the parser. The original values are restored with function <b>_restore_dynamic_code()</b>.</p> <h3>_restore_dynamic_code</h3>
<p>Internal function used to restore plpgsql dynamic code in plpgsql that was removed by the <b>_remove_dynamic_code()</b> method.</p> <h3>_quote_operator</h3>
<p>Internal function used to quote operator with multiple character to be tokenized as a single word. The original values are restored with function <b>_restore_operator()</b>.</p> <h3>_restore_operator</h3>
<p>Internal function used to restore operator that was removed by the <b>_quote_operator()</b> method.</p> <h3>_quote_comment_stmt</h3>
<p>Internal function used to replace constant in a COMMENT statement to be tokenized as a single word. The original values are restored with function <b>_restore_comment_stmt()</b>.</p> <h3>_restore_comment_stmt</h3>
<p>Internal function used to restore comment string that was removed by the <b>_quote_comment_stmt()</b> method.</p> <h3>_remove_comments</h3>
<p>Internal function used to remove comments in SQL code to simplify the work of the wrap_lines. Comments must be restored with the <b>_restore_comments()</b> method.</p> <h3>_restore_comments</h3>
<p>Internal function used to restore comments in SQL code that was removed by the <b>_remove_comments()</b> method.</p> <h3>wrap_lines</h3>
<p>Internal function used to wrap line at a certain length.</p> <h2>AUTHOR</h2>
<p>pgFormatter is an original work from Gilles Darold</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to: https://github.com/darold/pgFormatter/issues</p> <h2>COPYRIGHT</h2>
<p>Copyright 2012-2026 Gilles Darold. All rights reserved.</p> <h2>LICENSE</h2>
<p>pgFormatter is free software distributed under the PostgreSQL Licence.</p>
<p>A modified version of the SQL::Beautify Perl Module is embedded in pgFormatter with copyright (C) 2009 by Jonas Kramer and is published under the terms of the Artistic License 2.0.</p>
