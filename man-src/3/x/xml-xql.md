---
title: "XML::XQL(3)"
name: "xml-xql"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-xql/"
description: "XML::XQL – A perl module for querying XML tree structures with XQL"
---

<p>XML::XQL – A perl module for querying XML tree structures with XQL</p> <h2>SYNOPSIS</h2>
<pre><code> use XML::XQL;
 use XML::XQL::DOM;
 $parser = new XML::DOM::Parser;
 $doc = $parser-&gt;parsefile ("file.xml");
 # Return all elements with tagName='title' under the root element 'book'
 $query = new XML::XQL::Query (Expr =&gt; "book/title");
 @result = $query-&gt;solve ($doc);
 $query-&gt;dispose; # Avoid memory leaks - Remove circular references
 # Or (to save some typing)
 @result = XML::XQL::solve ("book/title", $doc);
 # Or (to save even more typing)
 @result = $doc-&gt;xql ("book/title");</code></pre><h2>DESCRIPTION</h2>
<p>The XML::XQL module implements the XQL (XML Query Language) proposal submitted to the XSL Working Group in September 1998. The spec can be found at: &lt;http://www.w3.org/TandS/QL/QL98/pp/xql.html&gt; Most of the contents related to the XQL syntax can also be found in the XML::XQL::Tutorial that comes with this distribution. Note that XQL is not the same as XML-QL!</p>
<p>The current implementation only works with the XML::DOM module, but once the design is stable and the major bugs are flushed out, other extensions might follow, e.g. for XML::Grove.</p>
<p>XQL was designed to be extensible and this implementation tries to stick to that. Users can add their own functions, methods, comparison operators and data types. Plugging in a new XML tree structure (like XML::Grove) should be a piece of cake.</p>
<p>To use the XQL module, either</p>

<pre>  use XML::XQL;
</pre>
<p>or</p>

<pre>  use XML::XQL::Strict;
</pre>
<p>The Strict module only provides the core XQL functionality as found in the XQL spec. By default (i.e. by using XML::XQL) you get 'XQL+', which has some additional features.</p>
<p>See the section &quot;Additional Features in XQL+&quot; for the differences.</p>
<p>This module is still in development. See the To-do list in XQL.pm for what still needs to be done. Any suggestions are welcome, the sooner these implementation issues are resolved, the faster we can all use this module.</p>
<p>If you find a bug, you would do me great favor by sending it to me in the form of a test case. See the file t/xql_template.t that comes with this distribution.</p>
<p>If you have written a cool comparison operator, function, method or XQL data type that you would like to share, send it to tjmather@tjmather.com and I will add it to this module.</p> <h2>XML::XQL global functions</h2>
<dl> 
<dt>solve (QUERY_STRING, INPUT_LIST...)</dt> 
<dd> <pre> @result = XML::XQL::solve (&quot;doc//book&quot;, $doc);
    </pre> <p>This is provided as a shortcut for:</p>  <pre> $query = new XML::XQL::Query (Expr =&gt; &quot;doc//book&quot;);
 @result = $query-&gt;solve ($doc);
 $query-&gt;dispose;
    </pre> <p>Note that with XML::XQL::DOM, you can also write (see XML::DOM::Node for details):</p>  <pre> @result = $doc-&gt;xql (&quot;doc//book&quot;);
    </pre> </dd> 
<dt>setDocParser (PARSER)</dt> 
<dd>Sets the XML::DOM::Parser that is used by the new XQL+ <b>document()</b> method. By default it uses an XML::DOM::Parser that was created without any arguments, i.e.  <pre>  $PARSER = new XML::DOM::Parser;
    </pre> </dd> 
<dt>defineFunction (NAME, FUNCREF, ARGCOUNT [, ALLOWED_OUTSIDE [, CONST, [QUERY_ARG]]])</dt> 
<dd>Defines the XQL function (at the global level, i.e. for all newly created queries) with the specified NAME. The ARGCOUNT parameter can either be a single number or a reference to a list with numbers. A single number expands to [ARGCOUNT, ARGCOUNT]. The list contains pairs of numbers, indicating the number of arguments that the function allows. The value -1 means infinity. E.g. [2, 5, 7, 9, 12, -1] means that the function can have 2, 3, 4, 5, 7, 8, 9, 12 or more arguments. The number of arguments is checked when parsing the XQL query string. <p>The second parameter must be a reference to a Perl function or an anonymous sub. E.g. '\&amp;my_func' or 'sub { ... code ... }'</p> <p>If ALLOWED_OUTSIDE (default is 0) is set to 1, the function or method may also be used outside subqueries in <i>node queries</i>. (See NodeQuery parameter in Query constructor)</p> <p>If CONST (default is 0) is set to 1, the function is considered to be &quot;constant&quot;. See &quot;Constant Function Invocations&quot; for details.</p> <p>If QUERY_ARG (default is 0) is not -1, the argument with that index is considered to be a 'query parameter'. If the query parameter is a subquery, that returns multiple values, the result list of the function invocation will contain one result value for each value of the subquery. E.g. 'length(book/author)' will return a list of Numbers, denoting the string lengths of all the author elements returned by 'book/author'.</p> <p>Note that only methods (not functions) may appear after a Bang &quot;!&quot; operator. This is checked when parsing the XQL query string.</p> <p>See also: defineMethod</p> </dd> 
<dt>generateFunction (NAME, FUNCNAME, RETURN_TYPE [, ARGCOUNT [, ALLOWED_OUTSIDE [, CONST [, QUERY_ARG]]]])</dt> 
<dd>Generates and defines an XQL function wrapper for the Perl function with the name FUNCNAME. The function name will be NAME in XQL query expressions. The return type should be one of the builtin XQL Data Types or a class derived from XML::XQL::PrimitiveType (see &quot;Adding Data Types&quot;.) See defineFunction for the meaning of ARGCOUNT, ALLOWED_OUTSIDE, CONST and QUERY_ARG. <p>Function values are always converted to Perl strings with xql_toString before they are passed to the Perl function implementation. The function return value is cast to an object of type RETURN_TYPE, or to the empty list [] if the result is undef. It uses expandType to expand XQL primitive type names. If RETURN_TYPE is &quot;*&quot;, it returns the function result as is, unless the function result is undef, in which case it returns [].</p> </dd> 
<dt>defineMethod (NAME, FUNCREF, ARGCOUNT [, ALLOWED_OUTSIDE])</dt> 
<dd>Defines the XQL method (at the global level, i.e. for all newly created queries) with the specified NAME. The ARGCOUNT parameter can either be a single number or a reference to a list with numbers. A single number expands to [ARGCOUNT, ARGCOUNT]. The list contains pairs of numbers, indicating the number of arguments that the method allows. The value -1 means infinity. E.g. [2, 5, 7, 9, 12, -1] means that the method can have 2, 3, 4, 5, 7, 8, 9, 12 or more arguments. The number of arguments is checked when parsing the XQL query string. <p>The second parameter must be a reference to a Perl function or an anonymous sub. E.g. '\&amp;my_func' or 'sub { ... code ... }'</p> <p>If ALLOWED_OUTSIDE (default is 0) is set to 1, the function or method may also be used outside subqueries in <i>node queries</i>. (See NodeQuery parameter in Query constructor)</p> <p>Note that only methods (not functions) may appear after a Bang &quot;!&quot; operator. This is checked when parsing the XQL query string.</p> <p>See also: defineFunction</p> </dd> 
<dt>defineComparisonOperators (NAME =&gt; FUNCREF [, NAME =&gt; FUNCREF]*)</dt> 
<dd>Defines XQL comparison operators at the global level. The FUNCREF parameters must be a references to a Perl function or an anonymous sub. E.g. '\&amp;my_func' or 'sub { ... code ... }' <p>E.g. define the operators $my_op$ and $my_op2$:</p>  <pre> defineComparisonOperators ('my_op' =&gt; \&amp;my_op,
                            'my_op2' =&gt; sub { ... insert code here ... });
    </pre> </dd> 
<dt>defineElementValueConvertor (TAG_NAME, FUNCREF)</dt> 
<dd>Defines that the result of the <b>value()</b> call for Elements with the specified TAG_NAME uses the specified function. The function will receive two parameters. The second one is the TAG_NAME of the Element node and the first parameter is the Element node itself. FUNCREF should be a reference to a Perl function, e.g. \&amp;my_sub, or an anonymous sub. <p>E.g. to define that all Elements with tag name 'date-of-birth' should return XML::XQL::Date objects:</p>  <pre>        defineElementValueConvertor ('date-of-birth', sub {
                my $elem = shift;
                # Always pass in the node as the second parameter. This is
                # the reference node for the object, which is used when
                # sorting values in document order.
                new XML::XQL::Date ($elem-&gt;xql_text, $elem); 
        });
    </pre> <p>These converters can only be specified at a global level, not on a per query basis. To undefine a converter, simply pass a FUNCREF of undef.</p> </dd> 
<dt>defineAttrValueConvertor (ELEM_TAG_NAME, ATTR_NAME, FUNCREF)</dt> 
<dd>Defines that the result of the <b>value()</b> call for Attributes with the specified ATTR_NAME and a parent Element with the specified ELEM_TAG_NAME uses the specified function. An ELEM_TAG_NAME of &quot;*&quot; will match regardless of the tag name of the parent Element. The function will receive 3 parameters. The third one is the tag name of the parent Element (even if ELEM_TAG_NAME was &quot;*&quot;), the second is the ATTR_NAME and the first is the Attribute node itself. FUNCREF should be a reference to a Perl function, e.g. \&amp;my_sub, or an anonymous sub. <p>These converters can only be specified at a global level, not on a per query basis. To undefine a converter, simply pass a FUNCREF of undef.</p> </dd> 
<dt>defineTokenQ (Q)</dt> 
<dd>Defines the token for the q// string delimiters at a global level. The default value for XQL+ is 'q', for XML::XQL::Strict it is undef. A value of undef will deactivate this feature.</dd> 
<dt>defineTokenQQ (QQ)</dt> 
<dd>Defines the token for the qq// string delimiters at a global level. The default value for XQL+ is 'qq', for XML::XQL::Strict it is undef. A value of undef will deactivate this feature.</dd> 
<dt>expandType (TYPE)</dt> 
<dd>Used internally to expand type names of XQL primitive types. E.g. it expands &quot;Number&quot; to &quot;XML::XQL::Number&quot; and is not case-sensitive, so &quot;number&quot; and &quot;NuMbEr&quot; will both expand correctly.</dd> 
<dt>defineExpandedTypes (ALIAS, FULL_NAME [, ...])</dt> 
<dd>For each pair of arguments it allows the class name FULL_NAME to be abbreviated with ALIAS. The definitions are used by <b>expandType()</b>. (ALIAS is always converted to lowercase internally, because expandType is case-insensitive.) <p>Overriding the ALIAS for &quot;date&quot;, also affects the object type returned by the <b>date()</b> function.</p> </dd> 
<dt>setErrorContextDelimiters (START, END, BOLD_ON, BOLD_OFF)</dt> 
<dd>Sets the delimiters used when printing error messages during query evaluation. The default delimiters on Unix are `tput smul` (underline on) and `tput rmal` (underline off). On other systems (that don't have tput), the delimiters are &quot;&gt;&gt;&quot; and &quot;&lt;&lt;&quot; resp. <p>When printing the error message, the subexpression that caused the error will be enclosed by the delimiters, i.e. underlined on Unix.</p> <p>For certain subexpressions the significant keyword, e.g. &quot;$and$&quot; is enclosed in the bold delimiters BOLD_ON (default: `tput bold` on Unix, &quot;&quot; elsewhere) and BOLD_OFF (default: (`tput rmul` . `tput smul`) on Unix, &quot;&quot; elsewhere, see $BoldOff in XML::XQL::XQL.pm for details.)</p> </dd> 
<dt>isEmptyList (VAR)</dt> 
<dd>Returns 1 if VAR is [], else 0. Can be used in user defined functions.</dd>
</dl> <h2>Additional Features in XQL+</h2>
<dl> 
<dt>Parent operator '..'</dt> 
<dd>The '..' operator returns the parent of the current node, where '.' would return the current node. This is not part of any XQL standard, because you would normally use return operators, which are not implemented here.</dd> 
<dt>Sequence operators ';' and ';;'</dt> 
<dd>The sequence operators ';' (precedes) and ';;' (immediately precedes) are not in the XQL spec, but are described in 'The Design of XQL' by Jonathan Robie who is one of the designers of XQL. It can be found at &lt;http://www.texcel.no/whitepapers/xql-design.html&gt; See also the XQL Tutorial for a description of what they mean.</dd> 
<dt>q// and qq// String Tokens</dt> 
<dd>String tokens a la q// and qq// are allowed. q// evaluates like Perl's single quotes and qq// like Perl's double quotes. Note that the default XQL strings do not allow escaping etc., so it's not possible to define a string with both single and double quotes. If 'q' and 'qq' are not to your liking, you may redefine them to something else or undefine them altogether, by assigning undef to them. E.g:  <pre> # at a global level - shared by all queries (that don't (re)define 'q')
 XML::XQL::defineTokenQ ('k');
 XML::XQL::defineTokenQQ (undef);
 # at a query level - only defined for this query
 $query = new XML::XQL::Query (Expr =&gt; &quot;book/title&quot;, q =&gt; 'k', qq =&gt; undef);
    </pre> <p>From now on k// works like q// did and qq// doesn't work at all anymore.</p> </dd> 
<dt>Query strings can have embedded Comments</dt> 
<dd>For example:  <pre> $queryExpr = &quot;book/title          # this comment is inside the query string
               [. = 'Moby Dick']&quot;; # this comment is outside
    </pre> </dd> 
<dt>Optional dollar delimiters and case-insensitive XQL keywords</dt> 
<dd>The following XQL keywords are case-insensitive and the dollar sign delimiters may be omitted: $and$, $or$, $not$, $union$, $intersect$, $to$, $any$, $all$, $eq$, $ne$, $lt$, $gt$, $ge$, $le$, $ieq$, $ine$, $ilt$, $igt$, $ige$, $ile$. <p>E.g. $AND$, $And$, $aNd$, and, And, aNd are all valid replacements for $and$.</p> <p>Note that XQL+ comparison operators ($match$, $no_match$, $isa$, $can$) still require dollar delimiters and are case-sensitive.</p> </dd> 
<dt>Comparison operator: $match$ or '=~'</dt> 
<dd>E.g. &quot;book/title =~ '/(Moby|Dick)/']&quot; will return all book titles containing Moby or Dick. Note that the match expression needs to be quoted and should contain the // or m// delimiters for Perl. <p>When casting the values to be matched, both are converted to Text.</p> </dd> 
<dt>Comparison operator: $no_match$ or '!~'</dt> 
<dd>E.g. &quot;book/title !~ '/(Moby|Dick)/']&quot; will return all book titles that don't contain Moby or Dick. Note that the match expression needs to be quoted and should contain the // or m// delimiters for Perl. <p>When casting the values to be matched, both are converted to Text.</p> </dd> 
<dt>Comparison operator: $isa$</dt> 
<dd>E.g. '//. $isa$ &quot;XML::XQL::Date&quot;' returns all elements for which the <b>value()</b> function returns an XML::XQL::Date object. (Note that the <b>value()</b> function can be overridden to return a specific object type for certain elements and attributes.) It uses expandType to expand XQL primitive type names.</dd> 
<dt>Comparison operator: $can$</dt> 
<dd>E.g. '//. $can$ &quot;swim&quot;' returns all elements for which the <b>value()</b> function returns an object that implements the (Perl) <b>swim()</b> method. (Note that the <b>value()</b> function can be overridden to return a specific object type for certain elements and attributes.)</dd> 
<dt>Function: once (QUERY)</dt> 
<dd>E.g. 'once(id(&quot;foo&quot;))' will evaluate the QUERY expression only once per query. Certain query results (like the above example) will always return the same value within a query. Using <b>once()</b> will cache the QUERY result for the rest of the query. <p>Note that &quot;constant&quot; function invocations are always cached. See also &quot;Constant Function Invocations&quot;</p> </dd> 
<dt>Function: subst (QUERY, EXPR, EXPR [,MODIFIERS, [MODE]])</dt> 
<dd>E.g. 'subst(book/title, &quot;[M|m]oby&quot;, &quot;Dick&quot;, &quot;g&quot;)' will replace Moby or moby with Dick globally (&quot;g&quot;) in all book title elements. Underneath it uses Perl's substitute operator s///. Don't worry about which delimiters are used underneath. The function returns all the book/titles for which a substitution occurred. The default MODIFIERS string is &quot;&quot; (empty.) The function name may be abbreviated to &quot;s&quot;. <p>For most Node types, it converts the <b>value()</b> to a string (with xql_toString) to match the string and xql_setValue to set the new value in case it matched. For XQL primitives (Boolean, Number, Text) and other data types (e.g. Date) it uses xql_toString to match the String and xql_setValue to set the result. Beware that performing a substitution on a primitive that was found in the original XQL query expression, changes the value of that constant.</p> <p>If MODE is 0 (default), it treats Element nodes differently by matching and replacing <i>text blocks</i> occurring in the Element node. A text block is defined as the concatenation of the raw text of subsequent Text, CDATASection and EntityReference nodes. In this mode it skips embedded Element nodes. If a text block matches, it is replaced by a single Text node, regardless of the original node type(s).</p> <p>If MODE is 1, it treats Element nodes like the other nodes, i.e. it converts the <b>value()</b> to a string etc. Note that the default implementation of <b>value()</b> calls <b>text()</b>, which normalizes whitespace and includes embedded Element descendants (recursively.) This is probably not what you want to use in most cases, but since I'm not a professional psychic... :-)</p> </dd> 
<dt>Function: map (QUERY, CODE)</dt> 
<dd>E.g. 'map(book/title, &quot;s/[M|m]oby/Dick/g; $_&quot;)' will replace Moby or moby with Dick globally (&quot;g&quot;) in all book title elements. Underneath it uses Perl's map operator. The function returns all the book/titles for which a change occurred. <p>??? add more specifics</p> </dd> 
<dt>Function: eval (EXPR [,TYPE])</dt> 
<dd>Evaluates the Perl expression EXPR and returns an object of the specified TYPE. It uses expandType to expand XQL primitive type names. If the result of the eval was undef, the empty list [] is returned. <p>E.g. 'eval(&quot;2 + 5&quot;, &quot;Number&quot;)' returns a Number object with the value 7, and <br/> 'eval(&quot;%ENV{USER}&quot;)' returns a Text object with the user name.</p> <p>Consider using <b>once()</b> to cache the return value, when the invocation will return the same result for each invocation within a query.</p> <p>??? add more specifics</p> </dd> 
<dt>Function: new (TYPE [, QUERY [, PAR] *])</dt> 
<dd>Creates a new object of the specified object TYPE. The constructor may have any number of arguments. The first argument of the constructor (the 2nd argument of the <b>new()</b> function) is considered to be a 'query parameter'. See defineFunction for a definition of <i>query parameter</i>. It uses expandType to expand XQL primitive type names.</dd> 
<dt>Function: document (QUERY) or doc (QUERY)</dt> 
<dd>The <b>document()</b> function creates a new XML::XML::Document for each result of QUERY (QUERY may be a simple string expression, like &quot;/usr/enno/file.xml&quot;. See t/xql_document.t or below for an example with a more complex QUERY.) <p><b>document()</b> may be abbreviated to <b>doc()</b>.</p> <p><b>document()</b> uses an XML::DOM::Parser underneath, which can be set with <b>XML::XQL::setDocParser()</b>. By default it uses a parser that was created without any arguments, i.e.</p>  <pre>  $PARSER = new XML::DOM::Parser;
    </pre> <p>Let's try a more complex example, assuming $doc contains:</p>  <pre> &lt;doc&gt;
  &lt;file name=&quot;file1.xml&quot;/&gt;
  &lt;file name=&quot;file2.xml&quot;/&gt;
 &lt;/doc&gt;
    </pre> <p>Then the following query will return two XML::XML::Documents, one for file1.xml and one for file2.xml:</p>  <pre> @result = XML::XQL::solve (&quot;document(doc/file/@name)&quot;, $doc);
    </pre> <p>The resulting documents can be used as input for following queries, e.g.</p>  <pre> @result = XML::XQL::solve (&quot;document(doc/file/@name)/root/bla&quot;, $doc);
    </pre> <p>will return all /root/bla elements from the documents returned by <b>document()</b>.</p> </dd> 
<dt>Method: DOM_nodeType ()</dt> 
<dd>Returns the DOM node type. Note that these are mostly the same as <b>nodeType()</b>, except for CDATASection and EntityReference nodes. <b>DOM_nodeType()</b> returns 4 and 5 respectively, whereas <b>nodeType()</b> returns 3, because they are considered text nodes.</dd> 
<dt>Function wrappers for Perl builtin functions</dt> 
<dd>XQL function wrappers have been provided for most Perl builtin functions. When using a Perl builtin function like &quot;substr&quot; in an XQL+ querry, an XQL function wrapper will be generated on the fly. The arguments to these functions may be regular XQL+ subqueries (that return one or more values) for a <i>query parameter</i> (see generateFunction for a definition.) Most wrappers of Perl builtin functions have argument 0 for a query parameter, except for: chmod (parameter 1 is the query parameter), chown (2) and utime (2). The following functions have no query parameter, which means that all parameters should be a single value: atan2, rand, srand, sprintf, rename, unlink, system. <p>The function result is casted to the appropriate XQL primitive type (Number, Text or Boolean), or to an empty list if the result was undef.</p> </dd>
</dl> <h3>XPath functions and methods</h3>
<p>The following functions were found in the XPath specification:</p>
<dl> 
<dt>Function: concat (STRING, STRING, STRING*)</dt> 
<dd>The concat function returns the concatenation of its arguments.</dd> 
<dt>Function: starts-with (STRING, STRING)</dt> 
<dd>The starts-with function returns true if the first argument string starts with the second argument string, and otherwise returns false.</dd> 
<dt>Function: contains (STRING, STRING)</dt> 
<dd>The contains function returns true if the first argument string contains the second argument string, and otherwise returns false.</dd> 
<dt>Function: substring-before (STRING, STRING)</dt> 
<dd>The substring-before function returns the substring of the first argument string that precedes the first occurrence of the second argument string in the first argument string, or the empty string if the first argument string does not contain the second argument string. For example,  <pre> substring-before(&quot;1999/04/01&quot;,&quot;/&quot;) returns 1999.
    </pre> </dd> 
<dt>Function: substring-after (STRING, STRING)</dt> 
<dd>The substring-after function returns the substring of the first argument string that follows the first occurrence of the second argument string in the first argument string, or the empty string if the first argument string does not contain the second argument string. For example,  <pre> substring-after(&quot;1999/04/01&quot;,&quot;/&quot;) returns 04/01,
    </pre> <p>and</p>  <pre> substring-after(&quot;1999/04/01&quot;,&quot;19&quot;) returns 99/04/01.
    </pre> </dd> 
<dt>Function: substring (STRING, NUMBER [, NUMBER] )</dt> 
<dd>The substring function returns the substring of the first argument starting at the position specified in the second argument with length specified in the third argument. For example,  <pre> substring(&quot;12345&quot;,2,3) returns &quot;234&quot;.
    </pre> <p>If the third argument is not specified, it returns the substring starting at the position specified in the second argument and continuing to the end of the string. For example,</p>  <pre> substring(&quot;12345&quot;,2) returns &quot;2345&quot;.
    </pre> <p>More precisely, each character in the string is considered to have a numeric position: the position of the first character is 1, the position of the second character is 2 and so on.</p> <p>NOTE: This differs from the <b>substr</b> method , in which the method treats the position of the first character as 0.</p> <p>The XPath spec says this about rounding, but that is not true in this implementation: <i>The returned substring contains those characters for which the position of the</i> <i>character is greater than or equal to the rounded value of the</i> <i>second argument and, if the third argument is specified, less than the</i> <i>sum of the rounded value of the second argument and the rounded value of</i> <i>the third argument; the comparisons and addition used for the above</i> <i>follow the standard IEEE 754 rules; rounding is done as if by a call to the</i> <i>round function.</i></p> </dd> 
<dt>Method: string-length ( [ QUERY ] )</dt> 
<dd>The string-length returns the number of characters in the string. If the argument is omitted, it defaults to the context node converted to a string, in other words the string-value of the context node. <p>Note that the generated XQL wrapper for the Perl built-in <b>substr</b> does not allow the argument to be omitted.</p> </dd> 
<dt>Method: normalize-space ( [ QUERY ] )</dt> 
<dd>The normalize-space function returns the argument string with whitespace normalized by stripping leading and trailing whitespace and replacing sequences of whitespace characters by a single space. Whitespace characters are the same as those allowed by the S production in XML. If the argument is omitted, it defaults to the context node converted to a string, in other words the string-value of the context node.</dd> 
<dt>Function: translate (STRING, STRING, STRING)</dt> 
<dd>The translate function returns the first argument string with occurrences of characters in the second argument string replaced by the character at the corresponding position in the third argument string. For example,  <pre> translate(&quot;bar&quot;,&quot;abc&quot;,&quot;ABC&quot;) returns the string BAr.
    </pre> <p>If there is a character in the second argument string with no character at a corresponding position in the third argument string (because the second argument string is longer than the third argument string), then occurrences of that character in the first argument string are removed. For example,</p>  <pre> translate(&quot;--aaa--&quot;,&quot;abc-&quot;,&quot;ABC&quot;) returns &quot;AAA&quot;.
    </pre> <p>If a character occurs more than once in the second argument string, then the first occurrence determines the replacement character. If the third argument string is longer than the second argument string, then excess characters are ignored.</p> <p>NOTE: The translate function is not a sufficient solution for case conversion in all languages. A future version may provide additional functions for case conversion.</p> <p>This function was implemented using tr///d.</p> </dd> 
<dt>Function: sum ( QUERY )</dt> 
<dd>The sum function returns the sum of the QUERY results, by converting the string values of each result to a number.</dd> 
<dt>Function: floor (NUMBER)</dt> 
<dd>The floor function returns the largest (closest to positive infinity) number that is not greater than the argument and that is an integer.</dd> 
<dt>Function: ceiling (NUMBER)</dt> 
<dd>The ceiling function returns the smallest (closest to negative infinity) number that is not less than the argument and that is an integer.</dd> 
<dt>Function: round (NUMBER)</dt> 
<dd>The round function returns the number that is closest to the argument and that is an integer. If there are two such numbers, then the one that is closest to positive infinity is returned.</dd>
</dl> <h2>Implementation Details</h2>
<dl> 
<dt>XQL Builtin Data Types</dt> 
<dd>The XQL engine uses the following object classes internally. Only Number, Boolean and Text are considered <i>primitive XQL types</i>:</dd>
</dl> <ul> <li>XML::XQL::Number <p>For integers and floating point numbers.</p> </li> <li>XML::XQL::Boolean <p>For booleans, e.g returned by <b>true()</b> and <b>false()</b>.</p> </li> <li>XML::XQL::Text <p>For string values.</p> </li> <li>XML::XQL::Date <p>For date, time and date/time values. E.g. returned by the <b>date()</b> function.</p> </li> <li>XML::XQL::Node <p>Superclass of all XML node types. E.g. all subclasses of XML::DOM::Node subclass from this.</p> </li> <li>Perl list reference <p>Lists of values are passed by reference (i.e. using [] delimiters). The empty list [] has a double meaning. It also means 'undef' in certain situations, e.g. when a function invocation or comparison failed.</p> </li>
</ul> 
<dl> 
<dt>Type casting in comparisons</dt> 
<dd>When two values are compared in an XML comparison (e.g. $eq$) the values are first casted to the same data type. Node values are first replaced by their <b>value()</b> (i.e. the XQL <b>value()</b> function is used, which returns a Text value by default, but may return any data type if the user so chooses.) The resulting values are then casted to the type of the object with the highest <b>xql_primType()</b> value. They are as follows: Node (0), Text (1), Number (2), Boolean (3), Date (4), other data types (4 by default, but this may be overridden by the user.) <p>E.g. if one value is a Text value and the other is a Number, the Text value is cast to a Number and the resulting low-level (Perl) comparison is (for $eq$):</p>  <pre> $number-&gt;xql_toString == $text-&gt;xql_toString
    </pre> <p>If both were Text values, it would have been</p>  <pre> $text1-&gt;xql_toString eq $text2-&gt;xql_toString
    </pre> <p>Note that the XQL spec is vague and even conflicting where it concerns type casting. This implementation resulted after talking to Joe Lapp, one of the spec writers.</p> </dd> 
<dt>Adding Data Types</dt> 
<dd>If you want to add your own data type, make sure it derives from XML::XQL::PrimitiveType and implements the necessary methods. <p>I will add more stuff here to explain it all, but for now, look at the code for the primitive XQL types or the Date class (XML::XQL::Date in Date.pm.)</p> </dd> 
<dt>Document Order</dt> 
<dd>The XQL spec states that query results always return their values in <i>document order</i>, which means the order in which they appeared in the original XML document. Values extracted from Nodes (e.g. with <b>value()</b>, <b>text()</b>, <b>rawText()</b>, <b>nodeName()</b>, etc.) always have a pointer to the reference node (i.e. the Node from which the value was extracted.) These pointers are acknowledged when (intermediate) result lists are sorted. Currently, the only place where a result list is sorted is in a $union$ expression, which is the only place where the result list can be unordered. (If you find that this is not true, let me know.) <p>Non-node values that have no associated reference node, always end up at the end of the result list in the order that they were added. The XQL spec states that the reference node for an XML Attribute is the Element to which it belongs, and that the order of values with the same reference node is undefined. This means that the order of an Element and its attributes would be undefined. But since the XML::DOM module keeps track of the order of the attributes, the XQL engine does the same, and therefore, the attributes of an Element are sorted and appear after their parent Element in a sorted result list.</p> </dd> 
<dt>Constant Function Invocations</dt> 
<dd>If a function always returns the same value when given &quot;constant&quot; arguments, the function is considered to be &quot;constant&quot;. A &quot;constant&quot; argument can be either an XQL primitive (Number, Boolean, Text) or a &quot;constant&quot; function invocation. E.g.  <pre> date(&quot;12-03-1998&quot;)
 true()
 sin(0.3)
 length(&quot;abc&quot;)
 date(substr(&quot;12-03-1998 is the date&quot;, 0, 10))
    </pre> <p>are constant, but not:</p>  <pre> length(book[2])
    </pre> <p>Results of constant function invocations are cached and calculated only once for each query. See also the CONST parameter in defineFunction. It is not necessary to wrap constant function invocations in a <b>once()</b> call.</p> <p>Constant XQL functions are: date, true, false and a lot of the XQL+ wrappers for Perl builtin functions. Function wrappers for certain builtins are not made constant on purpose to force the invocation to be evaluated every time, e.g. 'mkdir(&quot;/user/enno/my_dir&quot;, &quot;0644&quot;)' (although constant in appearance) may return different results for multiple invocations. See %PerlFunc in Plus.pm for details.</p> </dd> 
<dt>Function: count ([QUERY])</dt> 
<dd>The <b>count()</b> function has no parameters in the XQL spec. In this implementation it will return the number of QUERY results when passed a QUERY parameter.</dd> 
<dt>Method: text ([RECURSE])</dt> 
<dd>When expanding an Element node, the <b>text()</b> method adds the expanded <b>text()</b> value of sub-Elements. When RECURSE is set to 0 (default is 1), it will not include sub-elements. This is useful e.g. when using the $match$ operator in a recursive context (using the // operator), so it won't return parent Elements when one of the children matches.</dd> 
<dt>Method: rawText ([RECURSE])</dt> 
<dd>See <b>text()</b>.</dd>
</dl> <h2>SEE ALSO</h2>
<p>XML::XQL::Query, XML::XQL::DOM, XML::XQL::Date</p>
<p>The Japanese version of this document can be found on-line at &lt;http://member.nifty.ne.jp/hippo2000/perltips/xml/xql.htm&gt;</p>
<p>The XML::XQL::Tutorial manual page. The Japanese version can be found at &lt;http://member.nifty.ne.jp/hippo2000/perltips/xml/xql/tutorial.htm&gt;</p>
<p>The XQL spec at &lt;http://www.w3.org/TandS/QL/QL98/pp/xql.html&gt;</p>
<p>The Design of XQL at &lt;http://www.texcel.no/whitepapers/xql-design.html&gt;</p>
<p>The DOM Level 1 specification at &lt;http://www.w3.org/TR/REC-DOM-Level-1&gt;</p>
<p>The XML spec (Extensible Markup Language 1.0) at &lt;http://www.w3.org/TR/REC-xml&gt;</p>
<p>The XML::Parser and XML::Parser::Expat manual pages.</p> <h2>AUTHOR</h2>
<p>Enno Derksen is the original author.</p>
<p>Please send bugs, comments and suggestions to T.J. Mather &lt;<i>tjmather@tjmather.com</i>&gt;</p>
