---
title: "Syntax::Highlight::Perl::Improved(3)"
name: "syntax-highlight-perl-improved"
section: "3"
letter: "s"
url: "/docs/linux/man/3-syntax-highlight-perl-improved/"
description: "Syntax::Highlight::Perl::Improved – Highlighting of Perl Syntactical Structures"
---

<p>Syntax::Highlight::Perl::Improved – Highlighting of Perl Syntactical Structures</p> <h2>VERSION</h2>
<p>This file documents Syntax::Highlight::Perl::Improved version <b>1.0</b>.</p> <h2>SYNOPSIS</h2>
<pre><code>    # simple procedural
    use Syntax::Highlight::Perl::Improved ':BASIC';  # or ':FULL'
    print format_string($my_string);
    # OO
    use Syntax::Highlight::Perl::Improved;
    my $formatter = new Syntax::Highlight::Perl::Improved;
    print $formatter-&gt;format_string($my_string);</code></pre><h2>DESCRIPTION</h2>
<p>This module provides syntax highlighting for Perl code. The design bias is roughly line-oriented and streamed (ie, processing a file line-by-line in a single pass). Provisions <i>may</i> be made in the future for tasks related to &quot;back-tracking&quot; (ie, re-doing a single line in the middle of a stream) such as speeding up state copying.</p> <h3>Constructors</h3>
<p>The only constructor provided is &quot;new()&quot;. When called on an existing object, &quot;new()&quot; will create a new <i></i><b><i>copy</i></b><i></i> of that object. Otherwise, &quot;new()&quot; creates a new copy of the (internal) <i>Default Object</i>. Note that the use of the procedural syntax modifies the <i>Default Object</i> and that those changes <i>will</i> be reflected in any subsequent &quot;new()&quot; calls.</p> <h3>Formatting</h3>
<p>Formatting is done using the &quot;format_string()&quot; method. Call &quot;format_string()&quot; with one or more strings to format, or it will default to using $_.</p> <h3>Setting and Getting Formats</h3>
<p>You can set the text used for formatting a syntax element using &quot;set_format()&quot; (or set the start and end format individually using &quot;set_start_format()&quot; and &quot;set_end_format()&quot;, respectively).</p>
<p>You can also retrieve the text used for formatting for an element via &quot;get_start_format()&quot; or &quot;get_end_format&quot;. Bulk retrieval of the names or values of defined formats is possible via &quot;get_format_names_list()&quot; (names), &quot;get_start_format_values_list()&quot; and &quot;get_end_format_values_list()&quot;.</p>
<p>See &quot;FORMAT TYPES&quot; later in this document for information on what format elements can be used.</p> <h3>Checking and Setting the State</h3>
<p>You can check certain aspects of the state of the formatter via the methods: &quot;in_heredoc()&quot;, &quot;in_string()&quot;, &quot;in_pod()&quot;, &quot;was_pod()&quot;, &quot;in_data()&quot;, and &quot;line_count()&quot;.</p>
<p>You can reset all of the above states (and a few other internal ones) using &quot;reset()&quot;.</p> <h3>Stable and Unstable Formatting Modes</h3>
<p>You can set or check the stability of formatting via &quot;unstable()&quot;.</p>
<p>In unstable (TRUE) mode, formatting is not considered to be persistent with nested formats. Or, put another way, when unstable, the formatter can only &quot;remember&quot; one format at a time and must reinstate formatting for each token. An example of unstable formatting is using ANSI color escape sequences in a terminal.</p>
<p>In stable (FALSE) mode (the default), formatting is considered persistent within arbitrarily nested formats. Even in stable mode, however, formatting is never allowed to span multiple lines; it is always fully closed at the end of the line and reinstated at the beginning of a new line, if necessary. This is to ensure properly balanced tags when only formatting a partial code snippet. An example of stable formatting is HTML.</p> <h3>Substitutions</h3>
<p>Using &quot;define_substitution()&quot;, you can have the formatter substitute certain strings with others, after the original string has been parsed (but before formatting is applied). This is useful for escaping characters special to the output mode (eg, &gt; and &lt; in HTML) without them affecting the way the code is parsed.</p>
<p>You can retrieve the current substitutions (as a hash-ref) via &quot;substitutions()&quot;.</p> <h2>FORMAT TYPES</h2>
<p>The Syntax::Highlight::Perl::Improved formatter recognizes and differentiates between many Perl syntactical elements. Each type of syntactical element has a Format Type associated with it. There is also a 'DEFAULT' type that is applied to any element who's Format Type does not have a value.</p>
<p>Several of the Format Types have underscores in their name. This underscore is special, and indicates that the Format Type can be &quot;generalized.&quot; This means that you can assign a value to just the first part of the Format Type name (the part before the underscore) and that value will be applied to all Format Types with the same first part. For example, the Format Types for all types of variables begin with &quot;Variable_&quot;. Thus, if you assign a value to the Format Type &quot;Variable&quot;, it will be applied to any type of variable. Generalized Format Types take precedence over non-generalized Format Types. So the value assigned to &quot;Variable&quot; would be applied to &quot;Variable_Scalar&quot;, even if &quot;Variable_Scalar&quot; had a value explicitly assigned to it.</p>
<p>You can also define a &quot;short-cut&quot; name for each Format Type that can be generalized. The short-cut name would be the part of the Format Type name after the underscore. For example, the short-cut for &quot;Variable_Scalar&quot; would be &quot;Scalar&quot;. Short-cut names have the least precedence and are only assigned if neither the generalized Type name, nor the full Type name have values.</p>
<p>Following is a list of all the syntactical elements that Syntax::Highlight::Perl::Improved currently recognizes, along with a short description of what each would be applied to.</p>
<dl> 
<dt>Comment_Normal</dt> 
<dd>A normal Perl comment. Starts with '#' and goes until the end of the line.</dd> 
<dt>Comment_POD</dt> 
<dd>Inline documentation. Starts with a line beginning with an equal sign ('=') followed by a word (eg: '=pod') and continuing until a line beginning with '=cut'.</dd> 
<dt>Directive</dt> 
<dd>Either the &quot;she-bang&quot; line at the beginning of the file, or a line directive altering what the compiler thinks the current line and file is.</dd> 
<dt>Label</dt> 
<dd>A loop or statement label (to be the target of a goto, next, last or redo).</dd> 
<dt>Quote</dt> 
<dd>Any string or character that begins or ends a String. Including, but not necessarily limited to: quote-like regular expression operators (&quot;m//&quot;, &quot;s///&quot;, &quot;tr///&quot;, etc), a Here-Document terminating line, the lone period terminating a format, and, of course, normal quotes (&quot;'&quot;, &quot;&quot;&quot;, &quot;`&quot;, &quot;q{}&quot;, &quot;qq{}&quot;, &quot;qr{}&quot;, &quot;qx{}&quot;).</dd> 
<dt>String</dt> 
<dd>Any text within quotes, &quot;format&quot;s, Here-Documents, Regular Expressions, and the like.</dd> 
<dt>Subroutine</dt> 
<dd>The identifier used to define, identify, or call a subroutine (or method). Note that Syntax::Highlight::Perl::Improved cannot recognize a subroutine if it is called without using parentheses or an ampersand, or methods called using the indirect object syntax. It formats those as barewords.</dd> 
<dt>Variable_Scalar</dt> 
<dd>A scalar variable. <p>Note that (theoretically) this format is not applied to non-scalar variables that are being used as scalars (ie: array or hash lookups, nor references to anything other than scalars). Syntax::Highlight::Perl::Improved figures out (or at least tries to) the actual <i>type</i> of the variable being used (by looking at how you're subscripting it) and formats it accordingly. The first character of the variable (ie, the &quot;$&quot;, &quot;@&quot;, &quot;%&quot;, or &quot;*&quot;) tells you the type of value being used, and the color (hopefully) tells you the type of variable being used to get that value.</p> <p>(See &quot;KNOWN ISSUES&quot; for information about when this doesn't work quite right.)</p> </dd> 
<dt>Variable_Array</dt> 
<dd>An array variable (but not usually a slice; see above).</dd> 
<dt>Variable_Hash</dt> 
<dd>A hash variable.</dd> 
<dt>Variable_Typeglob</dt> 
<dd>A typeglob. Note that typeglobs not beginning with an asterisk (*) (eg: filehandles) are formatted as barewords. This is because, well, they are.</dd> 
<dt>Whitespace</dt> 
<dd>Whitespace. Not usually formatted but it can be.</dd> 
<dt>Character</dt> 
<dd>A special, or backslash-escaped, character. For example: &quot;\n&quot; (newline), or &quot;\d&quot; (digits). <p>Only occurs within strings or regular expressions.</p> </dd> 
<dt>Keyword</dt> 
<dd>A Perl keyword. Some examples include: my, local, sub, next. <p>Note that Perl does not make any distinction between keywords and built-in functions (at least not in the documentation). Thus I had to make a subjective call as to what would be considered keywords and what would be built-in functions.</p> <p>The list of keywords can be found (and overloaded) in the variable $Syntax::Highlight::Perl::Improved::keyword_list_re as a pre-compiled regular expression.</p> </dd> 
<dt>Builtin_Function</dt> 
<dd>A Perl built-in function, called as a function (ie, using parentheses). <p>The list of built-in functions can be found (and overloaded) in the variable $Syntax::Highlight::Perl::Improved::builtin_list_re as a pre-compiled regular expression.</p> </dd> 
<dt>Builtin_Operator</dt> 
<dd>A Perl built-in function, called as a list or unary operator (ie, without using parentheses). <p>The list of built-in functions can be found (and overloaded) in the variable $Syntax::Highlight::Perl::Improved::builtin_list_re as a pre-compiled regular expression.</p> </dd> 
<dt>Operator</dt> 
<dd>A Perl operator. <p>The list of operators can be found (and overloaded) in the variable $Syntax::Highlight::Perl::Improved::operator_list_re as a pre-compiled regular expression.</p> </dd> 
<dt>Bareword</dt> 
<dd>A bareword. This can be user-defined subroutine called without parentheses, a typeglob used without an asterisk (*), or just a plain old bareword.</dd> 
<dt>Package</dt> 
<dd>The name of a package or pragmatic module. <p>Note that this does not apply to the package portion of a fully qualified variable name.</p> </dd> 
<dt>Number</dt> 
<dd>A numeric literal.</dd> 
<dt>Symbol</dt> 
<dd>A symbol (ie, non-operator punctuation).</dd> 
<dt>CodeTerm</dt> 
<dd>The special tokens that signal the end of executable code and the beginning of the DATA section. Specifically, '&quot;__END__&quot;' and '&quot;__DATA__&quot;'.</dd> 
<dt>DATA</dt> 
<dd>Anything in the DATA section (see &quot;CodeTerm&quot;).</dd>
</dl> <h2>PROCEDURAL vs. OBJECT ORIENTED</h2>
<p>Syntax::Highlight::Perl::Improved uses OO method-calls internally (and actually defines a Default Object that is used when the functions are invoked procedurally) so you will not gain anything (efficiency-wise) by using the procedural interface. It is just a matter of style.</p>
<p>It is actually recommended that you use the OO interface, as this allows you to instantiate multiple, concurrent-yet-separate formatters. Though I cannot think of <i>why</i> you would <i>need</i> multiple formatters instantiated. :-)</p>
<p>One point to note: the &quot;new()&quot; method uses the Default Object to initialize new objects. This means that any changes to the state of the Default Object (including Format definitions) made by using the procedural interface will be reflected in any subsequently created objects. This can be useful in some cases (eg, call &quot;set_format()&quot; procedurally just before creating a batch of new objects to define default Formats for them all) but will most likely lead to trouble.</p> <h2>METHODS</h2>
<dl> 
<dt>new PACKAGE</dt> 
 
<dt>new OBJECT</dt> 
<dd>Creates a new object. If called on an existing object, creates a new copy of that object (which is thenceforth totally separate from the original).</dd> 
<dt>reset</dt> 
<dd>Resets the object's internal state. This breaks out of strings and here-docs, ends PODs, resets the line-count, and otherwise gets the object back into a &quot;normal&quot; state to begin processing a new stream. <p>Note that this does <b></b><b><i>not</i></b><b></b> reset any user options (including formats and format stability).</p> </dd> 
<dt>unstable EXPR</dt> 
 
<dt>unstable</dt> 
<dd>Returns true if the formatter is in unstable mode. <p>If called with a non-zero number, puts the formatter into unstable formatting mode.</p> <p>In unstable mode, it is assumed that formatting is not persistent one token to the next and that each token must be explicitly formatted.</p> </dd> 
<dt>in_heredoc</dt> 
<dd>Returns true if the next string to be formatted will be inside a Here-Document.</dd> 
<dt>in_string</dt> 
<dd>Returns true if the next string to be formatted will be inside a multi-line string.</dd> 
<dt>in_pod</dt> 
<dd>Returns true if the formatter would consider the next string passed to it as begin within a POD structure. This is false immediately before any POD instigators (&quot;=pod&quot;, &quot;=head1&quot;, &quot;=item&quot;, etc), true immediately after an instigator, throughout the POD and immediately before the POD terminator (&quot;=cut&quot;), and false immediately after the POD terminator.</dd> 
<dt>was_pod</dt> 
<dd>Returns true if the last line of the string just formatted was part of a POD structure. This includes the &quot;/^=\w+/&quot; POD instigators and terminators.</dd> 
<dt>in_data</dt> 
<dd>Returns true if the next string to be formatted will be inside the DATA section (ie, follows a &quot;__DATA__&quot; or &quot;__END__&quot; tag).</dd> 
<dt>line_count</dt> 
<dd>Returns the number of lines processed by the formatter.</dd> 
<dt>substitutions</dt> 
<dd>Returns a reference to the substitution table used. The substitution table is a hash whose keys are the strings to be replaced, and whose values are what to replace them with.</dd> 
<dt>define_substitution HASH_REF</dt> 
 
<dt>define_substitution LIST</dt> 
<dd>Allows user to define certain characters that will be substituted before formatting is done (but after they have been processed for meaning). <p>If the first parameter is a reference to a hash, the formatter will replace it's own hash with the given one, and subsequent changes to the hash outside the formatter will be reflected.</p> <p>Otherwise, it will copy the arguments passed into it's own hash, and any substitutions already defined (but not in the parameter list) will be preserved. (ie, the new substitutions will be added, without destroying what was there already.)</p> </dd> 
<dt>set_start_format HASH_REF</dt> 
 
<dt>set_start_format LIST</dt> 
<dd>Given either a list of keys/values, or a reference to a hash of keys/values, copy them into the object's Formats list.</dd> 
<dt>set_end_format HASH_REF</dt> 
 
<dt>set_end_format LIST</dt> 
<dd>Given either a list of keys/values, or a reference to a hash of keys/values, copy them into the object's Formats list.</dd> 
<dt>set_format LIST</dt> 
<dd>Sets the formatting string for one or more formats. <p>You should pass a list of keys/values where the keys are the format names and the values are references to arrays containing the starting and ending formatting strings (in that order) for that format.</p> </dd> 
<dt>get_start_format LIST</dt> 
<dd>Retrieve the string that is inserted to begin a given format type (starting format string). <p>The names are looked for in the following order:</p> <p><b>First:</b> Prefer the names joined by underscore, from most general to least. For example, given (&quot;Variable&quot;, &quot;Scalar&quot;): &quot;Variable&quot; then &quot;Variable_Scalar&quot;.</p> <p><b>Second:</b> Then try each name singly, in reverse order. For example, &quot;Scalar&quot; then &quot;Variable&quot;.</p> <p>See &quot;FORMAT TYPES&quot; for more information.</p> </dd> 
<dt>get_end_format LIST</dt> 
<dd>Retrieve the string that is inserted to end a given format type (ending format string).</dd> 
<dt>get_format_names_list</dt> 
<dd>Returns a list of the <i>names</i> of all the Formats defined.</dd> 
<dt>get_start_format_values_list</dt> 
<dd>Returns a list of the <i>values</i> of all the start Formats defined (in the same order as the names returned by &quot;get_format_names_list()&quot;).</dd> 
<dt>get_end_format_values_list</dt> 
<dd>Returns a list of the <i>values</i> of all the end Formats defined (in the same order as the names returned by &quot;get_format_names_list()&quot;).</dd> 
<dt>format_string LIST</dt> 
<dd>Formats one or more strings of Perl code. If no strings are specified, defaults to $_. Returns the list of formatted strings (or the first string formatted if called in scalar context). <p><b>Note:</b> The end of the string is considered to be the end of a line, regardless of whether or not there is a trailing line-break (but trailing line-breaks will <i>not</i> cause an extra, empty line).</p> <p><b>Another Note:</b> The function actually uses $/ to determine line-breaks, unless $/ is set to &quot;\n&quot; (newline). If $/ <i>is</i> &quot;\n&quot;, then it looks for the first match of &quot;m/\r?\n|\n?\r/&quot; in the string and uses that to determine line-breaks. This is to make it easy to handle non-unix text. Whatever characters it ends up using as line-breaks are preserved.</p> </dd> 
<dt>format_token TOKEN, LIST</dt> 
<dd>Returns TOKEN wrapped in the start and end Formats corresponding to LIST (as would be returned by &quot;get_start_format( LIST )&quot; and &quot;get_end_format( LIST )&quot;, respectively). <p>No syntax checking is done on TOKEN but substitutions defined with &quot;define_substitution()&quot; are performed.</p> </dd>
</dl> <h2>KNOWN ISSUES or LIMITATIONS</h2>
<ul> <li>Barewords used as keys to a hash are formatted as strings. This is Good. They should not be, however, if they are not the only thing within the curly braces. That can be fixed.</li> <li>This version does not handle formats (see <b><a href="/docs/linux/man/1-perlform/">perlform</a></b>(1)) very well. It treats them as Here-Documents and ignores the rules for comment lines, as well as the fact that picture lines are not supposed to be interpolated. Thus, your picture lines will look strange with the '@'s being formatted as array variables (albeit, invalid ones). Ideally, it would also treat value lines as normal Perl code and format accordingly. I think I'll get to the comment lines and non-interpolating picture lines first. If/When I do get this fixed, I will most likely add a format type of 'Format' or something, so that they can be formatted differently, if so desired.</li> <li>This version does not handle Regular Expression significant characters. It simply treats Regular Expressions as interpolated strings.</li> <li>User-defined subroutines, called without parentheses, are formatted as barewords. This is because there is no way to tell them apart from barewords without parsing the code, and would require us to go as far as perl does when doing the &quot;-c&quot; check (ie, executing BEGIN and END blocks and the like). That's not going to happen.</li> <li>If you are indexing (subscripting) an array or hash, the formatter tries to figure out the &quot;real&quot; variable class by looking at how you index the variable. However, if you do something funky (but legal in Perl) and put line-breaks or comments between the variable class character ($) and your identifier, the formatter will get confused and treat your variable as a scalar. Until it finds the index character. Then it will format the scalar class character ($) as a scalar and your identifier as the &quot;correct&quot; class.</li> <li>If you put a line-break between your variable identifier and it's indexing character (see above), which is also legal in Perl, the formatter will never find it and treat your variable as a scalar.</li> <li>If you put a line-break between a bareword hash-subscript and the hash variable, or between a bareword and its associated &quot;=&gt;&quot; operator, the bareword will not be formatted correctly (as a string). <i>(Noticing a pattern here?)</i></li>
</ul> <h2>BUGS</h2>
<p>Bug reports are always welcome. Email me at b&lt;davidcyl@cpan.org&gt;.</p> <h2>AUTHOR</h2>
<p>David C.Y. Liu b&lt;davidcyl@cpan.org&gt;</p>
<p>based on code by Cory Johns <b>darkness@yossman.net</b></p>
<p>Copyright (c) 2004 David C.Y. Liu. This library is free software; you can redistribute and/or modify it under the same conditions as Perl itself.</p> <h2>TO DO</h2>
<p><i>Note:</i> This is Cory John's todo list, not mine. Currently none of these features are planned for the near future.</p>
<dl> 
<dt>1.</dt> 
<dd>Improve handling of regular expressions. Add support for regexp-special characters. Recognize the /e option to the substitution operator (maybe).</dd> 
<dt>2.</dt> 
<dd>Improve handling of formats. Don't treat format definitions as interpolating. Handle format-comments. Possibly format value lines as normal Perl code.</dd> 
<dt>3.</dt> 
<dd>Create in-memory deep-copy routine to replace &quot;eval(Data::Dumper)&quot; deep-copy.</dd> 
<dt>4.</dt> 
<dd>Generalize state transitions (&quot;reset()&quot; and, in the future, &quot;copy_state()&quot;) to use non-hard-coded keys and values for state variables. Probably will extrapolate them into an overloadable hash, and use the aforementioned deep-copy to assign them.</dd> 
<dt>5.</dt> 
<dd>Create a method to save or copy states between objects (&quot;copy_state()&quot;). Would be useful for using this module in an editor.</dd> 
<dt>6.</dt> 
<dd>Add support for greater-than-one length special characters. Specifically, octal, hexadecimal, and control character codes. For example, &quot;\644&quot;, &quot;\x1a4&quot; or &quot;\c[&quot;.</dd>
</dl> <h2>REVISIONS</h2> <h3>05-03-2004 David C.Y. Liu (Version 1.01)</h3>
<ul> <li>Added 'our' to the keywords list.</li> <li>Fixed bug that prevented interpolation inside <b>qq()</b> quotes.</li> <li>Renamed to Syntax::Highlight::Perl::Improved.</li>
</ul> <h3>04-04-2001 Cory Johns</h3>
<ul> <li>Fixed problem with special characters not formatting inside of Here-Documents.</li> <li>Fixed bug causing hash variables to format inside of Here-Documents.</li>
</ul> <h3>03-30-2001 Cory Johns</h3>
<dl> 
<dt>•</dt> 
<dd>Fixed bug where quote-terminators were checked for inside of Here-Documents.</dd>
</dl> <h3>03-29-2001 Cory Johns</h3>
<ul> <li>Moved token processing tests from <b>_format_line()</b> into <b>_process_token()</b> (where they should've been all along), generally making <b>_format_line()</b> more logical. Contemplating extrapolating the tokenizing and token loop into its own subroutine to avoid all the recursive calls.</li> <li>Fixed bug that caused special characters to be recognized outside of strings.</li> <li>Added $VERSION variable.</li> <li>Added support for different types of literal numbers: floating point, exponential notation (eg: 1.3e10), hexadecimal, and underscore-separated.</li> <li>Added the &quot;CodeTerm&quot; and &quot;DATA&quot; Formats.</li>
</ul> <h3>03-27-2001 Cory Johns</h3>
<dl> 
<dt>•</dt> 
<dd>Added <b>was_pod()</b> and updated the documentation for <b>in_pod()</b>.</dd>
</dl> <h3>03-20-2001 Cory Johns</h3>
<dl> 
<dt>•</dt> 
<dd>Added support for Perl formats (ie, `&quot;format = ...&quot;').</dd>
</dl>
