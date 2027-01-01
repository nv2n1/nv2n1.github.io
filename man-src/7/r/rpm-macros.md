---
title: "rpm-macros(7)"
name: "rpm-macros"
section: "7"
letter: "r"
url: "/docs/linux/man/7-rpm-macros/"
description: "rpm-macros – RPM macro processor"
---

<p>rpm-macros – RPM macro processor</p> <h2>SYNOPSIS</h2>
<h3>Defining</h3><p>%NAME[&lt;MODIFIERS&gt;] BODY</p><p>%NAME([OPTIONS])[&lt;MODIFIERS&gt;] BODY</p><h3>Expanding</h3><p>%NAME</p><p>%NAME [OPTIONS] [ARGUMENTS]</p><p>%{NAME}</p><p>%{NAME [OPTIONS] ARGUMENTS}</p><p>%{NAME:ARGUMENT}</p><p>%{?NAME}</p><p>%{?NAME:VALUE-IF-DEFINED}</p><p>%{!?NAME:VALUE-IF-NOT-DEFINED}</p><pre><code>%(SHELL-COMMAND)</code></pre><p>%[EXPRESSION]</p><p>%[EXPRESSION ? VALUE-IF-TRUE : VALUE-IF-FALSE]</p><p>%{lua:LUA-CODE}</p><h2>DESCRIPTION</h2>
<p>RPM has a powerful built-in macro processor. The primary uses of macros are configuration and other utility functions for RPM itself, and as a packaging aid in spec files.</p>
<p>In addition to simple text substitution, the macro processor supports the following facilities:</p>
<ul> <li>function-like <b>PARAMETRIC MACROS</b> with options and arguments processing and locally scoped automatic and user-defined macros</li> <li><b>Shell expansion</b></li> <li><b>Expression expansion</b></li> <li><b>Lua expansion</b> for embedded Lua processing</li> <li>various <b>BUILT-IN MACROS</b> for string processing and OS interaction</li>
</ul>
<p>The syntax for defining simple macros is:</p>

<p><i>NAME</i> <i>BODY</i></p>
<p>All whitespace surrounding <i>BODY</i> is removed. <i>NAME</i> may be composed of alphanumeric characters and the underscore (<b>_</b>), and must be at least two characters in length. By default, the body is (re-)expanded on each macro invocation. Macro names and options are case-sensitive.</p>
<p>Macro behavior can be altered by supplying modifiers: (Added: 6.1.0)</p>

<p><i>NAME</i><b>&lt;</b><i>MODIFIERS</i><b>&gt;</b> <i>BODY</i></p>
<p>Supported modifiers are:</p>
<ul> <li><b>l</b>: Literal expansion. <b>%</b> is not processed when expanding.</li> <li><b>o</b>: One-shot expansion. The macro is expanded on first use and the literal result is pushed on top of the original macro.</li>
</ul>
<p>Literal macros can simplify dealing with content that may contain percent signs (<b>%</b>) which otherwise would need to be escaped.</p>
<p>One-shot macros are useful for caching expansion results, for example to guard a result against underlying changes, or to perform an expensive shell invocation just once. The one-shot expansion can be re-armed by undefining the macro once.</p>
<p>See <b>PARAMETRIC MACROS</b> for the more advanced macro variant with options and arguments processing.</p>
<p>Macros can be defined via <b>rpm-macrofile</b>(5) files, and fully managed with macro primitives <b>%define</b>, <b>%global</b> and <b>%undefine</b>, RPM command-line described in <b>rpm-common</b>(8) and the API (C, Python, Lua).</p>
<p>Except for those defined inside parametric macros, macros are always global in scope.</p>
<p>RPM macros are stacked, ie. when redefining an already existing macro, the new definition is pushed on top of the previous one, shadowing it. Conversely, undefining a macro only pops the topmost definition, reactivating the previous macro definition if there is one.</p>
<p>Note that this manual only describes the macro processor engine itself. On a normal RPM based system, there are a vast number of other macros defined through <b>rpm-macrofile</b>(5) files that will not be covered here.</p> <h2>EXPANSION</h2>
<p>To expand a macro, place <b>%</b> in front of it. Several forms are supported:</p>
<p><b>%</b><i>NAME</i></p>
<p>Expand the macro <i>NAME</i>.</p>
<p><b>%{</b><i>NAME</i><b>}</b></p>
<p>Expand the macro <i>NAME</i>, allowing placement adjacent to other text (similar to <b>${ENV}</b> in shell).</p>
<p><b>%</b><i>NAME</i> [<i>OPTIONS</i>] [<i>ARGUMENTS</i>]</p>
<p>Expand the parametric/built-in macro <i>NAME</i>, using options and arguments parsed up to the string end or next newline.</p><p><b>--</b> can be used to separate options from arguments.</p> <p><b>%{</b><i>NAME</i> [<i>OPTIONS</i>] [<i>ARGUMENTS</i>]<b>}</b></p>
<p>Expand the parametric/built-in macro <i>NAME</i>, using options and arguments parsed up to the closing <b>}</b>. Allows usage adjacent to other text.</p>
<p><b>%{</b><i>NAME</i><b>:</b><i>ARGUMENT</i><b>}</b></p>
<p>Expand the parametric/built-in macro <i>NAME</i>, using the string after <b>:</b> as the sole argument. Allows usage adjacent to other text.</p>
<p>Note: The syntaxes for calling parametric and built-in macros are generally interchangeable now, but prior to 4.18, the <b>%{</b><i>NAME</i><b>:</b><i>ARGUMENT</i><b>}</b> syntax was exclusive to built-in macros.</p>
<p>Macro expansion can be escaped by placing a second <b>%</b> in front of the macro, for example <b>%%{name}</b> would be expanded to <b>%{name}</b>.</p>
<p>Attempting to expand an undefined macro expands to the literal invocation, e.g. <b>%_undefined</b> expands to <b>%_undefined</b>. If this is not desired, use conditionals.</p>
<p>Macro expansions can recurse up to 64 levels.</p> <h3>Shell expansion</h3>
<p>Shell expansion can be performed using <b>%(</b><i>shell command</i><b>)</b>. <i>shell_command</i> is expanded before executing it with <i>/bin/sh</i>, whose output becomes the expansion of the macro. The trailing newline is deleted.</p>
<p>Example:</p> <pre>%(echo aa-bb-cc | tr '-' '.')</pre> <h3>Conditional expansion</h3>
<p>The macro processor supports testing whether a macro is defined or not.</p>
<p><b>%{?</b><i>NAME</i><b>:</b><i>VALUE</i><b>}</b></p>
<p>Expands to the expansion of <i>VALUE</i> if <i>NAME</i> is defined, otherwise to an empty string.</p>
<p><b>%{!?</b><i>NAME</i><b>:</b><i>VALUE</i><b>}</b></p>
<p>Expands to the expansion of <i>VALUE</i> if <i>NAME</i> is <i>not</i> defined, otherwise it expands to an empty string.</p>
<p><b>%{?</b><i>NAME</i><b>}</b></p>
<p>Shorthand for <b>%{?</b><i>NAME</i><b>:%{</b><i>NAME</i><b>}}</b>.</p>
<p>For more complex tests, use <b>Expression expansion</b> or <b>Lua expansion</b>. Note that <b>%if</b>, <b>%ifarch</b> and the like are not macros, they are spec directives and only usable in that context.</p>
<p>Note that in RPM &gt;= 4.17, conditionals on built-in macros simply test for existence of that built-in, just like with any other macros. In older versions, the behavior of conditionals on built-ins is undefined.</p> <h3>Expression expansion</h3>
<p>Expression expansion can be performed using <b>%[</b><i>EXPRESSION</i><b>]</b>. An expression consists of terms that can be combined using operators.</p>
<p>RPM supports three kinds of terms:</p>
<ul> <li>numbers made up from digits</li> <li>strings enclosed in double quotes (e.g <b>&quot;somestring&quot;</b>)</li> <li>versions enclosed in double quotes preceded by <b>v</b> (e.g <b>v&quot;3:1.2-1&quot;</b>)</li>
</ul>
<p>RPM will expand macros when evaluating terms.</p>
<p>You can use the standard operators to combine terms:</p>
<ul> <li>logical operators <b>&amp;&amp;</b>, <b>||</b>, <b>!</b></li> <li>relational operators <b>!=</b>, <b>==</b>, <b>&lt;</b>, <b>&gt;</b>, <b>&lt;=</b>, <b>&gt;=</b></li> <li>arithmetic operators <b>+</b>, <b>-</b>, <b>/</b>, <b>*</b>,</li> <li>the ternary operator <b>? :</b></li> <li>parentheses</li>
</ul>
<p>For example, <b>%[ 3 + 4 * (1 + %two) ]</b> will expand to <b>15</b> if <b>%two</b> expands to <b>2</b>. Version terms are compared using RPM version ([<i>epoch</i>:]<i>version</i>[-<i>release</i>]) comparison algorithm, rather than regular string comparison.</p>
<p>Note that the <b>%[</b><i>EXPRESSION</i><b>]</b> expansion is different to the <b>%{expr:</b><i>EXPRESSION</i><b>}</b> macro. With the latter, the macros in the expression are expanded first and then the expression is evaluated (without re-expanding the terms). Thus</p>
 <pre>rpm --define 'foo 1 + 2' --eval '%{expr:%foo}'</pre> <p>will print <b>3</b>. Using <b>%[%foo]</b> instead will result in the error that &quot;1 + 2&quot; is not a number.</p>
<p>Doing the macro expansion when evaluating the terms has two advantages. First, it allows RPM to do correct short-circuit processing when evaluating logical operators. Second, the expansion result does not influence the expression parsing, e.g. <b>%[&quot;%file&quot;]</b> will even work if the <b>%file</b> macro expands to a string that contains a double quote.</p>
<p>Added: 4.16.0</p> <h3>Lua expansion</h3>
<p>The most powerful of the macro expansion methods is using RPM's embedded Lua interpreter:</p>
<p><b>%{lua:</b><i>LUA-CODE</i><b>}</b></p>
<p>Execute <i>LUA-CODE</i> using RPM's embedded Lua interpreter, expanding to the code's <b>print()</b>'ed output.</p>
<p>See <b>rpm-lua</b>(7) for the details.</p> <h2>PARAMETRIC MACROS</h2>
<p>Parametric macros are a powerful mechanism that allows building function-like utility macros with option processing and accepting a variable number of arguments, much like common shell tools.</p>
<p>The syntax for defining parametric macros is:</p>

<p><i>NAME</i><b>(</b>[<i>OPTIONS</i>]<b>)</b>[<b>&lt;</b><i>MODIFIERS</i><b>&gt;</b>] <i>BODY</i></p>
<p>If present, the <i>OPTIONS</i> (i.e. the string between parentheses) are passed exactly as is to <b><a href="/docs/linux/man/3-getopt/">getopt</a></b>(3) for argc/argv processing at the beginning of a macro invocation. Only short options are supported.</p>
<p><b>-</b> as the sole <i>OPTIONS</i> field disables RPM's option processing. This allows macros to fully decide how to handle their input, e.g. if the arguments of the macro only/mostly consist of items starting with <b>-</b>, the default processing only gets in the way.</p>
<p>A modifier field may be present, but currently there are no modifiers compatible with parametric macros.</p> <h3>Automatic macros</h3>
<p>While a parameterized macro is being expanded, the following shell-like automatic macros are available:</p>

<table border="1" style="border-style: solid;"> <tr> <td><b>Macro</b></td> <td><b>Description</b></td> </tr> <tr> <td><b>%0</b></td> <td>the name of the macro being invoked</td> </tr> <tr> <td><b>%*</b></td> <td>all arguments (unlike shell, not including any processed flags)</td> </tr> <tr> <td><b>%**</b></td> <td>all arguments (including any processed flags)</td> </tr> <tr> <td><b>%#</b></td> <td>the number of arguments</td> </tr> <tr> <td><b>%{-f}</b></td> <td>if present at invocation, the last occurrence of flag <b>f</b> (flag and argument)</td> </tr> <tr> <td><b>%{-f*}</b></td> <td>if present at invocation, the argument to the last occurrence of flag <b>f</b></td> </tr> <tr> <td><b>%1</b>, <b>%2</b>, ...</td> <td>the arguments themselves (after <b><a href="/docs/linux/man/3-getopt/">getopt</a></b>(3) processing)</td> </tr>
</table>
<p>If the built-in option processing was disabled with <b>-</b> as the <i>OPTIONS</i> field, only the following automatic macros are available:</p>

<table border="1" style="border-style: solid;"> <tr> <td><b>Macro</b></td> <td><b>Description</b></td> </tr> <tr> <td><b>%0</b></td> <td>the name of the macro being invoked</td> </tr> <tr> <td><b>%*</b>, <b>%**</b></td> <td>all arguments</td> </tr> <tr> <td><b>%#</b></td> <td> the number of arguments</td> </tr> <tr> <td><b>%1</b>, <b>%2</b>, ...</td> <td>the arguments themselves</td> </tr>
</table>
<p>Automatic macros are automatically defined and undefined on parametric macro entry and exit.</p> <h3>Accessing options</h3>
<p>Within the body of a parametric macro, there are several constructs that permit testing for the presence of optional parameters. The simplest construct is <b>%{-f}</b> which expands (literally) to <b>-f</b> if <b>-f</b> was mentioned when the macro was invoked. There are also provisions for including text if a flag was present using <b>%{-f:X}</b>. This macro expands to (the expansion of) <b>X</b> if the flag was present. The negative form, <b>%{!-f:Y}</b>, expanding to (the expansion of)<b> Y</b> if <b>-f</b> was <b>not</b> present, is also supported.</p> <h3>Scope and visibility</h3>
<p>In general, macros have a global scope, regardless of where and how they were defined. However, macros defined inside parametric macros have non-global scope as follows:</p>
<ul> <li>automatic macros have local scope, ie. are only visible on the call-level of the macro itself</li> <li>user-defined local macros have nested scope, ie. are visible on the call-level of the macro itself and deeper</li>
</ul>
<p>That is, a parametric macro cannot see the options or arguments of another one, but a user-defined local macro in a calling macro can be accessed in the callee(s).</p>
<p>To define a global macro inside a parametric macro, you <i>must</i> use <b>%global</b> instead of <b>%define</b>. Also note that because such a macro may be referring to other macros only visible in the current scope, <b>%global</b> expands the macro body once at the time of definition, unless it's a <b>l</b>iteral macro. Note that the body of a <b>o</b>ne-shot macro defined via <b>%global</b> is actually expanded twice: once at the time of definition, and the result of that expansion is expanded again on first use.</p> <h3>Calling convention</h3>
<p>When a parametric macro is expanded, the following calling convention is used:</p>
<dl> 
<dt>1.</dt> 
<dd>any arguments to the macro are expanded on the call-level of the callee</dd> 
<dt>2.</dt> 
<dd>any options to the macro are processed</dd> 
<dt>3.</dt> 
<dd>automatic macros are set up for the options and the arguments</dd> 
<dt>4.</dt> 
<dd>the macro body is recursively expanded</dd> 
<dt>5.</dt> 
<dd>all macros defined on this call-level are discarded</dd>
</dl> <h2>BUILT-IN MACROS</h2>
<p>RPM supports the following built-in macros for various operations. Built-in macros cannot be undefined or overridden.</p>
<p>Note: The <b>%{name:arg}</b> style is used here as it's the most backwards compatible and does not require quoting for whitespace, but it can generally be replaced with the other expansion forms too. Built-ins taking multiple arguments must use other styles, as indicated below.</p> <h3>Macro manipulation</h3>
<p>The macro primitives are used for macro manipulation in spec files and other macros. Note that all these operate on the macro name <i>without</i> the preceding <b>%</b>-character.</p>
<p><b>%define</b> [<i>DEFOPTS</i>] <i>NAME</i>[([<i>OPTIONS</i>])] <i>BODY</i></p>
<p>This is the primary way to define macros. By default, a <b>%define</b> is declarative: no macro expansion takes place and it has no side-effects. Macros are placed in the current scope by default: local inside parametric macros, otherwise global.</p><p>The <b>%define</b> macro accepts the following options (<i>DEFOPTS</i>):</p>
<p><b>-e</b></p>
<p>Expand body at the time of definition, making the result the actual macro body.</p><p><b>-g</b></p><p>Place macro in the global context. Has no effect outside parametric macros.</p>
<p><b>%define -eg</b> is identical to using <b>%global</b>.</p>
<p>Example:</p> <pre>%define mypath /usr/bin/mine</pre> <p><b>%global</b> <i>NAME</i>[([<i>OPTIONS</i>])] <i>BODY</i></p>
<p>The <b>%global</b> primitive is identical in syntax to <b>%define</b>, but has two critically important behavioral differences: as it's name suggests, a macro defined with <b>%global</b> always has a global scope regardless of where it's used.</p><p>The second difference is that the <i>BODY</i> is expanded once at the time of definition and the expansion becomes the actual macro body. Thus, arbitrary code execution and side-effects may occur when <b>%global</b> is used, depending on the contents and the other macros used in <i>BODY</i>. The latter can be handy for avoiding redundant, possibly expensive macro expansions if the value does not change, but be aware of the side-effects.</p>
<p>Note that while <b>%global</b> technically accepts an <i>OPTIONS</i> field, it is ill-suited for defining parametric macros because of the <i>BODY</i> expansion behavior.</p>
<p>Example:</p> <pre>%global snapver 0-0.48.20240616git</pre> <p><b>%undefine</b> <i>NAME</i></p>
<p>Note that <b>%undefine</b> only pops a macro definition from the stack, so using it does <i>not</i> guarantee that <i>NAME</i> is undefined after calling <b>%undefine</b> on it. Automatic macros and built-in macros cannot be undefined.</p><p>Example:</p> <pre>%undefine mypath</pre> <p><b>%{load:</b><i>FILE</i><b>}</b></p>
<p>Load an <b>rpm-macrofile</b>(5) file. (Added: 4.12.0)</p><p>Example:</p> <pre>%{load:/some/dir/macros.foo}</pre> <h3>Macro expansion</h3>
<p><b>%{expand:</b><i>BODY</i><b>}</b></p>
<p>Expand <i>BODY</i> as if it were a macro body. Useful for increased indirection, such as to expand a macro name constructed from two or more macros.</p><p>Example:</p> <pre>%{expand:%{foo_prefix}%{foo_suffix}}</pre> <p><b>%{expr:</b><i>EXPRESSION</i>}</p>
<p>Expand <i>EXPRESSION</i>. See <b>Expression expansion</b>. (Added: 4.15.0)</p><p>Example:</p> <pre>%{expr:5*1024}</pre> <p><b>%{lua:</b><i>LUA-CODE</i><b>}</b></p>
<p>Expand to output of <i>LUA-CODE</i> using the embedded Lua interpreter. See <b>Lua expansion</b>.</p><p>Example:</p> <pre>%{lua:for i=65,90 do print(string.char(i)) end}</pre> <p><b>%{macrobody:</b><i>NAME</i><b>}</b></p>
<p>Expand to the literal body of the macro <i>NAME</i>. (Added: 4.16.0)</p><p>Example:</p> <pre>%{macrobody:_libdir}</pre> <h3>String operations</h3>
<p><b>%dnl</b></p>
<p>Discard to next line (without expanding anything). <b>%dnl</b> is the recommended way to comment out things in spec files because it works everywhere and disables macro processing for that line. (Added: 4.15.0)</p><p>Example:</p> <pre>%dnl This is a comment on %{mymacro} behavior</pre> <p><b>%{gsub </b><i>STRING</i>, <i>PATTERN</i>, <i>REPL</i> [,<i>N</i>]<b>}</b></p>
<p>Replace all (or <i>N</i> first if given) occurrences of <i>PATTERN</i> in <i>STRING</i> by <i>REPL</i>.</p><p>Added: 4.19.0</p>
<p>Example:</p> <pre>%{gsub aabbaacc aa dd 1}</pre> <p><b>%{len:</b><i>STRING</i><b>}</b></p>
<p>Expand to length of <i>STRING</i>. (Added: 4.19.0)</p><p>Example:</p> <pre>%{len:9bf7da058a7c582878310e75be3d56a5a8b67f95}</pre> <p><b>%{lower:</b><i>STRING</i><b>}</b></p>
<p>Expand to lowercase <i>STRING</i>. (Added: 4.19.0)</p><p>Example:</p> <pre>%{lower:CamelCase}'</pre> <p><b>%{quote:</b><i>STRING</i><b>}</b></p>
<p>Quote arguments for passing empty strings and strings with embedded whitespace as parametric macro arguments. (Added: 4.14.0)</p><p>Example:</p> <pre>%myzip -x %{quote:empty spaces.zip}</pre> <p><b>%{rep </b><i>STRING</i>, <i>N</i> [,<i>SEP</i>]<b>}</b></p>
<p>Expand to a string that is the concatenation of <i>N</i> copies of <i>STRING</i>, separated by <i>SEP</i> (if specified).</p><p>Added: 4.19.0</p>
<p>Example:</p> <pre>%{rep a 5}</pre> <p><b>%{reverse:</b><i>STRING</i><b>}</b></p>
<p>Reverse a string. (Added: 4.19.0)</p><p>Example:</p> <pre>%{reverse:tac}</pre> <p><b>%{shescape:</b><i>STRING</i><b>}</b></p>
<p>Single quote <i>STRING</i> with escapes for use in shell. (Added: 4.18.0)</p><p>Example:</p> <pre>%{shescape:foo's}</pre> <p><b>%{shrink:</b><i>STRING</i><b>}</b></p>
<p>Trim leading and trailing whitespace from <i>STRING</i>, reduce intermediate whitespace to a single space. (Added: 4.14.0)</p><p>Example:</p> <pre>%{shrink:aa  bb   ccc   }</pre> <p><b>%{span:</b><i>STRING</i><b>}</b></p>
<p>As-is string, handy for wrapping multiline macros. (Added: 6.0.0)</p><p>Example:</p> <pre>%{span:
	%one thing
	%another thing
}</pre> <p><b>%{sub </b><i>STRING</i>, <i>I</i>, [,<i>J</i>]<b>}</b></p>
<p>Expand to substring of <i>STRING</i> that starts at <b>I</b> and continues until <b>J</b>. <b>I</b> and <b>J</b> can be negative to index from the string's end. If <b>J</b> is absent, then it is assumed to be equal to <b>-1</b> (ie. string end).</p><p>Added: 4.19.0</p>
<p>Example:</p> <pre>*%{sub myfile.zip 3 6}*</pre> <p><b>%{upper:</b><i>STRING</i><b>}</b></p>
<p>Expand to uppercase <i>STRING</i>. (Added: 4.19.0)</p><p>Example:</p> <pre>%{upper:CamelCase}'</pre> <h3>File and path operations</h3>
<p><b>%{basename:</b><i>PATH</i><b>}</b></p>
<p><b><a href="/docs/linux/man/1-basename/">basename</a></b>(1) macro analogue.</p><p>Example:</p> <pre>%{basename:/some/dir/file.suf}</pre> <p><b>%{dirname:</b><i>PATH</i><b>}</b></p>
<p><b><a href="/docs/linux/man/1-dirname/">dirname</a></b>(1) macro analogue.</p><p>Example:</p> <pre>%{dirname:/some/dir/file.suf}</pre> <p><b>%{exists:</b><i>PATH</i><b>}</b></p>
<p>Test file existence, expands to 1/0. (Added: 4.18.0)</p><p>Example:</p> <pre>%{exists:%{builddir}/myflag.txt}</pre> <p><b>%{suffix:</b><i>PATH</i><b>}</b></p>
<p>Expand to suffix part of a filename.</p><p>Example:</p> <pre>%{suffix:myfile.zip}</pre> <p><b>%{url2path:</b><i>URL</i><b>}</b></p>
<p>Convert url to a local path.</p><p>Example:</p> <pre>%{url2path:http://rpm.org/not/there}</pre> <p><b>%{uncompress:</b><i>PATH</i><b>}</b></p>
<p>Expand to a command for outputting argument <i>PATH</i> to standard output, uncompressing as needed.</p><p>Note: for unpackaging sources in <b>rpm-spec</b>(5) files, consider calling <b><a href="/docs/linux/man/1-rpmuncompress/">rpmuncompress</a></b>(1) directly instead.</p>
<p>Example:</p> <pre>%{uncompress /my/source.tar.gz}</pre> <p><b>%{xdg:</b><i>KIND</i><b>}</b></p>
<p>Expand to XDG base directory paths. Supported values for <i>KIND</i> are:</p><ul> <li><b>cache</b>: user-specific non-essential (cached) data</li> <li><b>config</b>: user-specific configuration files</li> <li><b>data</b>: user-specific data files</li> <li><b>state</b>: user-specific state data</li>
</ul>
<p>Added: 6.0.0</p>
<p>Example:</p> <pre>%{xdg config}</pre> <h3>Environment info</h3>
<p><b>%getncpus</b></p>
<p>Expand to the number of available CPUs. (Added: 4.15.0)</p>
<p><b>%{getncpus:</b><i>KIND</i><b>}</b></p>
<p>Expand to the number of available CPUs, supported valued for <i>KIND</i> are</p><ul> <li><b>total</b>: total number of available CPUs (same as <b>%getncpus</b>)</li> <li><b>proc</b>: number of available CPUs for processes</li> <li><b>thread</b>: number of available CPUs for threads</li>
</ul>
<p><b>proc</b> and <b>thread</b> account for available memory, including address space limitations for threads.</p>
<p>Added: 4.19.0.</p>
<p>Example:</p> <pre>%{getncpus proc}</pre> <p><b>%getconfdir</b></p>
<p>Expand to RPM &quot;home&quot; directory (typically /usr/lib/rpm).</p>
<p><b>%{getenv:</b><i>NAME</i><b>}</b></p>
<p><b><a href="/docs/linux/man/3-getenv/">getenv</a></b>(3) macro analogue.</p><p>Example:</p> <pre>%{getenv:HOME}</pre> <p><b>%rpmversion</b></p>
<p>Expand to running RPM version.</p> <h3>Output</h3>
<p><b>%{echo:</b><i>STRING</i><b>}</b></p>
<p>Print <i>STRING</i> to process standard output.</p><p>Example:</p> <pre>%{echo:Building with foo}</pre> <p><b>%{warn:</b><i>STRING</i><b>}</b></p>
<p>Print <i>STRING</i> prefixed with &quot;warning: &quot; to process standard error.</p><p>Example:</p> <pre>%{warning:Foo is deprecated}</pre> <p><b>%{error:</b><i>STRING</i><b>}</b></p>
<p>Print <i>STRING</i> prefixed with &quot;error: &quot; to process standard error and flag an error in the macro processor.</p><p>Example:</p> <pre>%{error:Invalid argument}</pre> <p><b>%verbose</b></p>
<p>Expand to 1/0 whether RPM is in verbose mode or not. (Added: 4.17.1)</p>
<p><b>%{verbose:</b><i>STRING</i><b>}</b></p>
<p>Expand to <i>STRING</i> if RPM is in verbose mode, the empty string if not. (Added: 4.17.1)</p><p>Example:</p> <pre>%{verbose:-x}</pre> <h3>Spec specific macros</h3>
<p><b>%{S:</b><i>NUMBER</i><b>}</b></p>
<p>Expand to the filename of the specified Source <i>NUMBER</i>. <b>%{S:n}</b> is equivalent to <b>%{SOURCEn}</b>.</p>
<p><b>%{P:</b><i>NUMBER</i><b>}</b></p>
<p>Expand to the filename of the specified Patch <i>NUMBER</i>. <b>%{P:n}</b> is equivalent to <b>%{PATCHn}</b>.</p> <h3>Diagnostics</h3>
<p><b>%trace</b></p>
<p>Toggle print of debugging information before/after expansion.</p>
<p><b>%dump</b></p>
<p>Print the active (i.e. non-covered) macro table.</p>
<p><b>%__file_name</b></p>
<p>Expand to current filename (if parsing a file). (Added: 4.15)</p>
<p><b>%__file_lineno</b></p>
<p>Expand to current line number in current file (if parsing a file). (Added: 4.15)</p> <h2>EXAMPLES</h2> <h3>Example 1. Define a simple macro</h3>
<p>Define macro <b>mylib</b> to a path relative to <b>%{_libdir}</b> macro in a spec:</p>
 <pre>%define mylib %{_libdir}/mine</pre> <h3>Example 2. Define a parametric macro</h3>
<p>Define parametric macro <b>myhelper</b> which executes the program specified by <b>%myprog</b> with it's first argument and always passing the option <b>--some-opt</b> to it, and additionally the <b>--xtra</b> option if it received the <b>-x</b> option itself:</p>
 <pre>%define myhelper(x) %{myprog} --some-opt %{?-x:--xtra} %{1}</pre> <h3>Example 3. Define a macro utilizing shell expansion</h3>
<p>Define macro <b>%today</b> that expands to the current date in <i>YYMMDD</i> format by calling the <b><a href="/docs/linux/man/1-date/">date</a></b>(1) shell utility. Note the 2nd <b>%</b> needed to escape the arguments to <b><a href="/docs/linux/man/1-date/">date</a></b>(1):</p>
 <pre>%define today %(date +%%y%%m%%d)</pre> <h3>Example 4. Define a macro conditionally</h3>
<p>Define macro <b>mypath</b> if it wasn't previously defined:</p>
 <pre>%{!?mypath: %define mypath /some/where}</pre> <h3>Example 5. Conditional expansion</h3>
<p>Expands to <b>1</b> if <b>use_foo</b> is defined and <b>0</b> otherwise:</p>
 <pre>%{?use_foo:1}%{!?use_foo:0}</pre> <h3>Example 6. Expressions</h3>
<p>Calculate 5 * 1024:</p>
 <pre>%[5 * 1024]</pre> <p>Expand to literal <b>true</b> or <b>false</b> depending on a condition:</p>
 <pre>%[1 &lt; 2 ? &quot;true&quot; : &quot;false&quot;]</pre> <p>Compare versions, expanding to <b>1</b> or <b>0</b> on true/false:</p>
 <pre>%[ v&quot;3.1.0-1&quot; &lt; v&quot;1.0~alpha-2&quot; ? 1 : 0]</pre> <p>Expands to <b>1</b> if <b>%aa</b> expands to <b>5</b>, otherwise expands to <b>2</b>:</p>
 <pre>%[ &quot;%{aa}&quot; == &quot;5&quot; ? 1 : 2]</pre> <h3>Example 7. Literal macros</h3>
<p>Define a macro whose body contains literal <b>%</b> characters, possibly overlapping with other macros:</p>
 <pre>%mymacro 1.2.3
%aa %mymacro
%bb&lt;l&gt; %mymacro</pre> <p><b>%aa</b> expands to <b>1.2.3</b>, whereas <b>%bb</b> expands to <b>%mymacro</b>.</p>
 <pre>%cc some%%thing
%dd&lt;l&gt; some%%thing</pre> <p><b>%cc</b> expands to <b>some%thing</b>, whereas <b>%dd</b> expands to <b>some%%thing</b>.</p> <h3>Example 8. One-shot macros</h3>
<p>Define a one-shot <b>_python_platlib</b> macro to output Python platform library path:</p>
 <pre>%_python_platlib&lt;o&gt; %(python -c &quot;import sysconfig; print(sysconfig.get_path('platlib'))&quot;)</pre> <p>The Python interpreter will only be invoked on the first use of this macro, the result of that expansion is pushed as a literal macro on top of the original.</p> <h2>DEBUGGING</h2>
<p>Some useful tools for working with and troubleshooting macros:</p>
<p><b>rpm --eval &quot;</b><i>VALUE</i><b>&quot;</b></p>
<p>Expand <i>VALUE</i> on the command line.</p>
<p><b>rpm --define &quot;aa 11&quot; --eval &quot;%aa&quot;</b></p>
<p>Define and evaluate a macro on the command line.</p>
<p><b>rpm --eval &quot;%global unamer %(uname -r)&quot; --eval &quot;%{macrobody:unamer}&quot;</b></p>
<p>Define and examine macro body using <b>%global</b> on the command line.</p>
<p><b>rpm --eval &quot;%define unamer %(uname -r)&quot; --eval &quot;%{macrobody:unamer}&quot;</b></p>
<p>Define and examine macro body using <b>%define</b> on the command line.</p>
<p><b>rpmlua</b></p>
<p>Run an interactive shell in the embedded Lua environment.</p>
<p><b>rpmlua -e 'print(macros.defined(&quot;_libdir&quot;))'</b></p>
<p>Using the embedded Lua interpreter in standalone form, print print 1/0 whether macro <b>_libdir</b> is defined or not.</p>
<p><b>rpmspec --shell</b></p>
<p>Run an interactive shell in the macro environment.</p>
<p><b>rpmspec --shell telnet.spec</b></p>
<p>Run an interactive shell in the macro environment after parsing <b>telnet.spec</b>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-rpm/">rpm</a></b>(8) <b>rpm-common</b>(8) <b>rpm-macrofile</b>(5) <b>rpm-config</b>(5) <b>rpm-lua</b>(7) <b><a href="/docs/linux/man/1-rpmspec/">rpmspec</a></b>(1) <b><a href="/docs/linux/man/1-rpmlua/">rpmlua</a></b>(1)</p>
