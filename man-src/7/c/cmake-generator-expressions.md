---
title: "cmake-generator-expressions(7)"
name: "cmake-generator-expressions"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cmake-generator-expressions/"
description: "cmake-generator-expressions – CMake Generator Expressions"
---

<p>cmake-generator-expressions – CMake Generator Expressions</p> <h2>INTRODUCTION</h2>
<p>Generator expressions are evaluated during build system generation to produce information specific to each build configuration. They have the form <b>$&lt;...&gt;</b>. For example:</p> 
<pre>target_include_directories(tgt PRIVATE /opt/include/$&lt;CXX_COMPILER_ID&gt;)
</pre>
<p>This would expand to <b>/opt/include/GNU</b>, <b>/opt/include/Clang</b>, etc. depending on the C++ compiler used.</p>
<p>Generator expressions are allowed in the context of many target properties, such as <b>LINK_LIBRARIES</b> &lt;#prop_tgt:LINK_LIBRARIES&gt;, <b>INCLUDE_DIRECTORIES</b> &lt;#prop_tgt:INCLUDE_DIRECTORIES&gt;, <b>COMPILE_DEFINITIONS</b> &lt;#prop_tgt:COMPILE_DEFINITIONS&gt; and others. They may also be used when using commands to populate those properties, such as <b>target_link_libraries()</b> &lt;#command:target_link_libraries&gt;, <b>target_include_directories()</b> &lt;#command:target_include_directories&gt;, <b>target_compile_definitions()</b> &lt;#command:target_compile_definitions&gt; and others. They enable conditional linking, conditional definitions used when compiling, conditional include directories, and more. The conditions may be based on the build configuration, target properties, platform information, or any other queryable information.</p>
<p>Generator expressions can be nested:</p> 
<pre>target_compile_definitions(tgt PRIVATE
  $&lt;$&lt;VERSION_LESS:$&lt;CXX_COMPILER_VERSION&gt;,4.2.0&gt;:OLD_COMPILER&gt;
)
</pre>
<p>The above would expand to <b>OLD_COMPILER</b> if the <b>CMAKE_CXX_COMPILER_VERSION</b> &lt;#variable:CMAKE_&lt;LANG&gt;_COMPILER_VERSION&gt; is less than 4.2.0.</p> <h2>WHITESPACE AND QUOTING</h2>
<p>Generator expressions are typically parsed after command arguments. If a generator expression contains spaces, new lines, semicolons or other characters that may be interpreted as command argument separators, the whole expression should be surrounded by quotes when passed to a command. Failure to do so may result in the expression being split and it may no longer be recognized as a generator expression.</p>
<p>When using <b>add_custom_command()</b> &lt;#command:add_custom_command&gt; or <b>add_custom_target()</b> &lt;#command:add_custom_target&gt;, use the <b>VERBATIM</b> and <b>COMMAND_EXPAND_LISTS</b> options to obtain robust argument splitting and quoting.</p> 
<pre># WRONG: Embedded space will be treated as an argument separator.
# This ends up not being seen as a generator expression at all.
add_custom_target(run_some_tool
  COMMAND some_tool -I$&lt;JOIN:$&lt;TARGET_PROPERTY:tgt,INCLUDE_DIRECTORIES&gt;, -I&gt;
  VERBATIM
)
</pre>

<pre># Better, but still not robust. Quotes prevent the space from splitting the
# expression. However, the tool will receive the expanded value as a single
# argument.
add_custom_target(run_some_tool
  COMMAND some_tool &quot;-I$&lt;JOIN:$&lt;TARGET_PROPERTY:tgt,INCLUDE_DIRECTORIES&gt;, -I&gt;&quot;
  VERBATIM
)
</pre>

<pre># Nearly correct. Using a semicolon to separate arguments and adding the
# COMMAND_EXPAND_LISTS option means that paths with spaces will be handled
# correctly. Quoting the whole expression ensures it is seen as a generator
# expression. But if the target property is empty, we will get a bare -I
# with nothing after it.
add_custom_target(run_some_tool
  COMMAND some_tool &quot;-I$&lt;JOIN:$&lt;TARGET_PROPERTY:tgt,INCLUDE_DIRECTORIES&gt;,;-I&gt;&quot;
  COMMAND_EXPAND_LISTS
  VERBATIM
)
</pre>
<p>Using variables to build up a more complex generator expression is also a good way to reduce errors and improve readability. The above example can be improved further like so:</p> 
<pre># The $&lt;BOOL:...&gt; check prevents adding anything if the property is empty,
# assuming the property value cannot be one of CMake's false constants.
set(prop &quot;$&lt;TARGET_PROPERTY:tgt,INCLUDE_DIRECTORIES&gt;&quot;)
add_custom_target(run_some_tool
  COMMAND some_tool &quot;$&lt;$&lt;BOOL:${prop}&gt;:-I$&lt;JOIN:${prop},;-I&gt;&gt;&quot;
  COMMAND_EXPAND_LISTS
  VERBATIM
)
</pre>
<p>Finally, the above example can be expressed in a more simple and robust way using an alternate generator expression:</p> 
<pre>add_custom_target(run_some_tool
  COMMAND some_tool &quot;$&lt;LIST:TRANSFORM,$&lt;TARGET_PROPERTY:tgt,INCLUDE_DIRECTORIES&gt;,PREPEND,-I&gt;&quot;
  COMMAND_EXPAND_LISTS
  VERBATIM
)
</pre>
<p>For tools that expect <b>-I</b>'s value to be a separate argument, use the semicolon trick learned earlier:</p> 
<pre>add_custom_target(run_some_tool
  COMMAND some_tool &quot;$&lt;LIST:TRANSFORM,$&lt;TARGET_PROPERTY:tgt,INCLUDE_DIRECTORIES&gt;,PREPEND,-I;&gt;&quot;
  COMMAND_EXPAND_LISTS
  VERBATIM
)
</pre>
<p>A common mistake is to try to split a generator expression across multiple lines with indenting:</p> 
<pre># WRONG: New lines and spaces all treated as argument separators, so the
# generator expression is split and not recognized correctly.
target_compile_definitions(tgt PRIVATE
  $&lt;$&lt;AND:
      $&lt;CXX_COMPILER_ID:GNU&gt;,
      $&lt;VERSION_GREATER_EQUAL:$&lt;CXX_COMPILER_VERSION&gt;,5&gt;
    &gt;:HAVE_5_OR_LATER&gt;
)
</pre>
<p>Again, use helper variables with well-chosen names to build up a readable expression instead:</p> 
<pre>set(is_gnu &quot;$&lt;CXX_COMPILER_ID:GNU&gt;&quot;)
set(v5_or_later &quot;$&lt;VERSION_GREATER_EQUAL:$&lt;CXX_COMPILER_VERSION&gt;,5&gt;&quot;)
set(meet_requirements &quot;$&lt;AND:${is_gnu},${v5_or_later}&gt;&quot;)
target_compile_definitions(tgt PRIVATE
  &quot;$&lt;${meet_requirements}:HAVE_5_OR_LATER&gt;&quot;
)
</pre>
<h2>DEBUGGING</h2>
<p>Since generator expressions are evaluated during generation of the buildsystem, and not during processing of <b>CMakeLists.txt</b> files, it is not possible to inspect their result with the <b>message()</b> &lt;#command:message&gt; command. One possible way to generate debug messages is to add a custom target:</p> 
<pre>add_custom_target(genexdebug COMMAND ${CMAKE_COMMAND} -E echo &quot;$&lt;...&gt;&quot;)
</pre>
<p>After running <b>cmake</b>, you can then build the <b>genexdebug</b> target to print the result of the <b>$&lt;...&gt;</b> expression (i.e. run the command <b>cmake --build ... --target genexdebug</b> &lt;#cmdoption-cmake-build-t&gt;).</p>
<p>Another way is to write debug messages to a file with <b>file(GENERATE)</b> &lt;#generate&gt;:</p> 
<pre>file(GENERATE OUTPUT filename CONTENT &quot;$&lt;...&gt;&quot;)
</pre>
<h2>GENERATOR EXPRESSION REFERENCE</h2>
<p><b>Note:</b></p> <p>This reference deviates from most of the CMake documentation in that it omits angular brackets <b>&lt;...&gt;</b> around placeholders like <b>condition</b>, <b>string</b>, <b>target</b>, etc. This is to prevent an opportunity for those placeholders to be misinterpreted as generator expressions.</p><h3>Conditional Expressions</h3>
<p>A fundamental category of generator expressions relates to conditional logic. Two forms of conditional generator expressions are supported:</p> <dl> 
<dt><b>$&lt;condition:true_string&gt;</b></dt> 
<dd>Evaluates to <b>true_string</b> if <b>condition</b> is <b>1</b>, or an empty string if <b>condition</b> evaluates to <b>0</b>. Any other value for <b>condition</b> results in an error.</dd>
</dl><dl> 
<dt><b>$&lt;IF:condition,true_string,false_string&gt;</b></dt> 
<dd>Added in version 3.8.  <p>Evaluates to <b>true_string</b> if <b>condition</b> is <b>1</b>, or <b>false_string</b> if <b>condition</b> is <b>0</b>. Any other value for <b>condition</b> results in an error.</p> <p>Added in version 3.28: This generator expression short-circuits such that generator expressions in <b>false_string</b> will not evaluate when <b>condition</b> is <b>1</b>, and generator expressions in <b>true_string</b> will not evaluate when condition is <b>0</b>.</p>  </dd>
</dl><p>Typically, the <b>condition</b> is itself a generator expression. For instance, the following expression expands to <b>DEBUG_MODE</b> when the <b>Debug</b> configuration is used, and the empty string for all other configurations:</p> 
<pre>$&lt;$&lt;CONFIG:Debug&gt;:DEBUG_MODE&gt;
</pre>
<p>Boolean-like <b>condition</b> values other than <b>1</b> or <b>0</b> can be handled by wrapping them with the <b>$&lt;BOOL:...&gt;</b> generator expression:</p> <dl> 
<dt><b>$&lt;BOOL:string&gt;</b></dt> 
<dd>Converts <b>string</b> to <b>0</b> or <b>1</b>. Evaluates to <b>0</b> if any of the following is true:</dd>
</dl> <ul> <li><b>string</b> is empty,</li> <li><b>string</b> is a case-insensitive equal of <b>0</b>, <b>FALSE</b>, <b>OFF</b>, <b>N</b>, <b>NO</b>, <b>IGNORE</b>, or <b>NOTFOUND</b>, or</li> <li><b>string</b> ends in the suffix <b>-NOTFOUND</b> (case-sensitive).</li>
</ul>
<p>Otherwise evaluates to <b>1</b>.</p><p>The <b>$&lt;BOOL:...&gt;</b> generator expression is often used when a <b>condition</b> is provided by a CMake variable:</p> 
<pre>$&lt;$&lt;BOOL:${HAVE_SOME_FEATURE}&gt;:-DENABLE_SOME_FEATURE&gt;
</pre>
<h3>Logical Operators</h3>
<p>The common boolean logic operators are supported:</p> <dl> 
<dt><b>$&lt;AND:conditions&gt;</b></dt> 
<dd>where <b>conditions</b> is a comma-separated list of boolean expressions, all of which must evaluate to either <b>1</b> or <b>0</b>. The whole expression evaluates to <b>1</b> if all conditions are <b>1</b>. If any condition is <b>0</b>, the whole expression evaluates to <b>0</b>.</dd>
</dl><dl> 
<dt><b>$&lt;OR:conditions&gt;</b></dt> 
<dd>where <b>conditions</b> is a comma-separated list of boolean expressions. all of which must evaluate to either <b>1</b> or <b>0</b>. The whole expression evaluates to <b>1</b> if at least one of the <b>conditions</b> is <b>1</b>. If all <b>conditions</b> evaluate to <b>0</b>, the whole expression evaluates to <b>0</b>.</dd>
</dl><dl> 
<dt><b>$&lt;NOT:condition&gt;</b></dt> 
<dd><b>condition</b> must be <b>0</b> or <b>1</b>. The result of the expression is <b>0</b> if <b>condition</b> is <b>1</b>, else <b>1</b>.</dd>
</dl><p>Added in version 3.28: Logical operators short-circuit such that generator expressions in the arguments list will not be evaluated once a return value can be determined.</p>
 <h3>Primary Comparison Expressions</h3>
<p>CMake supports a variety of generator expressions that compare things. This section covers the primary and most widely used comparison types. Other more specific comparison types are documented in their own separate sections further below.</p> <h3>Numeric Comparisons</h3> <dl> 
<dt><b>$&lt;EQUAL:value1,value2&gt;</b></dt> 
<dd><b>1</b> if <b>value1</b> and <b>value2</b> are numerically equal, else <b>0</b>.</dd>
</dl><h3>Version Comparisons</h3> <dl> 
<dt><b>$&lt;VERSION_LESS:v1,v2&gt;</b></dt> 
<dd><b>1</b> if <b>v1</b> is a version less than <b>v2</b>, else <b>0</b>.</dd>
</dl><dl> 
<dt><b>$&lt;VERSION_GREATER:v1,v2&gt;</b></dt> 
<dd><b>1</b> if <b>v1</b> is a version greater than <b>v2</b>, else <b>0</b>.</dd>
</dl><dl> 
<dt><b>$&lt;VERSION_EQUAL:v1,v2&gt;</b></dt> 
<dd><b>1</b> if <b>v1</b> is the same version as <b>v2</b>, else <b>0</b>.</dd>
</dl><dl> 
<dt><b>$&lt;VERSION_LESS_EQUAL:v1,v2&gt;</b></dt> 
<dd>Added in version 3.7.  <p><b>1</b> if <b>v1</b> is a version less than or equal to <b>v2</b>, else <b>0</b>.</p> </dd>
</dl><dl> 
<dt><b>$&lt;VERSION_GREATER_EQUAL:v1,v2&gt;</b></dt> 
<dd>Added in version 3.7.  <p><b>1</b> if <b>v1</b> is a version greater than or equal to <b>v2</b>, else <b>0</b>.</p> </dd>
</dl><h3>String Expressions</h3>
<p>Most of the expressions in this section are closely associated with the <b>string()</b> &lt;#command:string&gt; command, providing the same capabilities, but in the form of a generator expression.</p>
<p>In each of the following string-related generator expressions, the <b>string</b> must not contain any commas if that generator expression expects something to be provided after the <b>string</b>. For example, the expression <b>$&lt;STRING:FIND,string,value&gt;</b> requires a <b>value</b> after the <b>string</b>. Since a comma is used to separate the <b>string</b> and the <b>value</b>, the <b>string</b> cannot itself contain a comma. This restriction does not apply to the <b>string()</b> &lt;#command:string&gt; command, it is specific to the string-handling generator expressions only. The <b>$&lt;COMMA&gt;</b> generator expression can be used to specify a comma as part of the arguments of the string-related generator expressions.</p> <h3>String Comparisons</h3>
<p>The comparisons are case-sensitive. For a case-insensitive comparison, combine with a string transforming generator expression. For example, the following evaluates to <b>1</b> if <b>${foo}</b> is any of <b>BAR</b>, <b>Bar</b>, <b>bar</b>, etc.</p> 
<pre>$&lt;STREQUAL:$&lt;STRING:TOUPPER,${foo}&gt;,BAR&gt;
</pre>
<dl> 
<dt><b>$&lt;STREQUAL:string1,string2&gt;</b></dt> 
<dd><b>1</b> if <b>string1</b> and <b>string2</b> are lexicographically equal, else <b>0</b>.</dd>
</dl><dl> 
<dt><b>$&lt;STRLESS:string1,string2&gt;</b></dt> 
<dd>Added in version 4.3.  <p><b>1</b> if <b>string1</b> is lexicographically less than <b>string2</b>, else <b>0</b>.</p> </dd>
</dl><dl> 
<dt><b>$&lt;STRGREATER:string1,string2&gt;</b></dt> 
<dd>Added in version 4.3.  <p><b>1</b> if <b>string1</b> is lexicographically greater than <b>string2</b>, else <b>0</b>.</p> </dd>
</dl><dl> 
<dt><b>$&lt;STRLESS_EQUAL:string1,string2&gt;</b></dt> 
<dd>Added in version 4.3.  <p><b>1</b> if <b>string1</b> is lexicographically less than or equal to <b>string2</b>, else <b>0</b>.</p> </dd>
</dl><dl> 
<dt><b>$&lt;STRGREATER_EQUAL:string1,string2&gt;</b></dt> 
<dd>Added in version 4.3.  <p><b>1</b> if <b>string1</b> is lexicographically greater than or equal to <b>string2</b>, else <b>0</b>.</p> </dd>
</dl><h3>String Queries</h3> <dl> 
<dt><b>$&lt;STRING:LENGTH,string&gt;</b></dt> 
<dd>Added in version 4.3.  <p>The given string's length in bytes. Note that this means, if <b>string</b> contains multi-byte characters, the result will <i>not</i> be the number of characters.</p> </dd>
</dl><dl> 
<dt><b>$&lt;STRING:SUBSTRING,string,begin,length&gt;</b></dt> 
<dd>Added in version 4.3.  <p>The substring of the given <b>string</b>. If <b>length</b> is <b>-1</b> or greater than the <b>string</b> length the remainder of the string starting at <b>begin</b> will be returned.</p> <p>Both <b>begin</b> and <b>length</b> are counted in bytes, so care must be exercised if <b>string</b> could contain multi-byte characters.</p> </dd>
</dl><dl> 
<dt><b>$&lt;STRING:FIND,string[,FROM:(BEGIN|END)],substring&gt;</b></dt> 
<dd>Added in version 4.3.  <p>The position where the given <b>substring</b> was found in the supplied <b>string</b>. If the <b>substring</b> is not found, a position of -1 is returned.</p> <p>The <b>FROM:</b> option defines how the search will be done:</p> </dd>
</dl> <dl> 
<dt><b><b>BEGIN</b></b></dt> 
<dd>The search will start at the beginning of the <b>string</b>. This the default.</dd> 
<dt><b><b>END</b></b></dt> 
<dd>The search will start from the end of the <b>string</b>.</dd>
</dl>
<p>The <b>$&lt;STRING:FIND&gt;</b> generator expression treats all strings as ASCII-only characters. The index returned will also be counted in bytes, so strings containing multi-byte characters may lead to unexpected results.</p><dl> 
<dt><b>$&lt;STRING:MATCH,string[,SEEK:(ONCE|ALL)],regular_expression&gt;</b></dt> 
<dd>Added in version 4.3.  <p>Match, in the <b>string</b>, the <b>regular_expression</b>.</p> <p>The <b>SEEK:</b> option specifies the match behavior:</p> </dd>
</dl> <dl> 
<dt><b><b>ONCE</b></b></dt> 
<dd>Match only the first occurrence. This is the default.</dd> 
<dt><b><b>ALL</b></b></dt> 
<dd>Match as many times as possible and return the matches as a list.</dd>
</dl>
<p>See the Regular expressions specification &lt;#regex-specification&gt; for the syntax of the <b>regular_expression</b> parameter.</p><h3>String Generations</h3> <dl> 
<dt><b>$&lt;STRING:JOIN,glue,input[,input]...&gt;</b></dt> 
<dd>Added in version 4.3.  <p>Join all the <b>input</b> arguments together using the <b>glue</b> string.</p> </dd>
</dl><dl> 
<dt><b>$&lt;STRING:ASCII,number[,number]...&gt;</b></dt> 
<dd>Added in version 4.3.  <p>Convert all numbers, in the range 1-255, into corresponding ASCII characters. Any number outside this range will raise an error.</p> </dd>
</dl><dl> 
<dt><b>$&lt;STRING:TIMESTAMP[,(UTC|format)]...&gt;</b></dt> 
<dd>Added in version 4.3.  <p>Produce a string representation of the current date and/or time.</p> <p>If the generator expression is unable to obtain a timestamp, the result will be the empty string <b>&quot;&quot;</b>.</p> <p>The optional <b>UTC</b> flag requests the current date/time representation to be in Coordinated Universal Time (UTC) rather than local time.</p> <p>If the <b>SOURCE_DATE_EPOCH</b> environment variable is set, its value will be used instead of the current time. See &lt;https://reproducible-builds.org/specs/source-date-epoch/&gt; for details.</p> <p>The optional <b>&lt;format&gt;</b> may contain the following format specifiers:</p> </dd>
</dl> <dl> 
<dt><b><b>%%</b></b></dt> 
<dd>A literal percent sign (%).</dd> 
<dt><b><b>%d</b></b></dt> 
<dd>The day of the current month (01-31).</dd> 
<dt><b><b>%H</b></b></dt> 
<dd>The hour on a 24-hour clock (00-23).</dd> 
<dt><b><b>%I</b></b></dt> 
<dd>The hour on a 12-hour clock (01-12).</dd> 
<dt><b><b>%j</b></b></dt> 
<dd>The day of the current year (001-366).</dd> 
<dt><b><b>%m</b></b></dt> 
<dd>The month of the current year (01-12).</dd> 
<dt><b><b>%b</b></b></dt> 
<dd>Abbreviated month name (e.g. Oct).</dd> 
<dt><b><b>%B</b></b></dt> 
<dd>Full month name (e.g. October).</dd> 
<dt><b><b>%M</b></b></dt> 
<dd>The minute of the current hour (00-59).</dd> 
<dt><b><b>%s</b></b></dt> 
<dd>Seconds since midnight (UTC) 1-Jan-1970 (UNIX time).</dd> 
<dt><b><b>%S</b></b></dt> 
<dd>The second of the current minute. 60 represents a leap second. (00-60)</dd> 
<dt><b><b>%f</b></b></dt> 
<dd>The microsecond of the current second (000000-999999).</dd> 
<dt><b><b>%U</b></b></dt> 
<dd>The week number of the current year (00-53).</dd> 
<dt><b><b>%V</b></b></dt> 
<dd>The ISO 8601 week number of the current year (01-53).</dd> 
<dt><b><b>%w</b></b></dt> 
<dd>The day of the current week. 0 is Sunday. (0-6)</dd> 
<dt><b><b>%a</b></b></dt> 
<dd>Abbreviated weekday name (e.g. Fri).</dd> 
<dt><b><b>%A</b></b></dt> 
<dd>Full weekday name (e.g. Friday).</dd> 
<dt><b><b>%y</b></b></dt> 
<dd>The last two digits of the current year (00-99).</dd> 
<dt><b><b>%Y</b></b></dt> 
<dd>The current year.</dd> 
<dt><b><b>%z</b></b></dt> 
<dd>The offset of the time zone from UTC, in hours and minutes, with format <b>+hhmm</b> or <b>-hhmm</b>.</dd> 
<dt><b><b>%Z</b></b></dt> 
<dd>The time zone name.</dd>
</dl>
<p>Unknown format specifiers will be ignored and copied to the output as-is.</p>
<p>If no explicit <b>format</b> is given, it will default to:</p> <ul> <li><b>%Y-%m-%dT%H:%M:%S</b> for local time.</li> <li><b>%Y-%m-%dT%H:%M:%SZ</b> for UTC.</li>
</ul>
<dl> 
<dt><b>$&lt;STRING:RANDOM[,(LENGTH:length|ALPHABET:alphabet|RANDOM_SEED:seed)]...&gt;</b></dt> 
<dd>Added in version 4.3.  <p>Produce a random string of ASCII characters. The possible options are:</p> </dd>
</dl> <dl> 
<dt><b><b>LENGTH:length</b></b></dt> 
<dd>Define the length of the string. The default length is 5 characters.</dd> 
<dt><b><b>ALPHABET:alphabet</b></b></dt> 
<dd>Define the characters used for the generation. The alphabet is always interpreted as holding ASCII characters. The default alphabet is all numbers and upper and lower case letters.</dd> 
<dt><b><b>RANDOM_SEED:seed</b></b></dt> 
<dd>Specify an integer which will be used to seed the random number generator.</dd>
</dl>
<dl> 
<dt><b>$&lt;STRING:UUID,NAMESPACE:namespace,TYPE:(MD5|SHA1)[,NAME:name][,CASE:(LOWER|UPPER)]&gt;</b></dt> 
<dd>Added in version 4.3.  <p>Create a universally unique identifier (aka GUID) as per RFC4122. A UUID has the format <b>xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx</b> where each <b>x</b> represents an hexadecimal character.</p> <p>The UUID is based on the hash of the combined values of:</p> </dd>
</dl> <dl> 
<dt><b><b>NAMESPACE:namespace</b></b></dt> 
<dd><b>namespace</b> which has to be a valid UUID.</dd> 
<dt><b><b>NAME:name</b></b></dt> 
<dd><b>name</b> is an arbitrary string.</dd> 
<dt><b><b>TYPE:</b></b></dt> 
<dd>The hash algorithm can be either:</dd>
</dl> <dl> 
<dt><b><b>MD5</b></b></dt> 
<dd>Version 3 UUID.</dd> 
<dt><b><b>SHA1</b></b></dt> 
<dd>Version 5 UUID.</dd>
</dl>
<dl> 
<dt><b><b>CASE:</b></b></dt> 
<dd>Specify the case of the hexadecimal characters.</dd>
</dl> <dl> 
<dt><b><b>LOWER</b></b></dt> 
<dd>Hexadecimal characters are all of lowercase. This is the default.</dd> 
<dt><b><b>UPPER</b></b></dt> 
<dd>Hexadecimal characters are all of uppercase.</dd>
</dl>
<h3>String Transformations</h3> <dl> 
<dt><b>$&lt;STRING:REPLACE[,(STRING|REGEX)],string,match_string,replace_string&gt;</b></dt> 
<dd>Added in version 4.3.  <p>Replace all occurrences of <b>match_string</b> in the <b>string</b> with <b>replace_string</b>.</p> <p>The <b>match_string</b> can be of two different types:</p> </dd>
</dl> <dl> 
<dt><b><b>STRING</b></b></dt> 
<dd><b>match_string</b> is a literal string and match will be done by simple string comparison. This is the default.</dd> 
<dt><b><b>REGEX</b></b></dt> 
<dd><b>match_string</b> is a regular expression. Match this regular_expression as many times as possible and substitute the <b>replace_string</b> for the match in the <b>string</b>. <p>The <b>replace_string</b> may refer to parenthesis-delimited subexpressions of the match using \1, \2, ..., \9. Note that two backslashes (\\1) are required in CMake code to get a backslash through argument parsing.</p> </dd>
</dl>
<dl> 
<dt><b>$&lt;STRING:APPEND,string,input[,input]...&gt;</b></dt> 
<dd>Added in version 4.3.  <p>Append all the <b>input</b> arguments to the <b>string</b>.</p> </dd>
</dl><dl> 
<dt><b>$&lt;STRING:PREPEND,string,input[,input]...&gt;</b></dt> 
<dd>Added in version 4.3.  <p>Prepend all the <b>input</b> arguments to the <b>string</b>.</p> </dd>
</dl><dl> 
<dt><b>$&lt;STRING:TOLOWER,string&gt;</b></dt> 
<dd>Added in version 4.3.  <p>Content of <b>string</b> converted to lower case.</p> </dd>
</dl><dl> 
<dt><b>$&lt;STRING:TOUPPER,string&gt;</b></dt> 
<dd>Added in version 4.3.  <p>Content of <b>string</b> converted to upper case.</p> </dd>
</dl><dl> 
<dt><b>$&lt;STRING:STRIP,SPACES,string&gt;</b></dt> 
<dd>Added in version 4.3.  <p>Remove the specified elements from the <b>string</b>. The possible options are:</p> </dd>
</dl> <dl> 
<dt><b><b>SPACES</b></b></dt> 
<dd>Remove the leading and trailing spaces of the <b>string</b>.</dd>
</dl>
<dl> 
<dt><b>$&lt;STRING:QUOTE,REGEX,string&gt;</b></dt> 
<dd>Added in version 4.3.  <p>Escape the specified elements of the <b>string</b>. The possible options are:</p> </dd>
</dl> <dl> 
<dt><b><b>REGEX</b></b></dt> 
<dd>Escape all characters that have special meaning in a regular expressions, such that the <b>string</b> can be used as part of a regular expression to match the input literally.</dd>
</dl>
<dl> 
<dt><b>$&lt;STRING:HEX,string&gt;</b></dt> 
<dd>Added in version 4.3.  <p>Convert each byte in the <b>string</b> to its hexadecimal representation. Letters in the result (a through f) are in lowercase.</p> </dd>
</dl><dl> 
<dt><b>$&lt;STRING:HASH,string,ALGORITHM:algorithm&gt;</b></dt> 
<dd>Added in version 4.3.  <p>Compute a cryptographic hash of the <b>string</b>. The supported algorithm names, as specified by the <b>ALGORITHM:</b> option are:</p> </dd>
</dl> <dl> 
<dt><b><b>MD5</b></b></dt> 
<dd>Message-Digest Algorithm 5, RFC 1321.</dd> 
<dt><b><b>SHA1</b></b></dt> 
<dd>US Secure Hash Algorithm 1, RFC 3174.</dd> 
<dt><b><b>SHA224</b></b></dt> 
<dd>US Secure Hash Algorithms, RFC 4634.</dd> 
<dt><b><b>SHA256</b></b></dt> 
<dd>US Secure Hash Algorithms, RFC 4634.</dd> 
<dt><b><b>SHA384</b></b></dt> 
<dd>US Secure Hash Algorithms, RFC 4634.</dd> 
<dt><b><b>SHA512</b></b></dt> 
<dd>US Secure Hash Algorithms, RFC 4634.</dd> 
<dt><b><b>SHA3_224</b></b></dt> 
<dd>Keccak SHA-3.</dd> 
<dt><b><b>SHA3_256</b></b></dt> 
<dd>Keccak SHA-3.</dd> 
<dt><b><b>SHA3_384</b></b></dt> 
<dd>Keccak SHA-3.</dd> 
<dt><b><b>SHA3_512</b></b></dt> 
<dd>Keccak SHA-3.</dd>
</dl>
<dl> 
<dt><b>$&lt;STRING:MAKE_C_IDENTIFIER,string&gt;</b></dt> 
<dd>Added in version 4.3.  <p>Convert each non-alphanumeric character in the <b>string</b> to an underscore. If the first character of the <b>string</b> is a digit, an underscore will also be prepended.</p> </dd>
</dl><dl> 
<dt><b>$&lt;LOWER_CASE:string&gt;</b></dt> 
<dd>Content of <b>string</b> converted to lower case.</dd>
</dl><dl> 
<dt><b>$&lt;UPPER_CASE:string&gt;</b></dt> 
<dd>Content of <b>string</b> converted to upper case.</dd>
</dl><dl> 
<dt><b>$&lt;MAKE_C_IDENTIFIER:string&gt;</b></dt> 
<dd>Content of <b>string</b> converted to a C identifier. The conversion follows the same behavior as <b>string(MAKE_C_IDENTIFIER)</b> &lt;#make-c-identifier&gt;.</dd>
</dl><h3>List Expressions</h3>
<p>Most of the expressions in this section are closely associated with the <b>list()</b> &lt;#command:list&gt; command, providing the same capabilities, but in the form of a generator expression.</p>
<p>In each of the following list-related generator expressions, the <b>list</b> must not contain any commas if that generator expression expects something to be provided after the <b>list</b>. For example, the expression <b>$&lt;LIST:FIND,list,value&gt;</b> requires a <b>value</b> after the <b>list</b>. Since a comma is used to separate the <b>list</b> and the <b>value</b>, the <b>list</b> cannot itself contain a comma. This restriction does not apply to the <b>list()</b> &lt;#command:list&gt; command, it is specific to the list-handling generator expressions only.</p> <h3>List Comparisons</h3> <dl> 
<dt><b>$&lt;IN_LIST:string,list&gt;</b></dt> 
<dd>Added in version 3.12.  <p><b>1</b> if <b>string</b> is an item in the semicolon-separated <b>list</b>, else <b>0</b>. It uses case-sensitive comparisons.</p> </dd>
</dl><h3>List Queries</h3> <dl> 
<dt><b>$&lt;LIST:LENGTH,list&gt;</b></dt> 
<dd>Added in version 3.27.  <p>The number of items in the <b>list</b>.</p> </dd>
</dl><dl> 
<dt><b>$&lt;LIST:GET,list,index,...&gt;</b></dt> 
<dd>Added in version 3.27.  <p>Expands to the list of items specified by indices from the <b>list</b>.</p> </dd>
</dl><dl> 
<dt><b>$&lt;LIST:SUBLIST,list,begin,length&gt;</b></dt> 
<dd>Added in version 3.27.  <p>A sublist of the given <b>list</b>. If <b>length</b> is 0, an empty list will be returned. If <b>length</b> is -1 or the list is smaller than <b>begin + length</b>, the remaining items of the list starting at <b>begin</b> will be returned.</p> </dd>
</dl><dl> 
<dt><b>$&lt;LIST:FIND,list,value&gt;</b></dt> 
<dd>Added in version 3.27.  <p>The index of the first item in <b>list</b> with the specified <b>value</b>, or -1 if <b>value</b> is not in the <b>list</b>.</p> </dd>
</dl><h3>List Transformations</h3> <dl> 
<dt><b>$&lt;LIST:JOIN,list,glue&gt;</b></dt> 
<dd>Added in version 3.27.  <p>Converts <b>list</b> to a single string with the content of the <b>glue</b> string inserted between each item. This is conceptually the same operation as <b>$&lt;JOIN:list,glue&gt;</b>, but the two have different behavior with regard to empty items. <b>$&lt;LIST:JOIN,list,glue&gt;</b> preserves all empty items, whereas <b>$&lt;JOIN:list,glue&gt;</b> drops all empty items from the list.</p> </dd>
</dl><dl> 
<dt><b>$&lt;LIST:APPEND,list,item,...&gt;</b></dt> 
<dd>Added in version 3.27.  <p>The <b>list</b> with each <b>item</b> appended. Multiple items should be separated by commas.</p> </dd>
</dl><dl> 
<dt><b>$&lt;LIST:PREPEND,list,item,...&gt;</b></dt> 
<dd>Added in version 3.27.  <p>The <b>list</b> with each <b>item</b> inserted at the beginning. If there are multiple items, they should be separated by commas, and the order of the prepended items will be preserved.</p> </dd>
</dl><dl> 
<dt><b>$&lt;LIST:INSERT,list,index,item,...&gt;</b></dt> 
<dd>Added in version 3.27.  <p>The <b>list</b> with the <b>item</b> (or multiple items) inserted at the specified <b>index</b>. Multiple items should be separated by commas.</p> <p>It is an error to specify an out-of-range <b>index</b>. Valid indexes are 0 to N, where N is the length of the list, inclusive. An empty list has length 0.</p> </dd>
</dl><dl> 
<dt><b>$&lt;LIST:POP_BACK,list&gt;</b></dt> 
<dd>Added in version 3.27.  <p>The <b>list</b> with the last item removed.</p> </dd>
</dl><dl> 
<dt><b>$&lt;LIST:POP_FRONT,list&gt;</b></dt> 
<dd>Added in version 3.27.  <p>The <b>list</b> with the first item removed.</p> </dd>
</dl><dl> 
<dt><b>$&lt;LIST:REMOVE_ITEM,list,value,...&gt;</b></dt> 
<dd>Added in version 3.27.  <p>The <b>list</b> with all instances of the given <b>value</b> (or values) removed. If multiple values are given, they should be separated by commas.</p> </dd>
</dl><dl> 
<dt><b>$&lt;LIST:REMOVE_AT,list,index,...&gt;</b></dt> 
<dd>Added in version 3.27.  <p>The <b>list</b> with the item at each given <b>index</b> removed.</p> </dd>
</dl><dl> 
<dt><b>$&lt;LIST:REMOVE_DUPLICATES,list&gt;</b></dt> 
<dd>Added in version 3.27.  <p>The <b>list</b> with all duplicated items removed. The relative order of items is preserved, but if duplicates are encountered, only the first instance is preserved. The result is the same as <b>$&lt;REMOVE_DUPLICATES:list&gt;</b>.</p> </dd>
</dl><dl> 
<dt><b>$&lt;LIST:FILTER,list,INCLUDE|EXCLUDE,regex&gt;</b></dt> 
<dd>Added in version 3.27.  <p>A list of items from the <b>list</b> which match (<b>INCLUDE</b>) or do not match (<b>EXCLUDE</b>) the regular expression <b>regex</b>. The result is the same as <b>$&lt;FILTER:list,INCLUDE|EXCLUDE,regex&gt;</b>.</p> </dd>
</dl><dl> 
<dt><b>$&lt;LIST:TRANSFORM,list,ACTION[,SELECTOR]&gt;</b></dt> 
<dd>Added in version 3.27.  <p>The <b>list</b> transformed by applying an <b>ACTION</b> to all or, by specifying a <b>SELECTOR</b>, to the selected list items.</p> <p><b>Note:</b></p> </dd>
</dl> <p>The <b>TRANSFORM</b> sub-command does not change the number of items in the list. If a <b>SELECTOR</b> is specified, only some items will be changed, the other ones will remain the same as before the transformation.</p><p><b>ACTION</b> specifies the action to apply to the items of the list. The actions have exactly the same semantics as for the <b>list(TRANSFORM)</b> &lt;#transform&gt; command. <b>ACTION</b> must be one of the following:</p> <dl> 
<dt><b><b>APPEND</b> &lt;#transform-append&gt;, <b>PREPEND</b> &lt;#transform-append&gt;</b></dt> 
<dd>Append, prepend specified value to each item of the list.</dd>
</dl> 
<pre>$&lt;LIST:TRANSFORM,list,(APPEND|PREPEND),value[,SELECTOR]&gt;
</pre>
<dl> 
<dt><b><b>TOLOWER</b> &lt;#transform-tolower&gt;, <b>TOUPPER</b> &lt;#transform-tolower&gt;</b></dt> 
<dd>Convert each item of the list to lower, upper characters.</dd>
</dl> 
<pre>$&lt;LIST:TRANSFORM,list,(TOLOWER|TOUPPER)[,SELECTOR]&gt;
</pre>
<dl> 
<dt><b><b>STRIP</b> &lt;#transform-strip&gt;</b></dt> 
<dd>Remove leading and trailing spaces from each item of the list.</dd>
</dl> 
<pre>$&lt;LIST:TRANSFORM,list,STRIP[,SELECTOR]&gt;
</pre>
<dl> 
<dt><b><b>REPLACE</b> &lt;#transform-replace&gt;:</b></dt> 
<dd>Match the regular expression as many times as possible and substitute the replacement expression for the match for each item of the list.</dd>
</dl> 
<pre>$&lt;LIST:TRANSFORM,list,REPLACE,regular_expression,replace_expression[,SELECTOR]&gt;
</pre>
<p>Changed in version 4.1: The <b>^</b> anchor now matches only at the beginning of the input element instead of the beginning of each repeated search. See policy <b>CMP0186</b> &lt;#policy:CMP0186&gt;.</p>

<p><b>SELECTOR</b> determines which items of the list will be transformed. Only one type of selector can be specified at a time. When given, <b>SELECTOR</b> must be one of the following:</p> <dl> 
<dt><b><b>AT</b></b></dt> 
<dd>Specify a list of indexes.</dd>
</dl> 
<pre>$&lt;LIST:TRANSFORM,list,ACTION,AT,index[,index...]&gt;
</pre>
<dl> 
<dt><b><b>FOR</b></b></dt> 
<dd>Specify a range with, optionally, an increment used to iterate over the range.</dd>
</dl> 
<pre>$&lt;LIST:TRANSFORM,list,ACTION,FOR,start,stop[,step]&gt;
</pre>
<dl> 
<dt><b><b>REGEX</b></b></dt> 
<dd>Specify a regular expression. Only items matching the regular expression will be transformed.</dd>
</dl> 
<pre>$&lt;LIST:TRANSFORM,list,ACTION,REGEX,regular_expression&gt;
</pre>
<dl> 
<dt><b>$&lt;JOIN:list,glue&gt;</b></dt> 
<dd>Joins the <b>list</b> with the content of the <b>glue</b> string inserted between each item. This is conceptually the same operation as <b>$&lt;LIST:JOIN,list,glue&gt;</b>, but the two have different behavior with regard to empty items. <b>$&lt;LIST:JOIN,list,glue&gt;</b> preserves all empty items, whereas <b>$&lt;JOIN:list,glue&gt;</b> drops all empty items from the list.</dd>
</dl><dl> 
<dt><b>$&lt;REMOVE_DUPLICATES:list&gt;</b></dt> 
<dd>Added in version 3.15.  <p>Removes duplicated items in the given <b>list</b>. The relative order of items is preserved, and if duplicates are encountered, only the first instance is retained. The result is the same as <b>$&lt;LIST:REMOVE_DUPLICATES,list&gt;</b>.</p> </dd>
</dl><dl> 
<dt><b>$&lt;FILTER:list,INCLUDE|EXCLUDE,regex&gt;</b></dt> 
<dd>Added in version 3.15.  <p>Includes or removes items from <b>list</b> that match the regular expression <b>regex</b>. The result is the same as <b>$&lt;LIST:FILTER,list,INCLUDE|EXCLUDE,regex&gt;</b>.</p> </dd>
</dl><h3>List Ordering</h3> <dl> 
<dt><b>$&lt;LIST:REVERSE,list&gt;</b></dt> 
<dd>Added in version 3.27.  <p>The <b>list</b> with the items in reverse order.</p> </dd>
</dl><dl> 
<dt><b>$&lt;LIST:SORT,list[,(COMPARE:option|CASE:option|ORDER:option)]...&gt;</b></dt> 
<dd>Added in version 3.27.  <p>The <b>list</b> sorted according to the specified options.</p> <p>Use one of the <b>COMPARE</b> options to select the comparison method for sorting:</p> </dd>
</dl> <dl> 
<dt><b><b>STRING</b></b></dt> 
<dd>Sorts a list of strings alphabetically. This is the default behavior if the <b>COMPARE</b> option is not given.</dd> 
<dt><b><b>FILE_BASENAME</b></b></dt> 
<dd>Sorts a list of file paths by their basenames.</dd> 
<dt><b><b>NATURAL</b></b></dt> 
<dd>Sorts a list of strings using natural order (see the man page for <b><a href="/docs/linux/man/3-strverscmp/">strverscmp</a>(3)</b>), such that contiguous digits are compared as whole numbers. For example, the following list <b>10.0 1.1 2.1 8.0 2.0 3.1</b> will be sorted as <b>1.1 2.0 2.1 3.1 8.0 10.0</b> if the <b>NATURAL</b> comparison is selected, whereas it will be sorted as <b>1.1 10.0 2.0 2.1 3.1 8.0</b> with the <b>STRING</b> comparison.</dd>
</dl>
<p>Use one of the <b>CASE</b> options to select a case-sensitive or case-insensitive sort mode:</p> <dl> 
<dt><b><b>SENSITIVE</b></b></dt> 
<dd>List items are sorted in a case-sensitive manner. This is the default behavior if the <b>CASE</b> option is not given.</dd> 
<dt><b><b>INSENSITIVE</b></b></dt> 
<dd>List items are sorted in a case-insensitive manner. The order of items which differ only by upper/lowercase is not specified.</dd>
</dl>
<p>To control the sort order, one of the <b>ORDER</b> options can be given:</p> <dl> 
<dt><b><b>ASCENDING</b></b></dt> 
<dd>Sorts the list in ascending order. This is the default behavior when the <b>ORDER</b> option is not given.</dd> 
<dt><b><b>DESCENDING</b></b></dt> 
<dd>Sorts the list in descending order.</dd>
</dl>
<p>Options can be specified in any order, but it is an error to specify the same option multiple times.</p> 
<pre>$&lt;LIST:SORT,list,CASE:SENSITIVE,COMPARE:STRING,ORDER:DESCENDING&gt;
</pre>
<h3>Path Expressions</h3>
<p>Most of the expressions in this section are closely associated with the <b>cmake_path()</b> &lt;#command:cmake_path&gt; command, providing the same capabilities, but in the form of a generator expression.</p>
<p>For all generator expressions in this section, paths are expected to be in cmake-style format. The <b>$&lt;PATH:CMAKE_PATH&gt;</b> generator expression can be used to convert a native path to a cmake-style one.</p> <h3>Path Comparisons</h3> <dl> 
<dt><b>$&lt;PATH_EQUAL:path1,path2&gt;</b></dt> 
<dd>Added in version 3.24.  <p>Compares the lexical representations of two paths. No normalization is performed on either path. Returns <b>1</b> if the paths are equal, <b>0</b> otherwise.</p> <p>See cmake_path(COMPARE) &lt;#path-comparison&gt; for more details.</p> </dd>
</dl><h3>Path Queries</h3>
<p>These expressions provide the generation-time capabilities equivalent to the Query &lt;#path-query&gt; options of the <b>cmake_path()</b> &lt;#command:cmake_path&gt; command. All paths are expected to be in cmake-style format.</p> <dl> 
<dt><b>$&lt;PATH:HAS_*,path&gt;</b></dt> 
<dd>Added in version 3.24.  <p>The following operations return <b>1</b> if the particular path component is present, <b>0</b> otherwise. See Path Structure And Terminology &lt;#path-structure-and-terminology&gt; for the meaning of each path component.</p> </dd>
</dl> 
<pre>$&lt;PATH:HAS_ROOT_NAME,path&gt;
$&lt;PATH:HAS_ROOT_DIRECTORY,path&gt;
$&lt;PATH:HAS_ROOT_PATH,path&gt;
$&lt;PATH:HAS_FILENAME,path&gt;
$&lt;PATH:HAS_EXTENSION,path&gt;
$&lt;PATH:HAS_STEM,path&gt;
$&lt;PATH:HAS_RELATIVE_PART,path&gt;
$&lt;PATH:HAS_PARENT_PATH,path&gt;
</pre>
<p>Note the following special cases:</p> <ul> <li>For <b>HAS_ROOT_PATH</b>, a true result will only be returned if at least one of <b>root-name</b> or <b>root-directory</b> is non-empty.</li> <li>For <b>HAS_PARENT_PATH</b>, the root directory is also considered to have a parent, which will be itself. The result is true except if the path consists of just a filename &lt;#filename-def&gt;.</li>
</ul>
<dl> 
<dt><b>$&lt;PATH:IS_ABSOLUTE,path&gt;</b></dt> 
<dd>Added in version 3.24.  <p>Returns <b>1</b> if the path is absolute according to <b>cmake_path(IS_ABSOLUTE)</b> &lt;#is-absolute&gt;, <b>0</b> otherwise.</p> </dd>
</dl><dl> 
<dt><b>$&lt;PATH:IS_RELATIVE,path&gt;</b></dt> 
<dd>Added in version 3.24.  <p>Returns <b>1</b> if the path is relative according to <b>cmake_path(IS_RELATIVE)</b> &lt;#is-relative&gt;, <b>0</b> otherwise.</p> </dd>
</dl><dl> 
<dt><b>$&lt;PATH:IS_PREFIX[,NORMALIZE],path,input&gt;</b></dt> 
<dd>Added in version 3.24.  <p>Returns <b>1</b> if <b>path</b> is the prefix of <b>input</b>, <b>0</b> otherwise.</p> <p>When the <b>NORMALIZE</b> option is specified, <b>path</b> and <b>input</b> are normalized &lt;#normalization&gt; before the check.</p> </dd>
</dl><h3>Path Decomposition</h3>
<p>These expressions provide the generation-time capabilities equivalent to the Decomposition &lt;#path-decomposition&gt; options of the <b>cmake_path()</b> &lt;#command:cmake_path&gt; command. All paths are expected to be in cmake-style format.</p> <dl> 
<dt><b>$&lt;PATH:GET_*,...&gt;</b></dt> 
<dd>Added in version 3.24.  <p>The following operations retrieve a different component or group of components from a path. See Path Structure And Terminology &lt;#path-structure-and-terminology&gt; for the meaning of each path component.</p> <p>Changed in version 3.27: All operations now accept a list of paths as argument. When a list of paths is specified, the operation will be applied to each path.</p>  </dd>
</dl> 
<pre>$&lt;PATH:GET_ROOT_NAME,path...&gt;
$&lt;PATH:GET_ROOT_DIRECTORY,path...&gt;
$&lt;PATH:GET_ROOT_PATH,path...&gt;
$&lt;PATH:GET_FILENAME,path...&gt;
$&lt;PATH:GET_EXTENSION[,LAST_ONLY],path...&gt;
$&lt;PATH:GET_STEM[,LAST_ONLY],path...&gt;
$&lt;PATH:GET_RELATIVE_PART,path...&gt;
$&lt;PATH:GET_PARENT_PATH,path...&gt;
</pre>
<p>If a requested component is not present in the path, an empty string is returned.</p><h3>Path Transformations</h3>
<p>These expressions provide the generation-time capabilities equivalent to the Modification &lt;#path-modification&gt; and Generation &lt;#path-generation&gt; options of the <b>cmake_path()</b> &lt;#command:cmake_path&gt; command. All paths are expected to be in cmake-style format.</p>
<p>Changed in version 3.27: All operations now accept a list of paths as argument. When a list of paths is specified, the operation will be applied to each path.</p>
 <dl> 
<dt><b>$&lt;PATH:CMAKE_PATH[,NORMALIZE],path...&gt;</b></dt> 
<dd>Added in version 3.24.  <p>Returns <b>path</b>. If <b>path</b> is a native path, it is converted into a cmake-style path with forward-slashes (<b>/</b>). On Windows, the long filename marker is taken into account.</p> <p>When the <b>NORMALIZE</b> option is specified, the path is normalized &lt;#normalization&gt; after the conversion.</p> </dd>
</dl><dl> 
<dt><b>$&lt;PATH:NATIVE_PATH[,NORMALIZE],path...&gt;</b></dt> 
<dd>Added in version 4.0.  <p>Returns <b>path</b> converted into a native format with platform-specific slashes (<b>\</b> on Windows hosts and <b>/</b> elsewhere).</p> <p>When the <b>NORMALIZE</b> option is specified, the path is normalized &lt;#normalization&gt; before the conversion.</p> </dd>
</dl><dl> 
<dt><b>$&lt;PATH:APPEND,path...,input,...&gt;</b></dt> 
<dd>Added in version 3.24.  <p>Returns all the <b>input</b> arguments appended to <b>path</b> using <b>/</b> as the <b>directory-separator</b>. Depending on the <b>input</b>, the value of <b>path</b> may be discarded.</p> <p>See <b>cmake_path(APPEND)</b> &lt;#append&gt; for more details.</p> </dd>
</dl><dl> 
<dt><b>$&lt;PATH:REMOVE_FILENAME,path...&gt;</b></dt> 
<dd>Added in version 3.24.  <p>Returns <b>path</b> with filename component (as returned by <b>$&lt;PATH:GET_FILENAME&gt;</b>) removed. After removal, any trailing <b>directory-separator</b> is left alone, if present.</p> <p>See <b>cmake_path(REMOVE_FILENAME)</b> &lt;#remove-filename&gt; for more details.</p> </dd>
</dl><dl> 
<dt><b>$&lt;PATH:REPLACE_FILENAME,path...,input&gt;</b></dt> 
<dd>Added in version 3.24.  <p>Returns <b>path</b> with the filename component replaced by <b>input</b>. If <b>path</b> has no filename component (i.e. <b>$&lt;PATH:HAS_FILENAME&gt;</b> returns <b>0</b>), <b>path</b> is unchanged.</p> <p>See <b>cmake_path(REPLACE_FILENAME)</b> &lt;#replace-filename&gt; for more details.</p> </dd>
</dl><dl> 
<dt><b>$&lt;PATH:REMOVE_EXTENSION[,LAST_ONLY],path...&gt;</b></dt> 
<dd>Added in version 3.24.  <p>Returns <b>path</b> with the extension &lt;#extension-def&gt; removed, if any.</p> <p>See <b>cmake_path(REMOVE_EXTENSION)</b> &lt;#remove-extension&gt; for more details.</p> </dd>
</dl><dl> 
<dt><b>$&lt;PATH:REPLACE_EXTENSION[,LAST_ONLY],path...,input&gt;</b></dt> 
<dd>Added in version 3.24.  <p>Returns <b>path</b> with the extension &lt;#extension-def&gt; replaced by <b>input</b>, if any.</p> <p>See <b>cmake_path(REPLACE_EXTENSION)</b> &lt;#replace-extension&gt; for more details.</p> </dd>
</dl><dl> 
<dt><b>$&lt;PATH:NORMAL_PATH,path...&gt;</b></dt> 
<dd>Added in version 3.24.  <p>Returns <b>path</b> normalized according to the steps described in Normalization &lt;#normalization&gt;.</p> </dd>
</dl><dl> 
<dt><b>$&lt;PATH:RELATIVE_PATH,path...,base_directory&gt;</b></dt> 
<dd>Added in version 3.24.  <p>Returns <b>path</b>, modified to make it relative to the <b>base_directory</b> argument.</p> <p>See <b>cmake_path(RELATIVE_PATH)</b> &lt;#relative-path&gt; for more details.</p> </dd>
</dl><dl> 
<dt><b>$&lt;PATH:ABSOLUTE_PATH[,NORMALIZE],path...,base_directory&gt;</b></dt> 
<dd>Added in version 3.24.  <p>Returns <b>path</b> as absolute. If <b>path</b> is a relative path (<b>$&lt;PATH:IS_RELATIVE&gt;</b> returns <b>1</b>), it is evaluated relative to the given base directory specified by <b>base_directory</b> argument.</p> <p>When the <b>NORMALIZE</b> option is specified, the path is normalized &lt;#normalization&gt; after the path computation.</p> <p>See <b>cmake_path(ABSOLUTE_PATH)</b> &lt;#absolute-path&gt; for more details.</p> </dd>
</dl><h3>Shell Paths</h3> <dl> 
<dt><b>$&lt;SHELL_PATH:...&gt;</b></dt> 
<dd>Added in version 3.4.  <p>Content of <b>...</b> converted to shell path style. For example, slashes are converted to backslashes in Windows shells and drive letters are converted to posix paths in MSYS shells. The <b>...</b> must be an absolute path.</p> <p>Added in version 3.14: The <b>...</b> may be a semicolon-separated list &lt;#cmake-language-lists&gt; of paths, in which case each path is converted individually and a result list is generated using the shell path separator (<b>:</b> on POSIX and <b>;</b> on Windows). Be sure to enclose the argument containing this genex in double quotes in CMake source code so that <b>;</b> does not split arguments.</p>  </dd>
</dl><h3>Configuration Expressions</h3> <dl> 
<dt><b>$&lt;CONFIG&gt;</b></dt> 
<dd>Configuration name. Use this instead of the deprecated <b>CONFIGURATION</b> generator expression.</dd>
</dl><dl> 
<dt><b>$&lt;CONFIG:cfgs&gt;</b></dt> 
<dd><b>1</b> if config is any one of the entries in comma-separated list <b>cfgs</b>, else <b>0</b>. This is a case-insensitive comparison. The mapping in <b>MAP_IMPORTED_CONFIG_&lt;CONFIG&gt;</b> &lt;#prop_tgt:MAP_IMPORTED_CONFIG_&lt;CONFIG&gt;&gt; is also considered by this expression when it is evaluated on a property of an <b>IMPORTED</b> &lt;#prop_tgt:IMPORTED&gt; target. <p>Changed in version 3.19: Multiple configurations can be specified for <b>cfgs</b>. CMake 3.18 and earlier only accepted a single configuration.</p>  </dd>
</dl><dl> 
<dt><b>$&lt;OUTPUT_CONFIG:...&gt;</b></dt> 
<dd>Added in version 3.20.  <p>Only valid in <b>add_custom_command()</b> &lt;#command:add_custom_command&gt; and <b>add_custom_target()</b> &lt;#command:add_custom_target&gt; as the outer-most generator expression in an argument. With the <b>Ninja Multi-Config</b> &lt;#generator:Ninja Multi-Config&gt; generator, generator expressions in <b>...</b> are evaluated using the custom command's &quot;output config&quot;. With other generators, the content of <b>...</b> is evaluated normally.</p> </dd>
</dl><dl> 
<dt><b>$&lt;COMMAND_CONFIG:...&gt;</b></dt> 
<dd>Added in version 3.20.  <p>Only valid in <b>add_custom_command()</b> &lt;#command:add_custom_command&gt; and <b>add_custom_target()</b> &lt;#command:add_custom_target&gt; as the outer-most generator expression in an argument. With the <b>Ninja Multi-Config</b> &lt;#generator:Ninja Multi-Config&gt; generator, generator expressions in <b>...</b> are evaluated using the custom command's &quot;command config&quot;. With other generators, the content of <b>...</b> is evaluated normally.</p> </dd>
</dl><h3>Toolchain And Language Expressions</h3> <h3>Platform</h3> <dl> 
<dt><b>$&lt;PLATFORM_ID&gt;</b></dt> 
<dd>The current system's CMake platform id. See also the <b>CMAKE_SYSTEM_NAME</b> &lt;#variable:CMAKE_SYSTEM_NAME&gt; variable.</dd>
</dl><dl> 
<dt><b>$&lt;PLATFORM_ID:platform_ids&gt;</b></dt> 
<dd><b>1</b> if CMake's platform id matches any one of the entries in comma-separated list <b>platform_ids</b>, otherwise <b>0</b>. See also the <b>CMAKE_SYSTEM_NAME</b> &lt;#variable:CMAKE_SYSTEM_NAME&gt; variable.</dd>
</dl><h3>Compiler Version</h3>
<p>See also the <b>CMAKE_&lt;LANG&gt;_COMPILER_VERSION</b> &lt;#variable:CMAKE_&lt;LANG&gt;_COMPILER_VERSION&gt; variable, which is closely related to the expressions in this sub-section.</p> <dl> 
<dt><b>$&lt;C_COMPILER_VERSION&gt;</b></dt> 
<dd>The version of the C compiler used.</dd>
</dl><dl> 
<dt><b>$&lt;C_COMPILER_VERSION:version&gt;</b></dt> 
<dd><b>1</b> if the version of the C compiler matches <b>version</b>, otherwise <b>0</b>.</dd>
</dl><dl> 
<dt><b>$&lt;CXX_COMPILER_VERSION&gt;</b></dt> 
<dd>The version of the CXX compiler used.</dd>
</dl><dl> 
<dt><b>$&lt;CXX_COMPILER_VERSION:version&gt;</b></dt> 
<dd><b>1</b> if the version of the C++ compiler matches <b>version</b>, otherwise <b>0</b>.</dd>
</dl><dl> 
<dt><b>$&lt;CUDA_COMPILER_VERSION&gt;</b></dt> 
<dd>Added in version 3.15.  <p>The version of the CUDA compiler used.</p> </dd>
</dl><dl> 
<dt><b>$&lt;CUDA_COMPILER_VERSION:version&gt;</b></dt> 
<dd>Added in version 3.15.  <p><b>1</b> if the version of the C++ compiler matches <b>version</b>, otherwise <b>0</b>.</p> </dd>
</dl><dl> 
<dt><b>$&lt;OBJC_COMPILER_VERSION&gt;</b></dt> 
<dd>Added in version 3.16.  <p>The version of the Objective-C compiler used.</p> </dd>
</dl><dl> 
<dt><b>$&lt;OBJC_COMPILER_VERSION:version&gt;</b></dt> 
<dd>Added in version 3.16.  <p><b>1</b> if the version of the Objective-C compiler matches <b>version</b>, otherwise <b>0</b>.</p> </dd>
</dl><dl> 
<dt><b>$&lt;OBJCXX_COMPILER_VERSION&gt;</b></dt> 
<dd>Added in version 3.16.  <p>The version of the Objective-C++ compiler used.</p> </dd>
</dl><dl> 
<dt><b>$&lt;OBJCXX_COMPILER_VERSION:version&gt;</b></dt> 
<dd>Added in version 3.16.  <p><b>1</b> if the version of the Objective-C++ compiler matches <b>version</b>, otherwise <b>0</b>.</p> </dd>
</dl><dl> 
<dt><b>$&lt;Fortran_COMPILER_VERSION&gt;</b></dt> 
<dd>The version of the Fortran compiler used.</dd>
</dl><dl> 
<dt><b>$&lt;Fortran_COMPILER_VERSION:version&gt;</b></dt> 
<dd><b>1</b> if the version of the Fortran compiler matches <b>version</b>, otherwise <b>0</b>.</dd>
</dl><dl> 
<dt><b>$&lt;HIP_COMPILER_VERSION&gt;</b></dt> 
<dd>Added in version 3.21.  <p>The version of the HIP compiler used.</p> </dd>
</dl><dl> 
<dt><b>$&lt;HIP_COMPILER_VERSION:version&gt;</b></dt> 
<dd>Added in version 3.21.  <p><b>1</b> if the version of the HIP compiler matches <b>version</b>, otherwise <b>0</b>.</p> </dd>
</dl><dl> 
<dt><b>$&lt;ISPC_COMPILER_VERSION&gt;</b></dt> 
<dd>Added in version 3.19.  <p>The version of the ISPC compiler used.</p> </dd>
</dl><dl> 
<dt><b>$&lt;ISPC_COMPILER_VERSION:version&gt;</b></dt> 
<dd>Added in version 3.19.  <p><b>1</b> if the version of the ISPC compiler matches <b>version</b>, otherwise <b>0</b>.</p> </dd>
</dl><h3>Compiler Language, ID, and Frontend-Variant</h3>
<p>See also the <b>CMAKE_&lt;LANG&gt;_COMPILER_ID</b> &lt;#variable:CMAKE_&lt;LANG&gt;_COMPILER_ID&gt; and <b>CMAKE_&lt;LANG&gt;_COMPILER_FRONTEND_VARIANT</b> &lt;#variable:CMAKE_&lt;LANG&gt;_COMPILER_FRONTEND_VARIANT&gt; variables, which are closely related to most of the expressions in this sub-section.</p> <dl> 
<dt><b>$&lt;C_COMPILER_ID&gt;</b></dt> 
<dd>CMake's compiler id of the C compiler used.</dd>
</dl><dl> 
<dt><b>$&lt;C_COMPILER_ID:compiler_ids&gt;</b></dt> 
<dd>where <b>compiler_ids</b> is a comma-separated list. <b>1</b> if CMake's compiler id of the C compiler matches any one of the entries in <b>compiler_ids</b>, otherwise <b>0</b>. <p>Changed in version 3.15: Multiple <b>compiler_ids</b> can be specified. CMake 3.14 and earlier only accepted a single compiler ID.</p>  </dd>
</dl><dl> 
<dt><b>$&lt;CXX_COMPILER_ID&gt;</b></dt> 
<dd>CMake's compiler id of the C++ compiler used.</dd>
</dl><dl> 
<dt><b>$&lt;CXX_COMPILER_ID:compiler_ids&gt;</b></dt> 
<dd>where <b>compiler_ids</b> is a comma-separated list. <b>1</b> if CMake's compiler id of the C++ compiler matches any one of the entries in <b>compiler_ids</b>, otherwise <b>0</b>. <p>Changed in version 3.15: Multiple <b>compiler_ids</b> can be specified. CMake 3.14 and earlier only accepted a single compiler ID.</p>  </dd>
</dl><dl> 
<dt><b>$&lt;CUDA_COMPILER_ID&gt;</b></dt> 
<dd>Added in version 3.15.  <p>CMake's compiler id of the CUDA compiler used.</p> </dd>
</dl><dl> 
<dt><b>$&lt;CUDA_COMPILER_ID:compiler_ids&gt;</b></dt> 
<dd>Added in version 3.15.  <p>where <b>compiler_ids</b> is a comma-separated list. <b>1</b> if CMake's compiler id of the CUDA compiler matches any one of the entries in <b>compiler_ids</b>, otherwise <b>0</b>.</p> </dd>
</dl><dl> 
<dt><b>$&lt;OBJC_COMPILER_ID&gt;</b></dt> 
<dd>Added in version 3.16.  <p>CMake's compiler id of the Objective-C compiler used.</p> </dd>
</dl><dl> 
<dt><b>$&lt;OBJC_COMPILER_ID:compiler_ids&gt;</b></dt> 
<dd>Added in version 3.16.  <p>where <b>compiler_ids</b> is a comma-separated list. <b>1</b> if CMake's compiler id of the Objective-C compiler matches any one of the entries in <b>compiler_ids</b>, otherwise <b>0</b>.</p> </dd>
</dl><dl> 
<dt><b>$&lt;OBJCXX_COMPILER_ID&gt;</b></dt> 
<dd>Added in version 3.16.  <p>CMake's compiler id of the Objective-C++ compiler used.</p> </dd>
</dl><dl> 
<dt><b>$&lt;OBJCXX_COMPILER_ID:compiler_ids&gt;</b></dt> 
<dd>Added in version 3.16.  <p>where <b>compiler_ids</b> is a comma-separated list. <b>1</b> if CMake's compiler id of the Objective-C++ compiler matches any one of the entries in <b>compiler_ids</b>, otherwise <b>0</b>.</p> </dd>
</dl><dl> 
<dt><b>$&lt;Fortran_COMPILER_ID&gt;</b></dt> 
<dd>CMake's compiler id of the Fortran compiler used.</dd>
</dl><dl> 
<dt><b>$&lt;Fortran_COMPILER_ID:compiler_ids&gt;</b></dt> 
<dd>where <b>compiler_ids</b> is a comma-separated list. <b>1</b> if CMake's compiler id of the Fortran compiler matches any one of the entries in <b>compiler_ids</b>, otherwise <b>0</b>. <p>Changed in version 3.15: Multiple <b>compiler_ids</b> can be specified. CMake 3.14 and earlier only accepted a single compiler ID.</p>  </dd>
</dl><dl> 
<dt><b>$&lt;HIP_COMPILER_ID&gt;</b></dt> 
<dd>Added in version 3.21.  <p>CMake's compiler id of the HIP compiler used.</p> </dd>
</dl><dl> 
<dt><b>$&lt;HIP_COMPILER_ID:compiler_ids&gt;</b></dt> 
<dd>Added in version 3.21.  <p>where <b>compiler_ids</b> is a comma-separated list. <b>1</b> if CMake's compiler id of the HIP compiler matches any one of the entries in <b>compiler_ids</b>, otherwise <b>0</b>.</p> </dd>
</dl><dl> 
<dt><b>$&lt;ISPC_COMPILER_ID&gt;</b></dt> 
<dd>Added in version 3.19.  <p>CMake's compiler id of the ISPC compiler used.</p> </dd>
</dl><dl> 
<dt><b>$&lt;ISPC_COMPILER_ID:compiler_ids&gt;</b></dt> 
<dd>Added in version 3.19.  <p>where <b>compiler_ids</b> is a comma-separated list. <b>1</b> if CMake's compiler id of the ISPC compiler matches any one of the entries in <b>compiler_ids</b>, otherwise <b>0</b>.</p> </dd>
</dl><dl> 
<dt><b>$&lt;C_COMPILER_FRONTEND_VARIANT&gt;</b></dt> 
<dd>Added in version 3.30.  <p>CMake's compiler frontend variant of the C compiler used.</p> </dd>
</dl><dl> 
<dt><b>$&lt;C_COMPILER_FRONTEND_VARIANT:compiler_ids&gt;</b></dt> 
<dd>Added in version 3.30.  <p>where <b>compiler_ids</b> is a comma-separated list. <b>1</b> if CMake's compiler frontend variant of the C compiler matches any one of the entries in <b>compiler_ids</b>, otherwise <b>0</b>.</p> </dd>
</dl><dl> 
<dt><b>$&lt;CXX_COMPILER_FRONTEND_VARIANT&gt;</b></dt> 
<dd>Added in version 3.30.  <p>CMake's compiler frontend variant of the C++ compiler used.</p> </dd>
</dl><dl> 
<dt><b>$&lt;CXX_COMPILER_FRONTEND_VARIANT:compiler_ids&gt;</b></dt> 
<dd>Added in version 3.30.  <p>where <b>compiler_ids</b> is a comma-separated list. <b>1</b> if CMake's compiler frontend variant of the C++ compiler matches any one of the entries in <b>compiler_ids</b>, otherwise <b>0</b>.</p> </dd>
</dl><dl> 
<dt><b>$&lt;CUDA_COMPILER_FRONTEND_VARIANT&gt;</b></dt> 
<dd>Added in version 3.30.  <p>CMake's compiler id of the CUDA compiler used.</p> </dd>
</dl><dl> 
<dt><b>$&lt;CUDA_COMPILER_FRONTEND_VARIANT:compiler_ids&gt;</b></dt> 
<dd>Added in version 3.30.  <p>where <b>compiler_ids</b> is a comma-separated list. <b>1</b> if CMake's compiler frontend variant of the CUDA compiler matches any one of the entries in <b>compiler_ids</b>, otherwise <b>0</b>.</p> </dd>
</dl><dl> 
<dt><b>$&lt;OBJC_COMPILER_FRONTEND_VARIANT&gt;</b></dt> 
<dd>Added in version 3.30.  <p>CMake's compiler frontend variant of the Objective-C compiler used.</p> </dd>
</dl><dl> 
<dt><b>$&lt;OBJC_COMPILER_FRONTEND_VARIANT:compiler_ids&gt;</b></dt> 
<dd>Added in version 3.30.  <p>where <b>compiler_ids</b> is a comma-separated list. <b>1</b> if CMake's compiler frontend variant of the Objective-C compiler matches any one of the entries in <b>compiler_ids</b>, otherwise <b>0</b>.</p> </dd>
</dl><dl> 
<dt><b>$&lt;OBJCXX_COMPILER_FRONTEND_VARIANT&gt;</b></dt> 
<dd>Added in version 3.30.  <p>CMake's compiler frontend variant of the Objective-C++ compiler used.</p> </dd>
</dl><dl> 
<dt><b>$&lt;OBJCXX_COMPILER_FRONTEND_VARIANT:compiler_ids&gt;</b></dt> 
<dd>Added in version 3.30.  <p>where <b>compiler_ids</b> is a comma-separated list. <b>1</b> if CMake's compiler frontend variant of the Objective-C++ compiler matches any one of the entries in <b>compiler_ids</b>, otherwise <b>0</b>.</p> </dd>
</dl><dl> 
<dt><b>$&lt;Fortran_COMPILER_FRONTEND_VARIANT&gt;</b></dt> 
<dd>Added in version 3.30.  <p>CMake's compiler id of the Fortran compiler used.</p> </dd>
</dl><dl> 
<dt><b>$&lt;Fortran_COMPILER_FRONTEND_VARIANT:compiler_ids&gt;</b></dt> 
<dd>Added in version 3.30.  <p>where <b>compiler_ids</b> is a comma-separated list. <b>1</b> if CMake's compiler frontend variant of the Fortran compiler matches any one of the entries in <b>compiler_ids</b>, otherwise <b>0</b>.</p> </dd>
</dl><dl> 
<dt><b>$&lt;HIP_COMPILER_FRONTEND_VARIANT&gt;</b></dt> 
<dd>Added in version 3.30.  <p>CMake's compiler id of the HIP compiler used.</p> </dd>
</dl><dl> 
<dt><b>$&lt;HIP_COMPILER_FRONTEND_VARIANT:compiler_ids&gt;</b></dt> 
<dd>Added in version 3.30.  <p>where <b>compiler_ids</b> is a comma-separated list. <b>1</b> if CMake's compiler frontend variant of the HIP compiler matches any one of the entries in <b>compiler_ids</b>, otherwise <b>0</b>.</p> </dd>
</dl><dl> 
<dt><b>$&lt;ISPC_COMPILER_FRONTEND_VARIANT&gt;</b></dt> 
<dd>Added in version 3.30.  <p>CMake's compiler id of the ISPC compiler used.</p> </dd>
</dl><dl> 
<dt><b>$&lt;ISPC_COMPILER_FRONTEND_VARIANT:compiler_ids&gt;</b></dt> 
<dd>Added in version 3.30.  <p>where <b>compiler_ids</b> is a comma-separated list. <b>1</b> if CMake's compiler frontend variant of the ISPC compiler matches any one of the entries in <b>compiler_ids</b>, otherwise <b>0</b>.</p> </dd>
</dl><dl> 
<dt><b>$&lt;COMPILE_LANGUAGE&gt;</b></dt> 
<dd>Added in version 3.3.  <p>The compile language of source files when evaluating compile options. See the related boolean expression <b>$&lt;COMPILE_LANGUAGE:languages&gt;</b> for notes about the portability of this generator expression.</p> </dd>
</dl><dl> 
<dt><b>$&lt;COMPILE_LANGUAGE:languages&gt;</b></dt> 
<dd>Added in version 3.3.  <p>Changed in version 3.15: Multiple languages can be specified for <b>languages</b>. CMake 3.14 and earlier only accepted a single language.</p>  <p><b>1</b> when the language used for compilation unit matches any of the comma-separated entries in <b>languages</b>, otherwise <b>0</b>. This expression may be used to specify compile options, compile definitions, and include directories for source files of a particular language in a target. For example:</p> </dd>
</dl> 
<pre>add_executable(myapp main.cpp foo.c bar.cpp zot.cu)
target_compile_options(myapp
  PRIVATE $&lt;$&lt;COMPILE_LANGUAGE:CXX&gt;:-fno-exceptions&gt;
)
target_compile_definitions(myapp
  PRIVATE $&lt;$&lt;COMPILE_LANGUAGE:CXX&gt;:COMPILING_CXX&gt;
          $&lt;$&lt;COMPILE_LANGUAGE:CUDA&gt;:COMPILING_CUDA&gt;
)
target_include_directories(myapp
  PRIVATE $&lt;$&lt;COMPILE_LANGUAGE:CXX,CUDA&gt;:/opt/foo/headers&gt;
)
</pre>
<p>This specifies the use of the <b>-fno-exceptions</b> compile option, <b>COMPILING_CXX</b> compile definition, and <b>cxx_headers</b> include directory for C++ only (compiler id checks elided). It also specifies a <b>COMPILING_CUDA</b> compile definition for CUDA.</p>
<p>Note that with Visual Studio Generators &lt;#visual-studio-generators&gt; and <b>Xcode</b> &lt;#generator:Xcode&gt; there is no way to represent target-wide compile definitions or include directories separately for <b>C</b> and <b>CXX</b> languages. Also, with Visual Studio Generators &lt;#visual-studio-generators&gt; there is no way to represent target-wide flags separately for <b>C</b> and <b>CXX</b> languages. Under these generators, expressions for both C and C++ sources will be evaluated using <b>CXX</b> if there are any C++ sources and otherwise using <b>C</b>. A workaround is to create separate libraries for each source file language instead:</p> 
<pre>add_library(myapp_c foo.c)
add_library(myapp_cxx bar.cpp)
target_compile_options(myapp_cxx PUBLIC -fno-exceptions)
add_executable(myapp main.cpp)
target_link_libraries(myapp myapp_c myapp_cxx)
</pre>
<dl> 
<dt><b>$&lt;COMPILE_LANG_AND_ID:language,compiler_ids&gt;</b></dt> 
<dd>Added in version 3.15.  <p><b>1</b> when the language used for compilation unit matches <b>language</b> and CMake's compiler id of the <b>language</b> compiler matches any one of the comma-separated entries in <b>compiler_ids</b>, otherwise <b>0</b>. This expression is a short form for the combination of <b>$&lt;COMPILE_LANGUAGE:language&gt;</b> and <b>$&lt;LANG_COMPILER_ID:compiler_ids&gt;</b>. This expression may be used to specify compile options, compile definitions, and include directories for source files of a particular language and compiler combination in a target. For example:</p> </dd>
</dl> 
<pre>add_executable(myapp main.cpp foo.c bar.cpp zot.cu)
target_compile_definitions(myapp
  PRIVATE $&lt;$&lt;COMPILE_LANG_AND_ID:CXX,AppleClang,Clang&gt;:COMPILING_CXX_WITH_CLANG&gt;
          $&lt;$&lt;COMPILE_LANG_AND_ID:CXX,Intel&gt;:COMPILING_CXX_WITH_INTEL&gt;
          $&lt;$&lt;COMPILE_LANG_AND_ID:C,Clang&gt;:COMPILING_C_WITH_CLANG&gt;
)
</pre>
<p>This specifies the use of different compile definitions based on both the compiler id and compilation language. This example will have a <b>COMPILING_CXX_WITH_CLANG</b> compile definition when Clang is the CXX compiler, and <b>COMPILING_CXX_WITH_INTEL</b> when Intel is the CXX compiler. Likewise, when the C compiler is Clang, it will only see the <b>COMPILING_C_WITH_CLANG</b> definition.</p>
<p>Without the <b>COMPILE_LANG_AND_ID</b> generator expression, the same logic would be expressed as:</p> 
<pre>target_compile_definitions(myapp
  PRIVATE $&lt;$&lt;AND:$&lt;COMPILE_LANGUAGE:CXX&gt;,$&lt;CXX_COMPILER_ID:AppleClang,Clang&gt;&gt;:COMPILING_CXX_WITH_CLANG&gt;
          $&lt;$&lt;AND:$&lt;COMPILE_LANGUAGE:CXX&gt;,$&lt;CXX_COMPILER_ID:Intel&gt;&gt;:COMPILING_CXX_WITH_INTEL&gt;
          $&lt;$&lt;AND:$&lt;COMPILE_LANGUAGE:C&gt;,$&lt;C_COMPILER_ID:Clang&gt;&gt;:COMPILING_C_WITH_CLANG&gt;
)
</pre>
<h3>Compile Features</h3> <dl> 
<dt><b>$&lt;COMPILE_FEATURES:features&gt;</b></dt> 
<dd>Added in version 3.1.  <p>where <b>features</b> is a comma-separated list. Evaluates to <b>1</b> if all of the <b>features</b> are available for the 'head' target, and <b>0</b> otherwise. If this expression is used while evaluating the link implementation of a target and if any dependency transitively increases the required <b>C_STANDARD</b> &lt;#prop_tgt:C_STANDARD&gt; or <b>CXX_STANDARD</b> &lt;#prop_tgt:CXX_STANDARD&gt; for the 'head' target, an error is reported. See the <b><a href="/docs/linux/man/7-cmake-compile-features/">cmake-compile-features</a>(7)</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-compile-features/">cmake-compile-features</a>(7)&gt; manual for information on compile features and a list of supported compilers.</p> </dd>
</dl><h3>Compile Context</h3> <dl> 
<dt><b>$&lt;COMPILE_ONLY:...&gt;</b></dt> 
<dd>Added in version 3.27.  <p>Content of <b>...</b>, when collecting transitive compile properties &lt;#transitive-compile-properties&gt;, otherwise it is the empty string. This is intended for use in an <b>INTERFACE_LINK_LIBRARIES</b> &lt;#prop_tgt:INTERFACE_LINK_LIBRARIES&gt; and <b>LINK_LIBRARIES</b> &lt;#prop_tgt:LINK_LIBRARIES&gt; target properties, typically populated via the <b>target_link_libraries()</b> &lt;#command:target_link_libraries&gt; command. Provides compilation usage requirements without any linking requirements.</p> <p>Use cases include header-only usage where all usages are known to not have linking requirements (e.g., all-<b>inline</b> or C++ template libraries).</p> <p>Note that for proper evaluation of this expression requires policy <b>CMP0099</b> &lt;#policy:CMP0099&gt; to be set to <b>NEW</b>.</p> </dd>
</dl><h3>Link Language and ID</h3> <dl> 
<dt><b>$&lt;LINK_LANGUAGE&gt;</b></dt> 
<dd>Added in version 3.18.  <p>The link language of the target when evaluating link options. See the related boolean expression <b>$&lt;LINK_LANGUAGE:languages&gt;</b> for notes about the portability of this generator expression.</p> <p><b>Note:</b></p> </dd>
</dl> <p>This generator expression is not supported by the link libraries properties to avoid side-effects due to the double evaluation of these properties.</p><dl> 
<dt><b>$&lt;LINK_LANGUAGE:languages&gt;</b></dt> 
<dd>Added in version 3.18.  <p><b>1</b> when the language used for link step matches any of the comma-separated entries in <b>languages</b>, otherwise <b>0</b>. This expression may be used to specify link libraries, link options, link directories and link dependencies of a particular language in a target. For example:</p> </dd>
</dl> 
<pre>add_library(api_C ...)
add_library(api_CXX ...)
add_library(api INTERFACE)
target_link_options(api   INTERFACE $&lt;$&lt;LINK_LANGUAGE:C&gt;:-opt_c&gt;
                                    $&lt;$&lt;LINK_LANGUAGE:CXX&gt;:-opt_cxx&gt;)
target_link_libraries(api INTERFACE $&lt;$&lt;LINK_LANGUAGE:C&gt;:api_C&gt;
                                    $&lt;$&lt;LINK_LANGUAGE:CXX&gt;:api_CXX&gt;)
add_executable(myapp1 main.c)
target_link_options(myapp1 PRIVATE api)
add_executable(myapp2 main.cpp)
target_link_options(myapp2 PRIVATE api)
</pre>
<p>This specifies to use the <b>api</b> target for linking targets <b>myapp1</b> and <b>myapp2</b>. In practice, <b>myapp1</b> will link with target <b>api_C</b> and option <b>-opt_c</b> because it will use <b>C</b> as link language. And <b>myapp2</b> will link with <b>api_CXX</b> and option <b>-opt_cxx</b> because <b>CXX</b> will be the link language.</p>
<p><b>Note:</b></p> <p>To determine the link language of a target, it is required to collect, transitively, all the targets which will be linked to it. So, for link libraries properties, a double evaluation will be done. During the first evaluation, <b>$&lt;LINK_LANGUAGE:..&gt;</b> expressions will always return <b>0</b>. The link language computed after this first pass will be used to do the second pass. To avoid inconsistency, it is required that the second pass do not change the link language. Moreover, to avoid unexpected side-effects, it is required to specify complete entities as part of the <b>$&lt;LINK_LANGUAGE:..&gt;</b> expression. For example:</p> 
<pre>add_library(lib STATIC file.cxx)
add_library(libother STATIC file.c)
# bad usage
add_executable(myapp1 main.c)
target_link_libraries(myapp1 PRIVATE lib$&lt;$&lt;LINK_LANGUAGE:C&gt;:other&gt;)
# correct usage
add_executable(myapp2 main.c)
target_link_libraries(myapp2 PRIVATE $&lt;$&lt;LINK_LANGUAGE:C&gt;:libother&gt;)
</pre>
<p>In this example, for <b>myapp1</b>, the first pass will, unexpectedly, determine that the link language is <b>CXX</b> because the evaluation of the generator expression will be an empty string so <b>myapp1</b> will depends on target <b>lib</b> which is <b>C++</b>. On the contrary, for <b>myapp2</b>, the first evaluation will give <b>C</b> as link language, so the second pass will correctly add target <b>libother</b> as link dependency.</p>
<dl> 
<dt><b>$&lt;LINK_LANG_AND_ID:language,compiler_ids&gt;</b></dt> 
<dd>Added in version 3.18.  <p><b>1</b> when the language used for link step matches <b>language</b> and the CMake's compiler id of the language linker matches any one of the comma-separated entries in <b>compiler_ids</b>, otherwise <b>0</b>. This expression is a short form for the combination of <b>$&lt;LINK_LANGUAGE:language&gt;</b> and <b>$&lt;LANG_COMPILER_ID:compiler_ids&gt;</b>. This expression may be used to specify link libraries, link options, link directories and link dependencies of a particular language and linker combination in a target. For example:</p> </dd>
</dl> 
<pre>add_library(libC_Clang ...)
add_library(libCXX_Clang ...)
add_library(libC_Intel ...)
add_library(libCXX_Intel ...)
add_executable(myapp main.c)
if (CXX_CONFIG)
  target_sources(myapp PRIVATE file.cxx)
endif()
target_link_libraries(myapp
  PRIVATE $&lt;$&lt;LINK_LANG_AND_ID:CXX,Clang,AppleClang&gt;:libCXX_Clang&gt;
          $&lt;$&lt;LINK_LANG_AND_ID:C,Clang,AppleClang&gt;:libC_Clang&gt;
          $&lt;$&lt;LINK_LANG_AND_ID:CXX,Intel&gt;:libCXX_Intel&gt;
          $&lt;$&lt;LINK_LANG_AND_ID:C,Intel&gt;:libC_Intel&gt;)
</pre>
<p>This specifies the use of different link libraries based on both the compiler id and link language. This example will have target <b>libCXX_Clang</b> as link dependency when <b>Clang</b> or <b>AppleClang</b> is the <b>CXX</b> linker, and <b>libCXX_Intel</b> when <b>Intel</b> is the <b>CXX</b> linker. Likewise when the <b>C</b> linker is <b>Clang</b> or <b>AppleClang</b>, target <b>libC_Clang</b> will be added as link dependency and <b>libC_Intel</b> when <b>Intel</b> is the <b>C</b> linker.</p>
<p>See the note related to <b>$&lt;LINK_LANGUAGE:language&gt;</b> for constraints about the usage of this generator expression.</p><h3>Link Features</h3> <dl> 
<dt><b>$&lt;LINK_LIBRARY:feature,library-list&gt;</b></dt> 
<dd>Added in version 3.24.  <p>Specify a set of libraries to link to a target, along with a <b>feature</b> which provides details about <i>how</i> they should be linked. For example:</p> </dd>
</dl> 
<pre>add_library(lib1 STATIC ...)
add_library(lib2 ...)
target_link_libraries(lib2 PRIVATE &quot;$&lt;LINK_LIBRARY:WHOLE_ARCHIVE,lib1&gt;&quot;)
</pre>
<p>This specifies that <b>lib2</b> should link to <b>lib1</b> and use the <b>WHOLE_ARCHIVE</b> feature when doing so.</p>
<p>Feature names are case-sensitive and may only contain letters, numbers and underscores. Feature names defined in all uppercase are reserved for CMake's own built-in features. The pre-defined built-in library features are:</p> <dl> 
<dt><b><b>DEFAULT</b></b></dt> 
<dd>This feature corresponds to standard linking, essentially equivalent to using no feature at all. It is typically only used with the <b>LINK_LIBRARY_OVERRIDE</b> &lt;#prop_tgt:LINK_LIBRARY_OVERRIDE&gt; and <b>LINK_LIBRARY_OVERRIDE_&lt;LIBRARY&gt;</b> &lt;#prop_tgt:LINK_LIBRARY_OVERRIDE_&lt;LIBRARY&gt;&gt; target properties.</dd> 
<dt><b><b>WHOLE_ARCHIVE</b></b></dt> 
<dd>Force inclusion of all members of a static library when linked as a dependency of consuming Executables &lt;#executables&gt;, Shared Libraries &lt;#shared-libraries&gt;, and Module Libraries &lt;#module-libraries&gt;. This feature is only supported for the following platforms, with limitations as noted:</dd>
</dl> <ul> <li>Linux.</li> <li>All BSD variants.</li> <li>SunOS.</li> <li>All Apple variants. The library must be specified as a CMake target name, a library file name (such as <b>libfoo.a</b>), or a library file path (such as <b>/path/to/libfoo.a</b>). Due to a limitation of the Apple linker, it cannot be specified as a plain library name like <b>foo</b>, where <b>foo</b> is not a CMake target.</li> <li>Windows. When using a MSVC or MSVC-like toolchain, the MSVC version must be greater than 1900.</li> <li>Cygwin.</li> <li>MSYS.</li>
</ul>
<p><b>Note:</b></p> <p>Since Static Libraries &lt;#static-libraries&gt; are archives and not linked binaries, CMake records their link dependencies for transitive use when linking consuming binaries. Therefore <b>WHOLE_ARCHIVE</b> does not cause a static library's objects to be included in other static libraries. Use Object Libraries &lt;#object-libraries&gt; for that.</p><dl> 
<dt><b><b>FRAMEWORK</b></b></dt> 
<dd>This option tells the linker to search for the specified framework using the <b>-framework</b> linker option. It can only be used on Apple platforms, and only with a linker that understands the option used (i.e. the linker provided with Xcode, or one compatible with it). <p>The framework can be specified as a CMake framework target, a bare framework name, or a file path. If a target is given, that target must have the <b>FRAMEWORK</b> &lt;#prop_tgt:FRAMEWORK&gt; target property set to true. For a file path, if it contains a directory part, that directory will be added as a framework search path.</p> </dd>
</dl> 
<pre>add_library(lib SHARED ...)
target_link_libraries(lib PRIVATE &quot;$&lt;LINK_LIBRARY:FRAMEWORK,/path/to/my_framework&gt;&quot;)
# The constructed linker command line will contain:
#   -F/path/to -framework my_framework
</pre>
<p>File paths must conform to one of the following patterns (<b>*</b> is a wildcard, and optional parts are shown as <b>[...]</b>):</p> <ul> <li><b>[/path/to/]FwName[.framework]</b></li> <li><b>[/path/to/]FwName.framework/FwName[suffix]</b></li> <li><b>[/path/to/]FwName.framework/Versions/*/FwName[suffix]</b></li>
</ul>
<p>Note that CMake recognizes and automatically handles framework targets, even without using the <b>$&lt;LINK_LIBRARY:FRAMEWORK,...&gt;</b> expression. The generator expression can still be used with a CMake target if the project wants to be explicit about it, but it is not required to do so. The linker command line may have some differences between using the generator expression or not, but the final result should be the same. On the other hand, if a file path is given, CMake will recognize some paths automatically, but not all cases. The project may want to use <b>$&lt;LINK_LIBRARY:FRAMEWORK,...&gt;</b> for file paths so that the expected behavior is clear.</p>
<p>Added in version 3.25: The <b>FRAMEWORK_MULTI_CONFIG_POSTFIX_&lt;CONFIG&gt;</b> &lt;#prop_tgt:FRAMEWORK_MULTI_CONFIG_POSTFIX_&lt;CONFIG&gt;&gt; target property as well as the <b>suffix</b> of the framework library name are now supported by the <b>FRAMEWORK</b> features.</p>

<dl> 
<dt><b><b>NEEDED_FRAMEWORK</b></b></dt> 
<dd>This is similar to the <b>FRAMEWORK</b> feature, except it forces the linker to link with the framework even if no symbols are used from it. It uses the <b>-needed_framework</b> option and has the same linker constraints as <b>FRAMEWORK</b>.</dd> 
<dt><b><b>REEXPORT_FRAMEWORK</b></b></dt> 
<dd>This is similar to the <b>FRAMEWORK</b> feature, except it tells the linker that the framework should be available to clients linking to the library being created. It uses the <b>-reexport_framework</b> option and has the same linker constraints as <b>FRAMEWORK</b>.</dd> 
<dt><b><b>WEAK_FRAMEWORK</b></b></dt> 
<dd>This is similar to the <b>FRAMEWORK</b> feature, except it forces the linker to mark the framework and all references to it as weak imports. It uses the <b>-weak_framework</b> option and has the same linker constraints as <b>FRAMEWORK</b>.</dd> 
<dt><b><b>NEEDED_LIBRARY</b></b></dt> 
<dd>This is similar to the <b>NEEDED_FRAMEWORK</b> feature, except it is for use with non-framework targets or libraries (Apple platforms only). It uses the <b>-needed_library</b> or <b>-needed-l</b> option as appropriate, and has the same linker constraints as <b>NEEDED_FRAMEWORK</b>.</dd> 
<dt><b><b>REEXPORT_LIBRARY</b></b></dt> 
<dd>This is similar to the <b>REEXPORT_FRAMEWORK</b> feature, except it is for use with non-framework targets or libraries (Apple platforms only). It uses the <b>-reexport_library</b> or <b>-reexport-l</b> option as appropriate, and has the same linker constraints as <b>REEXPORT_FRAMEWORK</b>.</dd> 
<dt><b><b>WEAK_LIBRARY</b></b></dt> 
<dd>This is similar to the <b>WEAK_FRAMEWORK</b> feature, except it is for use with non-framework targets or libraries (Apple platforms only). It uses the <b>-weak_library</b> or <b>-weak-l</b> option as appropriate, and has the same linker constraints as <b>WEAK_FRAMEWORK</b>.</dd>
</dl>
<p>Built-in and custom library features are defined in terms of the following variables:</p> <ul> <li><b>CMAKE_&lt;LANG&gt;_LINK_LIBRARY_USING_&lt;FEATURE&gt;_SUPPORTED</b> &lt;#variable:CMAKE_&lt;LANG&gt;_LINK_LIBRARY_USING_&lt;FEATURE&gt;_SUPPORTED&gt;</li> <li><b>CMAKE_&lt;LANG&gt;_LINK_LIBRARY_USING_&lt;FEATURE&gt;</b> &lt;#variable:CMAKE_&lt;LANG&gt;_LINK_LIBRARY_USING_&lt;FEATURE&gt;&gt;</li> <li><b>CMAKE_LINK_LIBRARY_USING_&lt;FEATURE&gt;_SUPPORTED</b> &lt;#variable:CMAKE_LINK_LIBRARY_USING_&lt;FEATURE&gt;_SUPPORTED&gt;</li> <li><b>CMAKE_LINK_LIBRARY_USING_&lt;FEATURE&gt;</b> &lt;#variable:CMAKE_LINK_LIBRARY_USING_&lt;FEATURE&gt;&gt;</li>
</ul>
<p>The value used for each of these variables is the value as set at the end of the directory scope in which the target was created. The usage is as follows:</p> <dl> 
<dt>1.</dt> 
<dd>If the language-specific <b>CMAKE_&lt;LANG&gt;_LINK_LIBRARY_USING_&lt;FEATURE&gt;_SUPPORTED</b> &lt;#variable:CMAKE_&lt;LANG&gt;_LINK_LIBRARY_USING_&lt;FEATURE&gt;_SUPPORTED&gt; variable is true, the <b>feature</b> must be defined by the corresponding <b>CMAKE_&lt;LANG&gt;_LINK_LIBRARY_USING_&lt;FEATURE&gt;</b> &lt;#variable:CMAKE_&lt;LANG&gt;_LINK_LIBRARY_USING_&lt;FEATURE&gt;&gt; variable.</dd> 
<dt>2.</dt> 
<dd>If no language-specific <b>feature</b> is supported, then the <b>CMAKE_LINK_LIBRARY_USING_&lt;FEATURE&gt;_SUPPORTED</b> &lt;#variable:CMAKE_LINK_LIBRARY_USING_&lt;FEATURE&gt;_SUPPORTED&gt; variable must be true and the <b>feature</b> must be defined by the corresponding <b>CMAKE_LINK_LIBRARY_USING_&lt;FEATURE&gt;</b> &lt;#variable:CMAKE_LINK_LIBRARY_USING_&lt;FEATURE&gt;&gt; variable.</dd>
</dl>
<p>The following limitations should be noted:</p> <ul> <li>The <b>library-list</b> can specify CMake targets or libraries. Any CMake target of type OBJECT &lt;#object-libraries&gt; or INTERFACE &lt;#interface-libraries&gt; will ignore the feature aspect of the expression and instead be linked in the standard way.</li> <li>The <b>$&lt;LINK_LIBRARY:...&gt;</b> generator expression can only be used to specify link libraries. In practice, this means it can appear in the <b>LINK_LIBRARIES</b> &lt;#prop_tgt:LINK_LIBRARIES&gt;, <b>INTERFACE_LINK_LIBRARIES</b> &lt;#prop_tgt:INTERFACE_LINK_LIBRARIES&gt;, and <b>INTERFACE_LINK_LIBRARIES_DIRECT</b> &lt;#prop_tgt:INTERFACE_LINK_LIBRARIES_DIRECT&gt; target properties, and be specified in <b>target_link_libraries()</b> &lt;#command:target_link_libraries&gt; and <b>link_libraries()</b> &lt;#command:link_libraries&gt; commands.</li> <li>If a <b>$&lt;LINK_LIBRARY:...&gt;</b> generator expression appears in the <b>INTERFACE_LINK_LIBRARIES</b> &lt;#prop_tgt:INTERFACE_LINK_LIBRARIES&gt; property of a target, it will be included in the imported target generated by a <b>install(EXPORT)</b> &lt;#export&gt; command. It is the responsibility of the environment consuming this import to define the link feature used by this expression.</li> <li>Each target or library involved in the link step must have at most only one kind of library feature. The absence of a feature is also incompatible with all other features. For example:</li>
</ul> 
<pre>add_library(lib1 ...)
add_library(lib2 ...)
add_library(lib3 ...)
# lib1 will be associated with feature1
target_link_libraries(lib2 PUBLIC &quot;$&lt;LINK_LIBRARY:feature1,lib1&gt;&quot;)
# lib1 is being linked with no feature here. This conflicts with the
# use of feature1 in the line above and would result in an error.
target_link_libraries(lib3 PRIVATE lib1 lib2)
</pre>
<p>Where it isn't possible to use the same feature throughout a build for a given target or library, the <b>LINK_LIBRARY_OVERRIDE</b> &lt;#prop_tgt:LINK_LIBRARY_OVERRIDE&gt; and <b>LINK_LIBRARY_OVERRIDE_&lt;LIBRARY&gt;</b> &lt;#prop_tgt:LINK_LIBRARY_OVERRIDE_&lt;LIBRARY&gt;&gt; target properties can be used to resolve such incompatibilities.</p>
<dl> 
<dt>•</dt> 
<dd>The <b>$&lt;LINK_LIBRARY:...&gt;</b> generator expression does not guarantee that the list of specified targets and libraries will be kept grouped together. To manage constructs like <b>--start-group</b> and <b>--end-group</b>, as supported by the GNU <b>ld</b> linker, use the <b>LINK_GROUP</b> generator expression instead.</dd>
</dl>
<dl> 
<dt><b>$&lt;LINK_GROUP:feature,library-list&gt;</b></dt> 
<dd>Added in version 3.24.  <p>Specify a group of libraries to link to a target, along with a <b>feature</b> which defines how that group should be linked. For example:</p> </dd>
</dl> 
<pre>add_library(lib1 STATIC ...)
add_library(lib2 ...)
target_link_libraries(lib2 PRIVATE &quot;$&lt;LINK_GROUP:RESCAN,lib1,external&gt;&quot;)
</pre>
<p>This specifies that <b>lib2</b> should link to <b>lib1</b> and <b>external</b>, and that both of those two libraries should be included on the linker command line according to the definition of the <b>RESCAN</b> feature.</p>
<p>Feature names are case-sensitive and may only contain letters, numbers and underscores. Feature names defined in all uppercase are reserved for CMake's own built-in features. Currently, there is only one pre-defined built-in group feature:</p> <dl> 
<dt><b><b>RESCAN</b></b></dt> 
<dd>Some linkers are single-pass only. For such linkers, circular references between libraries typically result in unresolved symbols. This feature instructs the linker to search the specified static libraries repeatedly until no new undefined references are created. <p>Normally, a static library is searched only once in the order that it is specified on the command line. If a symbol in that library is needed to resolve an undefined symbol referred to by an object in a library that appears later on the command line, the linker would not be able to resolve that reference. By grouping the static libraries with the <b>RESCAN</b> feature, they will all be searched repeatedly until all possible references are resolved. This will use linker options like <b>--start-group</b> and <b>--end-group</b>, or on SunOS, <b>-z rescan-start</b> and <b>-z rescan-end</b>.</p> <p>Using this feature has a significant performance cost. It is best to use it only when there are unavoidable circular references between two or more static libraries.</p> <p>This feature is available when using toolchains that target Linux, BSD, and SunOS. It can also be used when targeting Windows platforms if the GNU toolchain is used.</p> </dd>
</dl>
<p>Built-in and custom group features are defined in terms of the following variables:</p> <ul> <li><b>CMAKE_&lt;LANG&gt;_LINK_GROUP_USING_&lt;FEATURE&gt;_SUPPORTED</b> &lt;#variable:CMAKE_&lt;LANG&gt;_LINK_GROUP_USING_&lt;FEATURE&gt;_SUPPORTED&gt;</li> <li><b>CMAKE_&lt;LANG&gt;_LINK_GROUP_USING_&lt;FEATURE&gt;</b> &lt;#variable:CMAKE_&lt;LANG&gt;_LINK_GROUP_USING_&lt;FEATURE&gt;&gt;</li> <li><b>CMAKE_LINK_GROUP_USING_&lt;FEATURE&gt;_SUPPORTED</b> &lt;#variable:CMAKE_LINK_GROUP_USING_&lt;FEATURE&gt;_SUPPORTED&gt;</li> <li><b>CMAKE_LINK_GROUP_USING_&lt;FEATURE&gt;</b> &lt;#variable:CMAKE_LINK_GROUP_USING_&lt;FEATURE&gt;&gt;</li>
</ul>
<p>The value used for each of these variables is the value as set at the end of the directory scope in which the target was created. The usage is as follows:</p> <dl> 
<dt>1.</dt> 
<dd>If the language-specific <b>CMAKE_&lt;LANG&gt;_LINK_GROUP_USING_&lt;FEATURE&gt;_SUPPORTED</b> &lt;#variable:CMAKE_&lt;LANG&gt;_LINK_GROUP_USING_&lt;FEATURE&gt;_SUPPORTED&gt; variable is true, the <b>feature</b> must be defined by the corresponding <b>CMAKE_&lt;LANG&gt;_LINK_GROUP_USING_&lt;FEATURE&gt;</b> &lt;#variable:CMAKE_&lt;LANG&gt;_LINK_GROUP_USING_&lt;FEATURE&gt;&gt; variable.</dd> 
<dt>2.</dt> 
<dd>If no language-specific <b>feature</b> is supported, then the <b>CMAKE_LINK_GROUP_USING_&lt;FEATURE&gt;_SUPPORTED</b> &lt;#variable:CMAKE_LINK_GROUP_USING_&lt;FEATURE&gt;_SUPPORTED&gt; variable must be true and the <b>feature</b> must be defined by the corresponding <b>CMAKE_LINK_GROUP_USING_&lt;FEATURE&gt;</b> &lt;#variable:CMAKE_LINK_GROUP_USING_&lt;FEATURE&gt;&gt; variable.</dd>
</dl>
<p>The <b>LINK_GROUP</b> generator expression is compatible with the <b>LINK_LIBRARY</b> generator expression. The libraries involved in a group can be specified using the <b>LINK_LIBRARY</b> generator expression.</p>
<p>Each target or external library involved in the link step is allowed to be part of multiple groups, but only if all the groups involved specify the same <b>feature</b>. Such groups will not be merged on the linker command line, the individual groups will still be preserved. Mixing different group features for the same target or library is forbidden.</p> 
<pre>add_library(lib1 ...)
add_library(lib2 ...)
add_library(lib3 ...)
add_library(lib4 ...)
add_library(lib5 ...)
target_link_libraries(lib3 PUBLIC  &quot;$&lt;LINK_GROUP:feature1,lib1,lib2&gt;&quot;)
target_link_libraries(lib4 PRIVATE &quot;$&lt;LINK_GROUP:feature1,lib1,lib3&gt;&quot;)
# lib4 will be linked with the groups {lib1,lib2} and {lib1,lib3}.
# Both groups specify the same feature, so this is fine.
target_link_libraries(lib5 PRIVATE &quot;$&lt;LINK_GROUP:feature2,lib1,lib3&gt;&quot;)
# An error will be raised here because both lib1 and lib3 are part of two
# groups with different features.
</pre>
<p>When a target or an external library is involved in the link step as part of a group and also as not part of any group, any occurrence of the non-group link item will be replaced by the groups it belongs to.</p> 
<pre>add_library(lib1 ...)
add_library(lib2 ...)
add_library(lib3 ...)
add_library(lib4 ...)
target_link_libraries(lib3 PUBLIC lib1)
target_link_libraries(lib4 PRIVATE lib3 &quot;$&lt;LINK_GROUP:feature1,lib1,lib2&gt;&quot;)
# lib4 will only be linked with lib3 and the group {lib1,lib2}
</pre>
<p>Because <b>lib1</b> is part of the group defined for <b>lib4</b>, that group then gets applied back to the use of <b>lib1</b> for <b>lib3</b>. The end result will be as though the linking relationship for <b>lib3</b> had been specified as:</p> 
<pre>target_link_libraries(lib3 PUBLIC &quot;$&lt;LINK_GROUP:feature1,lib1,lib2&gt;&quot;)
</pre>
<p>Be aware that the precedence of the group over the non-group link item can result in circular dependencies between groups. If this occurs, a fatal error is raised because circular dependencies are not allowed for groups.</p> 
<pre>add_library(lib1A ...)
add_library(lib1B ...)
add_library(lib2A ...)
add_library(lib2B ...)
add_library(lib3 ...)
# Non-group linking relationships, these are non-circular so far
target_link_libraries(lib1A PUBLIC lib2A)
target_link_libraries(lib2B PUBLIC lib1B)
# The addition of these groups creates circular dependencies
target_link_libraries(lib3 PRIVATE
  &quot;$&lt;LINK_GROUP:feat,lib1A,lib1B&gt;&quot;
  &quot;$&lt;LINK_GROUP:feat,lib2A,lib2B&gt;&quot;
)
</pre>
<p>Because of the groups defined for <b>lib3</b>, the linking relationships for <b>lib1A</b> and <b>lib2B</b> effectively get expanded to the equivalent of:</p> 
<pre>target_link_libraries(lib1A PUBLIC &quot;$&lt;LINK_GROUP:feat,lib2A,lib2B&gt;&quot;)
target_link_libraries(lib2B PUBLIC &quot;$&lt;LINK_GROUP:feat,lib1A,lib1B&gt;&quot;)
</pre>
<p>This creates a circular dependency between groups: <b>lib1A --&gt; lib2B --&gt; lib1A</b>.</p>
<p>The following limitations should also be noted:</p> <ul> <li>The <b>library-list</b> can specify CMake targets or libraries. Any CMake target of type OBJECT &lt;#object-libraries&gt; or INTERFACE &lt;#interface-libraries&gt; will ignore the feature aspect of the expression and instead be linked in the standard way.</li> <li>The <b>$&lt;LINK_GROUP:...&gt;</b> generator expression can only be used to specify link libraries. In practice, this means it can appear in the <b>LINK_LIBRARIES</b> &lt;#prop_tgt:LINK_LIBRARIES&gt;, <b>INTERFACE_LINK_LIBRARIES</b> &lt;#prop_tgt:INTERFACE_LINK_LIBRARIES&gt;,and <b>INTERFACE_LINK_LIBRARIES_DIRECT</b> &lt;#prop_tgt:INTERFACE_LINK_LIBRARIES_DIRECT&gt; target properties, and be specified in <b>target_link_libraries()</b> &lt;#command:target_link_libraries&gt; and <b>link_libraries()</b> &lt;#command:link_libraries&gt; commands.</li> <li>If a <b>$&lt;LINK_GROUP:...&gt;</b> generator expression appears in the <b>INTERFACE_LINK_LIBRARIES</b> &lt;#prop_tgt:INTERFACE_LINK_LIBRARIES&gt; property of a target, it will be included in the imported target generated by a <b>install(EXPORT)</b> &lt;#export&gt; command. It is the responsibility of the environment consuming this import to define the link feature used by this expression.</li>
</ul>
<h3>Link Context</h3> <dl> 
<dt><b>$&lt;LINK_ONLY:...&gt;</b></dt> 
<dd>Added in version 3.1.  <p>Content of <b>...</b>, except while collecting usage requirements from transitive compile properties &lt;#transitive-compile-properties&gt;, in which case it is the empty string. This is intended for use in an <b>INTERFACE_LINK_LIBRARIES</b> &lt;#prop_tgt:INTERFACE_LINK_LIBRARIES&gt; target property, typically populated via the <b>target_link_libraries()</b> &lt;#command:target_link_libraries&gt; command, to specify private link dependencies without other usage requirements such as include directories or compile options.</p> <p>Added in version 3.24: <b>LINK_ONLY</b> may also be used in a <b>LINK_LIBRARIES</b> &lt;#prop_tgt:LINK_LIBRARIES&gt; target property. See policy <b>CMP0131</b> &lt;#policy:CMP0131&gt;.</p>  </dd>
</dl><dl> 
<dt><b>$&lt;DEVICE_LINK:list&gt;</b></dt> 
<dd>Added in version 3.18.  <p>Returns the list if it is the device link step, an empty list otherwise. The device link step is controlled by <b>CUDA_SEPARABLE_COMPILATION</b> &lt;#prop_tgt:CUDA_SEPARABLE_COMPILATION&gt; and <b>CUDA_RESOLVE_DEVICE_SYMBOLS</b> &lt;#prop_tgt:CUDA_RESOLVE_DEVICE_SYMBOLS&gt; properties and policy <b>CMP0105</b> &lt;#policy:CMP0105&gt;. This expression can only be used to specify link options.</p> </dd>
</dl><dl> 
<dt><b>$&lt;HOST_LINK:list&gt;</b></dt> 
<dd>Added in version 3.18.  <p>Returns the list if it is the normal link step, an empty list otherwise. This expression is mainly useful when a device link step is also involved (see <b>$&lt;DEVICE_LINK:list&gt;</b> generator expression). This expression can only be used to specify link options.</p> </dd>
</dl><h3>Linker ID and Frontend-Variant</h3>
<p>See also the <b>CMAKE_&lt;LANG&gt;_COMPILER_LINKER_ID</b> &lt;#variable:CMAKE_&lt;LANG&gt;_COMPILER_LINKER_ID&gt; and <b>CMAKE_&lt;LANG&gt;_COMPILER_LINKER_FRONTEND_VARIANT</b> &lt;#variable:CMAKE_&lt;LANG&gt;_COMPILER_LINKER_FRONTEND_VARIANT&gt; variables, which are closely related to most of the expressions in this sub-section.</p> <dl> 
<dt><b>$&lt;C_COMPILER_LINKER_ID&gt;</b></dt> 
<dd>Added in version 4.2.  <p>CMake's linker id of the C linker used.</p> </dd>
</dl><dl> 
<dt><b>$&lt;C_COMPILER_LINKER_ID:linker_ids&gt;</b></dt> 
<dd>Added in version 4.2.  <p>where <b>linker_ids</b> is a comma-separated list. <b>1</b> if CMake's linker id of the C linker matches any one of the entries in <b>linker_ids</b>, otherwise <b>0</b>.</p> </dd>
</dl><dl> 
<dt><b>$&lt;CXX_COMPILER_LINKER_ID&gt;</b></dt> 
<dd>Added in version 4.2.  <p>CMake's linker id of the C++ linker used.</p> </dd>
</dl><dl> 
<dt><b>$&lt;CXX_COMPILER_LINKER_ID:linker_ids&gt;</b></dt> 
<dd>Added in version 4.2.  <p>where <b>linker_ids</b> is a comma-separated list. <b>1</b> if CMake's linker id of the C++ linker matches any one of the entries in <b>linker_ids</b>, otherwise <b>0</b>.</p> </dd>
</dl><dl> 
<dt><b>$&lt;CUDA_COMPILER_LINKER_ID&gt;</b></dt> 
<dd>Added in version 4.2.  <p>CMake's linker id of the CUDA linker used.</p> </dd>
</dl><dl> 
<dt><b>$&lt;CUDA_COMPILER_LINKER_ID:linker_ids&gt;</b></dt> 
<dd>Added in version 4.2.  <p>where <b>linker_ids</b> is a comma-separated list. <b>1</b> if CMake's linker id of the CUDA linker matches any one of the entries in <b>linker_ids</b>, otherwise <b>0</b>.</p> </dd>
</dl><dl> 
<dt><b>$&lt;OBJC_COMPILER_LINKER_ID&gt;</b></dt> 
<dd>Added in version 4.2.  <p>CMake's linker id of the Objective-C linker used.</p> </dd>
</dl><dl> 
<dt><b>$&lt;OBJC_COMPILER_LINKER_ID:linker_ids&gt;</b></dt> 
<dd>Added in version 4.2.  <p>where <b>linker_ids</b> is a comma-separated list. <b>1</b> if CMake's linker id of the Objective-C linker matches any one of the entries in <b>linker_ids</b>, otherwise <b>0</b>.</p> </dd>
</dl><dl> 
<dt><b>$&lt;OBJCXX_COMPILER_LINKER_ID&gt;</b></dt> 
<dd>Added in version 4.2.  <p>CMake's linker id of the Objective-C++ linker used.</p> </dd>
</dl><dl> 
<dt><b>$&lt;OBJCXX_COMPILER_LINKER_ID:linker_ids&gt;</b></dt> 
<dd>Added in version 4.2.  <p>where <b>linker_ids</b> is a comma-separated list. <b>1</b> if CMake's linker id of the Objective-C++ linker matches any one of the entries in <b>linker_ids</b>, otherwise <b>0</b>.</p> </dd>
</dl><dl> 
<dt><b>$&lt;Fortran_COMPILER_LINKER_ID&gt;</b></dt> 
<dd>Added in version 4.2.  <p>CMake's linker id of the Fortran linker used.</p> </dd>
</dl><dl> 
<dt><b>$&lt;Fortran_COMPILER_LINKER_ID:linker_ids&gt;</b></dt> 
<dd>Added in version 4.2.  <p>where <b>linker_ids</b> is a comma-separated list. <b>1</b> if CMake's linker id of the Fortran linker matches any one of the entries in <b>linker_ids</b>, otherwise <b>0</b>.</p> </dd>
</dl><dl> 
<dt><b>$&lt;HIP_COMPILER_LINKER_ID&gt;</b></dt> 
<dd>Added in version 4.2.  <p>CMake's linker id of the HIP linker used.</p> </dd>
</dl><dl> 
<dt><b>$&lt;HIP_COMPILER_LINKER_ID:linker_ids&gt;</b></dt> 
<dd>Added in version 4.2.  <p>where <b>linker_ids</b> is a comma-separated list. <b>1</b> if CMake's linker id of the HIP linker matches any one of the entries in <b>linker_ids</b>, otherwise <b>0</b>.</p> </dd>
</dl><dl> 
<dt><b>$&lt;C_COMPILER_LINKER_FRONTEND_VARIANT&gt;</b></dt> 
<dd>Added in version 4.2.  <p>CMake's linker frontend variant of the C linker used.</p> </dd>
</dl><dl> 
<dt><b>$&lt;C_COMPILER_LINKER_FRONTEND_VARIANT:variant_ids&gt;</b></dt> 
<dd>Added in version 4.2.  <p>where <b>variant_ids</b> is a comma-separated list. <b>1</b> if CMake's linker frontend variant of the C linker matches any one of the entries in <b>variant_ids</b>, otherwise <b>0</b>.</p> </dd>
</dl><dl> 
<dt><b>$&lt;CXX_COMPILER_LINKER_FRONTEND_VARIANT&gt;</b></dt> 
<dd>Added in version 4.2.  <p>CMake's linker frontend variant of the C++ linker used.</p> </dd>
</dl><dl> 
<dt><b>$&lt;CXX_COMPILER_LINKER_FRONTEND_VARIANT:variant_ids&gt;</b></dt> 
<dd>Added in version 4.2.  <p>where <b>variant_ids</b> is a comma-separated list. <b>1</b> if CMake's linker frontend variant of the C++ linker matches any one of the entries in <b>variant_ids</b>, otherwise <b>0</b>.</p> </dd>
</dl><dl> 
<dt><b>$&lt;CUDA_COMPILER_LINKER_FRONTEND_VARIANT&gt;</b></dt> 
<dd>Added in version 4.2.  <p>CMake's linker frontend variant of the CUDA linker used.</p> </dd>
</dl><dl> 
<dt><b>$&lt;CUDA_COMPILER_LINKER_FRONTEND_VARIANT:variant_ids&gt;</b></dt> 
<dd>Added in version 4.2.  <p>where <b>variant_ids</b> is a comma-separated list. <b>1</b> if CMake's linker frontend variant of the CUDA linker matches any one of the entries in <b>variant_ids</b>, otherwise <b>0</b>.</p> </dd>
</dl><dl> 
<dt><b>$&lt;OBJC_COMPILER_LINKER_FRONTEND_VARIANT&gt;</b></dt> 
<dd>Added in version 4.2.  <p>CMake's linker frontend variant of the Objective-C linker used.</p> </dd>
</dl><dl> 
<dt><b>$&lt;OBJC_COMPILER_LINKER_FRONTEND_VARIANT:variant_ids&gt;</b></dt> 
<dd>Added in version 4.2.  <p>where <b>variant_ids</b> is a comma-separated list. <b>1</b> if CMake's linker frontend variant of the Objective-C linker matches any one of the entries in <b>variant_ids</b>, otherwise <b>0</b>.</p> </dd>
</dl><dl> 
<dt><b>$&lt;OBJCXX_COMPILER_LINKER_FRONTEND_VARIANT&gt;</b></dt> 
<dd>Added in version 4.2.  <p>CMake's linker frontend variant of the Objective-C++ linker used.</p> </dd>
</dl><dl> 
<dt><b>$&lt;OBJCXX_COMPILER_LINKER_FRONTEND_VARIANT:variant_ids&gt;</b></dt> 
<dd>Added in version 4.2.  <p>where <b>variant_ids</b> is a comma-separated list. <b>1</b> if CMake's linker frontend variant of the Objective-C++ linker matches any one of the entries in <b>variant_ids</b>, otherwise <b>0</b>.</p> </dd>
</dl><dl> 
<dt><b>$&lt;Fortran_COMPILER_LINKER_FRONTEND_VARIANT&gt;</b></dt> 
<dd>Added in version 4.2.  <p>CMake's linker frontend variant of the Fortran linker used.</p> </dd>
</dl><dl> 
<dt><b>$&lt;Fortran_COMPILER_LINKER_FRONTEND_VARIANT:variant_ids&gt;</b></dt> 
<dd>Added in version 4.2.  <p>where <b>variant_ids</b> is a comma-separated list. <b>1</b> if CMake's linker frontend variant of the Fortran linker matches any one of the entries in <b>variant_ids</b>, otherwise <b>0</b>.</p> </dd>
</dl><dl> 
<dt><b>$&lt;HIP_COMPILER_LINKER_FRONTEND_VARIANT&gt;</b></dt> 
<dd>Added in version 4.2.  <p>CMake's linker frontend variant of the HIP linker used.</p> </dd>
</dl><dl> 
<dt><b>$&lt;HIP_COMPILER_LINKER_FRONTEND_VARIANT:variant_ids&gt;</b></dt> 
<dd>Added in version 4.2.  <p>where <b>variant_ids</b> is a comma-separated list. <b>1</b> if CMake's linker frontend variant of the HIP linker matches any one of the entries in <b>variant_ids</b>, otherwise <b>0</b>.</p> </dd>
</dl><h3>Source-Dependent Expressions</h3>
<p>The source file, as specified in the following expressions, can be nonexistent on the file system (i.e. generated file) but must be known from CMake. A source file becomes known from CMake if it is part of some target (library or executable) or when a source file property is defined. Moreover, this information is specific to the directory where the declaration occurred.</p>
<p>For example, these generator expressions enable to offer a uniform behavior, for the <b>add_custom_command()</b> &lt;#command:add_custom_command&gt; and <b>add_custom_target()</b> &lt;#command:add_custom_target&gt; commands, regarding the source properties:</p> 
<pre>function(custom_add_library target)
  unset(sources)
  foreach(source IN LISTS ARGN)
    add_custom_command(
      OUTPUT ${CMAKE_CURRENT_BINARY_DIR}/${source}.bin
      COMMAND my-compiler -o ${CMAKE_CURRENT_BINARY_DIR}/${source}.bin
                          &quot;$&lt;$&lt;SOURCE_EXISTS:${source}&gt;:$&lt;SOURCE_PROPERTY:${source},COMPILE_OPTIONS&gt;&gt;&quot;
                          ${source})
    list(APPEND sources ${CMAKE_CURRENT_BINARY_DIR}/${source}.bin)
  endforeach()
  add_custom_target(${target}
                    DEPENDS ${sources})
endfunction()
custom_add_library(my-lib file1.x file2.x file3.x)
set_property(SOURCE file1.x PROPERTY COMPILE_OPTIONS -X)
set_property(SOURCE file2.x PROPERTY COMPILE_OPTIONS -Y)
</pre>
<h3>Source Meta-Data</h3>
<p>These expressions look up information about a source file.</p> <dl> 
<dt><b>$&lt;SOURCE_EXISTS:src[,(DIRECTORY:dir|TARGET_DIRECTORY:tgt)]&gt;</b></dt> 
<dd>Added in version 4.3.  <p><b>1</b> if <b>src</b> exists as a CMake source file, else <b>0</b>. By default, the source file is searched in the scope of the current source directory or the directory of the consuming target.</p> <p>Directory scope can be overridden with one of the following sub-options:</p> </dd>
</dl> <dl> 
<dt><b><b>DIRECTORY:dir</b></b></dt> 
<dd>The source file will be searched in the <b>dir</b> directory's scope. CMake must know about the directory, either by having added it through a call to <b>add_subdirectory()</b> &lt;#command:add_subdirectory&gt; or <b>dir</b> being the top level directory. Relative paths are treated as relative to the current source directory.</dd> 
<dt><b><b>TARGET_DIRECTORY:target</b></b></dt> 
<dd>The source file will be searched in the directory scope in which <b>target</b> was created (<b>target</b> must therefore exist).</dd>
</dl>
<h3>Source Properties</h3>
<p>These expressions look up the values of source file properties &lt;#source-file-properties&gt;.</p> <dl> 
<dt><b>$&lt;SOURCE_PROPERTY:src[,(DIRECTORY:dir|TARGET_DIRECTORY:target)],prop&gt;</b></dt> 
<dd>Added in version 4.3.  <p>Value of the property <b>prop</b> on the source file <b>src</b>, or empty if the property is not set. An error will be raised if the source file is not known by CMake. By default, the source file's property will be read from the current source directory's scope or the directory of the consuming target.</p> <p>Directory scope can be overridden with one of the following sub-options:</p> </dd>
</dl> <dl> 
<dt><b><b>DIRECTORY:dir</b></b></dt> 
<dd>The source file property will be read from the <b>dir</b> directory's scope. CMake must know about the directory, either by having added it through a call to <b>add_subdirectory()</b> &lt;#command:add_subdirectory&gt; or <b>dir</b> being the top level directory. Relative paths are treated as relative to the current source directory.</dd> 
<dt><b><b>TARGET_DIRECTORY:target</b></b></dt> 
<dd>The source file property will be read from the directory scope in which <b>target</b> was created (<b>target</b> must therefore exist).</dd>
</dl>
<h3>FileSet-Dependent Expressions</h3> <h3>FileSet Meta-Data</h3>
<p>These expressions look up information about a file set.</p> <dl> 
<dt><b>$&lt;FILE_SET_EXISTS:fileset,TARGET:target&gt;</b></dt> 
<dd>Added in version 4.3.  <p><b>1</b> if the <b>fileset</b> exists as a CMake file set attached to the <b>target</b>, else <b>0</b>.</p> <p>The possible sub-options are:</p> </dd>
</dl> <dl> 
<dt><b><b>TARGET:target</b></b></dt> 
<dd>The target on which the file set depends.</dd>
</dl>
<h3>FileSet Properties</h3>
<p>These expressions look up the values of file set properties.</p> <dl> 
<dt><b>$&lt;FILE_SET_PROPERTY:fileset,TARGET:target,prop&gt;</b></dt> 
<dd>Added in version 4.3.  <p>Value of the property <b>prop</b> on the file set <b>fileset</b>, or empty if the property is not set. An error will be raised if the file set is not known by CMake.</p> <p>The possible sub-options are:</p> </dd>
</dl> <dl> 
<dt><b><b>TARGET:target</b></b></dt> 
<dd>The target on which the file set depends.</dd>
</dl>
<h3>Target-Dependent Expressions</h3> <h3>Target Meta-Data</h3>
<p>These expressions look up information about a target.</p> <dl> 
<dt><b>$&lt;TARGET_EXISTS:tgt&gt;</b></dt> 
<dd>Added in version 3.12.  <p><b>1</b> if <b>tgt</b> exists as a CMake target, else <b>0</b>.</p> </dd>
</dl><dl> 
<dt><b>$&lt;TARGET_NAME_IF_EXISTS:tgt&gt;</b></dt> 
<dd>Added in version 3.12.  <p>The target name <b>tgt</b> if the target exists, an empty string otherwise.</p> <p>Note that <b>tgt</b> is not added as a dependency of the target this expression is evaluated on.</p> </dd>
</dl><dl> 
<dt><b>$&lt;TARGET_NAME:tgt&gt;</b></dt> 
<dd>The target name <b>tgt</b> as written. This marks <b>tgt</b> as being the name of a target inside a larger expression, which is required if exporting targets to multiple dependent export sets. The <b>tgt</b> text must be a literal name of a target; it may not contain generator expressions. The target does not have to exist.</dd>
</dl><dl> 
<dt><b>$&lt;TARGET_POLICY:policy&gt;</b></dt> 
<dd><b>1</b> if the <b>policy</b> was <b>NEW</b> when the 'head' target was created, else <b>0</b>. If the <b>policy</b> was not set, the warning message for the policy will be emitted. This generator expression only works for a subset of policies.</dd>
</dl><h3>Target Properties</h3>
<p>These expressions look up the values of target properties &lt;#target-properties&gt;.</p> <dl> 
<dt><b>$&lt;TARGET_PROPERTY:tgt,prop&gt;</b></dt> 
<dd>Value of the property <b>prop</b> on the target <b>tgt</b>, or empty if the property is not set. <p>Note that <b>tgt</b> is not added as a dependency of the target this expression is evaluated on.</p> <p>Changed in version 3.26: When encountered during evaluation of Target Usage Requirements &lt;#target-usage-requirements&gt;, typically in an <b>INTERFACE_*</b> target property, lookup of the <b>tgt</b> name occurs in the directory of the target specifying the requirement, rather than the directory of the consuming target for which the expression is being evaluated.</p>  </dd>
</dl><dl> 
<dt><b>$&lt;TARGET_PROPERTY:prop&gt;</b></dt> 
<dd>Value of the property <b>prop</b> on the target for which the expression is being evaluated, or empty if the property is not set. Note that for generator expressions in Target Usage Requirements &lt;#target-usage-requirements&gt; this is the consuming target rather than the target specifying the requirement.</dd>
</dl><p>The expressions have special evaluation rules for some properties:</p> <dl> 
<dt><b>Target Build Specification Properties &lt;#target-build-specification&gt;</b></dt> 
<dd>These evaluate as a semicolon-separated list &lt;#cmake-language-lists&gt; representing the union of the value on the target itself with the values of the corresponding Target Usage Requirements &lt;#target-usage-requirements&gt; on targets named by the target's <b>LINK_LIBRARIES</b> &lt;#prop_tgt:LINK_LIBRARIES&gt;:</dd>
</dl> <ul> <li>For Target Compile Properties &lt;#target-compile-properties&gt;, evaluation of corresponding usage requirements is transitive over the closure of the linked targets' <b>INTERFACE_LINK_LIBRARIES</b> &lt;#prop_tgt:INTERFACE_LINK_LIBRARIES&gt; <i>excluding</i> entries guarded by the <b>LINK_ONLY</b> generator expression.</li> <li>For Target Link Properties &lt;#target-link-properties&gt;, evaluation of corresponding usage requirements is transitive over the closure of the linked targets' <b>INTERFACE_LINK_LIBRARIES</b> &lt;#prop_tgt:INTERFACE_LINK_LIBRARIES&gt; <i>including</i> entries guarded by the <b>LINK_ONLY</b> generator expression. See policy <b>CMP0166</b> &lt;#policy:CMP0166&gt;.</li>
</ul>
<p>Changed in version 4.1: Evaluation of <b>LINK_LIBRARIES</b> &lt;#prop_tgt:LINK_LIBRARIES&gt; itself is now transitive. See policy <b>CMP0189</b> &lt;#policy:CMP0189&gt;.</p>

<dl> 
<dt><b>Target Usage Requirement Properties &lt;#target-usage-requirements&gt;</b></dt> 
<dd>These evaluate as a semicolon-separated list &lt;#cmake-language-lists&gt; representing the union of the value on the target itself with the values of the same properties on targets named by the target's <b>INTERFACE_LINK_LIBRARIES</b> &lt;#prop_tgt:INTERFACE_LINK_LIBRARIES&gt;:</dd>
</dl> <ul> <li>For Transitive Compile Properties &lt;#transitive-compile-properties&gt;, evaluation is transitive over the closure of the target's <b>INTERFACE_LINK_LIBRARIES</b> &lt;#prop_tgt:INTERFACE_LINK_LIBRARIES&gt; <i>excluding</i> entries guarded by the <b>LINK_ONLY</b> generator expression.</li> <li>For Transitive Link Properties &lt;#transitive-link-properties&gt;, evaluation is transitive over the closure of the target's <b>INTERFACE_LINK_LIBRARIES</b> &lt;#prop_tgt:INTERFACE_LINK_LIBRARIES&gt; <i>including</i> entries guarded by the <b>LINK_ONLY</b> generator expression. See policy <b>CMP0166</b> &lt;#policy:CMP0166&gt;.</li>
</ul>
<p>Changed in version 4.1: Evaluation of <b>INTERFACE_LINK_LIBRARIES</b> &lt;#prop_tgt:INTERFACE_LINK_LIBRARIES&gt; itself is now transitive. See policy <b>CMP0189</b> &lt;#policy:CMP0189&gt;.</p>

<dl> 
<dt><b>Custom Transitive Properties &lt;#custom-transitive-properties&gt;</b></dt> 
<dd>Added in version 3.30.  <p>These are processed during evaluation as follows:</p> </dd>
</dl> <dl> 
<dt>•</dt> 
<dd>Evaluation of <b>$&lt;TARGET_PROPERTY:tgt,PROP&gt;</b> for some property <b>PROP</b>, named without an <b>INTERFACE_</b> prefix, checks the <b>TRANSITIVE_COMPILE_PROPERTIES</b> &lt;#prop_tgt:TRANSITIVE_COMPILE_PROPERTIES&gt; and <b>TRANSITIVE_LINK_PROPERTIES</b> &lt;#prop_tgt:TRANSITIVE_LINK_PROPERTIES&gt; properties on target <b>tgt</b>, on targets named by its <b>LINK_LIBRARIES</b> &lt;#prop_tgt:LINK_LIBRARIES&gt;, and on the transitive closure of targets named by the linked targets' <b>INTERFACE_LINK_LIBRARIES</b> &lt;#prop_tgt:INTERFACE_LINK_LIBRARIES&gt;. <p>If <b>PROP</b> is listed by one of those properties, then it evaluates as a semicolon-separated list &lt;#cmake-language-lists&gt; representing the union of the value on the target itself with the values of the corresponding <b>INTERFACE_PROP</b> on targets named by the target's <b>LINK_LIBRARIES</b> &lt;#prop_tgt:LINK_LIBRARIES&gt;:</p> </dd>
</dl> <ul> <li>If <b>PROP</b> is named by <b>TRANSITIVE_COMPILE_PROPERTIES</b> &lt;#prop_tgt:TRANSITIVE_COMPILE_PROPERTIES&gt;, evaluation of the corresponding <b>INTERFACE_PROP</b> is transitive over the closure of the linked targets' <b>INTERFACE_LINK_LIBRARIES</b> &lt;#prop_tgt:INTERFACE_LINK_LIBRARIES&gt;, excluding entries guarded by the <b>LINK_ONLY</b> generator expression.</li> <li>If <b>PROP</b> is named by <b>TRANSITIVE_LINK_PROPERTIES</b> &lt;#prop_tgt:TRANSITIVE_LINK_PROPERTIES&gt;, evaluation of the corresponding <b>INTERFACE_PROP</b> is transitive over the closure of the linked targets' <b>INTERFACE_LINK_LIBRARIES</b> &lt;#prop_tgt:INTERFACE_LINK_LIBRARIES&gt;, including entries guarded by the <b>LINK_ONLY</b> generator expression.</li>
</ul>
<dl> 
<dt>•</dt> 
<dd>Evaluation of <b>$&lt;TARGET_PROPERTY:tgt,INTERFACE_PROP&gt;</b> for some property <b>INTERFACE_PROP</b>, named with an <b>INTERFACE_</b> prefix, checks the <b>TRANSITIVE_COMPILE_PROPERTIES</b> &lt;#prop_tgt:TRANSITIVE_COMPILE_PROPERTIES&gt; and <b>TRANSITIVE_LINK_PROPERTIES</b> &lt;#prop_tgt:TRANSITIVE_LINK_PROPERTIES&gt; properties on target <b>tgt</b>, and on the transitive closure of targets named by its <b>INTERFACE_LINK_LIBRARIES</b> &lt;#prop_tgt:INTERFACE_LINK_LIBRARIES&gt;. <p>If the corresponding <b>PROP</b> is listed by one of those properties, then <b>INTERFACE_PROP</b> evaluates as a semicolon-separated list &lt;#cmake-language-lists&gt; representing the union of the value on the target itself with the value of the same property on targets named by the target's <b>INTERFACE_LINK_LIBRARIES</b> &lt;#prop_tgt:INTERFACE_LINK_LIBRARIES&gt;:</p> </dd>
</dl> <ul> <li>If <b>PROP</b> is named by <b>TRANSITIVE_COMPILE_PROPERTIES</b> &lt;#prop_tgt:TRANSITIVE_COMPILE_PROPERTIES&gt;, evaluation of the corresponding <b>INTERFACE_PROP</b> is transitive over the closure of the target's <b>INTERFACE_LINK_LIBRARIES</b> &lt;#prop_tgt:INTERFACE_LINK_LIBRARIES&gt;, excluding entries guarded by the <b>LINK_ONLY</b> generator expression.</li> <li>If <b>PROP</b> is named by <b>TRANSITIVE_LINK_PROPERTIES</b> &lt;#prop_tgt:TRANSITIVE_LINK_PROPERTIES&gt;, evaluation of the corresponding <b>INTERFACE_PROP</b> is transitive over the closure of the target's <b>INTERFACE_LINK_LIBRARIES</b> &lt;#prop_tgt:INTERFACE_LINK_LIBRARIES&gt;, including entries guarded by the <b>LINK_ONLY</b> generator expression.</li>
</ul>
<p>If a <b>PROP</b> is named by both <b>TRANSITIVE_COMPILE_PROPERTIES</b> &lt;#prop_tgt:TRANSITIVE_COMPILE_PROPERTIES&gt; and <b>TRANSITIVE_LINK_PROPERTIES</b> &lt;#prop_tgt:TRANSITIVE_LINK_PROPERTIES&gt;, the latter takes precedence.</p>
<dl> 
<dt><b>Compatible Interface Properties &lt;#compatible-interface-properties&gt;</b></dt> 
<dd>These evaluate as a single value combined from the target itself, from targets named by the target's <b>LINK_LIBRARIES</b> &lt;#prop_tgt:LINK_LIBRARIES&gt;, and from the transitive closure of the linked targets' <b>INTERFACE_LINK_LIBRARIES</b> &lt;#prop_tgt:INTERFACE_LINK_LIBRARIES&gt;. Values of a compatible interface property from multiple targets combine based on the type of compatibility required by the <b>COMPATIBLE_INTERFACE_*</b> property defining it.</dd>
</dl><h3>Target Artifacts</h3>
<p>These expressions look up information about artifacts associated with a given target <b>tgt</b>. Unless otherwise stated, this can be any runtime artifact, namely:</p> <ul> <li>An executable target created by <b>add_executable()</b> &lt;#command:add_executable&gt;.</li> <li>A shared library target (<b>.so</b>, <b>.dll</b> but not their <b>.lib</b> import library) created by <b>add_library()</b> &lt;#command:add_library&gt;.</li> <li>A static library target created by <b>add_library()</b> &lt;#command:add_library&gt;.</li>
</ul><p>In the following, the phrase &quot;the <b>tgt</b> filename&quot; means the name of the <b>tgt</b> binary file. This has to be distinguished from the phrase &quot;the target name&quot;, which is just the string <b>tgt</b>.</p> <dl> 
<dt><b>$&lt;TARGET_FILE:tgt&gt;</b></dt> 
<dd>Full path to the <b>tgt</b> binary file. <p>Note that <b>tgt</b> is not added as a dependency of the target this expression is evaluated on, unless the expression is being used in <b>add_custom_command()</b> &lt;#command:add_custom_command&gt; or <b>add_custom_target()</b> &lt;#command:add_custom_target&gt;.</p> </dd>
</dl><dl> 
<dt><b>$&lt;TARGET_FILE_BASE_NAME:tgt[,POSTFIX:(INCLUDE|EXCLUDE)]&gt;</b></dt> 
<dd>Added in version 3.15.  <p>Added in version 4.2: The <b>POSTFIX</b> option can be used to control the inclusion or not of the <b>&lt;CONFIG&gt;_POSTFIX</b> &lt;#prop_tgt:&lt;CONFIG&gt;_POSTFIX&gt; target property value as part of the base name. The default is <b>POSTFIX:INCLUDE</b>.</p>  <p>Base name of <b>tgt</b>, i.e. <b>$&lt;TARGET_FILE_NAME:tgt&gt;</b> without prefix and suffix and, optionally, postfix. For example, if the <b>tgt</b> filename is <b>libbase_postfix.so</b>, the base name is:</p> </dd>
</dl> <ul> <li><b>base_postfix</b> for <b>$&lt;TARGET_FILE_BASE_NAME:tgt&gt;</b> or <b>$&lt;TARGET_FILE_BASE_NAME:tgt,POSTFIX:INCLUDE&gt;</b>.</li> <li><b>base</b> for <b>$&lt;TARGET_FILE_BASE_NAME:tgt,POSTFIX:EXCLUDE&gt;</b>.</li>
</ul>
<p>See also the <b>OUTPUT_NAME</b> &lt;#prop_tgt:OUTPUT_NAME&gt;, <b>ARCHIVE_OUTPUT_NAME</b> &lt;#prop_tgt:ARCHIVE_OUTPUT_NAME&gt;, <b>LIBRARY_OUTPUT_NAME</b> &lt;#prop_tgt:LIBRARY_OUTPUT_NAME&gt; and <b>RUNTIME_OUTPUT_NAME</b> &lt;#prop_tgt:RUNTIME_OUTPUT_NAME&gt; target properties, their configuration-specific variants <b>OUTPUT_NAME_&lt;CONFIG&gt;</b> &lt;#prop_tgt:OUTPUT_NAME_&lt;CONFIG&gt;&gt;, <b>ARCHIVE_OUTPUT_NAME_&lt;CONFIG&gt;</b> &lt;#prop_tgt:ARCHIVE_OUTPUT_NAME_&lt;CONFIG&gt;&gt;, <b>LIBRARY_OUTPUT_NAME_&lt;CONFIG&gt;</b> &lt;#prop_tgt:LIBRARY_OUTPUT_NAME_&lt;CONFIG&gt;&gt; and <b>RUNTIME_OUTPUT_NAME_&lt;CONFIG&gt;</b> &lt;#prop_tgt:RUNTIME_OUTPUT_NAME_&lt;CONFIG&gt;&gt;, and the <b>&lt;CONFIG&gt;_POSTFIX</b> &lt;#prop_tgt:&lt;CONFIG&gt;_POSTFIX&gt; and <b>DEBUG_POSTFIX</b> &lt;#prop_tgt:DEBUG_POSTFIX&gt; target properties.</p>
<p>Note that <b>tgt</b> is not added as a dependency of the target this expression is evaluated on.</p><dl> 
<dt><b>$&lt;TARGET_FILE_PREFIX:tgt&gt;</b></dt> 
<dd>Added in version 3.15.  <p>Prefix of the <b>tgt</b> filename (such as <b>lib</b>).</p> <p>See also the <b>PREFIX</b> &lt;#prop_tgt:PREFIX&gt; target property.</p> <p>Note that <b>tgt</b> is not added as a dependency of the target this expression is evaluated on.</p> </dd>
</dl><dl> 
<dt><b>$&lt;TARGET_FILE_SUFFIX:tgt&gt;</b></dt> 
<dd>Added in version 3.15.  <p>Suffix of the <b>tgt</b> filename (extension such as <b>.so</b> or <b>.exe</b>).</p> <p>See also the <b>SUFFIX</b> &lt;#prop_tgt:SUFFIX&gt; target property.</p> <p>Note that <b>tgt</b> is not added as a dependency of the target this expression is evaluated on.</p> </dd>
</dl><dl> 
<dt><b>$&lt;TARGET_FILE_NAME:tgt&gt;</b></dt> 
<dd>The <b>tgt</b> filename. <p>Note that <b>tgt</b> is not added as a dependency of the target this expression is evaluated on (see policy <b>CMP0112</b> &lt;#policy:CMP0112&gt;).</p> </dd>
</dl><dl> 
<dt><b>$&lt;TARGET_FILE_DIR:tgt&gt;</b></dt> 
<dd>Directory of the <b>tgt</b> binary file. <p>Note that <b>tgt</b> is not added as a dependency of the target this expression is evaluated on (see policy <b>CMP0112</b> &lt;#policy:CMP0112&gt;).</p> </dd>
</dl><dl> 
<dt><b>$&lt;TARGET_IMPORT_FILE:tgt&gt;</b></dt> 
<dd>Added in version 3.27.  <p>Full path to the linker import file. On DLL platforms, it would be the <b>.lib</b> file. For executables on AIX, and for shared libraries on macOS, it could be, respectively, the <b>.imp</b> or <b>.tbd</b> import file, depending on the value of the <b>ENABLE_EXPORTS</b> &lt;#prop_tgt:ENABLE_EXPORTS&gt; property.</p> <p>This expands to an empty string when there is no import file associated with the target.</p> </dd>
</dl><dl> 
<dt><b>$&lt;TARGET_IMPORT_FILE_BASE_NAME:tgt[,POSTFIX:(INCLUDE|EXCLUDE)]&gt;</b></dt> 
<dd>Added in version 3.27.  <p>Added in version 4.2: The <b>POSTFIX</b> option can be used to control the inclusion or not of the <b>&lt;CONFIG&gt;_POSTFIX</b> &lt;#prop_tgt:&lt;CONFIG&gt;_POSTFIX&gt; target property value as part of the base name. The default is <b>POSTFIX:INCLUDE</b>.</p>  <p>Base name of the linker import file of the target <b>tgt</b> without prefix or suffix and, optionally, postfix. For example, if the target file name is <b>libbase_postfix.tbd</b>, the base name is:</p> </dd>
</dl> <ul> <li><b>base_postfix</b> for <b>$&lt;TARGET_IMPORT_FILE_BASE_NAME:tgt&gt;</b> or <b>$&lt;TARGET_IMPORT_FILE_BASE_NAME:tgt,POSTFIX:INCLUDE&gt;</b>.</li> <li><b>base</b> for <b>$&lt;TARGET_IMPORT_FILE_BASE_NAME:tgt,POSTFIX:EXCLUDE&gt;</b>.</li>
</ul>
<p>See also the <b>OUTPUT_NAME</b> &lt;#prop_tgt:OUTPUT_NAME&gt; and <b>ARCHIVE_OUTPUT_NAME</b> &lt;#prop_tgt:ARCHIVE_OUTPUT_NAME&gt; target properties, their configuration-specific variants <b>OUTPUT_NAME_&lt;CONFIG&gt;</b> &lt;#prop_tgt:OUTPUT_NAME_&lt;CONFIG&gt;&gt; and <b>ARCHIVE_OUTPUT_NAME_&lt;CONFIG&gt;</b> &lt;#prop_tgt:ARCHIVE_OUTPUT_NAME_&lt;CONFIG&gt;&gt;, and the <b>&lt;CONFIG&gt;_POSTFIX</b> &lt;#prop_tgt:&lt;CONFIG&gt;_POSTFIX&gt; and <b>DEBUG_POSTFIX</b> &lt;#prop_tgt:DEBUG_POSTFIX&gt; target properties.</p>
<p>Note that <b>tgt</b> is not added as a dependency of the target this expression is evaluated on.</p><dl> 
<dt><b>$&lt;TARGET_IMPORT_FILE_PREFIX:tgt&gt;</b></dt> 
<dd>Added in version 3.27.  <p>Prefix of the import file of the target <b>tgt</b>.</p> <p>See also the <b>IMPORT_PREFIX</b> &lt;#prop_tgt:IMPORT_PREFIX&gt; target property.</p> <p>Note that <b>tgt</b> is not added as a dependency of the target this expression is evaluated on.</p> </dd>
</dl><dl> 
<dt><b>$&lt;TARGET_IMPORT_FILE_SUFFIX:tgt&gt;</b></dt> 
<dd>Added in version 3.27.  <p>Suffix of the import file of the target <b>tgt</b>.</p> <p>The suffix corresponds to the file extension (such as <b>.lib</b> or <b>.tbd</b>).</p> <p>See also the <b>IMPORT_SUFFIX</b> &lt;#prop_tgt:IMPORT_SUFFIX&gt; target property.</p> <p>Note that <b>tgt</b> is not added as a dependency of the target this expression is evaluated on.</p> </dd>
</dl><dl> 
<dt><b>$&lt;TARGET_IMPORT_FILE_NAME:tgt&gt;</b></dt> 
<dd>Added in version 3.27.  <p>Name of the import file of the target <b>tgt</b>.</p> <p>Note that <b>tgt</b> is not added as a dependency of the target this expression is evaluated on.</p> </dd>
</dl><dl> 
<dt><b>$&lt;TARGET_IMPORT_FILE_DIR:tgt&gt;</b></dt> 
<dd>Added in version 3.27.  <p>Directory of the import file of the target <b>tgt</b>.</p> <p>Note that <b>tgt</b> is not added as a dependency of the target this expression is evaluated on.</p> </dd>
</dl><dl> 
<dt><b>$&lt;TARGET_LINKER_FILE:tgt&gt;</b></dt> 
<dd>File used when linking to the <b>tgt</b> target. This will usually be the library that <b>tgt</b> represents (<b>.a</b>, <b>.lib</b>, <b>.so</b>), but for a shared library on DLL platforms, it would be the <b>.lib</b> import library associated with the DLL. <p>Added in version 3.27: On macOS, it could be the <b>.tbd</b> import file associated with the shared library, depending on the value of the <b>ENABLE_EXPORTS</b> &lt;#prop_tgt:ENABLE_EXPORTS&gt; property.</p>  <p>This generator expression is equivalent to <b>$&lt;TARGET_LINKER_LIBRARY_FILE&gt;</b> or <b>$&lt;TARGET_LINKER_IMPORT_FILE&gt;</b> generator expressions, depending on the characteristics of the target and the platform.</p> </dd>
</dl><dl> 
<dt><b>$&lt;TARGET_LINKER_FILE_BASE_NAME:tgt[,POSTFIX:(INCLUDE|EXCLUDE)]&gt;</b></dt> 
<dd>Added in version 3.15.  <p>Added in version 4.2: The <b>POSTFIX</b> option can be used to control the inclusion or not of the <b>&lt;CONFIG&gt;_POSTFIX</b> &lt;#prop_tgt:&lt;CONFIG&gt;_POSTFIX&gt; target property value as part of the base name. The default is <b>POSTFIX:INCLUDE</b>.</p>  <p>Base name of file used to link the target <b>tgt</b>, i.e. <b>$&lt;TARGET_LINKER_FILE_NAME:tgt&gt;</b> without prefix and suffix, and, optionally, postfix. For example, if the target file name is <b>libbase_postfix.a</b>, the base name is:</p> </dd>
</dl> <ul> <li><b>base_postfix</b> for <b>$&lt;TARGET_LINKER_FILE_BASE_NAME:tgt&gt;</b> or <b>$&lt;TARGET_LINKER_FILE_BASE_NAME:tgt,POSTFIX:INCLUDE&gt;</b>.</li> <li><b>base</b> for <b>$&lt;TARGET_LINKER_FILE_BASE_NAME:tgt,POSTFIX:EXCLUDE&gt;</b>.</li>
</ul>
<p>See also the <b>OUTPUT_NAME</b> &lt;#prop_tgt:OUTPUT_NAME&gt;, <b>ARCHIVE_OUTPUT_NAME</b> &lt;#prop_tgt:ARCHIVE_OUTPUT_NAME&gt;, and <b>LIBRARY_OUTPUT_NAME</b> &lt;#prop_tgt:LIBRARY_OUTPUT_NAME&gt; target properties, their configuration-specific variants <b>OUTPUT_NAME_&lt;CONFIG&gt;</b> &lt;#prop_tgt:OUTPUT_NAME_&lt;CONFIG&gt;&gt;, <b>ARCHIVE_OUTPUT_NAME_&lt;CONFIG&gt;</b> &lt;#prop_tgt:ARCHIVE_OUTPUT_NAME_&lt;CONFIG&gt;&gt; and <b>LIBRARY_OUTPUT_NAME_&lt;CONFIG&gt;</b> &lt;#prop_tgt:LIBRARY_OUTPUT_NAME_&lt;CONFIG&gt;&gt;, and the <b>&lt;CONFIG&gt;_POSTFIX</b> &lt;#prop_tgt:&lt;CONFIG&gt;_POSTFIX&gt; and <b>DEBUG_POSTFIX</b> &lt;#prop_tgt:DEBUG_POSTFIX&gt; target properties.</p>
<p>Note that <b>tgt</b> is not added as a dependency of the target this expression is evaluated on.</p><dl> 
<dt><b>$&lt;TARGET_LINKER_FILE_PREFIX:tgt&gt;</b></dt> 
<dd>Added in version 3.15.  <p>Prefix of file used to link target <b>tgt</b>.</p> <p>See also the <b>PREFIX</b> &lt;#prop_tgt:PREFIX&gt; and <b>IMPORT_PREFIX</b> &lt;#prop_tgt:IMPORT_PREFIX&gt; target properties.</p> <p>Note that <b>tgt</b> is not added as a dependency of the target this expression is evaluated on.</p> </dd>
</dl><dl> 
<dt><b>$&lt;TARGET_LINKER_FILE_SUFFIX:tgt&gt;</b></dt> 
<dd>Added in version 3.15.  <p>Suffix of file used to link where <b>tgt</b> is the name of a target.</p> <p>The suffix corresponds to the file extension (such as &quot;.so&quot; or &quot;.lib&quot;).</p> <p>See also the <b>SUFFIX</b> &lt;#prop_tgt:SUFFIX&gt; and <b>IMPORT_SUFFIX</b> &lt;#prop_tgt:IMPORT_SUFFIX&gt; target properties.</p> <p>Note that <b>tgt</b> is not added as a dependency of the target this expression is evaluated on.</p> </dd>
</dl><dl> 
<dt><b>$&lt;TARGET_LINKER_FILE_NAME:tgt&gt;</b></dt> 
<dd>Name of file used to link target <b>tgt</b>. <p>Note that <b>tgt</b> is not added as a dependency of the target this expression is evaluated on (see policy <b>CMP0112</b> &lt;#policy:CMP0112&gt;).</p> </dd>
</dl><dl> 
<dt><b>$&lt;TARGET_LINKER_FILE_DIR:tgt&gt;</b></dt> 
<dd>Directory of file used to link target <b>tgt</b>. <p>Note that <b>tgt</b> is not added as a dependency of the target this expression is evaluated on (see policy <b>CMP0112</b> &lt;#policy:CMP0112&gt;).</p> </dd>
</dl><dl> 
<dt><b>$&lt;TARGET_LINKER_LIBRARY_FILE:tgt&gt;</b></dt> 
<dd>Added in version 3.27.  <p>File used when linking o the <b>tgt</b> target is done using directly the library, and not an import file. This will usually be the library that <b>tgt</b> represents (<b>.a</b>, <b>.so</b>, <b>.dylib</b>). So, on DLL platforms, it will be an empty string.</p> </dd>
</dl><dl> 
<dt><b>$&lt;TARGET_LINKER_LIBRARY_FILE_BASE_NAME:tgt[,POSTFIX:(INCLUDE|EXCLUDE)]&gt;</b></dt> 
<dd>Added in version 3.27.  <p>Added in version 4.2: The <b>POSTFIX</b> option can be used to control the inclusion or not of the <b>&lt;CONFIG&gt;_POSTFIX</b> &lt;#prop_tgt:&lt;CONFIG&gt;_POSTFIX&gt; target property value as part of the base name. The default is <b>POSTFIX:INCLUDE</b>.</p>  <p>Base name of library file used to link the target <b>tgt</b>, i.e. <b>$&lt;TARGET_LINKER_LIBRARY_FILE_NAME:tgt&gt;</b> without prefix and suffix,and, optionally, postfix. For example, if the target file name is <b>libbase_postfix.a</b>, the base name is:</p> </dd>
</dl> <ul> <li><b>base_postfix</b> for <b>$&lt;TARGET_LINKER_LIBRARY_FILE_BASE_NAME:tgt&gt;</b> or <b>$&lt;TARGET_LINKER_LIBRARY_FILE_BASE_NAME:tgt,POSTFIX:INCLUDE&gt;</b>.</li> <li><b>base</b> for <b>$&lt;TARGET_LINKER_LIBRARY_FILE_BASE_NAME:tgt,POSTFIX:EXCLUDE&gt;</b>.</li>
</ul>
<p>See also the <b>OUTPUT_NAME</b> &lt;#prop_tgt:OUTPUT_NAME&gt;, <b>ARCHIVE_OUTPUT_NAME</b> &lt;#prop_tgt:ARCHIVE_OUTPUT_NAME&gt;, and <b>LIBRARY_OUTPUT_NAME</b> &lt;#prop_tgt:LIBRARY_OUTPUT_NAME&gt; target properties, their configuration-specific variants <b>OUTPUT_NAME_&lt;CONFIG&gt;</b> &lt;#prop_tgt:OUTPUT_NAME_&lt;CONFIG&gt;&gt;, <b>ARCHIVE_OUTPUT_NAME_&lt;CONFIG&gt;</b> &lt;#prop_tgt:ARCHIVE_OUTPUT_NAME_&lt;CONFIG&gt;&gt; and <b>LIBRARY_OUTPUT_NAME_&lt;CONFIG&gt;</b> &lt;#prop_tgt:LIBRARY_OUTPUT_NAME_&lt;CONFIG&gt;&gt;, and the <b>&lt;CONFIG&gt;_POSTFIX</b> &lt;#prop_tgt:&lt;CONFIG&gt;_POSTFIX&gt; and <b>DEBUG_POSTFIX</b> &lt;#prop_tgt:DEBUG_POSTFIX&gt; target properties.</p>
<p>Note that <b>tgt</b> is not added as a dependency of the target this expression is evaluated on.</p><dl> 
<dt><b>$&lt;TARGET_LINKER_LIBRARY_FILE_PREFIX:tgt&gt;</b></dt> 
<dd>Added in version 3.27.  <p>Prefix of the library file used to link target <b>tgt</b>.</p> <p>See also the <b>PREFIX</b> &lt;#prop_tgt:PREFIX&gt; target property.</p> <p>Note that <b>tgt</b> is not added as a dependency of the target this expression is evaluated on.</p> </dd>
</dl><dl> 
<dt><b>$&lt;TARGET_LINKER_LIBRARY_FILE_SUFFIX:tgt&gt;</b></dt> 
<dd>Added in version 3.27.  <p>Suffix of the library file used to link target <b>tgt</b>.</p> <p>The suffix corresponds to the file extension (such as &quot;.a&quot; or &quot;.dylib&quot;).</p> <p>See also the <b>SUFFIX</b> &lt;#prop_tgt:SUFFIX&gt; target property.</p> <p>Note that <b>tgt</b> is not added as a dependency of the target this expression is evaluated on.</p> </dd>
</dl><dl> 
<dt><b>$&lt;TARGET_LINKER_LIBRARY_FILE_NAME:tgt&gt;</b></dt> 
<dd>Added in version 3.27.  <p>Name of the library file used to link target <b>tgt</b>.</p> <p>Note that <b>tgt</b> is not added as a dependency of the target this expression is evaluated on.</p> </dd>
</dl><dl> 
<dt><b>$&lt;TARGET_LINKER_LIBRARY_FILE_DIR:tgt&gt;</b></dt> 
<dd>Added in version 3.27.  <p>Directory of the library file used to link target <b>tgt</b>.</p> <p>Note that <b>tgt</b> is not added as a dependency of the target this expression is evaluated on.</p> </dd>
</dl><dl> 
<dt><b>$&lt;TARGET_LINKER_IMPORT_FILE:tgt&gt;</b></dt> 
<dd>Added in version 3.27.  <p>File used when linking to the <b>tgt</b> target is done using an import file. This will usually be the import file that <b>tgt</b> represents (<b>.lib</b>, <b>.tbd</b>). So, when no import file is involved in the link step, an empty string is returned.</p> </dd>
</dl><dl> 
<dt><b>$&lt;TARGET_LINKER_IMPORT_FILE_BASE_NAME:tgt[,POSTFIX:(INCLUDE|EXCLUDE)]&gt;</b></dt> 
<dd>Added in version 3.27.  <p>Added in version 4.2: The <b>POSTFIX</b> option can be used to control the inclusion or not of the <b>&lt;CONFIG&gt;_POSTFIX</b> &lt;#prop_tgt:&lt;CONFIG&gt;_POSTFIX&gt; target property value as part of the base name. The default is <b>POSTFIX:INCLUDE</b>.</p>  <p>Base name of the import file used to link the target <b>tgt</b>, i.e. <b>$&lt;TARGET_LINKER_IMPORT_FILE_NAME:tgt&gt;</b> without prefix and suffix, and, optionally, postfix. For example, if the target file name is <b>libbase_postfix.tbd</b>, the base name is</p> </dd>
</dl> <ul> <li><b>base_postfix</b> for <b>$&lt;TARGET_LINKER_IMPORT_FILE_BASE_NAME:tgt&gt;</b> or <b>$&lt;TARGET_LINKER_IMPORT_FILE_BASE_NAME:tgt,POSTFIX:INCLUDE&gt;</b>.</li> <li><b>base</b> for <b>$&lt;TARGET_LINKER_IMPORT_FILE_BASE_NAME:tgt,POSTFIX:EXCLUDE&gt;</b>.</li>
</ul>
<p>See also the <b>OUTPUT_NAME</b> &lt;#prop_tgt:OUTPUT_NAME&gt; and <b>ARCHIVE_OUTPUT_NAME</b> &lt;#prop_tgt:ARCHIVE_OUTPUT_NAME&gt;, target properties, their configuration-specific variants <b>OUTPUT_NAME_&lt;CONFIG&gt;</b> &lt;#prop_tgt:OUTPUT_NAME_&lt;CONFIG&gt;&gt; and <b>ARCHIVE_OUTPUT_NAME_&lt;CONFIG&gt;</b> &lt;#prop_tgt:ARCHIVE_OUTPUT_NAME_&lt;CONFIG&gt;&gt;, and the <b>&lt;CONFIG&gt;_POSTFIX</b> &lt;#prop_tgt:&lt;CONFIG&gt;_POSTFIX&gt; and <b>DEBUG_POSTFIX</b> &lt;#prop_tgt:DEBUG_POSTFIX&gt; target properties.</p>
<p>Note that <b>tgt</b> is not added as a dependency of the target this expression is evaluated on.</p><dl> 
<dt><b>$&lt;TARGET_LINKER_IMPORT_FILE_PREFIX:tgt&gt;</b></dt> 
<dd>Added in version 3.27.  <p>Prefix of the import file used to link target <b>tgt</b>.</p> <p>See also the <b>IMPORT_PREFIX</b> &lt;#prop_tgt:IMPORT_PREFIX&gt; target property.</p> <p>Note that <b>tgt</b> is not added as a dependency of the target this expression is evaluated on.</p> </dd>
</dl><dl> 
<dt><b>$&lt;TARGET_LINKER_IMPORT_FILE_SUFFIX:tgt&gt;</b></dt> 
<dd>Added in version 3.27.  <p>Suffix of the import file used to link target <b>tgt</b>.</p> <p>The suffix corresponds to the file extension (such as &quot;.lib&quot; or &quot;.tbd&quot;).</p> <p>See also the <b>IMPORT_SUFFIX</b> &lt;#prop_tgt:IMPORT_SUFFIX&gt; target property.</p> <p>Note that <b>tgt</b> is not added as a dependency of the target this expression is evaluated on.</p> </dd>
</dl><dl> 
<dt><b>$&lt;TARGET_LINKER_IMPORT_FILE_NAME:tgt&gt;</b></dt> 
<dd>Added in version 3.27.  <p>Name of the import file used to link target <b>tgt</b>.</p> <p>Note that <b>tgt</b> is not added as a dependency of the target this expression is evaluated on.</p> </dd>
</dl><dl> 
<dt><b>$&lt;TARGET_LINKER_IMPORT_FILE_DIR:tgt&gt;</b></dt> 
<dd>Added in version 3.27.  <p>Directory of the import file used to link target <b>tgt</b>.</p> <p>Note that <b>tgt</b> is not added as a dependency of the target this expression is evaluated on.</p> </dd>
</dl><dl> 
<dt><b>$&lt;TARGET_SONAME_FILE:tgt&gt;</b></dt> 
<dd>File with soname (<b>.so.3</b>) where <b>tgt</b> is the name of a target.</dd>
</dl><dl> 
<dt><b>$&lt;TARGET_SONAME_FILE_NAME:tgt&gt;</b></dt> 
<dd>Name of file with soname (<b>.so.3</b>). <p>Note that <b>tgt</b> is not added as a dependency of the target this expression is evaluated on (see policy <b>CMP0112</b> &lt;#policy:CMP0112&gt;).</p> </dd>
</dl><dl> 
<dt><b>$&lt;TARGET_SONAME_FILE_DIR:tgt&gt;</b></dt> 
<dd>Directory of file with soname (<b>.so.3</b>). <p>Note that <b>tgt</b> is not added as a dependency of the target this expression is evaluated on (see policy <b>CMP0112</b> &lt;#policy:CMP0112&gt;).</p> </dd>
</dl><dl> 
<dt><b>$&lt;TARGET_SONAME_IMPORT_FILE:tgt&gt;</b></dt> 
<dd>Added in version 3.27.  <p>Import file with soname (<b>.3.tbd</b>) where <b>tgt</b> is the name of a target.</p> </dd>
</dl><dl> 
<dt><b>$&lt;TARGET_SONAME_IMPORT_FILE_NAME:tgt&gt;</b></dt> 
<dd>Added in version 3.27.  <p>Name of the import file with soname (<b>.3.tbd</b>).</p> <p>Note that <b>tgt</b> is not added as a dependency of the target this expression is evaluated on.</p> </dd>
</dl><dl> 
<dt><b>$&lt;TARGET_SONAME_IMPORT_FILE_DIR:tgt&gt;</b></dt> 
<dd>Added in version 3.27.  <p>Directory of the import file with soname (<b>.3.tbd</b>).</p> <p>Note that <b>tgt</b> is not added as a dependency of the target this expression is evaluated on.</p> </dd>
</dl><dl> 
<dt><b>$&lt;TARGET_PDB_FILE:tgt&gt;</b></dt> 
<dd>Added in version 3.1.  <p>Full path to the linker generated program database file (.pdb) where <b>tgt</b> is the name of a target.</p> <p>Changed in version 4.2: The postfix, as specified by <b>DEBUG_POSTFIX</b> &lt;#prop_tgt:DEBUG_POSTFIX&gt; or <b>&lt;CONFIG&gt;_POSTFIX</b> &lt;#prop_tgt:&lt;CONFIG&gt;_POSTFIX&gt; target properties, is always included in the <b>PDB</b> file name. See the policy <b>CMP0202</b> &lt;#policy:CMP0202&gt;.</p>  <p>See also the <b>PDB_NAME</b> &lt;#prop_tgt:PDB_NAME&gt; and <b>PDB_OUTPUT_DIRECTORY</b> &lt;#prop_tgt:PDB_OUTPUT_DIRECTORY&gt; target properties and their configuration specific variants <b>PDB_NAME_&lt;CONFIG&gt;</b> &lt;#prop_tgt:PDB_NAME_&lt;CONFIG&gt;&gt; and <b>PDB_OUTPUT_DIRECTORY_&lt;CONFIG&gt;</b> &lt;#prop_tgt:PDB_OUTPUT_DIRECTORY_&lt;CONFIG&gt;&gt;.</p> </dd>
</dl><dl> 
<dt><b>$&lt;TARGET_PDB_FILE_BASE_NAME:tgt[,POSTFIX:(INCLUDE|EXCLUDE)]&gt;</b></dt> 
<dd>Added in version 3.15.  <p>Base name of the linker generated program database file (.pdb) where <b>tgt</b> is the name of a target.</p> <p>Added in version 4.2: The <b>POSTFIX</b> option can be used to control the inclusion or not of the <b>&lt;CONFIG&gt;_POSTFIX</b> &lt;#prop_tgt:&lt;CONFIG&gt;_POSTFIX&gt; target property value as part of the base name. The default is <b>POSTFIX:INCLUDE</b>.</p>  <p>Changed in version 4.2: The postfix, as specified by <b>DEBUG_POSTFIX</b> &lt;#prop_tgt:DEBUG_POSTFIX&gt; or <b>&lt;CONFIG&gt;_POSTFIX</b> &lt;#prop_tgt:&lt;CONFIG&gt;_POSTFIX&gt; target properties, is always included in the <b>PDB</b> base name, except if the <b>POSTFIX</b> option has the value <b>EXCLUDE</b>. See the policy <b>CMP0202</b> &lt;#policy:CMP0202&gt;.</p>  <p>The base name corresponds to the target PDB file name (see <b>$&lt;TARGET_PDB_FILE_NAME:tgt&gt;</b>) without prefix and suffix, and, optionally, postfix. For example, if the target file name is <b>base_postfix.pdb</b>, the base name is</p> </dd>
</dl> <ul> <li><b>base_postfix</b> for <b>$&lt;TARGET_PDB_FILE_BASE_NAME:tgt&gt;</b> or <b>$&lt;TARGET_PDB_FILE_BASE_NAME:tgt,POSTFIX:INCLUDE&gt;</b>.</li> <li><b>base</b> for <b>$&lt;TARGET_PDB_FILE_BASE_NAME:tgt,POSTFIX:EXCLUDE&gt;</b>.</li>
</ul>
<p>See also the <b>OUTPUT_NAME</b> &lt;#prop_tgt:OUTPUT_NAME&gt; and <b>PDB_NAME</b> &lt;#prop_tgt:PDB_NAME&gt; target properties, their configuration-specific variants <b>OUTPUT_NAME_&lt;CONFIG&gt;</b> &lt;#prop_tgt:OUTPUT_NAME_&lt;CONFIG&gt;&gt; and <b>PDB_NAME_&lt;CONFIG&gt;</b> &lt;#prop_tgt:PDB_NAME_&lt;CONFIG&gt;&gt;, and the <b>&lt;CONFIG&gt;_POSTFIX</b> &lt;#prop_tgt:&lt;CONFIG&gt;_POSTFIX&gt; and <b>DEBUG_POSTFIX</b> &lt;#prop_tgt:DEBUG_POSTFIX&gt; target properties.</p>
<p>Note that <b>tgt</b> is not added as a dependency of the target this expression is evaluated on.</p><dl> 
<dt><b>$&lt;TARGET_PDB_FILE_NAME:tgt&gt;</b></dt> 
<dd>Added in version 3.1.  <p>Name of the linker generated program database file (.pdb).</p> <p>Note that <b>tgt</b> is not added as a dependency of the target this expression is evaluated on (see policy <b>CMP0112</b> &lt;#policy:CMP0112&gt;).</p> </dd>
</dl><dl> 
<dt><b>$&lt;TARGET_PDB_FILE_DIR:tgt&gt;</b></dt> 
<dd>Added in version 3.1.  <p>Directory of the linker generated program database file (.pdb).</p> <p>Note that <b>tgt</b> is not added as a dependency of the target this expression is evaluated on (see policy <b>CMP0112</b> &lt;#policy:CMP0112&gt;).</p> </dd>
</dl><dl> 
<dt><b>$&lt;TARGET_BUNDLE_DIR:tgt&gt;</b></dt> 
<dd>Added in version 3.9.  <p>Full path to the bundle directory (<b>/path/to/my.app</b>, <b>/path/to/my.framework</b>, or <b>/path/to/my.bundle</b>), where <b>tgt</b> is the name of a target.</p> <p>Note that <b>tgt</b> is not added as a dependency of the target this expression is evaluated on (see policy <b>CMP0112</b> &lt;#policy:CMP0112&gt;).</p> </dd>
</dl><dl> 
<dt><b>$&lt;TARGET_BUNDLE_DIR_NAME:tgt&gt;</b></dt> 
<dd>Added in version 3.24.  <p>Name of the bundle directory (<b>my.app</b>, <b>my.framework</b>, or <b>my.bundle</b>), where <b>tgt</b> is the name of a target.</p> <p>Note that <b>tgt</b> is not added as a dependency of the target this expression is evaluated on (see policy <b>CMP0112</b> &lt;#policy:CMP0112&gt;).</p> </dd>
</dl><dl> 
<dt><b>$&lt;TARGET_BUNDLE_CONTENT_DIR:tgt&gt;</b></dt> 
<dd>Added in version 3.9.  <p>Full path to the bundle content directory where <b>tgt</b> is the name of a target. For the macOS SDK it leads to <b>/path/to/my.app/Contents</b>, <b>/path/to/my.framework</b>, or <b>/path/to/my.bundle/Contents</b>. For all other SDKs (e.g. iOS) it leads to <b>/path/to/my.app</b>, <b>/path/to/my.framework</b>, or <b>/path/to/my.bundle</b> due to the flat bundle structure.</p> <p>Note that <b>tgt</b> is not added as a dependency of the target this expression is evaluated on (see policy <b>CMP0112</b> &lt;#policy:CMP0112&gt;).</p> </dd>
</dl><dl> 
<dt><b>$&lt;TARGET_OBJECTS:tgt&gt;</b></dt> 
<dd>Added in version 3.1.  <p>List of objects resulting from building <b>tgt</b>. This would typically be used on object library &lt;#object-libraries&gt; targets.</p> </dd>
</dl><dl> 
<dt><b>$&lt;TARGET_RUNTIME_DLLS:tgt&gt;</b></dt> 
<dd>Added in version 3.21.  <p>List of DLLs that the target depends on at runtime. This is determined by the locations of all the <b>SHARED</b> targets in the target's transitive dependencies. If only the directories of the DLLs are needed, see the <b>TARGET_RUNTIME_DLL_DIRS</b> generator expression. Using this generator expression on targets other than executables, <b>SHARED</b> libraries, and <b>MODULE</b> libraries is an error. <b>On non-DLL platforms, this expression always evaluates to an empty string</b>.</p> <p>This generator expression can be used to copy all of the DLLs that a target depends on into its output directory in a <b>POST_BUILD</b> custom command using the <b>cmake -E copy -t</b> &lt;#cmdoption-cmake-E-arg-copy&gt; command. For example:</p> </dd>
</dl> 
<pre>find_package(foo CONFIG REQUIRED) # package generated by install(EXPORT)
add_executable(exe main.c)
target_link_libraries(exe PRIVATE foo::foo foo::bar)
add_custom_command(TARGET exe POST_BUILD
  COMMAND ${CMAKE_COMMAND} -E copy -t $&lt;TARGET_FILE_DIR:exe&gt; $&lt;TARGET_RUNTIME_DLLS:exe&gt;
  COMMAND_EXPAND_LISTS
)
</pre>
<p><b>Note:</b></p> <p>Imported Targets &lt;#imported-targets&gt; are supported only if they know the location of their <b>.dll</b> files. An imported <b>SHARED</b> library must have <b>IMPORTED_LOCATION</b> &lt;#prop_tgt:IMPORTED_LOCATION&gt; set to its <b>.dll</b> file. See the add_library imported libraries &lt;#add-library-imported-libraries&gt; section for details. Many Find Modules &lt;#find-modules&gt; produce imported targets with the <b>UNKNOWN</b> type and therefore will be ignored.</p><p>On platforms that support runtime paths (<b>RPATH</b>), refer to the <b>INSTALL_RPATH</b> &lt;#prop_tgt:INSTALL_RPATH&gt; target property. On Apple platforms, refer to the <b>INSTALL_NAME_DIR</b> &lt;#prop_tgt:INSTALL_NAME_DIR&gt; target property.</p><dl> 
<dt><b>$&lt;TARGET_RUNTIME_DLL_DIRS:tgt&gt;</b></dt> 
<dd>Added in version 3.27.  <p>List of the directories which contain the DLLs that the target depends on at runtime (see <b>TARGET_RUNTIME_DLLS</b>). This is determined by the locations of all the <b>SHARED</b> targets in the target's transitive dependencies. Using this generator expression on targets other than executables, <b>SHARED</b> libraries, and <b>MODULE</b> libraries is an error. <b>On non-DLL platforms, this expression always evaluates to an empty string</b>.</p> <p>This generator expression can e.g. be used to create a batch file using <b>file(GENERATE)</b> &lt;#generate&gt; which sets the PATH environment variable accordingly.</p> </dd>
</dl><dl> 
<dt><b>$&lt;TARGET_INTERMEDIATE_DIR:tgt&gt;</b></dt> 
<dd>Added in version 4.2.  <p>The full path to the directory where intermediate target files, such as object and dependency files, are stored.</p> </dd>
</dl><h3>Export And Install Expressions</h3> <dl> 
<dt><b>$&lt;INSTALL_INTERFACE:...&gt;</b></dt> 
<dd>Content of <b>...</b> when the property is exported using <b>install(EXPORT)</b> &lt;#export&gt;, and empty otherwise.</dd>
</dl><dl> 
<dt><b>$&lt;BUILD_INTERFACE:...&gt;</b></dt> 
<dd>Content of <b>...</b> when the property is exported using <b>export()</b> &lt;#command:export&gt;, or when the target is used by another target in the same buildsystem. Expands to the empty string otherwise.</dd>
</dl><dl> 
<dt><b>$&lt;BUILD_LOCAL_INTERFACE:...&gt;</b></dt> 
<dd>Added in version 3.26.  <p>Content of <b>...</b> when the target is used by another target in the same buildsystem. Expands to the empty string otherwise.</p> </dd>
</dl><dl> 
<dt><b>$&lt;INSTALL_PREFIX&gt;</b></dt> 
<dd>Content of the install prefix when the target is exported via <b>install(EXPORT)</b> &lt;#export&gt;, or when evaluated in the <b>INSTALL_NAME_DIR</b> &lt;#prop_tgt:INSTALL_NAME_DIR&gt; property or the <b>INSTALL_NAME_DIR</b> argument of <b>install(RUNTIME_DEPENDENCY_SET)</b> &lt;#runtime-dependency-set&gt;, and empty otherwise. <p>Changed in version 3.27: Evaluates to the content of the install prefix in the code argument of <b>install(CODE)</b> &lt;#code&gt; or the file argument of <b>install(SCRIPT)</b> &lt;#script&gt;.</p>  </dd>
</dl><h3>Multi-level Expression Evaluation</h3> <dl> 
<dt><b>$&lt;GENEX_EVAL:expr&gt;</b></dt> 
<dd>Added in version 3.12.  <p>Content of <b>expr</b> evaluated as a generator expression in the current context. This enables consumption of generator expressions whose evaluation results itself in generator expressions.</p> </dd>
</dl><dl> 
<dt><b>$&lt;TARGET_GENEX_EVAL:tgt,expr&gt;</b></dt> 
<dd>Added in version 3.12.  <p>Content of <b>expr</b> evaluated as a generator expression in the context of <b>tgt</b> target. This enables consumption of custom target properties that themselves contain generator expressions.</p> <p>Having the capability to evaluate generator expressions is very useful when you want to manage custom properties supporting generator expressions. For example:</p> </dd>
</dl> 
<pre>add_library(foo ...)
set_property(TARGET foo PROPERTY
  CUSTOM_KEYS $&lt;$&lt;CONFIG:DEBUG&gt;:FOO_EXTRA_THINGS&gt;
)
add_custom_target(printFooKeys
  COMMAND ${CMAKE_COMMAND} -E echo $&lt;TARGET_PROPERTY:foo,CUSTOM_KEYS&gt;
)
</pre>
<p>This naive implementation of the <b>printFooKeys</b> custom command is wrong because <b>CUSTOM_KEYS</b> target property is not evaluated and the content is passed as is (i.e. <b>$&lt;$&lt;CONFIG:DEBUG&gt;:FOO_EXTRA_THINGS&gt;</b>).</p>
<p>To have the expected result (i.e. <b>FOO_EXTRA_THINGS</b> if config is <b>Debug</b>), it is required to evaluate the output of <b>$&lt;TARGET_PROPERTY:foo,CUSTOM_KEYS&gt;</b>:</p> 
<pre>add_custom_target(printFooKeys
  COMMAND ${CMAKE_COMMAND} -E
    echo $&lt;TARGET_GENEX_EVAL:foo,$&lt;TARGET_PROPERTY:foo,CUSTOM_KEYS&gt;&gt;
)
</pre>
<h3>Escaped Characters</h3>
<p>These expressions evaluate to specific string literals. Use them in place of the actual string literal where you need to prevent them from having their special meaning.</p> <dl> 
<dt><b>$&lt;ANGLE-R&gt;</b></dt> 
<dd>A literal <b>&gt;</b>. Used for example to compare strings that contain a <b>&gt;</b>.</dd>
</dl><dl> 
<dt><b>$&lt;COMMA&gt;</b></dt> 
<dd>A literal <b>,</b>. Used for example to compare strings which contain a <b>,</b>.</dd>
</dl><dl> 
<dt><b>$&lt;SEMICOLON&gt;</b></dt> 
<dd>A literal <b>;</b>. Used to prevent list expansion on an argument with <b>;</b>.</dd>
</dl><dl> 
<dt><b>$&lt;QUOTE&gt;</b></dt> 
<dd>Added in version 3.30.  <p>A literal <b>&quot;</b>. Used to allow string literal quotes inside a generator expression.</p> </dd>
</dl><h3>Deprecated Expressions</h3> <dl> 
<dt><b>$&lt;CONFIGURATION&gt;</b></dt> 
<dd>Configuration name. Deprecated since CMake 3.0. Use <b>CONFIG</b> instead.</dd>
</dl><h2>Copyright</h2>
<p>2000-2026 Kitware, Inc. and Contributors</p>
