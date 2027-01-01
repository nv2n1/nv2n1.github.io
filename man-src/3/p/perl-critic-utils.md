---
title: "Perl::Critic::Utils(3)"
name: "perl-critic-utils"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-utils/"
description: "Perl::Critic::Utils – General utility subroutines and constants for Perl::Critic and derivative distributions."
---

<p>Perl::Critic::Utils – General utility subroutines and constants for Perl::Critic and derivative distributions.</p> <h2>DESCRIPTION</h2>
<p>This module provides several static subs and variables that are useful for developing Perl::Critic::Policy subclasses. Unless you are writing Policy modules, you probably don't care about this package.</p> <h2>INTERFACE SUPPORT</h2>
<p>This is considered to be a public module. Any changes to its interface will go through a deprecation cycle.</p> <h2>IMPORTABLE SUBS</h2>
<dl> 
<dt>&quot;find_keywords( $doc, $keyword )&quot;</dt> 
<dd><b>DEPRECATED:</b> Since version 0.11, every Policy is evaluated at each element of the document. So you shouldn't need to go looking for a particular keyword. If you <i>do</i> want to use this, please import it via the &quot;:deprecated&quot; tag, rather than directly, to mark the module as needing updating. <p>Given a PPI::Document as $doc, returns a reference to an array containing all the PPI::Token::Word elements that match $keyword. This can be used to find any built-in function, method call, bareword, or reserved keyword. It will not match variables, subroutine names, literal strings, numbers, or symbols. If the document doesn't contain any matches, returns undef.</p> </dd> 
<dt>is_assignment_operator( $element )</dt> 
<dd>Given a PPI::Token::Operator or a string, returns true if that token represents one of the assignment operators (e.g. &quot;= &amp;&amp;= ||= //= += -=&quot; etc.).</dd> 
<dt>is_perl_global( $element )</dt> 
<dd>Given a PPI::Token::Symbol or a string, returns true if that token represents one of the global variables provided by the English module, or one of the builtin global variables like %SIG, %ENV, or @ARGV. The sigil on the symbol is ignored, so things like $ARGV or $ENV will still return true.</dd> 
<dt>is_perl_builtin( $element )</dt> 
<dd>Given a PPI::Token::Word, PPI::Statement::Sub, or string, returns true if that token represents a call to any of the builtin functions.</dd> 
<dt>is_perl_bareword( $element )</dt> 
<dd>Given a PPI::Token::Word, PPI::Statement::Sub, or string, returns true if that token represents a bareword (e.g. &quot;if&quot;, &quot;else&quot;, &quot;sub&quot;, &quot;package&quot;).</dd> 
<dt>is_perl_filehandle( $element )</dt> 
<dd>Given a PPI::Token::Word, or string, returns true if that token represents one of the global filehandles (e.g. &quot;STDIN&quot;, &quot;STDERR&quot;, &quot;STDOUT&quot;, &quot;ARGV&quot;). Note that this function will return false if given a filehandle that is represented as a typeglob (e.g. *STDIN)</dd> 
<dt>is_perl_builtin_with_list_context( $element )</dt> 
<dd>Given a PPI::Token::Word, PPI::Statement::Sub, or string, returns true if that token represents a call to any of the builtin functions that provide a list context to the following tokens.</dd> 
<dt>is_perl_builtin_with_multiple_arguments( $element )</dt> 
<dd>Given a PPI::Token::Word, PPI::Statement::Sub, or string, returns true if that token represents a call to any of the builtin functions that <b>can</b> take multiple arguments.</dd> 
<dt>is_perl_builtin_with_no_arguments( $element )</dt> 
<dd>Given a PPI::Token::Word, PPI::Statement::Sub, or string, returns true if that token represents a call to any of the builtin functions that <b>cannot</b> take any arguments.</dd> 
<dt>is_perl_builtin_with_one_argument( $element )</dt> 
<dd>Given a PPI::Token::Word, PPI::Statement::Sub, or string, returns true if that token represents a call to any of the builtin functions that takes <b>one and only one</b> argument.</dd> 
<dt>is_perl_builtin_with_optional_argument( $element )</dt> 
<dd>Given a PPI::Token::Word, PPI::Statement::Sub, or string, returns true if that token represents a call to any of the builtin functions that takes <b>no more than one</b> argument. <p>The sets of values for which is_perl_builtin_with_multiple_arguments(), is_perl_builtin_with_no_arguments(), is_perl_builtin_with_one_argument(), and is_perl_builtin_with_optional_argument() return true are disjoint and their union is precisely the set of values that is_perl_builtin() will return true for.</p> </dd> 
<dt>is_perl_builtin_with_zero_and_or_one_arguments( $element )</dt> 
<dd>Given a PPI::Token::Word, PPI::Statement::Sub, or string, returns true if that token represents a call to any of the builtin functions that takes no and/or one argument. <p>Returns true if any of is_perl_builtin_with_no_arguments(), is_perl_builtin_with_one_argument(), and is_perl_builtin_with_optional_argument() returns true.</p> </dd> 
<dt>is_qualified_name( $name )</dt> 
<dd>Given a string, PPI::Token::Word, or PPI::Token::Symbol, answers whether it has a module component, i.e. contains &quot;::&quot;.</dd> 
<dt>precedence_of( $element )</dt> 
<dd>Given a PPI::Token::Operator or a string, returns the precedence of the operator, where 1 is the highest precedence. Returns undef if the precedence can't be determined (which is usually because it is not an operator).</dd> 
<dt>is_hash_key( $element )</dt> 
<dd>Given a PPI::Element, returns true if the element is a literal hash key. PPI doesn't distinguish between regular barewords (like keywords or subroutine calls) and barewords in hash subscripts (which are considered literal). So this subroutine is useful if your Policy is searching for PPI::Token::Word elements and you want to filter out the hash subscript variety. In both of the following examples, &quot;foo&quot; is considered a hash key:  <pre>    $hash1{foo} = 1;
    %hash2 = (foo =&gt; 1);
    </pre> <p>But if the bareword is followed by an argument list, then perl treats it as a function call. So in these examples, &quot;foo&quot; is <b>not</b> considered a hash key:</p>  <pre>    $hash1{ foo() } = 1;
    &amp;hash2 = (foo() =&gt; 1);
    </pre> </dd> 
<dt>is_included_module_name( $element )</dt> 
<dd>Given a PPI::Token::Word, returns true if the element is the name of a module that is being included via &quot;use&quot;, &quot;require&quot;, or &quot;no&quot;.</dd> 
<dt>is_integer( $value )</dt> 
<dd>Answers whether the parameter, as a string, looks like an integral value.</dd> 
<dt>is_class_name( $element )</dt> 
<dd>Given a PPI::Token::Word, returns true if the element that immediately follows this element is the dereference operator &quot;-&gt;&quot;. When a bareword has a &quot;-&gt;&quot; on the <b>right</b> side, it usually means that it is the name of the class (from which a method is being called).</dd> 
<dt>is_label_pointer( $element )</dt> 
<dd>Given a PPI::Token::Word, returns true if the element is the label in a &quot;next&quot;, &quot;last&quot;, &quot;redo&quot;, or &quot;goto&quot; statement. Note this is not the same thing as the label declaration.</dd> 
<dt>is_method_call( $element )</dt> 
<dd>Given a PPI::Token::Word, returns true if the element that immediately precedes this element is the dereference operator &quot;-&gt;&quot;. When a bareword has a &quot;-&gt;&quot; on the <b>left</b> side, it usually means that it is the name of a method (that is being called from a class).</dd> 
<dt>is_package_declaration( $element )</dt> 
<dd>Given a PPI::Token::Word, returns true if the element is the name of a package that is being declared.</dd> 
<dt>is_subroutine_name( $element )</dt> 
<dd>Given a PPI::Token::Word, returns true if the element is the name of a subroutine declaration. This is useful for distinguishing barewords and from function calls from subroutine declarations.</dd> 
<dt>is_function_call( $element )</dt> 
<dd>Given a PPI::Token::Word returns true if the element appears to be call to a static function. Specifically, this function returns true if &quot;is_hash_key&quot;, &quot;is_method_call&quot;, &quot;is_subroutine_name&quot;, &quot;is_included_module_name&quot;, &quot;is_package_declaration&quot;, &quot;is_perl_bareword&quot;, &quot;is_perl_filehandle&quot;, &quot;is_label_pointer&quot; and &quot;is_subroutine_name&quot; all return false for the given element.</dd> 
<dt>first_arg( $element )</dt> 
<dd>Given a PPI::Element that is presumed to be a function call (which is usually a PPI::Token::Word), return the first argument. This is similar of parse_arg_list() and follows the same logic. Note that for the code:  <pre>    int($x + 0.5)
    </pre> <p>this function will return just the $x, not the whole expression. This is different from the behavior of parse_arg_list(). Another caveat is:</p>  <pre>    int(($x + $y) + 0.5)
    </pre> <p>which returns &quot;($x + $y)&quot; as a PPI::Structure::List instance.</p> </dd> 
<dt>parse_arg_list( $element )</dt> 
<dd>Given a PPI::Element that is presumed to be a function call (which is usually a PPI::Token::Word), splits the argument expressions into arrays of tokens. Returns a list containing references to each of those arrays. This is useful because parentheses are optional when calling a function, and PPI parses them very differently. So this method is a poor-man's parse tree of PPI nodes. It's not bullet-proof because it doesn't respect precedence. In general, I don't like the way this function works, so don't count on it to be stable (or even present).</dd> 
<dt>split_nodes_on_comma( @nodes )</dt> 
<dd>This has the same return type as parse_arg_list() but expects to be passed the nodes that represent the interior of a list, like:  <pre>    'foo', 1, 2, 'bar'
    </pre> </dd> 
<dt>is_script( $document )</dt> 
<dd><b>This subroutine is deprecated and will be removed in a future release.</b> You should use the &quot;<b>is_program()</b>&quot; in Perl::Critic::Document method instead.</dd> 
<dt>is_in_void_context( $token )</dt> 
<dd>Given a PPI::Token, answer whether it appears to be in a void context.</dd> 
<dt>policy_long_name( $policy_name )</dt> 
<dd>Given a policy class name in long or short form, return the long form.</dd> 
<dt>policy_short_name( $policy_name )</dt> 
<dd>Given a policy class name in long or short form, return the short form.</dd> 
<dt>all_perl_files( @directories )</dt> 
<dd>Given a list of directories, recursively searches through all the directories (depth first) and returns a list of paths for all the files that are Perl code files. Any administrative files for CVS or Subversion are skipped, as are things that look like temporary or backup files. <p>A Perl code file is:</p> </dd>
</dl> <ul> <li>Any file that ends in <i>.PL</i>, <i>.pl</i>, <i>.pm</i>, <i>.psgi</i>, or <i>.t</i></li> <li>Any file that has a first line with a shebang containing 'perl'</li>
</ul> 
<dl> 
<dt>severity_to_number( $severity )</dt> 
<dd>If $severity is given as an integer, this function returns $severity but normalized to lie between $SEVERITY_LOWEST and $SEVERITY_HIGHEST. If $severity is given as a string, this function returns the corresponding severity number. If the string doesn't have a corresponding number, this function will throw an exception.</dd> 
<dt>is_valid_numeric_verbosity( $severity )</dt> 
<dd>Answers whether the argument has a translation to a Violation format.</dd> 
<dt>verbosity_to_format( $verbosity_level )</dt> 
<dd>Given a verbosity level between 1 and 10, returns the corresponding predefined format string. These formats are suitable for passing to the &quot;set_format&quot; method in Perl::Critic::Violation. See the perlcritic documentation for a listing of the predefined formats.</dd> 
<dt>hashify( @list )</dt> 
<dd>Given @list, return a hash where @list is in the keys and each value is 1. Duplicate values in @list are silently squished.</dd> 
<dt>interpolate( $literal )</dt> 
<dd>Given a $literal string that may contain control characters (e.g.. '\t' '\n'), this function does a double interpolation on the string and returns it as if it had been declared in double quotes. For example:  <pre>    'foo \t bar \n' ...becomes... &quot;foo \t bar \n&quot;
    </pre> </dd> 
<dt>shebang_line( $document )</dt> 
<dd>Given a PPI::Document, test if it starts with &quot;#!&quot;. If so, return that line. Otherwise return undef.</dd> 
<dt>words_from_string( $str )</dt> 
<dd>Given config string <i>$str</i><i></i>, return all the words from the string. This is safer than splitting on whitespace.</dd> 
<dt>&quot;is_unchecked_call( $element, $autodie_modules )&quot;</dt> 
<dd>Given a PPI::Element, test to see if it contains a function call whose return value is not checked. The second argument is an array reference of module names which export &quot;autodie&quot;. The &quot;autodie&quot; module is always included in this list by default.</dd>
</dl> <h2>IMPORTABLE VARIABLES</h2>
<dl> 
<dt>$COMMA</dt> 
 
<dt>$FATCOMMA</dt> 
 
<dt>$COLON</dt> 
 
<dt>$SCOLON</dt> 
 
<dt>$QUOTE</dt> 
 
<dt>$DQUOTE</dt> 
 
<dt>$BACKTICK</dt> 
 
<dt>$PERIOD</dt> 
 
<dt>$PIPE</dt> 
 
<dt>$EMPTY</dt> 
 
<dt>$EQUAL</dt> 
 
<dt>$SPACE</dt> 
 
<dt>$SLASH</dt> 
 
<dt>$BSLASH</dt> 
 
<dt>$LEFT_PAREN</dt> 
 
<dt>$RIGHT_PAREN</dt> 
<dd>These character constants give clear names to commonly-used strings that can be hard to read when surrounded by quotes and other punctuation. Can be imported in one go via the &quot;:characters&quot; tag.</dd> 
<dt>$SEVERITY_HIGHEST</dt> 
 
<dt>$SEVERITY_HIGH</dt> 
 
<dt>$SEVERITY_MEDIUM</dt> 
 
<dt>$SEVERITY_LOW</dt> 
 
<dt>$SEVERITY_LOWEST</dt> 
<dd>These numeric constants define the relative severity of violating each Perl::Critic::Policy. The &quot;get_severity&quot; and &quot;default_severity&quot; methods of every Policy subclass must return one of these values. Can be imported via the &quot;:severities&quot; tag.</dd> 
<dt>$DEFAULT_VERBOSITY</dt> 
<dd>The default numeric verbosity.</dd> 
<dt>$DEFAULT_VERBOSITY_WITH_FILE_NAME</dt> 
<dd>The numeric verbosity that corresponds to the format indicated by $DEFAULT_VERBOSITY, but with the file name prefixed to it.</dd> 
<dt>$TRUE</dt> 
 
<dt>$FALSE</dt> 
<dd>These are simple booleans. 1 and 0 respectively. Be mindful of using these with string equality. &quot;$FALSE ne $EMPTY&quot;. Can be imported via the &quot;:booleans&quot; tag.</dd>
</dl> <h2>IMPORT TAGS</h2>
<p>The following groups of functions and constants are available as parameters to a &quot;use Perl::Critic::Util&quot; statement.</p>
<dl> 
<dt>&quot;:all&quot;</dt> 
<dd>The lot.</dd> 
<dt>&quot;:booleans&quot;</dt> 
<dd>Includes: $TRUE, $FALSE</dd> 
<dt>&quot;:severities&quot;</dt> 
<dd>Includes: $SEVERITY_HIGHEST, $SEVERITY_HIGH, $SEVERITY_MEDIUM, $SEVERITY_LOW, $SEVERITY_LOWEST, @SEVERITY_NAMES</dd> 
<dt>&quot;:characters&quot;</dt> 
<dd>Includes: $COLON, $COMMA, $DQUOTE, $EMPTY, $FATCOMMA, $PERIOD, $PIPE, $QUOTE, $BACKTICK, $SCOLON, $SPACE, $SLASH, $BSLASH $LEFT_PAREN $RIGHT_PAREN</dd> 
<dt>&quot;:classification&quot;</dt> 
<dd>Includes: &quot;is_assignment_operator&quot;, &quot;is_class_name&quot;, &quot;is_function_call&quot;, &quot;is_hash_key&quot;, &quot;is_included_module_name&quot;, &quot;is_integer&quot;, &quot;is_label_pointer&quot;, &quot;is_method_call&quot;, &quot;is_package_declaration&quot;, &quot;is_perl_bareword&quot;, &quot;is_perl_builtin&quot;, &quot;is_perl_filehandle&quot;, &quot;is_perl_global&quot;, &quot;is_perl_builtin_with_list_context&quot; &quot;is_perl_builtin_with_multiple_arguments&quot; &quot;is_perl_builtin_with_no_arguments&quot; &quot;is_perl_builtin_with_one_argument&quot; &quot;is_perl_builtin_with_optional_argument&quot; &quot;is_perl_builtin_with_zero_and_or_one_arguments&quot; &quot;is_qualified_name&quot;, &quot;is_script&quot;, &quot;is_subroutine_name&quot;, &quot;is_unchecked_call&quot; &quot;is_valid_numeric_verbosity&quot; <p>See also Perl::Critic::Utils::PPI.</p> </dd> 
<dt>&quot;:data_conversion&quot;</dt> 
<dd>Generic manipulation, not having anything specific to do with Perl::Critic. <p>Includes: &quot;hashify&quot;, &quot;words_from_string&quot;, &quot;interpolate&quot;</p> </dd> 
<dt>&quot;:ppi&quot;</dt> 
<dd>Things for dealing with PPI, other than classification. <p>Includes: &quot;first_arg&quot;, &quot;parse_arg_list&quot;</p> <p>See also Perl::Critic::Utils::PPI.</p> </dd> 
<dt>&quot;:internal_lookup&quot;</dt> 
<dd>Translations between internal representations. <p>Includes: &quot;severity_to_number&quot;, &quot;verbosity_to_format&quot;</p> </dd> 
<dt>&quot;:language&quot;</dt> 
<dd>Information about Perl not programmatically available elsewhere. <p>Includes: &quot;precedence_of&quot;</p> </dd> 
<dt>&quot;:deprecated&quot;</dt> 
<dd>Not surprisingly, things that are deprecated. It is preferred to use this tag to get to these functions, rather than the function names themselves, so as to mark any module using them as needing cleanup. <p>Includes: &quot;find_keywords&quot;</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>Perl::Critic::Utils::Constants, Perl::Critic::Utils::McCabe, Perl::Critic::Utils::PPI,</p> <h2>AUTHOR</h2>
<p>Jeffrey Ryan Thalhammer &lt;jeff@imaginative-software.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2005-2023 Imaginative Software Systems</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. The full text of this license can be found in the LICENSE file included with this module.</p>
