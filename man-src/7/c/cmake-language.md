---
title: "cmake-language(7)"
name: "cmake-language"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cmake-language/"
description: "cmake-language – CMake Language Reference"
---

<p>cmake-language – CMake Language Reference</p> <h2>ORGANIZATION</h2>
<p>CMake input files are written in the &quot;CMake Language&quot; in source files named <b>CMakeLists.txt</b> or ending in a <b>.cmake</b> file name extension. The term <i>listfile</i> is a general name for any such source file containing CMake commands that the tool processes.</p>
<p>CMake Language source files in a project are organized into:</p> <ul> <li>Directories (<b>CMakeLists.txt</b>),</li> <li>Scripts (<b>&lt;script&gt;.cmake</b>), and</li> <li>Modules (<b>&lt;module&gt;.cmake</b>).</li>
</ul><h3>Directories</h3>
<p>When CMake processes a project source tree, the entry point is a source file called <b>CMakeLists.txt</b> in the top-level source directory. This file may contain the entire build specification or use the <b>add_subdirectory()</b> &lt;#command:add_subdirectory&gt; command to add subdirectories to the build. Each subdirectory added by the command must also contain a <b>CMakeLists.txt</b> file as the entry point to that directory. For each source directory whose <b>CMakeLists.txt</b> file is processed CMake generates a corresponding directory in the build tree to act as the default working and output directory.</p> <h3>Scripts</h3>
<p>An individual <b>&lt;script&gt;.cmake</b> source file may be processed in <i>script mode</i> by using the <b><a href="/docs/linux/man/1-cmake/">cmake</a>(1)</b> &lt;#manual:<a href="/docs/linux/man/1-cmake/">cmake</a>(1)&gt; command-line tool with the <b>-P</b> &lt;#cmdoption-cmake-P&gt; option. Script mode simply runs the commands in the given CMake Language source file and does not generate a build system. It does not allow CMake commands that define build targets or actions.</p> <h3>Modules</h3>
<p>CMake Language code in either Directories or Scripts may use the <b>include()</b> &lt;#command:include&gt; command to load a <b>&lt;module&gt;.cmake</b> source file in the scope of the including context. See the <b><a href="/docs/linux/man/7-cmake-modules/">cmake-modules</a>(7)</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-modules/">cmake-modules</a>(7)&gt; manual page for documentation of modules included with the CMake distribution. Project source trees may also provide their own modules and specify their location(s) in the <b>CMAKE_MODULE_PATH</b> &lt;#variable:CMAKE_MODULE_PATH&gt; variable.</p> <h2>SYNTAX</h2> <h3>Encoding</h3>
<p>A CMake Language source file may be written in 7-bit ASCII text for maximum portability across all supported platforms. Newlines may be encoded as either <b>\n</b> or <b>\r\n</b> but will be converted to <b>\n</b> as input files are read.</p>
<p>Note that the implementation is 8-bit clean so source files may be encoded as UTF-8 on platforms with system APIs supporting this encoding. In addition, CMake 3.2 and above support source files encoded in UTF-8 on Windows (using UTF-16 to call system APIs). Furthermore, CMake 3.0 and above allow a leading UTF-8 Byte-Order Mark &lt;https://en.wikipedia.org/wiki/Byte_order_mark&gt; in source files.</p>
<p>Added in version 4.3: The <b>cmake_host_system_information()</b> &lt;#command:cmake_host_system_information&gt; command's <b>LOCALE_CHARSET</b> query returns the expected character set encoding.</p>
 <h3>Source Files</h3>
<p>A CMake Language source file consists of zero or more Command Invocations separated by newlines and optionally spaces and Comments:</p>

<pre><b>file</b>         ::= <b>file_element</b>*
<b>file_element</b> ::= <b>command_invocation</b> <b>line_ending</b> |
                 (<b>bracket_comment</b>|<b>space</b>)* <b>line_ending</b>
<b>line_ending</b>  ::= <b>line_comment</b>? <b>newline</b>
<b>space</b>        ::= &lt;match '[ \t]+'&gt;
<b>newline</b>      ::= &lt;match '\n'&gt;
</pre>
<p>Note that any source file line not inside Command Arguments or a Bracket Comment can end in a Line Comment.</p> <h3>Command Invocations</h3>
<p>A <i>command invocation</i> is a name followed by paren-enclosed arguments separated by whitespace:</p>

<pre><b>command_invocation</b>  ::= <b>space</b>* <b>identifier</b> <b>space</b>* '(' <b>arguments</b> ')'
<b>identifier</b>          ::= &lt;match '[A-Za-z_][A-Za-z0-9_]*'&gt;
<b>arguments</b>           ::= <b>argument</b>? <b>separated_arguments</b>*
<b>separated_arguments</b> ::= <b>separation</b>+ <b>argument</b>? |
                        <b>separation</b>* '(' <b>arguments</b> ')'
<b>separation</b>          ::= <b>space</b> | <b>line_ending</b>
</pre>
<p>For example:</p> 
<pre>add_executable(hello world.c)
</pre>
<p>Command names are case-insensitive. Nested unquoted parentheses in the arguments must balance. Each <b>(</b> or <b>)</b> is given to the command invocation as a literal Unquoted Argument. This may be used in calls to the <b>if()</b> &lt;#command:if&gt; command to enclose conditions. For example:</p> 
<pre>if(FALSE AND (FALSE OR TRUE)) # evaluates to FALSE
</pre>
<p><b>Note:</b></p> <p>CMake versions prior to 3.0 require command name identifiers to be at least 2 characters.</p><p>CMake versions prior to 2.8.12 silently accept an Unquoted Argument or a Quoted Argument immediately following a Quoted Argument and not separated by any whitespace. For compatibility, CMake 2.8.12 and higher accept such code but produce a warning.</p>
<h3>Command Arguments</h3>
<p>There are three types of arguments within Command Invocations:</p>

<pre><b>argument</b> ::= <b>bracket_argument</b> | <b>quoted_argument</b> | <b>unquoted_argument</b>
</pre> <h3>Bracket Argument</h3>
<p>A <i>bracket argument</i>, inspired by Lua &lt;https://www.lua.org/&gt; long bracket syntax, encloses content between opening and closing &quot;brackets&quot; of the same length:</p>

<pre><b>bracket_argument</b> ::= <b>bracket_open</b> <b>bracket_content</b> <b>bracket_close</b>
<b>bracket_open</b>     ::= '[' '='* '['
<b>bracket_content</b>  ::= &lt;any text not containing a <b>bracket_close</b> with
                     the same number of '=' as the <b>bracket_open</b>&gt;
<b>bracket_close</b>    ::= ']' '='* ']'
</pre>
<p>An opening bracket is written <b>[</b> followed by zero or more <b>=</b> followed by <b>[</b>. The corresponding closing bracket is written <b>]</b> followed by the same number of <b>=</b> followed by <b>]</b>. Brackets do not nest. A unique length may always be chosen for the opening and closing brackets to contain closing brackets of other lengths.</p>
<p>Bracket argument content consists of all text between the opening and closing brackets, except that one newline immediately following the opening bracket, if any, is ignored. No evaluation of the enclosed content, such as Escape Sequences or Variable References, is performed. A bracket argument is always given to the command invocation as exactly one argument.</p>
<p>For example:</p> 
<pre>message([=[
This is the first line in a bracket argument with bracket length 1.
No \-escape sequences or ${variable} references are evaluated.
This is always one argument even though it contains a ; character.
The text does not end on a closing bracket of length 0 like ]].
It does end in a closing bracket of length 1.
]=])
</pre>
<p><b>Note:</b></p> <p>CMake versions prior to 3.0 do not support bracket arguments. They interpret the opening bracket as the start of an Unquoted Argument.</p><h3>Quoted Argument</h3>
<p>A <i>quoted argument</i> encloses content between opening and closing double-quote characters:</p>

<pre><b>quoted_argument</b>     ::= '&quot;' <b>quoted_element</b>* '&quot;'
<b>quoted_element</b>      ::= &lt;any character except '\' or '&quot;'&gt; |
                        <b>escape_sequence</b> |
                        <b>quoted_continuation</b>
<b>quoted_continuation</b> ::= '\' <b>newline</b>
</pre>
<p>Quoted argument content consists of all text between opening and closing quotes. Both Escape Sequences and Variable References are evaluated. A quoted argument is always given to the command invocation as exactly one argument.</p>
<p>For example:</p> 
<pre>message(&quot;This is a quoted argument containing multiple lines.
This is always one argument even though it contains a ; character.
Both \\-escape sequences and ${variable} references are evaluated.
The text does not end on an escaped double-quote like \&quot;.
It does end in an unescaped double quote.
&quot;)
</pre>
<p>The final <b>\</b> on any line ending in an odd number of backslashes is treated as a line continuation and ignored along with the immediately following newline character. For example:</p> 
<pre>message(&quot;\
This is the first line of a quoted argument. \
In fact it is the only line but since it is long \
the source code uses line continuation.\
&quot;)
</pre>
<p><b>Note:</b></p> <p>CMake versions prior to 3.0 do not support continuation with <b>\</b>. They report errors in quoted arguments containing lines ending in an odd number of <b>\</b> characters.</p><h3>Unquoted Argument</h3>
<p>An <i>unquoted argument</i> is not enclosed by any quoting syntax. It may not contain any whitespace, <b>(</b>, <b>)</b>, <b>#</b>, <b>&quot;</b>, or <b>\</b> except when escaped by a backslash:</p>

<pre><b>unquoted_argument</b> ::= <b>unquoted_element</b>+ | <b>unquoted_legacy</b>
<b>unquoted_element</b>  ::= &lt;any character except whitespace or one of '()#&quot;\'&gt; |
                      <b>escape_sequence</b>
<b>unquoted_legacy</b>   ::= &lt;see note in text&gt;
</pre>
<p>Unquoted argument content consists of all text in a contiguous block of allowed or escaped characters. Both Escape Sequences and Variable References are evaluated. The resulting value is divided in the same way Lists divide into elements. Each non-empty element is given to the command invocation as an argument. Therefore an unquoted argument may be given to a command invocation as zero or more arguments.</p>
<p>For example:</p> 
<pre>foreach(arg
    NoSpace
    Escaped\ Space
    This;Divides;Into;Five;Arguments
    Escaped\;Semicolon
    )
  message(&quot;${arg}&quot;)
endforeach()
</pre>
<p><b>Note:</b></p> <p>To support legacy CMake code, unquoted arguments may also contain double-quoted strings (<b>&quot;...&quot;</b>, possibly enclosing horizontal whitespace), and make-style variable references (<b>$(MAKEVAR)</b>).</p><p>Unescaped double-quotes must balance, may not appear at the beginning of an unquoted argument, and are treated as part of the content. For example, the unquoted arguments <b>-Da=&quot;b c&quot;</b>, <b>-Da=$(v)</b>, and <b>a&quot; &quot;b&quot;c&quot;d</b> are each interpreted literally. They may instead be written as quoted arguments <b>&quot;-Da=\&quot;b c\&quot;&quot;</b>, <b>&quot;-Da=$(v)&quot;</b>, and <b>&quot;a\&quot; \&quot;b\&quot;c\&quot;d&quot;</b>, respectively.</p>
<p>Make-style references are treated literally as part of the content and do not undergo variable expansion. They are treated as part of a single argument (rather than as separate <b>$</b>, <b>(</b>, <b>MAKEVAR</b>, and <b>)</b> arguments).</p>
<p>The above &quot;unquoted_legacy&quot; production represents such arguments. We do not recommend using legacy unquoted arguments in new code. Instead use a Quoted Argument or a Bracket Argument to represent the content.</p>
<h3>Escape Sequences</h3>
<p>An <i>escape sequence</i> is a <b>\</b> followed by one character:</p>

<pre><b>escape_sequence</b>  ::= <b>escape_identity</b> | <b>escape_encoded</b> | <b>escape_semicolon</b>
<b>escape_identity</b>  ::= '\' &lt;match '[^A-Za-z0-9;]'&gt;
<b>escape_encoded</b>   ::= '\t' | '\r' | '\n'
<b>escape_semicolon</b> ::= '\;'
</pre>
<p>A <b>\</b> followed by a non-alphanumeric character simply encodes the literal character without interpreting it as syntax. A <b>\t</b>, <b>\r</b>, or <b>\n</b> encodes a tab, carriage return, or newline character, respectively. A <b>\;</b> outside of any Variable References encodes itself but may be used in an Unquoted Argument to encode the <b>;</b> without dividing the argument value on it. A <b>\;</b> inside Variable References encodes the literal <b>;</b> character. (See also policy <b>CMP0053</b> &lt;#policy:CMP0053&gt; documentation for historical considerations.)</p> <h3>Variable References</h3>
<p>A <i>variable reference</i> has the form <b>${&lt;variable&gt;}</b> and is evaluated inside a Quoted Argument or an Unquoted Argument. A variable reference is replaced by the value of the specified variable or cache entry, or if neither is set, by the empty string. Variable references can nest and are evaluated from the inside out, e.g. <b>${outer_${inner_variable}_variable}</b>.</p>
<p>Literal variable references may consist of alphanumeric characters, the characters <b>/_.+-</b>, and Escape Sequences. Nested references may be used to evaluate variables of any name. See also policy <b>CMP0053</b> &lt;#policy:CMP0053&gt; documentation for historical considerations and reasons why the <b>$</b> is also technically permitted but is discouraged.</p>
<p>The Variables section documents the scope of variable names and how their values are set.</p>
<p>An <i>environment variable reference</i> has the form <b>$ENV{&lt;variable&gt;}</b>. See the Environment Variables section for more information.</p>
<p>A <i>cache variable reference</i> has the form <b>$CACHE{&lt;variable&gt;}</b>, and is replaced by the value of the specified cache entry without checking for a normal variable of the same name. If the cache entry does not exist, it is replaced by the empty string. See <b>CACHE</b> &lt;#variable:CACHE&gt; for more information.</p>
<p>The <b>if()</b> &lt;#command:if&gt; command has a special condition syntax that allows for variable references in the short form <b>&lt;variable&gt;</b> instead of <b>${&lt;variable&gt;}</b>. However, environment variables always need to be referenced as <b>$ENV{&lt;variable&gt;}</b>.</p> <h3>Comments</h3>
<p>A comment starts with a <b>#</b> character that is not inside a Bracket Argument, Quoted Argument, or escaped with <b>\</b> as part of an Unquoted Argument. There are two types of comments: a Bracket Comment and a Line Comment.</p> <h3>Bracket Comment</h3>
<p>A <b>#</b> immediately followed by a <b>bracket_open</b> forms a <i>bracket comment</i> consisting of the entire bracket enclosure:</p>

<pre><b>bracket_comment</b> ::= '#' <b>bracket_argument</b>
</pre>
<p>For example:</p> 
<pre>#[[This is a bracket comment.
It runs until the close bracket.]]
message(&quot;First Argument\n&quot; #[[Bracket Comment]] &quot;Second Argument&quot;)
</pre>
<p><b>Note:</b></p> <p>CMake versions prior to 3.0 do not support bracket comments. They interpret the opening <b>#</b> as the start of a Line Comment.</p><h3>Line Comment</h3>
<p>A <b>#</b> not immediately followed by a <b>bracket_open</b> forms a <i>line comment</i> that runs until the end of the line:</p>

<pre><b>line_comment</b> ::= '#' &lt;any text not starting in a <b>bracket_open</b>
                 and not containing a <b>newline</b>&gt;
</pre>
<p>For example:</p> 
<pre># This is a line comment.
message(&quot;First Argument\n&quot; # This is a line comment :)
        &quot;Second Argument&quot;) # This is a line comment.
</pre>
<h2>CONTROL STRUCTURES</h2> <h3>Conditional Blocks</h3>
<p>The <b>if()</b> &lt;#command:if&gt;/<b>elseif()</b> &lt;#command:elseif&gt;/<b>else()</b> &lt;#command:else&gt;/<b>endif()</b> &lt;#command:endif&gt; commands delimit code blocks to be executed conditionally.</p> <h3>Loops</h3>
<p>The <b>foreach()</b> &lt;#command:foreach&gt;/<b>endforeach()</b> &lt;#command:endforeach&gt; and <b>while()</b> &lt;#command:while&gt;/<b>endwhile()</b> &lt;#command:endwhile&gt; commands delimit code blocks to be executed in a loop. Inside such blocks the <b>break()</b> &lt;#command:break&gt; command may be used to terminate the loop early whereas the <b>continue()</b> &lt;#command:continue&gt; command may be used to start with the next iteration immediately.</p> <h3>Command Definitions</h3>
<p>The <b>macro()</b> &lt;#command:macro&gt;/<b>endmacro()</b> &lt;#command:endmacro&gt;, and <b>function()</b> &lt;#command:function&gt;/<b>endfunction()</b> &lt;#command:endfunction&gt; commands delimit code blocks to be recorded for later invocation as commands.</p> <h2>VARIABLES</h2>
<p>Variables are the basic unit of storage in the CMake Language. Their values are always of string type, though some commands may interpret the strings as values of other types. The <b>set()</b> &lt;#command:set&gt; and <b>unset()</b> &lt;#command:unset&gt; commands explicitly set or unset a variable, but other commands have semantics that modify variables as well. Variable names are case-sensitive and may consist of almost any text, but we recommend sticking to names consisting only of alphanumeric characters plus <b>_</b> and <b>-</b>.</p>
<p>Variables have dynamic scope. Each variable &quot;set&quot; or &quot;unset&quot; creates a binding in the current scope:</p> <dl> 
<dt><b>Block Scope</b></dt> 
<dd>The <b>block()</b> &lt;#command:block&gt; command may create a new scope for variable bindings.</dd> 
<dt><b>Function Scope</b></dt> 
<dd>Command Definitions created by the <b>function()</b> &lt;#command:function&gt; command create commands that, when invoked, process the recorded commands in a new variable binding scope. A variable &quot;set&quot; or &quot;unset&quot; binds in this scope and is visible for the current function and any nested calls within it, but not after the function returns.</dd> 
<dt><b>Directory Scope</b></dt> 
<dd>Each of the Directories in a source tree has its own variable bindings. Before processing the <b>CMakeLists.txt</b> file for a directory, CMake copies all variable bindings currently defined in the parent directory, if any, to initialize the new directory scope. CMake Scripts, when processed with <b>cmake -P</b> &lt;#cmdoption-cmake-P&gt;, bind variables in one &quot;directory&quot; scope. <p>A variable &quot;set&quot; or &quot;unset&quot; not inside a function call binds to the current directory scope.</p> </dd> 
<dt><b>Persistent Cache</b></dt> 
<dd>CMake stores a separate set of &quot;cache&quot; variables, or &quot;cache entries&quot;, whose values persist across multiple runs within a project build tree. Cache entries have an isolated binding scope modified only by explicit request, such as by the <b>CACHE</b> option of the <b>set()</b> &lt;#command:set&gt; and <b>unset()</b> &lt;#command:unset&gt; commands.</dd>
</dl><p>When evaluating Variable References, CMake first searches the function call stack, if any, for a binding and then falls back to the binding in the current directory scope, if any. If a &quot;set&quot; binding is found, its value is used. If an &quot;unset&quot; binding is found, or no binding is found, CMake then searches for a cache entry. If a cache entry is found, its value is used. Otherwise, the variable reference evaluates to an empty string. The <b>$CACHE{VAR}</b> syntax can be used to do direct cache entry lookups.</p>
<p>The <b><a href="/docs/linux/man/7-cmake-variables/">cmake-variables</a>(7)</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-variables/">cmake-variables</a>(7)&gt; manual documents the many variables that are provided by CMake or have meaning to CMake when set by project code.</p>
<p><b>Note:</b></p> <p>CMake reserves identifiers that:</p>
<ul> <li>begin with <b>CMAKE_</b> (upper-, lower-, or mixed-case), or</li> <li>begin with <b>_CMAKE_</b> (upper-, lower-, or mixed-case), or</li> <li>begin with <b>_</b> followed by the name of any <b>CMake Command</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-commands/">cmake-commands</a>(7)&gt;.</li>
</ul>
<h2>ENVIRONMENT VARIABLES</h2>
<p>Environment Variables are like ordinary Variables, with the following differences:</p> <dl> 
<dt><b>Scope</b></dt> 
<dd>Environment variables have global scope in a CMake process. They are never cached.</dd> 
<dt><b>References</b></dt> 
<dd>Variable References have the form <b>$ENV{&lt;variable&gt;}</b>, using the <b>ENV</b> &lt;#variable:ENV&gt; operator.</dd> 
<dt><b>Initialization</b></dt> 
<dd>Initial values of the CMake environment variables are those of the calling process. Values can be changed using the <b>set()</b> &lt;#command:set&gt; and <b>unset()</b> &lt;#command:unset&gt; commands. These commands only affect the running CMake process, not the system environment at large. Changed values are not written back to the calling process, and they are not seen by subsequent build or test processes. <p>See the <b>cmake -E env</b> &lt;#cmdoption-cmake-E-arg-env&gt; command-line tool to run a command in a modified environment.</p> </dd> 
<dt><b>Inspection</b></dt> 
<dd>See the <b>cmake -E environment</b> &lt;#cmdoption-cmake-E-arg-environment&gt; command-line tool to display all current environment variables.</dd>
</dl><p>The <b><a href="/docs/linux/man/7-cmake-env-variables/">cmake-env-variables</a>(7)</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-env-variables/">cmake-env-variables</a>(7)&gt; manual documents environment variables that have special meaning to CMake.</p> <h2>LISTS</h2>
<p>Although all values in CMake are stored as strings, a string may be treated as a list in certain contexts, such as during evaluation of an Unquoted Argument. In such contexts, a string is divided into list elements by splitting on <b>;</b> characters not following an unequal number of <b>[</b> and <b>]</b> characters and not immediately preceded by a <b>\</b>. The sequence <b>\;</b> does not divide a value but is replaced by <b>;</b> in the resulting element.</p>
<p>A list of elements is represented as a string by concatenating the elements separated by <b>;</b>. For example, the <b>set()</b> &lt;#command:set&gt; command stores multiple values into the destination variable as a list:</p> 
<pre>set(srcs a.c b.c c.c) # sets &quot;srcs&quot; to &quot;a.c;b.c;c.c&quot;
</pre>
<p>Lists are meant for simple use cases such as a list of source files and should not be used for complex data processing tasks. Most commands that construct lists do not escape <b>;</b> characters in list elements, thus flattening nested lists:</p> 
<pre>set(x a &quot;b;c&quot;) # sets &quot;x&quot; to &quot;a;b;c&quot;, not &quot;a;b\;c&quot;
</pre>
<p>In general, lists do not support elements containing <b>;</b> characters. To avoid problems, consider the following advice:</p> <ul> <li>The interfaces of many CMake commands, variables, and properties accept semicolon-separated lists. Avoid passing lists with elements containing semicolons to these interfaces unless they document either direct support or some way to escape or encode semicolons.</li> <li>When constructing a list, substitute an otherwise-unused placeholder for <b>;</b> in elements when. Then substitute <b>;</b> for the placeholder when processing list elements. For example, the following code uses <b>|</b> in place of <b>;</b> characters:</li>
</ul> 
<pre>set(mylist a &quot;b|c&quot;)
foreach(entry IN LISTS mylist)
  string(REPLACE &quot;|&quot; &quot;;&quot; entry &quot;${entry}&quot;)
  # use &quot;${entry}&quot; normally
endforeach()
</pre>
<p>The <b>ExternalProject</b> &lt;#module:ExternalProject&gt; module's <b>LIST_SEPARATOR</b> option is an example of an interface built using this approach.</p>
<ul> <li>In lists of <b>generator expressions</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-generator-expressions/">cmake-generator-expressions</a>(7)&gt;, use the <b>$&lt;SEMICOLON&gt;</b> &lt;#genex:SEMICOLON&gt; generator expression.</li> <li>In command calls, use Quoted Argument syntax whenever possible. The called command will receive the content of the argument with semicolons preserved. An Unquoted Argument will be split on semicolons.</li> <li>In <b>function()</b> &lt;#command:function&gt; implementations, avoid <b>ARGV</b> and <b>ARGN</b>, which do not distinguish semicolons in values from those separating values. Instead, prefer using named positional arguments and the <b>ARGC</b> and <b>ARGV#</b> variables. When using <b>cmake_parse_arguments()</b> &lt;#command:cmake_parse_arguments&gt; to parse arguments, prefer its <b>PARSE_ARGV</b> signature, which uses the <b>ARGV#</b> variables. <p>Note that this approach does not apply to <b>macro()</b> &lt;#command:macro&gt; implementations because they reference arguments using placeholders, not real variables.</p> </li>
</ul><h2>Copyright</h2>
<p>2000-2026 Kitware, Inc. and Contributors</p>
