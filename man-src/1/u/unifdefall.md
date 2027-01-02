---
title: "unifdefall(1)"
name: "unifdefall"
section: "1"
letter: "u"
url: "/docs/linux/man/1-unifdefall/"
description: "unifdef, unifdefall – remove preprocessor conditionals from code"
---

<p><code>unifdef</code>, <code>unifdefall</code> – remove preprocessor conditionals from code</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>unifdef</code></td> <td>[<code>-bBcdehKkmnsStV</code>] [<code>-I</code><var>path</var>] [<code>-[i]D</code><var>sym</var>[=<var>val</var>]] [<code>-[i]U</code><var>sym</var>] <var>...</var> [<code>-f</code> <var>defile</var>] [<code>-x</code> {<var>012</var>}] [<code>-M</code> <var>backext</var>] [<code>-o</code> <var>outfile</var>] [<var>infile ...</var>]</td> </tr>
</table><table> <tr> <td><code>unifdefall</code></td> <td>[<code>-I</code><var>path</var>] <var>...</var> <var>file</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <code>unifdef</code> utility selectively processes conditional <a href="/docs/linux/man/1-cpp/">cpp</a>(1) directives. It removes from a file both the directives and any additional text that they specify should be removed, while otherwise leaving the file alone.</p>
<p>The <code>unifdef</code> utility acts on <code>#if</code>, <code>#ifdef</code>, <code>#ifndef</code>, <code>#elif</code>, <code>#else</code>, and <code>#endif</code> lines, using macros specified in <code>-D</code> and <code>-U</code> command line options or in <code>-f</code> definitions files. A directive is processed if the macro specifications are sufficient to provide a definite value for its control expression. If the result is false, the directive and the following lines under its control are removed. If the result is true, only the directive is removed. An <code>#ifdef</code> or <code>#ifndef</code> directive is passed through unchanged if its controlling macro is not specified. Any <code>#if</code> or <code>#elif</code> control expression that has an unknown value or that <code>unifdef</code> cannot parse is passed through unchanged. By default, <code>unifdef</code> ignores <code>#if</code> and <code>#elif</code> lines with constant expressions; it can be told to process them by specifying the <code>-k</code> flag on the command line.</p>
<p>It understands a commonly-used subset of the expression syntax for <code>#if</code> and <code>#elif</code> lines: integer constants, integer values of macros defined on the command line, the <code>defined</code>() operator, the operators <code>!</code>, <code>~</code>, <code>-</code> (unary), <code>*</code>, <code>/</code>, <code>%</code>, <code>+</code>, <code>-</code>, <code>&lt;</code>, <code>&lt;=</code>, <code>&gt;</code>, <code>&gt;=</code>, <code>==</code>, <code>!=</code>, <code>&amp;</code>, <code>^</code>, <code>|</code>, <code>&amp;&amp;</code>, <code>||</code>, and parenthesized expressions. Division by zero is treated as an unknown value. A kind of “short circuit” evaluation is used for the <code>&amp;&amp;</code> operator: if either operand is definitely false then the result is false, even if the value of the other operand is unknown. Similarly, if either operand of <code>||</code> is definitely true then the result is true.</p>
<p>When evaluating an expression, <code>unifdef</code> does not expand macros first. The value of a macro must be a simple number, not an expression. A limited form of indirection is allowed, where one macro's value is the name of another.</p>
<p>In most cases, <code>unifdef</code> does not distinguish between object-like macros (without arguments) and function-like macros (with arguments). A function-like macro invocation can appear in <code>#if</code> and <code>#elif</code> control expressions. If the macro is not explicitly defined, or is defined with the <code>-D</code> flag on the command-line, or with <code>#define</code> in a <code>-f</code> definitions file, its arguments are ignored. If a macro is explicitly undefined on the command line with the <code>-U</code> flag, or with <code>#undef</code> in a <code>-f</code> definitions file, it may not have any arguments since this leads to a syntax error.</p>
<p>The <code>unifdef</code> utility understands just enough about C to know when one of the directives is inactive because it is inside a comment, or cannot be evaluated because it is split by a backslash-continued line. It spots unusually-formatted preprocessor directives and passes them through unchanged when the layout is too odd for it to handle. (See the BUGS section below.)</p>
<p>A script called <code>unifdefall</code> can be used to remove all conditional <a href="/docs/linux/man/1-cpp/">cpp</a>(1) directives from a file. It uses <code>unifdef</code> <code>-s</code> and <code>cpp</code> <code>-dM</code> to get lists of all the controlling macros and their definitions (or lack thereof), then invokes <code>unifdef</code> with appropriate arguments to process the file.</p> <h2>OPTIONS</h2>
<dl> 
<dt><code>-D</code><var>sym</var>=<var>val</var></dt> 
<dd>Specify that a macro is defined to a given value.  </dd> 
<dt><code>-D</code><var>sym</var></dt> 
<dd>Specify that a macro is defined to the value 1.  </dd> 
<dt><code>-U</code><var>sym</var></dt> 
<dd>Specify that a macro is undefined. <p>If the same macro appears in more than one argument, the last occurrence dominates.</p>  </dd> 
<dt><code>-iD</code><var>sym</var>[=<var>val</var>]</dt> <dd style="width: auto;"> </dd> 
<dt><code>-iU</code><var>sym</var></dt> 
<dd>C strings, comments, and line continuations are ignored within <code>#ifdef</code> and <code>#ifndef</code> blocks controlled by macros specified with these options.  </dd> 
<dt><code>-f</code> <var>defile</var></dt> 
<dd>The file <var>defile</var> contains <code>#define</code> and <code>#undef</code> preprocessor directives, which have the same effect as the corresponding <code>-D</code> and <code>-U</code> command-line arguments. You can have multiple <code>-f</code> arguments and mix them with <code>-D</code> and <code>-U</code> arguments; later options override earlier ones. <p>Each directive must be on a single line. Object-like macro definitions (without arguments) are set to the given value. Function-like macro definitions (with arguments) are treated as if they are set to 1.</p> <p><i>Warning:</i> string literals and character constants are not parsed correctly in <code>-f</code> files.</p>  </dd> 
<dt><code>-b</code></dt> 
<dd>Replace removed lines with blank lines instead of deleting them. Mutually exclusive with the <code>-B</code> option.  </dd> 
<dt><code>-B</code></dt> 
<dd>Compress blank lines around a deleted section. Mutually exclusive with the <code>-b</code> option.  </dd> 
<dt><code>-c</code></dt> 
<dd>Complement, i.e., lines that would have been removed or blanked are retained and vice versa.  </dd> 
<dt><code>-d</code></dt> 
<dd>Turn on printing of debugging messages.  </dd> 
<dt><code>-e</code></dt> 
<dd>By default, <code>unifdef</code> will report an error if it needs to remove a preprocessor directive that spans more than one line, for example, if it has a multi-line comment hanging off its right hand end. The <code>-e</code> flag makes it ignore the line instead.  </dd> 
<dt><code>-h</code></dt> 
<dd>Print help.  </dd> 
<dt><code>-I</code><var>path</var></dt> 
<dd>Specifies to <code>unifdefall</code> an additional place to look for <code>#include</code> files. This option is ignored by <code>unifdef</code> for compatibility with <a href="/docs/linux/man/1-cpp/">cpp</a>(1) and to simplify the implementation of <code>unifdefall</code>.  </dd> 
<dt><code>-K</code></dt> 
<dd>Always treat the result of <code>&amp;&amp;</code> and <code>||</code> operators as unknown if either operand is unknown, instead of short-circuiting when unknown operands can't affect the result. This option is for compatibility with older versions of <code>unifdef</code>.  </dd> 
<dt><code>-k</code></dt> 
<dd>Process <code>#if</code> and <code>#elif</code> lines with constant expressions. By default, sections controlled by such lines are passed through unchanged because they typically start “<code>#if 0</code>” and are used as a kind of comment to sketch out future or past development. It would be rude to strip them out, just as it would be for normal comments.  </dd> 
<dt><code>-m</code></dt> 
<dd>Modify one or more input files in place. If an input file is not modified, the original is preserved instead of being overwritten with an identical copy.  </dd> 
<dt><code>-M</code> <var>backext</var></dt> 
<dd>Modify input files in place, and keep backups of the original files by appending the <var>backext</var> to the input filenames. A zero length <var>backext</var> behaves the same as the <code>-m</code> option.  </dd> 
<dt><code>-n</code></dt> 
<dd>Add <code>#line</code> directives to the output following any deleted lines, so that errors produced when compiling the output file correspond to line numbers in the input file.  </dd> 
<dt><code>-o</code> <var>outfile</var></dt> 
<dd>Write output to the file <var>outfile</var> instead of the standard output when processing a single file.  </dd> 
<dt><code>-s</code></dt> 
<dd>Instead of processing an input file as usual, this option causes <code>unifdef</code> to produce a list of macros that are used in preprocessor directive controlling expressions.  </dd> 
<dt><code>-S</code></dt> 
<dd>Like the <code>-s</code> option, but the nesting depth of each macro is also printed. This is useful for working out the number of possible combinations of interdependent defined/undefined macros.  </dd> 
<dt><code>-t</code></dt> 
<dd>Disables parsing for C strings, comments, and line continuations, which is useful for plain text. This is a blanket version of the <code>-iD</code> and <code>-iU</code> flags.  </dd> 
<dt><code>-V</code></dt> 
<dd>Print version details.  </dd> 
<dt><code>-x</code> {<var>012</var>}</dt> 
<dd>Set exit status mode to zero, one, or two. See the EXIT STATUS section below for details.</dd>
</dl>
<p>The <code>unifdef</code> utility takes its input from <i>stdin</i> if there are no <var>file</var> arguments. You must use the <code>-m</code> or <code>-M</code> options if there are multiple input files. You can specify inut from stdin or output to stdout with ‘<code>-</code>’.</p>
<p>The <code>unifdef</code> utility works nicely with the <code>-D</code><var>sym</var> option of <a href="/docs/linux/man/1-diff/">diff</a>(1).</p> <h2>EXIT STATUS</h2>
<p>In normal usage the <code>unifdef</code> utility's exit status depends on the mode set using the <code>-x</code> option.</p>
<p>If the exit mode is zero (the default) then <code>unifdef</code> exits with status 0 if the output is an exact copy of the input, or with status 1 if the output differs.</p>
<p>If the exit mode is one, <code>unifdef</code> exits with status 1 if the output is unmodified or 0 if it differs.</p>
<p>If the exit mode is two, <code>unifdef</code> exits with status zero in both cases.</p>
<p>In all exit modes, <code>unifdef</code> exits with status 2 if there is an error.</p>
<p>The exit status is 0 if the <code>-h</code> or <code>-V</code> command line options are given.</p> <h2>DIAGNOSTICS</h2>
<ul> <li>EOF in comment</li> <li>Inappropriate <code>#elif</code>, <code>#else</code> or <code>#endif</code></li> <li>Missing macro name in #define or #undef</li> <li>Obfuscated preprocessor control line</li> <li>Premature EOF (with the line number of the most recent unterminated <code>#if</code>)</li> <li>Too many levels of nesting</li> <li>Unrecognized preprocessor directive</li> <li>Unterminated char or string literal</li>
</ul> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-cpp/">cpp</a>(1), <a href="/docs/linux/man/1-diff/">diff</a>(1)</p>
<p>The unifdef home page is http://dotat.at/prog/unifdef</p> <h2>HISTORY</h2>
<p>The <code>unifdef</code> command appeared in 2.9BSD. ANSI C support was added in FreeBSD 4.7.</p> <h2>AUTHORS</h2>
<p>The original implementation was written by Dave Yost &lt;<a href="mailto:Dave@Yost.com">Dave@Yost.com</a>&gt;. Tony Finch &lt;<a href="mailto:dot@dotat.at">dot@dotat.at</a>&gt; rewrote it to support ANSI C.</p> <h2>BUGS</h2>
<ul> <li>Expression evaluation is very limited.</li> <li>Character constants are not evaluated. String literals and character constants in <code>-f</code> definition files are ignored rather than parsed as part of a macro's replacement tokens.</li> <li>Only the basic form of C++ raw string literals is recognized, like <code>R&quot;(string)&quot;</code> without delimiters as in <code>R&quot;delimiter(string)delimiter&quot;</code>.</li> <li>Source files are processed one line at a time, so preprocessor directives split across more than one physical line (because of comments or backslash-newline) cannot be handled in every situation.</li> <li>Trigraphs are not recognized.</li> <li>There is no support for macros with different definitions at different points in the source file.</li> <li>The text-mode and ignore functionality does not correspond to modern <a href="/docs/linux/man/1-cpp/">cpp</a>(1) behaviour.</li>
</ul>
<p>Please send bug reports by email to &lt;<a href="mailto:dot@dotat.at">dot@dotat.at</a>&gt;.</p>
