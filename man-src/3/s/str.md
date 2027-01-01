---
title: "Str(3)"
name: "str"
section: "3"
letter: "s"
url: "/docs/linux/man/3-str/"
description: "Str – Regular expressions and high-level string processing"
---

<p>Str – Regular expressions and high-level string processing</p> <h2>Module</h2>
<p>Module Str</p> <h2>Documentation</h2>
<p>Module <b>Str</b> <br/> : <b>sig end</b></p>

<p>Regular expressions and high-level string processing</p>

 <h3>Regular expressions</h3>
<p>The <b>Str</b> library provides regular expressions on sequences of bytes. It is, in general, unsuitable to match Unicode characters.</p>
<p><i>type regexp</i></p>

<p>The type of compiled regular expressions.</p>

<p><i>val regexp</i> : <b>string -&gt; regexp</b></p>
<p>Compile a regular expression. The following constructs are recognized:</p>
<p>- <b>.</b> Matches any character except newline.</p>
<p>- <b>*</b> (postfix) Matches the preceding expression zero, one or several times</p>
<p>- <b>+</b> (postfix) Matches the preceding expression one or several times</p>
<p>- <b>?</b> (postfix) Matches the preceding expression once or not at all</p>
<p>- <b>[..]</b> Character set. Ranges are denoted with <b>-</b> , as in <b>[a-z]</b> . An initial <b>^</b> , as in <b>[^0-9]</b> , complements the set. To include a <b>]</b> character in a set, make it the first character of the set. To include a <b>-</b> character in a set, make it the first or the last character of the set.</p>
<p>- <b>^</b> Matches at beginning of line: either at the beginning of the matched string, or just after a '\n' character.</p>
<p>- <b>$</b> Matches at end of line: either at the end of the matched string, or just before a '\n' character.</p>
<p>- <b>\|</b> (infix) Alternative between two expressions.</p>
<p>- <b>\(..\)</b> Grouping and naming of the enclosed expression.</p>
<p>- <b>\1</b> The text matched by the first <b>\(...\)</b> expression ( <b>\2</b> for the second expression, and so on up to <b>\9</b> ).</p>
<p>- <b>\b</b> Matches word boundaries.</p>
<p>- <b>\</b> Quotes special characters. The special characters are <b>$^\.*+?[]</b> .</p>
<p>In regular expressions you will often use backslash characters; it's easier to use a quoted string literal <b>{|...|}</b> to avoid having to escape backslashes.</p>
<p>For example, the following expression:</p>
<pre><b>let r = Str.regexp {|hello \([A-Za-z]+\)|} in</b>
      Str.replace_first r {|\1|} &quot;hello world&quot; 
</pre><p>returns the string <b>&quot;world&quot;</b> .</p><p>If you want a regular expression that matches a literal backslash character, you need to double it: <b>Str.regexp {|\\|}</b> .</p>
<p>You can use regular string literals <b>&quot;...&quot;</b> too, however you will have to escape backslashes. The example above can be rewritten with a regular string literal as:</p>
<pre><b>let r = Str.regexp &quot;hello \\([A-Za-z]+\\)&quot; in</b>
      Str.replace_first r &quot;\\1&quot; &quot;hello world&quot; 
</pre>
<p>And the regular expression for matching a backslash becomes a quadruple backslash: <b>Str.regexp &quot;\\\\&quot;</b> .</p>

<p><i>val regexp_case_fold</i> : <b>string -&gt; regexp</b></p>
<p>Same as <b>regexp</b> , but the compiled expression will match text in a case-insensitive way: uppercase and lowercase letters will be considered equivalent.</p>

<p><i>val quote</i> : <b>string -&gt; string</b></p>

<p><b>Str.quote s</b> returns a regexp string that matches exactly <b>s</b> and nothing else.</p>

<p><i>val regexp_string</i> : <b>string -&gt; regexp</b></p>

<p><b>Str.regexp_string s</b> returns a regular expression that matches exactly <b>s</b> and nothing else.</p>

<p><i>val regexp_string_case_fold</i> : <b>string -&gt; regexp</b></p>

<p><b>Str.regexp_string_case_fold</b> is similar to <b>Str.regexp_string</b> , but the regexp matches in a case-insensitive way.</p>

 <h3>String matching and searching</h3>
<p><i>val string_match</i> : <b>regexp -&gt; string -&gt; int -&gt; bool</b></p>

<p><b>string_match r s start</b> tests whether a substring of <b>s</b> that starts at position <b>start</b> matches the regular expression <b>r</b> . The first character of a string has position <b>0</b> , as usual.</p>

<p><i>val search_forward</i> : <b>regexp -&gt; string -&gt; int -&gt; int</b></p>

<p><b>search_forward r s start</b> searches the string <b>s</b> for a substring matching the regular expression <b>r</b> . The search starts at position <b>start</b> and proceeds towards the end of the string. Return the position of the first character of the matched substring.</p>

<p><b>Raises Not_found</b> if no substring matches.</p>

<p><i>val search_backward</i> : <b>regexp -&gt; string -&gt; int -&gt; int</b></p>

<p><b>search_backward r s last</b> searches the string <b>s</b> for a substring matching the regular expression <b>r</b> . The search first considers substrings that start at position <b>last</b> and proceeds towards the beginning of string. Return the position of the first character of the matched substring.</p>

<p><b>Raises Not_found</b> if no substring matches.</p>

<p><i>val string_partial_match</i> : <b>regexp -&gt; string -&gt; int -&gt; bool</b></p>
<p>Similar to <b>Str.string_match</b> , but also returns true if the argument string is a prefix of a string that matches. This includes the case of a true complete match.</p>

<p><i>val matched_string</i> : <b>string -&gt; string</b></p>

<p><b>matched_string s</b> returns the substring of <b>s</b> that was matched by the last call to one of the following matching or searching functions:</p>
<p>- <b>Str.string_match</b></p>

<p>- <b>Str.search_forward</b></p>

<p>- <b>Str.search_backward</b></p>

<p>- <b>Str.string_partial_match</b></p>

<p>- <b>Str.global_substitute</b></p>

<p>- <b>Str.substitute_first</b></p>
<p>provided that none of the following functions was called in between:</p>
<p>- <b>Str.global_replace</b></p>

<p>- <b>Str.replace_first</b></p>

<p>- <b>Str.split</b></p>

<p>- <b>Str.bounded_split</b></p>

<p>- <b>Str.split_delim</b></p>

<p>- <b>Str.bounded_split_delim</b></p>

<p>- <b>Str.full_split</b></p>

<p>- <b>Str.bounded_full_split</b></p>
<p>Note: in the case of <b>global_substitute</b> and <b>substitute_first</b> , a call to <b>matched_string</b> is only valid within the <b>subst</b> argument, not after <b>global_substitute</b> or <b>substitute_first</b> returns.</p>
<p>The user must make sure that the parameter <b>s</b> is the same string that was passed to the matching or searching function.</p>

<p><i>val match_beginning</i> : <b>unit -&gt; int</b></p>

<p><b>match_beginning()</b> returns the position of the first character of the substring that was matched by the last call to a matching or searching function (see <b>Str.matched_string</b> for details).</p>

<p><i>val match_end</i> : <b>unit -&gt; int</b></p>

<p><b>match_end()</b> returns the position of the character following the last character of the substring that was matched by the last call to a matching or searching function (see <b>Str.matched_string</b> for details).</p>

<p><i>val matched_group</i> : <b>int -&gt; string -&gt; string</b></p>

<p><b>matched_group n s</b> returns the substring of <b>s</b> that was matched by the <b>n</b> th group <b>\(...\)</b> of the regular expression that was matched by the last call to a matching or searching function (see <b>Str.matched_string</b> for details). When <b>n</b> is <b>0</b> , it returns the substring matched by the whole regular expression. The user must make sure that the parameter <b>s</b> is the same string that was passed to the matching or searching function.</p>

<p><b>Raises Not_found</b> if the <b>n</b> th group of the regular expression was not matched. This can happen with groups inside alternatives <b>\|</b> , options <b>?</b> or repetitions <b>*</b> . For instance, the empty string will match <b>\(a\)*</b> , but <b>matched_group 1 &quot;&quot;</b> will raise <b>Not_found</b> because the first group itself was not matched.</p>

<p><i>val group_beginning</i> : <b>int -&gt; int</b></p>

<p><b>group_beginning n</b> returns the position of the first character of the substring that was matched by the <b>n</b> th group of the regular expression that was matched by the last call to a matching or searching function (see <b>Str.matched_string</b> for details).</p>

<p><b>Raises Not_found</b> if the <b>n</b> th group of the regular expression was not matched.</p>

<p><b>Raises Invalid_argument</b> if there are fewer than <b>n</b> groups in the regular expression.</p>

<p><i>val group_end</i> : <b>int -&gt; int</b></p>

<p><b>group_end n</b> returns the position of the character following the last character of substring that was matched by the <b>n</b> th group of the regular expression that was matched by the last call to a matching or searching function (see <b>Str.matched_string</b> for details).</p>

<p><b>Raises Not_found</b> if the <b>n</b> th group of the regular expression was not matched.</p>

<p><b>Raises Invalid_argument</b> if there are fewer than <b>n</b> groups in the regular expression.</p>

 <h3>Replacement</h3>
<p><i>val global_replace</i> : <b>regexp -&gt; string -&gt; string -&gt; string</b></p>

<p><b>global_replace regexp templ s</b> returns a string identical to <b>s</b> , except that all substrings of <b>s</b> that match <b>regexp</b> have been replaced by <b>templ</b> . The replacement template <b>templ</b> can contain <b>\1</b> , <b>\2</b> , etc; these sequences will be replaced by the text matched by the corresponding group in the regular expression. <b>\0</b> stands for the text matched by the whole regular expression.</p>

<p><i>val replace_first</i> : <b>regexp -&gt; string -&gt; string -&gt; string</b></p>
<p>Same as <b>Str.global_replace</b> , except that only the first substring matching the regular expression is replaced.</p>

<p><i>val global_substitute</i> : <b>regexp -&gt; (string -&gt; string) -&gt; string -&gt; string</b></p>

<p><b>global_substitute regexp subst s</b> returns a string identical to <b>s</b> , except that all substrings of <b>s</b> that match <b>regexp</b> have been replaced by the result of function <b>subst</b> . The function <b>subst</b> is called once for each matching substring, and receives <b>s</b> (the whole text) as argument.</p>

<p><i>val substitute_first</i> : <b>regexp -&gt; (string -&gt; string) -&gt; string -&gt; string</b></p>
<p>Same as <b>Str.global_substitute</b> , except that only the first substring matching the regular expression is replaced.</p>

<p><i>val replace_matched</i> : <b>string -&gt; string -&gt; string</b></p>

<p><b>replace_matched repl s</b> returns the replacement text <b>repl</b> in which <b>\1</b> , <b>\2</b> , etc. have been replaced by the text matched by the corresponding groups in the regular expression that was matched by the last call to a matching or searching function (see <b>Str.matched_string</b> for details). <b>s</b> must be the same string that was passed to the matching or searching function.</p>

 <h3>Splitting</h3>
<p><i>val split</i> : <b>regexp -&gt; string -&gt; string list</b></p>

<p><b>split r s</b> splits <b>s</b> into substrings, taking as delimiters the substrings that match <b>r</b> , and returns the list of substrings. For instance, <b>split (regexp &quot;[ \t]+&quot;) s</b> splits <b>s</b> into blank-separated words. An occurrence of the delimiter at the beginning or at the end of the string is ignored.</p>

<p><i>val bounded_split</i> : <b>regexp -&gt; string -&gt; int -&gt; string list</b></p>
<p>Same as <b>Str.split</b> , but splits into at most <b>n</b> substrings, where <b>n</b> is the extra integer parameter.</p>

<p><i>val split_delim</i> : <b>regexp -&gt; string -&gt; string list</b></p>
<p>Same as <b>Str.split</b> but occurrences of the delimiter at the beginning and at the end of the string are recognized and returned as empty strings in the result. For instance, <b>split_delim (regexp &quot; &quot;) &quot; abc &quot;</b> returns <b>[&quot;&quot;; &quot;abc&quot;; &quot;&quot;]</b> , while <b>split</b> with the same arguments returns <b>[&quot;abc&quot;]</b> .</p>

<p><i>val bounded_split_delim</i> : <b>regexp -&gt; string -&gt; int -&gt; string list</b></p>
<p>Same as <b>Str.bounded_split</b> , but occurrences of the delimiter at the beginning and at the end of the string are recognized and returned as empty strings in the result.</p>

<p><i>type split_result</i> = <br/> | Text <b>of</b> <b>string</b> <br/> | Delim <b>of</b> <b>string</b></p>

<p><i>val full_split</i> : <b>regexp -&gt; string -&gt; split_result list</b></p>
<p>Same as <b>Str.split_delim</b> , but returns the delimiters as well as the substrings contained between delimiters. The former are tagged <b>Delim</b> in the result list; the latter are tagged <b>Text</b> . For instance, <b>full_split (regexp &quot;[{}]&quot;) &quot;{ab}&quot;</b> returns <b>[Delim &quot;{&quot;; Text &quot;ab&quot;; Delim &quot;}&quot;]</b> .</p>

<p><i>val bounded_full_split</i> : <b>regexp -&gt; string -&gt; int -&gt; split_result list</b></p>
<p>Same as <b>Str.bounded_split_delim</b> , but returns the delimiters as well as the substrings contained between delimiters. The former are tagged <b>Delim</b> in the result list; the latter are tagged <b>Text</b> .</p>

 <h3>Extracting substrings</h3>
<p><i>val string_before</i> : <b>string -&gt; int -&gt; string</b></p>

<p><b>string_before s n</b> returns the substring of all characters of <b>s</b> that precede position <b>n</b> (excluding the character at position <b>n</b> ).</p>

<p><i>val string_after</i> : <b>string -&gt; int -&gt; string</b></p>

<p><b>string_after s n</b> returns the substring of all characters of <b>s</b> that follow position <b>n</b> (including the character at position <b>n</b> ).</p>

<p><i>val first_chars</i> : <b>string -&gt; int -&gt; string</b></p>

<p><b>first_chars s n</b> returns the first <b>n</b> characters of <b>s</b> . This is the same function as <b>Str.string_before</b> .</p>

<p><i>val last_chars</i> : <b>string -&gt; int -&gt; string</b></p>

<p><b>last_chars s n</b> returns the last <b>n</b> characters of <b>s</b> .</p>
