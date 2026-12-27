---
title: "regsub(3)"
name: "regsub"
section: "3"
letter: "r"
url: "/docs/linux/man/3-regsub/"
description: "regsub – Perform substitutions based on regular expression pattern matching"
---

<p>regsub – Perform substitutions based on regular expression pattern matching</p> <h2>SYNOPSIS</h2>
<p>regsub ?switches? exp string subSpec ?varName?</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This command matches the regular expression <i>exp</i> against <i>string</i>, and either copies <i>string</i> to the variable whose name is given by <i>varName</i> or returns <i>string</i> if <i>varName</i> is not present. (Regular expression matching is described in the <b>re_syntax</b> reference page.) If there is a match, then while copying <i>string</i> to <i>varName</i> (or to the result of this command if <i>varName</i> is not present) the portion of <i>string</i> that matched <i>exp</i> is replaced with <i>subSpec</i>. If <i>subSpec</i> contains a “&amp;” or “\0”, then it is replaced in the substitution with the portion of <i>string</i> that matched <i>exp</i>. If <i>subSpec</i> contains a “\<i>n</i>”, where <i>n</i> is a digit between 1 and 9, then it is replaced in the substitution with the portion of <i>string</i> that matched the <i>n</i>'th parenthesized subexpression of <i>exp</i>. Additional backslashes may be used in <i>subSpec</i> to prevent special interpretation of “&amp;”, “\0”, “\<i>n</i>” and backslashes. The use of backslashes in <i>subSpec</i> tends to interact badly with the Tcl parser's use of backslashes, so it is generally safest to enclose <i>subSpec</i> in braces if it includes backslashes.</p>
<p>If the initial arguments to <b>regsub</b> start with <b>-</b> then they are treated as switches. The following switches are currently supported:</p>
<dl> 
<dt><b>-all</b></dt> 
<dd>All ranges in <i>string</i> that match <i>exp</i> are found and substitution is performed for each of these ranges. Without this switch only the first matching range is found and substituted. If <b>-all</b> is specified, then “&amp;” and “\<i>n</i>” sequences are handled for each substitution using the information from the corresponding match.</dd> 
<dt><b>-expanded</b></dt> 
<dd>Enables use of the expanded regular expression syntax where whitespace and comments are ignored. This is the same as specifying the <b>(?x)</b> embedded option (see the <b>re_syntax</b> manual page).</dd> 
<dt><b>-line</b></dt> 
<dd>Enables newline-sensitive matching. By default, newline is a completely ordinary character with no special meaning. With this flag, “[^” bracket expressions and “.” never match newline, “^” matches an empty string after any newline in addition to its normal function, and “$” matches an empty string before any newline in addition to its normal function. This flag is equivalent to specifying both <b>-linestop</b> and <b>-lineanchor</b>, or the <b>(?n)</b> embedded option (see the <b>re_syntax</b> manual page).</dd> 
<dt><b>-linestop</b></dt> 
<dd>Changes the behavior of “[^” bracket expressions and “.” so that they stop at newlines. This is the same as specifying the <b>(?p)</b> embedded option (see the <b>re_syntax</b> manual page).</dd> 
<dt><b>-lineanchor</b></dt> 
<dd>Changes the behavior of “^” and “$” (the “anchors”) so they match the beginning and end of a line respectively. This is the same as specifying the <b>(?w)</b> embedded option (see the <b>re_syntax</b> manual page).</dd> 
<dt><b>-nocase</b></dt> 
<dd>Upper-case characters in <i>string</i> will be converted to lower-case before matching against <i>exp</i>; however, substitutions specified by <i>subSpec</i> use the original unconverted form of <i>string</i>.</dd> 
<dt><b>-start</b> <i>index</i></dt> 
<dd>Specifies a character index offset into the string to start matching the regular expression at. The <i>index</i> value is interpreted in the same manner as the <i>index</i> argument to <b>string index</b>. When using this switch, “^” will not match the beginning of the line, and \A will still match the start of the string at <i>index</i>. <i>index</i> will be constrained to the bounds of the input string.</dd> 
<dt><b>--</b></dt> 
<dd>Marks the end of switches. The argument following this one will be treated as <i>exp</i> even if it starts with a <b>-</b>.</dd>
</dl>
<p>If <i>varName</i> is supplied, the command returns a count of the number of matching ranges that were found and replaced, otherwise the string after replacement is returned. See the manual entry for <b>regexp</b> for details on the interpretation of regular expressions.</p> <h2>EXAMPLES</h2>
<p>Replace (in the string in variable <i>string</i>) every instance of <b>foo</b> which is a word by itself with <b>bar</b>:</p>
 <pre><b>regsub</b> -all {\mfoo\M} $string bar string</pre> <p>or (using the “basic regular expression” syntax):</p>
 <pre><b>regsub</b> -all {(?b)\&lt;foo\&gt;} $string bar string</pre> <p>Insert double-quotes around the first instance of the word <b>interesting</b>, however it is capitalized.</p>
 <pre><b>regsub</b> -nocase {\yinteresting\y} $string {&quot;&amp;&quot;} string</pre> <p>Convert all non-ASCII and Tcl-significant characters into \u escape sequences by using <b>regsub</b> and <b>subst</b> in combination:</p>
 <pre># This RE is just a character class for almost everything &quot;bad&quot;
set RE {[][{};#\\\$ \r\t\u0080-\uffff]}
# We will substitute with a fragment of Tcl script in brackets
set substitution {[format \\\\u%04x [scan &quot;\\&amp;&quot; %c]]}
# Now we apply the substitution to get a subst-string that
# will perform the computational parts of the conversion. Note
# that newline is handled specially through <b>string map</b> since
# backslash-newline is a special sequence.
set quoted [subst [string map {\n {\\u000a}} \
        [<b>regsub</b> -all $RE $string $substitution]]]</pre> <h2>SEE ALSO</h2>
<p>regexp(3tcl), re_syntax(3tcl), subst(3tcl), string(3tcl)</p> <h2>KEYWORDS</h2>
<p>match, pattern, quoting, regular expression, substitution</p>
