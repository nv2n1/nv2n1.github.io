---
title: "icmscript(7)"
name: "icmscript"
section: "7"
letter: "i"
url: "/docs/linux/man/7-icmscript/"
description: "icmscript – The C-like icmake scripting language"
---

<p>icmscript – The <b>C</b>-like <i>icmake</i> scripting language</p> <h2>DESCRIPTION</h2>
<p><b>Icmake</b>(1) is a generic tool handling program maintenance that can be used as an alternative for <b><a href="/docs/linux/man/1-make/">make</a></b>(1). It’s a generic tool in that <i>icmake</i>-scripts, written in a language closely resembling the <b>C</b> programming language, can perform tasks that are traditionally the domain of scripting languages.</p>
<p><b>Icmake</b> allows programmers to use a programming language (closely resembling the <b>C</b>-programming language) to define the actions that are required for (complex) program maintenance. For this, <b>icmake</b> offers various special operators as well as a set of support functions that have shown their usefulness in program maintenance.</p>
<p>This man-page covers the <b>icmake</b> scripting language in de following sections:</p>
<dl> 
<dt>o</dt> 
<dd><b>DATA TYPES</b> <br/> - <i>int, list, string</i>, and <i>void</i> (for functions);</dd> 
<dt>o</dt> 
<dd><b>OUTLINE</b> <br/> - outline of <b>icmake</b> scripts: what are their requirements, the structure and organization of their <i>main</i>-functions.</dd> 
<dt>o</dt> 
<dd><b>PREPROCESSOR DIRECTIVES</b> <br/> - supported preprocessor directives, like <i>#include</i> and <i>#define</i>;</dd> 
<dt>o</dt> 
<dd><b>PREDEFINED CONSTANTS</b> <br/> - like <i>O_FILE, OFF</i>, and <i>S_IFREG</i>;</dd> 
<dt>o</dt> 
<dd><b>OPERATORS</b> <br/> - like <i>+, younger</i>, and casts</dd> 
<dt>o</dt> 
<dd><b>FLOW CONTROL</b> <br/> - <i>if, for, while</i>, etc. (the <i>switch</i> is not available);</dd> 
<dt>o</dt> 
<dd><b>PREDEFINED FUNCTIONS</b> <br/> - executing programs, changing directories, operations on <i>string</i> and <i>list</i> type variables, etc.. Functions are marked as <i>INT FUNCTIONS</i>, <i>LIST FUNCTIONS</i>, <i>STRING</i> <i>FUNCTIONS</i></dd> 
<dt>o</dt> 
<dd><b>USER DEFINED FUNCTIONS</b> <br/> - at least <i>main</i>, with or without its common parameters <i>argc, argv,</i> and <i>envp</i>.  </dd>
</dl> <h2>DATA TYPES</h2>
<p><b>Icmake</b> supports the following five data and value types:</p>
<dl> 
<dt>o</dt> 
<dd><i>ASCII character constants</i> <br/> ASCII character constants are ascii-characters, surrounded by single or double quotes. Single characters (e.g., <i>’a’</i>) represent the character itself. Standard escape sequences (e.g., <i>’\n’</i>) are supported and are converted to their well-known values (e.g., <i>’\n’</i> represents ascii value 10 (decimal)). Non-standard escape sequences (e.g., <i>’\x’</i>) are converted to the ascii character following the escape character (so <i>’\x’</i> equals <i>’x’</i>). Escaped sequences consisting of three octal digits represent the ascii character corresponding to the octal value, modulo 256 (e.g., <i>’\113’</i> represents <i>’K’</i>). Escape sequences consisting of an x followed by two hexadecimal digits represent the ascii character corresponding to the hexadecimal value (e.g., <i>’\x4b’</i>, also representing <i>’K’</i>);</dd> 
<dt>o</dt> 
<dd><i>int</i> <br/> Integral values, ranging from <i>-0x8000</i> through <i>0x7fff</i>. <i>int</i> constants may be specified as decimal numbers (starting with digits 1 through 9), octal numbers (starting with 0, followed by one or more octal digits), hexadecimal numbers (starting with 0x, followed by one or more hexadecimal digits), or as <i>ASCII</i> character constants;</dd> 
<dt>o</dt> 
<dd><i>string</i> <br/> Text values: text (or `string’) constants are delimited by double or single quotes. Multiple string constants may be concatenated, but a single string constant may not span multiple lines. Multiple string constants, only separated by white space (i.e., blanks, newlines, comment) are concatenated and are considered one single string constant. To indicate an end-of-line in a string constant use the <i>\n</i> escape sequence;</dd> 
 
<dd>If arithmetic expressions use at least one <i>int</i> operand then those expressions may also contain single character ASCII constants using double or single quotes. In those cases they represent the ascii-values of their characters.</dd> 
 
<dd>Conversely, ASCII character constants using single quotes may be used in situations where string operands are expected;</dd> 
<dt>o</dt> 
<dd><i>list</i> <br/> A <i>list</i> is a data structure containing a series of individually accessible <i>string</i> values. When a list contains elements, its first element has index 0;</dd> 
 
<dd>Lists may be written to the standard output stream or to file (using <i>printf</i> or <i>fprintf</i>). Lists can also be inserted into <i>string</i> variables using the function <i>strformat</i>. In these cases all (space delimited) elements of the lists are inserted into their destinations;</dd> 
 
<dd>Lists can also be defined as constants. They consist of an optional series of comma separated string constants surrounded by a pair of square brackets. E.g., <pre>    list words = [&quot;a&quot;, &quot;list&quot;, &quot;constant&quot;];
    </pre>  </dd> 
<dt>o</dt> 
<dd><i>void</i> <br/> The type <i>void</i> is used when defining functions which do not return values. Alternatively, functions may return <i>int, string</i> or <i>list</i> values (cf. section <b>USER DEFINED FUNCTIONS</b>).  </dd>
</dl>
<p>Variables can be defined at the global level and inside functions (not only at the top of compound statements but also between statements and in the initialization section of for- and if-statements). When defined inside functions, the standard <b>C</b> scoping and visibility rules apply. Variables are strongly typed, and cannot have type <i>void</i>.</p>
<p>Variables may be initialized when they are defined. Initializations are expressions which may use predefined or user-defined functions, constant values, and values of variables. Functions or variables that are used for initialization must be visible at the initialization point.</p> <h2>OUTLINE</h2>
<p><b>Icmake</b> scripts require a user-defined function <i>main</i>. The function <i>main</i> has three optional parameters, which may be omitted from the last one (<i>envp</i>) to the first one (<i>argc</i>), like in <b>C</b>. Its full prototype is:</p>
<pre>    void main(int argc, list argv, list envp)
        </pre>
<p>or</p>
<pre>    int main(int argc, list argv, list envp)
        </pre>
<p>When a <i>void main</i> function ends (using a <i>return;</i> statement or when its execution reaches its body’s closing curly) the value 0 is returned to the operating system. When <i>int main</i> functions end using <i>return</i> statements then those statements must be provided with <i>int</i>-expressions. It’s OK when the execution of an <i>int main</i> function reaches its body’s closing curly, in which case 0 is automatically returned to the operating system</p>
<p>In <i>main</i> the parameter</p>
<dl> 
<dt>o</dt> 
<dd><i>argc</i> represents the number of elements in <i>argv</i>;</dd> 
<dt>o</dt> 
<dd><i>argv</i> contains the arguments, with element 0 being equal to the name of the <i>.bim</i> file, that were passed to the <i>.bim</i> file. The <b>OPTIONS</b> section of the <b>icmake</b>(1) manpage covers how these arguments are forwarded to the <b>icmake</b> script using options <i>-e, -s,</i> and <i>-t</i>.</dd> 
<dt>o</dt> 
<dd><i>envp</i> contains the `environment’ variables. The function <i>listlen</i> can be used to determine the number of its elements. Elements in <i>envp</i> use the format <i>variable=value</i>. Alternatively, the (predefined) function <i>getenv</i> can be used to retrieve a specific environment variable immediately.  </dd>
</dl>
<p>Example (the implementations of the user-defined functions <i>usage,</i> <i>modified,</i> and <i>compile</i> are left as an exercise for the reader):</p>
<pre>    void main(int argc, list argv)
    {
        if (argc == 1)
            usage(argv[0]);
        if (list toCompile = modified(&quot;*.cc&quot;))
        {
            for (int idx = listlen(toCompile); idx--; )
                compile(toCompile[idx]);
        }
    }
        </pre><p>When executing an <b>icmake</b> script <b>icmake’s</b> run-time support system first initializes all all global variables in the order of their definitions. Following this the function <i>main</i> is called. The script ends when <i>main</i> returns or when the function <i>exit</i> is called by the script.</p><h2>PREPROCESSOR DIRECTIVES</h2>
<p>Before actually compiling <b>icmake</b> scripts they are first pre-processed by the <b>icmake</b> pre-processor. The pre-processor removes comment, includes files specified by <i>include</i>-directives, and processes <i>#define</i> and comparable directives.</p>
<p>The following preprocessor directives are recognized:</p>
<dl> 
<dt>o</dt> 
<dd>comment: <br/> standard <b>C</b> comment (everything from <i>/*</i> through <i>*/</i>) as well as comment-to-end-of-line (starting at <i>//</i>, continuing to the end of the line) is ignored;</dd> 
<dt>o</dt> 
<dd>Shell startup: The first line of the <b>icmake</b>-script may start with <i>#!path</i>, where <i>path</i> defines the (usually absolute) location of the <b>icmake</b> program. By making the script executable, it can be called without explicitly calling <b>icmake</b>.</dd> 
 
<dd>E.g., if the first line of an (executable) icmake script ’icm’ (without extension) contains <pre>    #!/usr/bin/icmake -t.
        </pre> then <i>icm</i> can be issued as a command, interpreting the remaining lines of the script as an <b>icmake</b> source which is compiled and then executed by <b>icmake</b>. The <b>icmake</b>(1) man-page’s section <b>EXECUTING</b> <b>ICMAKE SCRIPTS</b> covers the elements of the first line of <b>icmake</b> scripts.</dd> 
<dt>o</dt> 
<dd><i>#include &quot;filename&quot;</i> <br/> The file <i>filename</i> is included at the location of the directive;</dd> 
<dt>o</dt> 
<dd><i>#include &lt;filename&gt;</i> <br/> The file <i>filename</i> is included at the location of the <i>#include</i> directive; <i>filename</i> is searched in the colon-separated directories specified by the <i>IM</i> environment variable. The first occurrence of <i>filename</i> in the directories specified by the <i>IM</i> environment variable is used;</dd> 
<dt>o</dt> 
<dd><i>#define identifier [definition]</i> <br/> The text <i>identifier</i> is replaced by <i>definition</i>. The definition may contain references to already defined identifiers, using the syntax <i>${identifier}</i>. If the <i>${identifier}</i> hasn’t been defined (yet), the literal text <i>${identifier}</i> is used. To prevent infinite recursion at most 100 <i>${identifier}</i> replacements are accepted;</dd> 
 
<dd>If the last character on a line is a backslash (<i>\</i>) then definitions continue at the next line. (the backslash is not included in the definition). The preprocessor concatenates double-quoted strings. Double quoted strings themselves may not span multiple lines. Multiple blanks (outside of double quoted strings) in definitions are contracted to a single space character;</dd> 
 
<dd>Following the <i>#define’s</i> identifier a definition may optional be provided. If omitted, the macro is defined, so it can be used in <i>#if(n)def</i> directives (see below), but in those cases these intentifiers are simply removed from <b>icmake</b> code statements.</dd> 
<dt>o</dt> 
<dd><i>#ifdef identifier</i> <br/> If the <i>identifier</i> macro was defined the next block of code (until a matching <i>#else</i> or <i>#endif</i> directive was read) is byte-compiled. Otherwise, the code block is ignored;</dd> 
<dt>o</dt> 
<dd><i>#ifndef identifier</i> <br/> If the <i>identifier</i> macro was <i>not</i> defined the next block of code (until a matching <i>#else</i> or <i>#endif</i> directive was detected) is byte-compiled. Otherwise, the code block is ignored;</dd> 
<dt>o</dt> 
<dd><i>#else</i> <br/> Terminates <i>#ifdef</i> and <i>#ifndef</i> code blocks, reversing the acceptance decision about the following code block. Only one <i>#else</i> directive can be associated with <i>#if(n)def</i> directives;</dd> 
<dt>o</dt> 
<dd><i>#endif</i> <br/> Terminates the code block starting beyond the matching <i>#ifdef</i>, <i>#ifndef</i> or <i>#else</i> directive. Associated <i>#if(n)def, #else</i>, and <i>#endif</i> directives must be specified in the same file;</dd> 
<dt>o</dt> 
<dd><i>#undef identifier</i> <br/> Remove <i>identifier</i> from the set of defined symbols. This does not affect the specification of any previously defined symbols using <i>identifier’s</i> definition. If <i>identifier</i> hasn’t been defined a warning is issued.  </dd>
</dl> <h2>PREDEFINED CONSTANTS</h2>
<p>The following predefined <i>int</i> constants are available (the functions listed in the <i>intended for</i> column are described in the upcoming sections covering the predefined functions):</p>
<table> <tr> </tr> <tr> <td>symbol</td> <td>value</td> <td>intended for</td> </tr> <tr> </tr> <tr> <td>O_ALL</td> <td>8</td> <td>makelist</td> </tr> <tr> <td>O_DIR</td> <td>2</td> <td>makelist</td> </tr> <tr> <td>O_FILE</td> <td>1</td> <td>makelist</td> </tr> <tr> <td>O_SUBDIR</td> <td>4</td> <td>makelist</td> </tr> <tr> </tr> <tr> <td>OFF</td> <td>0</td> <td>echo</td> </tr> <tr> <td>ON</td> <td>1</td> <td>echo</td> </tr> <tr> </tr> <tr> <td>P_CHECK</td> <td>0</td> <td>system calls</td> </tr> <tr> <td>P_NOCHECK</td> <td>1</td> <td>system calls</td> </tr> <tr> </tr> <tr> <td>S_IEXEC</td> <td>32</td> <td>stat</td> </tr> <tr> <td>S_IFCHR</td> <td>1</td> <td>stat</td> </tr> <tr> <td>S_IFDIR</td> <td>2</td> <td>stat</td> </tr> <tr> <td>S_IFREG</td> <td>4</td> <td>stat</td> </tr> <tr> <td>S_IREAD</td> <td>8</td> <td>stat</td> </tr> <tr> <td>S_IWRITE</td> <td>16</td> <td>stat</td> </tr> <tr> </tr> <tr> </tr>
</table>

<p>The following constants are architecture dependent:</p>
<table> <tr> </tr> <tr> <td>symbol</td> <td>1 when defined on the platform, otherwise 0</td> </tr> <tr> </tr> <tr> <td>unix</td> <td>Unix, usually with GNU’s gcc compiler</td> </tr> <tr> <td>UNIX</td> <td>may alternatively be available</td> </tr> <tr> <td>linux</td> <td>x86 running Linux (usually with gcc)</td> </tr> <tr> <td>LINUX</td> <td>may alternatively be available</td> </tr> <tr> <td>M_SYSV, M_UNIX</td> <td>x86 running SCO/Unix</td> </tr> <tr> <td>_POSIX</td> <td>_SOURCE Unix with Posix compliant compiler</td> </tr> <tr> <td>__hpux</td> <td>HP-UX, with the native HP compiler</td> </tr> <tr> </tr> <tr> </tr>
</table>
 <h2>OPERATORS</h2>
<p>Since <b>icmake</b> version 10.00.00 the <i>&lt;&lt;</i> operator can be used like the <b>C++</b> insertion operator. See the description of the functions <i>printf</i> and <i>fprintf</i> below.</p>

<p><b>int-operators:</b></p>

<p>All <b>C</b> operators (including the ternary operator) are available (except for pointer operators, as <b>icmake</b> does not support pointers). They operate like their <b>C</b>-programming language’s counterparts. Comparison operators return 1 if the comparison is true, otherwise 0 is returned.</p>

<p><b>string-operators:</b></p>

<p>For <i>string</i> variables and/or constants the following operators are available (<i>lhs</i> and <i>rhs</i> are <i>string</i> variables or constants):</p>
<dl> 
<dt>o</dt> 
<dd><i>lhs + rhs</i>: returns a new <i>string</i> value containing the concatenation of <i>strings lhs</i> and <i>rhs</i>. Note that <i>string</i> constants can also directly be concatetated (not using the <i>+</i> operator), e.g., the following two lines both define the string <i>&quot;hello world&quot;</i>: <pre>    &quot;hello &quot;   &quot;world&quot;
    &quot;hello &quot; + &quot;world&quot;
        </pre>  </dd> 
<dt>o</dt> 
<dd><i>lhs += rhs</i>: <i>lhs</i> must be a <i>string</i> variable, to which the <i>string</i> variable or value <i>rhs</i> is appended;</dd> 
<dt>o</dt> 
<dd>string comparisons: operators <i>== != &lt;= &gt;= &lt; &gt; !=</i> and <i>==</i> return 1 if the comparison is true, otherwise 0. The ordering operators (like <i>&lt;</i> and <i>&gt;=</i>) use the (case sensitive) character ordering defined by the <i>ASCII</i> character set;</dd> 
<dt>o</dt> 
<dd><i>!lhs</i>: the boolean <i>!</i> (not) operator returns 1 if the <i>string</i> <i>lhs</i> is empty, otherwise 0 is returned. Strings merely containing white-space characters are not empty;</dd> 
<dt>o</dt> 
<dd><i>lhs younger rhs, lhs newer rhs</i>: returns 1 if file <i>lhs</i> is more recent than file <i>rhs</i>. E.g., <i>&quot;source.cc&quot; newer &quot;source.o&quot;</i>. The files <i>lhs</i> and <i>rhs</i> do not have to exist:</dd>
</dl> <dl> 
<dt>o</dt> 
<dd>if both don’t exist 0 is returned,</dd> 
<dt>o</dt> 
<dd>if <i>lhs</i> doesn’t exist 0 is returned,</dd> 
<dt>o</dt> 
<dd>if <i>rhs</i> doesn’t exist, 1 is returned,</dd> 
<dt>o</dt> 
<dd>if they are equally old 0 is returned.</dd>
</dl> 
<dl> 
 
<dd>The function <i>exists()</i> (see below, section <b>PREDEFINED</b> <b>FUNCTIONS</b>) can be used to test whether a file exists;</dd> 
<dt>o</dt> 
<dd><i>lhs older rhs</i>: returns 1 if file <i>lhs</i> is older than file <i>rhs</i>. E.g., <i>&quot;libprog.a&quot; older &quot;source.o&quot;</i>. The files <i>lhs</i> and <i>rhs</i> do not have to exist:</dd>
</dl> <dl> 
<dt>o</dt> 
<dd>if both don’t exist 0 is returned,</dd> 
<dt>o</dt> 
<dd>if <i>lhs</i> doesn’t exist 1 is returned,</dd> 
<dt>o</dt> 
<dd>if <i>rhs</i> doesn’t exist, 0 is returned,</dd> 
<dt>o</dt> 
<dd>if they are equally old 0 is returned.</dd>
</dl> 
<dl> 
<dt>o</dt> 
<dd><i>[]</i>: the index operator returns a character from a string variable or constant. A string is returned as an <i>rvalue</i>. Thus, the following statement compiles OK: <pre>    lhs = rhs[3];
        </pre> but the following statement won’t compile (as <i>lhs[3]</i> is an <i>rvalue</i>): <pre>    lhs[3] = &quot;a&quot;; 
 </pre> If an invalid (out of bounds) index value is specified an empty string is returned.</dd> 
<dt>o</dt> 
<dd>The <i>backtick</i> operator (<i>`string cmd`</i>) <br/> A string placed between two backticks is executed as a separate command. Different from the <i>exec</i> and <i>system</i> calls the backtick operator collects the standard output produced by `cmd’ returning this output as a list.</dd> 
 
<dd>The elements of the list contain the subsequent lines of output (including a final newline, if present) produced by `cmd’. A command that could be executed but that did not produce any output returns a list containing one string element, which is empty.</dd> 
 
<dd>An empty list indicates that the command could not be executed.</dd> 
 
<dd>The command’s standard error stream output is ignored by the backtick operator. However, standard shell redirection may be used to collect the standard error stream’s output.</dd> 
 
<dd>Example: <pre>    printf &lt;&lt; `&quot;ls&quot;`;   // prints the elements in 
                        // the current directory
 </pre> Note that the backtick operator requires a string argument: either a string constant or a string variable.</dd> 
 
<dd>The function <i>eval(string cmd)</i> behaves exactly like the backtick operator: they are synonyms.  </dd>
</dl>

<p><b>list-operators:</b></p>

<p>For <i>list</i> variables and/or values the following operators are available:</p>
<dl> 
<dt>o</dt> 
<dd><i>lhs + rhs</i>: returns a new <i>list</i> value containing the concatenation of the values of <i>lists lhs</i> and <i>rhs</i>. This is <i>not</i> a set operation: if an element appears both in <i>lhs</i> and in <i>rhs</i>, then both will appear in the resulting list (set-addition is provided by the function <i>listunion</i>);</dd> 
<dt>o</dt> 
<dd><i>lhs - rhs</i>: returns a new <i>list</i> value containing the elements in <i>lhs</i> that are not present in <i>rhs</i>. This is a set-difference operation. The ordering of the remaining elements in the returned list is equal to the ordering of those elements in <i>lhs</i>;</dd> 
<dt>o</dt> 
<dd><i>lhs += rhs</i>: elements in <i>rhs</i> are added to the elements in <i>lhs</i>, which must be a <i>list</i> variable. This is <i>not</i> a set operation;</dd> 
<dt>o</dt> 
<dd><i>lhs -= rhs</i>: elements in <i>rhs</i> are removed from the elements in <i>lhs</i>. This is a set operation: all elements of <i>lhs</i> that are found in <i>rhs</i> are removed from <i>lhs</i>. The ordering of the remaining elements in <i>lhs</i> is not altered;</dd> 
<dt>o</dt> 
<dd>list equality comparisons: operators <i>!=</i> and <i>==</i> may be applied to <i>list</i> values or variables. Operator <i>==</i> returns 1 if both lists have element-by-element identical elements, otherwise 0 is returned. Operator <i>!=</i> reverses the result of <i>==</i>;</dd> 
<dt>o</dt> 
<dd><i>!lhs</i>: the boolean <i>!</i> operator returns 1 if the <i>list lhs</i> is empty, otherwise 0 is returned;</dd> 
<dt>o</dt> 
<dd><i>[]</i>: the index operator retrieves an element from a list variable: it returns a string as an <i>rvalue</i>. Thus, the following statement compiles OK: <pre>    // assume lst is a list, str is a string
    str = lst[3];
        </pre> but the following statement won’t compile (as <i>lst[3]</i> is an <i>rvalue</i>): <pre>    lst[3] = str;
 </pre> If an invalid (out of bounds) index value is specified an empty string is returned.  </dd>
</dl>

<p><b>casting:</b></p>

<p>Type-casts using the standard <b>C</b>-style cast-operator can be used to cast:</p>
<dl> 
<dt>o</dt> 
<dd>strings to ints and vice versa (<i>(int)&quot;123&quot;, (string)55</i>) <br/> If the content of a string does not represent a (decimal) <i>int</i> value 0 the cast returns 0;</dd> 
<dt>o</dt> 
<dd>Strings to lists (<i>list lst = (list)&quot;hello&quot;</i>): this returns a list having one element (<i>hello</i>) (note that casting a string to a list as shown is overkill as <i>list lst = [&quot;hello&quot;]</i> performs the same initialization).  </dd>
</dl> <h2>FLOW CONTROL</h2>
<p><b>Icmake</b> offers a subset of <b>C</b>’s flow control statements. They can be used as in the <b>C</b> programming language.</p>
<dl> 
<dt>o</dt> 
<dd><i>expression ;</i> <br/> The plain expression statement.</dd> 
 
<dd>Insert-expression statements are defined for the functions <i>fprintf</i> and <i>printf</i>. Expression statements may start with <i>printf &lt;&lt;</i> or <i>fprintf &lt;&lt; filename &lt;&lt;</i>. The values of all subsequent expressions, separated by <i>&lt;&lt;</i> operators (which in this context are called <i>insertion operators</i>) are written to the standard output stream (when using <i>printf &lt;&lt;</i>), or to the file whose name is provided in the <i>string filename</i> (when using <i>fprintf &lt;&lt; filename &lt;&lt;</i>). Examples: <pre>    printf &lt;&lt; &quot;hello&quot; &lt;&lt; ’ ’ &lt;&lt; &quot;world&quot; &lt;&lt; ’\n’;
    fprintf &lt;&lt; &quot;out.txt&quot; &lt;&lt; &quot;hello&quot; &lt;&lt; ’ ’ &lt;&lt; &quot;world&quot; &lt;&lt; ’\n’;
        </pre>  </dd> 
<dt>o</dt> 
<dd>The compound statement <br/> Variables may be defined and initialized inside compound statements at locations where expression statements can also be used. The <i>visibility</i> of variables starts at their points of definition;</dd> 
<dt>o</dt> 
<dd><i>if ([definition;] condition) statement</i> <br/> The <i>[definition;]</i> phrase is optional. If used it defines a type followed by a comma-separated list of variables which may be provided with initialization expressions.</dd> 
 
<dd>The condition phrase is required, and may define and initialize a variable. E.g, <pre>    if (string str = getText())
        process(str);
            </pre> In this example, <i>process</i> is not called if <i>getText()</i> returns an empty string.</dd> 
 
<dd>Variables defined in the definition and condition phrases do not exist either before or after the <i>if</i> statement.  </dd> 
<dt>o</dt> 
<dd><i>if ([definition;] condition) statement1 else statement2</i> <br/> Acts like the previous statement. If the condition is true <i>statement1</i> is executed; if the condition is false <i>statement2</i> is executed;</dd> 
<dt>o</dt> 
<dd><i>for (init; condition; increment) statement</i> <br/> Variables (of a single type) may be initialized (and optionally defined) in the <i>init</i> section. The condition phrase may define and initialize a variable. The <i>init</i>, <i>condition</i> and <i>increment</i> sections may remain empty. An empty condition section is interpreted as `always <i>true</i>’;</dd> 
<dt>o</dt> 
<dd><i>while (condition) statement</i> <br/> Inside the condition a variable may be defined and initialized.</dd> 
 
<dd>A complementary <i>do ... while()</i> statement is not available. Note that when a variable is defined and initialized in the condition section the initialization expression is executed at each iteration of the <i>while</i> statement. Thus the following statement never ends, and displays a never ending stream of values 10: <pre>    while (int x = 10)
        printf(x--, &quot;\n&quot;);
        </pre>  </dd> 
<dt>o</dt> 
<dd><i>return;</i>, and <i>return expression;</i> <br/> Plain <i>return</i> statements can be used in <i>void</i> functions, and <i>return expression</i> statements are used in other type of functions.</dd> 
<dt>o</dt> 
<dd><i>break</i> <br/> <i>break;</i> statements can only be used in <i>for</i> and <i>while</i> statements, ending those statements;</dd> 
<dt>o</dt> 
<dd><i>continue</i> <br/> <i>continue;</i> statements can only be used in <i>for</i> and <i>while</i> statements, continuing their next iteration.  </dd>
</dl> <h2>PREDEFINED FUNCTIONS</h2>
<p><b>Icmake</b> provides the following predefined functions, which can be used anywhere in <b>icmake</b> scripts. In the following overview the functions are ordered by categories, and within categories they are ordered alphabetically by function name.</p>
<p>Five categories are distinguished:</p>
<dl> 
<dt>o</dt> 
<dd>Functions operating on ints (see <i>INT FUNCTIONS</i> below): <br/> these functions receive <i>int</i> arguments, processing those arguments;</dd> 
<dt>o</dt> 
<dd>Functions operating on strings (see <i>STRING FUNCTIONS</i> below): <br/> these functions operate on the strings which are passed to these functions as arguments;</dd> 
<dt>o</dt> 
<dd>Functions operating on lists (see <i>LIST FUNCTIONS</i> below): <br/> these functions operate on the lists which are passed to these functions as arguments;</dd> 
<dt>o</dt> 
<dd>Functions manipulating file system entries (see <i>FILESYSTEM</i> <i>FUNCTIONS</i> below): <br/> these functions receive the names of file-system entries (files, directories, etc.) as their <i>string</i> arguments.</dd> 
 
<dd>Note that these functions are not listed in the <i>STRING FUNCTIONS</i> section, as they do not directly operate on their <i>string</i> arguments, but merely use those arguments to identify file system entries.</dd> 
 
<dd>On the other hand, functions like <i>change_base</i> do not operate on file-system entries and are therefore entries in the <i>STRING</i> <i>FUNCTIONS</i> section;</dd> 
<dt>o</dt> 
<dd>System-related functions (see <i>SYSTEM FUNCTIONS</i> below): <br/> these functions interface to facilities provided by the operating system, like executing programs or changing the script’s environment variables. Some of these functions use specialized support functions, which are also included in this section.  </dd>
</dl>

<p><b>INT FUNCTIONS:</b></p>

<dl> 
<dt>o</dt> 
<dd><i>string ascii(int value)</i> <br/> returns <i>value</i> as a string: <i>ascii(65)</i> returns the string <i>&quot;A&quot;</i>;</dd> 
<dt>o</dt> 
<dd><i>echo(int opt)</i> <br/> controls echoing of called programs (and their arguments), specify <i>OFF</i> if echoing is not requested. By default <i>echo(ON)</i> is active.  </dd>
</dl>

<p><b>STRING FUNCTIONS:</b></p>

<dl> 
<dt>o</dt> 
<dd><i>int ascii(string str)</i> <br/> returns the first character of <i>str</i> as an in: <i>ascii(&quot;A&quot;)</i> returns 65;</dd> 
<dt>o</dt> 
<dd><i>string change_base(string file, string base)</i> <br/> returns <i>file</i> whose base name is changed into <i>base</i>: <i>change_base(&quot;/path/demo.im&quot;, &quot;out&quot;)</i> returns <i>&quot;/path/out.im&quot;</i>;</dd> 
<dt>o</dt> 
<dd><i>string change_ext(string file, string ext)</i> <br/> returns <i>file</i> whose extension is changed into <i>ext</i>: <i>change_ext(&quot;source.cc&quot;, &quot;o&quot;)</i> returns <i>&quot;source.o&quot;</i>. The extension of the returned <i>string</i> is separated from the file’s base name by a single dot (e.g., <i>change_ext(&quot;source.&quot;, &quot;.cc&quot;)</i> returns <i>&quot;source.cc&quot;</i>);</dd> 
<dt>o</dt> 
<dd><i>string change_path(string file, string path)</i> <br/> return <i>file</i> whose path is changed into <i>path</i>: <i>change_path(&quot;tmp/binary&quot;, &quot;/usr/bin&quot;)</i> returns <i>&quot;/usr/bin/binary&quot;</i>. To remove the path specify <i>path</i> as an empty string;</dd> 
<dt>o</dt> 
<dd><i>string element(int index, string var)</i> <br/> acts identically to the index operator: refer to the index (<i>[]</i>) operator in section <b>OPERATORS</b>;</dd> 
<dt>o</dt> 
<dd><i>string get_base(string file)</i> <br/> returns the base name of <i>file</i>. The base name is the file without its path prefix and without its extension. The extension is all information starting at the final dot in the filename. If no final dot is found, the file name is the base name. E.g., the base name of <i>a.b</i> equals <i>a</i>, the base name of <i>a.b.c</i> equals <i>a.b</i>, the base name of <i>a/b/c</i> equals <i>c</i>;</dd> 
<dt>o</dt> 
<dd><i>string get_dext(string file)</i> <br/> returns the extension of <i>file</i>, including the separating dot (hence the <i>d</i> in <i>dext</i>). The extension is all information starting at the filename’s final dot. If <i>file</i> does not have a final dot then an empty string is returned;</dd> 
<dt>o</dt> 
<dd><i>string get_ext(string file)</i> <br/> returns the extension of <i>file</i>, without the separating dot. The extension are all characters in <i>file</i> starting at <i>file’s</i> final dot. If no final dot is found, an empty string is returned;</dd> 
<dt>o</dt> 
<dd><i>string get_path(string file)</i> <br/> returns <i>file’s</i> path-prefix. The path prefix is all information up to (and including) the final directory separator (which is, depending on the operating system, a forward slash or a backslash). If <i>file</i> does not contain a path-element, then an empty string is returned;</dd> 
<dt>o</dt> 
<dd><i>string resize(string str, int newlength)</i> returns a copy of string <i>str</i>, resized to <i>newlength</i> characters. If <i>newlength</i> is negative then an empty string is returned, if <i>newlength</i> exceeds <i>str’s</i> length then the newly added characters are initialized to blank spaces;</dd> 
<dt>o</dt> 
<dd><i>int strchr(string str, string chars)</i> <br/> returns the first index in <i>str</i> where any of the characters in <i>chars</i> is found, or -1 if <i>str</i> does not contain any of the characters in <i>chars</i>;</dd> 
<dt>o</dt> 
<dd><i>int strfind(string haystack, string needle)</i> <br/> returns index in <i>haystack</i> where <i>needle</i> is found, or -1 if <i>needle</i> is not found in <i>haystack</i>;</dd> 
<dt>o</dt> 
<dd><i>string strformat(string format, argument(s))</i> <br/> returns a string constructed from the <i>format</i> string containing placeholders %1 .. %2 to refer to arguments following the format string. The specification %1 refers to the first argument following the format string. If fewer arguments than <i>n</i> are provided then additional 0 arguments are provided by <b>icmake</b>. Example: <br/> <pre>    void main()
    {
        string s2 = = strformat(&quot;%1 %2 %1\n&quot;, 10, 20);
        printf(&quot;s2 = &quot;, s2);        // shows: s2 = 10 20 10
    }
        </pre>  </dd> 
<dt>o</dt> 
<dd><i>int strlen(string str)</i> <br/> returns the number of characters in <i>str</i> (not counting the terminating NUL-character);</dd> 
<dt>o</dt> 
<dd><i>string strlwr(string str)</i> <br/> returns a lower-case duplicate of <i>str</i>;</dd> 
<dt>o</dt> 
<dd><i>list strtok(string str, string separators)</i> <br/> returns a list containing all substrings of <i>str</i> separated by one or more (consecutive) characters in <i>separators</i>: <i>strtok(&quot;hello icmake’s+world&quot;, &quot; +&quot;)</i> returns a list containing the three strings <i>&quot;hello&quot;</i>, <i>&quot;icmake’s&quot;</i>, and <i>&quot;world&quot;</i>;</dd> 
<dt>o</dt> 
<dd><i>string strupr(string str)</i> <br/> returns an upper-case duplicate of <i>str</i>.</dd> 
<dt>o</dt> 
<dd><i>string substr(string text, int offset, int count)</i> <br/> returns a substring of <i>text</i>, starting at <i>offset</i>, consisting of <i>count</i> characters. If <i>offset</i> exceeds (or equals) the string’s length or if <i>count &lt;= 0</i>, then an empty string is returned. If <i>offset</i> is less than 0 then <i>offset = 0</i> is used. If <i>offset +</i> <i>count</i> exceeds <i>text’s</i> length then the available substring starting at <i>text[offset]</i> is returned (which may be empty);</dd> 
<dt>o</dt> 
<dd><i>string trim(string str)</i> <br/> returns a copy of <i>str</i> without leading and trailing white spaces;</dd> 
<dt>o</dt> 
<dd><i>string trimleft(string str)</i> <br/> returns a copy of <i>str</i> without leading white spaces;</dd> 
<dt>o</dt> 
<dd><i>string trimright(string str)</i> <br/> Returns a copy of <i>str</i> without trailing white spaces.  </dd>
</dl>

<p><b>LIST FUNCTIONS:</b></p>

<dl> 
<dt>o</dt> 
<dd><i>string element(int index, list var)</i> <br/> acts identically to the index operator: refer to the index (<i>[]</i>) operator in section <b>OPERATORS</b>;</dd> 
<dt>o</dt> 
<dd><i>int listfind(list lst, string str)</i> <br/> returns the smallest index in <i>lst</i> where the string <i>str</i> is found, or -1 if <i>lst</i> does not contain <i>str</i>;</dd> 
<dt>o</dt> 
<dd><i>int listlen(list l)</i> <br/> returns the number of elements in <i>list</i>;</dd> 
<dt>o</dt> 
<dd><i>list listunion(list lhs, list rhs)</i> <br/> returns a list containing the union of the elements in <i>lhs</i> and the elements of <i>rhs</i>. The original order of the elements in <i>lhs</i> is kept. Subsequent elements in <i>rhs</i> that are not available in <i>lhs</i> are added to the end of <i>lhs</i>;</dd> 
<dt>o</dt> 
<dd><i>list listunion(list lst, string str)</i> <br/> returns a list containing the union of the elements in <i>lst</i> and <i>str</i>. The original order of the elements in <i>lhs</i> is kept. If <i>rhs</i> is not available in <i>lhs</i> then it is added to the end of <i>lhs</i>.  </dd>
</dl>

<p><b>FILESYSTEM FUNCTIONS:</b></p>

<dl> 
<dt>o</dt> 
<dd><i>string chdir([int check,] string dir)</i> <br/> changes the script’s working directory to <i>dir</i> (which may be specified as absolute or relative to the script’s current working directory). The first argument is optional: if omitted and changing the working directory fails then the <b>icmake</b>-script ends with exit value 1; by specifying <i>P_NOCHECK</i> the function won’t terminate the script but merely returns the script’s current working directory. The script’s working directory after completing the change-dir request is returned as an absolute path, ending in a `/’ directory separator.</dd> 
 
<dd>Use <i>chdir(&quot;.&quot;)</i> to merely obtain the current working directory; use <i>chdir(&quot;&quot;)</i> to change-dir to the script’s startup working directory;</dd> 
<dt>o</dt> 
<dd><i>int exists(string file)</i> <br/> if <i>file</i> exists, 1 is returned, otherwise 0 is returned;</dd> 
<dt>o</dt> 
<dd><i>list fgets(string file, list offset)</i> <br/> the next line found at offset value <i>offset[3]</i> is read from <i>file</i>. Pass an empty list to <i>fgets</i> to read <i>file</i> from its beginning.</dd> 
 
<dd>The returned list has four elements:</dd>
</dl> <dl> 
<dt>o</dt> 
<dd>its first element ([0]) contains the read line (without the line’s <i>\n</i> line terminator);</dd> 
<dt>o</dt> 
<dd>its second element ([1]) contains the line’s <i>\n</i> line terminator (or an empty string if the line was not terminated by a <i>\n</i>);</dd> 
<dt>o</dt> 
<dd>its third element ([2]) contains the string <i>OK</i> if the line was successfully read and <i>FAIL</i> if reading from file failed;</dd> 
<dt>o</dt> 
<dd>its fourth element ([3]) contains the offset beyond the last read byte.</dd>
</dl> 
<dl> 
 
<dd>To read multiple lines, pass the returned list as argument to <i>fgets</i>: <pre>    list ret;
    while (ret = fgets(&quot;filename&quot;, ret))
        process(ret);
    </pre> Be careful not to define <i>list ret</i> in <i>while’s</i> condition, as this will reset <i>ret</i> to an empty list at each iteration;</dd> 
<dt>o</dt> 
<dd><i>int fprintf(string filename, argument(s))</i> <br/> appends all (comma or left-shift (insertion) operator separated) arguments to the file <i>filename</i>. Returns the number of printed arguments.</dd> 
 
<dd>If the first argument (following <i>filename</i>) contains placeholders (<i>%1, %2, ... %n</i>) then that argument is considered a format string (see also the function <i>strformat</i> in the string functions section for additional information about format strings). Some examples: <pre>    fprintf(&quot;out&quot;, &quot;hello&quot;, &quot;world&quot;, ’\n’); 
    fprintf &lt;&lt; &quot;out&quot; &lt;&lt; &quot;hello&quot; &lt;&lt; &quot;world&quot; &lt;&lt; ’\n’; 
    fprintf(&quot;out&quot;, &quot;%1 %2\n&quot;, &quot;hello&quot;, &quot;world&quot;);           // 1
    fprintf &lt;&lt; &quot;out&quot; &lt;&lt; &quot;hello&quot; &lt;&lt; ’ ’ &lt;&lt; &quot;world&quot; &lt;&lt; ’\n’; // 2
    fprintf &lt;&lt; &quot;out&quot; &lt;&lt; &quot;%1 %2\n&quot; &lt;&lt; &quot;hello&quot; &lt;&lt; &quot;world&quot;;   // 3
  </pre> When writing statement 1 using insertion operators (cf. the expression statement description in section <i>FLOW CONTROL</i>) statement 2 would normally be encountered, although statement 3, using the format string, would still be accepted;</dd> 
<dt>o</dt> 
<dd><i>string getch()</i> <br/> returns the next pressed key as a string (pressing the `Enter’-key is not required). The pressed key is not echoed. If the key should be echoed use, e.g., <i>printf(getch())</i>;</dd> 
<dt>o</dt> 
<dd><i>string gets()</i> <br/> returns the next line read from the keyboard as a <i>string</i>. The line contains all entered characters until the `Enter’-key was pressed. The `Enter’-key’s value itself is not stored in the returned string;</dd> 
<dt>o</dt> 
<dd><i>list makelist([int type = O_FILE], string mask)</i> <br/> the argument <i>type</i> is optional, in which case <i>O_FILE</i> is used. <i>Makelist</i> returns a list of all <i>type</i> file-system entries matching <i>mask</i>. E.g., <i>makelist(&quot;*.c&quot;)</i> returns a list containing all files ending in <i>.c</i>. For <i>type</i> one of the following set of values can be used to obtain a more specific selection of directory entries: <table> <tr> <td>symbol</td> <td>meaning</td> </tr> <tr> <td>O_ALL</td> <td>obtain all directory entries</td> </tr> <tr> <td>O_DIR</td> <td>obtain all directories, including . and ..</td> </tr> <tr> <td>O_FILE</td> <td>obtain a list of regular files</td> </tr> <tr> <td>O_SUBDIR</td> <td>obtain all directories except for . and ..</td> </tr> <tr> </tr> </table> In Unix-type operating systems the pattern <i>*</i> does not match entries starting with a dot (hidden entries). To obtain a list of such entries use the pattern <i>.*</i>;</dd> 
<dt>o</dt> 
<dd><i>list makelist([int type = O_FILE,] string mask, {newer,older,younger},</i> <i>string comparefile)</i> <br/> the (optional) parameter <i>type</i> may be specified as in the previous variant of <i>makelist</i>. The third parameter must be either <i>newer</i> (or <i>younger</i>) or <i>older</i>. A list of all file-system entries matching mask which are, resp., newer or older than a provided <i>comparefile</i> is returned. Note that <i>newer</i> and <i>younger</i> are operators, not strings;</dd> 
<dt>o</dt> 
<dd><i>int printf(argument(s))</i> <br/> the function’s (comma or left-shift (insertion) operator separated) arguments are written to the standard output file (cf. the expression statement description in section <i>FLOW CONTROL</i> and this section’s description of the <i>fprintf</i> function). If the first argument contains <i>%1, %2, ... %n</i> specifications then it’s considered a format string (see also the function <i>strformat</i> in the <i>STRING FUNCTIONS</i> section for additional information about format strings). Like <i>fprintf printf</i> returns the number of printed arguments;</dd> 
<dt>o</dt> 
<dd><i>list stat([int check,] string entry)</i> <br/> Returns <b><a href="/docs/linux/man/2-stat/">stat</a></b>(2) information of directory entry <i>entry</i> as a list. The first argument is optional: if omitted and calling the system <i>stat</i> function fails then the <b>icmake</b>-script ends with exit value 1; by specifying <i>P_NOCHECK</i> the function won’t terminate the script but returns the return value (-1) of the system <i>stat</i> function.</dd> 
 
<dd>The returned list has two elements:</dd> 
 
<dd>its first element ([0]) holds the entry’s attributes. Attributes are returned as the file type and mode of the specified file (cf. <b><a href="/docs/linux/man/2-stat/">stat</a></b>(2) and <b><a href="/docs/linux/man/7-inode/">inode</a></b>(7)). E.g., <pre>    S_IRUSR  - owner has read permission
    S_IWUSR  - owner has write permission
    S_IXUSR  - owner has execute permission
    S_IFSOCK - socket
    S_IFLNK  - symbolic link
    S_IFREG  - regular file
    S_IFBLK  - block device
    S_IFDIR  - directory
    S_IFCHR  - character device
    S_IFIFO  - FIFO
    </pre> its second element ([1]) contains the entry’s size in bytes. If <i>P_NOCHECK</i> was specified and ’entry’ doesn’t exists then a list having one element is returned containing -1.  </dd>
</dl>

<p><b>SYSTEM FUNCTIONS:</b></p>

<dl> 
<dt>o</dt> 
<dd><i>void arghead(string str)</i> <br/> support function of <i>exec()</i> (see also below at <i>exec()</i>): defines the `argument head’ that is used with <i>exec()</i>. By default, the `argument head’ is an empty string. The argument head is text that is prefixed to all <i>exec</i> arguments, like a directory in which provided arguments are found;</dd> 
<dt>o</dt> 
<dd><i>void argtail (string str)</i> <br/> support function of <i>exec()</i> (see also below at <i>exec()</i>): defines the `argument tail’ that is used with <i>exec()</i>. By default, the `argument tail’ is an empty string. The argument tail is text that is appended to all <i>exec</i> arguments, like the extensions of files that are passed as arguments to <i>exec</i>;</dd> 
<dt>o</dt> 
<dd><i>cmdhead(string str)</i> <br/> support function of <i>exec()</i> (see also below at <i>exec()</i>). Defines a `command head’ that is used with <i>exec()</i>. By default it is an empty string. It can be used to specify, e.g., compiler options when the arguments themselves are modified by <i>arghead</i> and <i>argtail</i>. The <i>cmdhead</i> argument itself is not modified by <i>arghead</i> or <i>argtail</i>;</dd> 
<dt>o</dt> 
<dd><i>cmdtail(string str)</i> <br/> support function of <i>exec()</i> (see also below at <i>exec()</i>). Defines a `command tail that is used with <i>exec()</i>. By default it is an empty string. It can be used to specify a final argument (not modified by <i>arghead</i> and <i>argtail</i>);</dd> 
<dt>o</dt> 
<dd><i>list eval(string str)</i> <br/> this function can be used instead of the backtick operator (cf. section <i>OPERATORS</i>). The example provided with the backtick operator could therefore also have been written like this: <pre> 
    printf &lt;&lt; eval(&quot;ls&quot;);   // prints the elements in the current 
                            // directory 
        </pre> As mentioned at the backtick operator: the elements of the list contain the subsequent lines of output (including a final newline, if present) produced by `cmd’. A command that could be executed but that did not produce any output returns a list containing one string element, which is empty.</dd> 
 
<dd>An empty list indicates that the command could not be executed.</dd> 
<dt>o</dt> 
<dd><i>int exec([int check,] string cmd, argument(s))</i> <br/> Executes the command <i>cmd</i> with (optional) arguments. Each argument is prefixed by <i>arghead</i> and postfixed by <i>argtail</i>. Note that no blanks are inserted between <i>arghead</i>, argument(s), and <i>argtail</i>. The thus modified arguments are concatenated, separated by single blanks. <i>Cmdhead</i> is inserted between <i>cmd</i> and the first argument (delimited by single blanks) and <i>cmdtail</i> is appended to the arguments, separated by a single blank. <i>PATH</i> is searched to locate <i>cmd</i>. 0 is returned.</dd> 
 
<dd>The first argument is optional: if omitted and the command does not return 0 the <b>icmake</b> script terminates. By specifying <i>P_NOCHECK</i> <i>exec</i> won’t terminate the script but returns the called command’s exit status, or <i>0x7f00</i> if the command wasn’t found.</dd> 
 
<dd>The remaining arguments may be ints, strings or lists. Int and list arguments are cast to strings. Their string representations are then appended to <i>cmd</i>;</dd> 
<dt>o</dt> 
<dd><i>int execute([int checking,] string cmd, string cmdhead,</i> <i>string arghead, argument(s), string argtail, string cmdtail)</i> <br/> Same functionality as the previous function, but the <i>cmdhead,</i> <i>arghead, argtail,</i> and <i>cmdtail</i> are explicitly specified (and are reset to empty strings after executing <i>cmd</i>);</dd> 
<dt>o</dt> 
<dd><i>exit(expression)</i> <br/> Ends the execution of an <b>icmake</b>-script. The <i>expression</i> must evaluate to an <i>int</i> value, which is used as the script’s exit value;</dd> 
<dt>o</dt> 
<dd><i>list getenv(string envvar)</i> <br/> returns the value of environment variable <i>envvar</i> in a list containing two elements:</dd> 
 
<dd>if the first element ([0]) is <i>&quot;1&quot;</i> then the environment variable was defined;</dd> 
 
<dd>environment variables are of the form <i>variable=value</i>. If element <i>[0]</i> is <i>&quot;1&quot;</i> then the returned list’s second element [1] holds the <i>value</i> part of the environment variable, which is empty if the environment variable is merely defined;</dd> 
<dt>o</dt> 
<dd><i>int getpid()</i> <br/> returns the process-id of the icmake byte code interpreter <b>icm-exec</b>;</dd> 
<dt>o</dt> 
<dd><i>int putenv(string envvar)</i> <br/> adds or modifies <i>envvar</i> to the current <b>icmake</b>-script environment. Use the format: <i>&quot;VAR=value&quot;</i>. Use <i>&quot;VAR&quot;</i> to remove <i>&quot;VAR&quot;</i> from the environment. The function returns 0 unless <i>envvar</i> is empty, in which case 1 is returned;</dd> 
<dt>o</dt> 
<dd><i>int system([int check,] string command)</i> <br/> executes <i>command</i> using the <b><a href="/docs/linux/man/3-system/">system</a></b>(3) function. The first argument is optional: if omitted and calling the <b><a href="/docs/linux/man/3-system/">system</a></b>(3) function does not return 0 then the <b>icmake</b>-script ends with exit value 1; by specifying <i>P_NOCHECK</i> <b>icmake</b>’s <i>system</i> function won’t terminate the script but returns the return value of the <b><a href="/docs/linux/man/3-system/">system</a></b>(3) function (normally the executed command’s exit value). The string <i>command</i> may use redirection and/or piping.  </dd>
</dl> <h2>USER DEFINED FUNCTIONS</h2>
<p>In addition to <i>main</i> additional functions can be defined. Once defined, they can be called. Forward referencing of either variables or functions is not supported, but calling functions recursively is. As function declarations are not supported indirect recursion cannot be used.</p>
<p>Function overloading (based on differently typed parameters) is supported.</p>
<p>User-defined functions must have the following elements:</p>
<dl> 
<dt>o</dt> 
<dd>The function’s return type, which must be <i>void, int, string</i> or <i>list</i>. There is no default type;</dd> 
<dt>o</dt> 
<dd>The function’s name, e.g., <i>compile</i>;</dd> 
<dt>o</dt> 
<dd>A parameter list, defining zero or more comma-separated parameters. The parameters themselves consist of a type name (<i>int,</i> <i>string</i>, or <i>list</i>) followed by the parameter’s identifier. E.g., <i>(string outfile, string source)</i>;</dd> 
<dt>o</dt> 
<dd>A <i>body</i> surrounded by a pair of curly braces (<i>{</i> and <i>}</i>).  </dd>
</dl>
<p>Function bodies may contain variable definitions (optionally initialized at their definitions). Variable definitions start with a type name, followed by one or more comma separated and optionally initialized variable identifiers.</p>
<p>If a variable is not explicitly initialized it is initialized by default: <i>int</i> variables are initialized to 0, <i>string</i> variables are initialized to empty strings (<i>&quot;&quot;</i>) and <i>list</i> variables are initialized to empty lists.</p>
<p>Function bodies may also contain zero or more statements (cf. section <b>FLOW CONTROL</b>). Note that variables may be defined (and optionally initialized) anywhere inside functions where expression statements can be used, and also in the condition sections of <i>if, for,</i> and <i>while</i> statements and in the initialization sections of <i>if</i> andd <i>for</i> statements.</p> <h2>EXAMPLE</h2>
<p>In the following example all <b>C++</b> source files in the current directory are compiled unless their object files are more recent. The main function creates a list of source files and then passes each of them to a function <i>inspect</i>. That function inspects whether the source file is younger than its object file, and if so it calls <i>compile</i>. The function <i>compile</i> uses <i>exec</i> to call the compiler. If a compilation fails the script stops so the error can be repaired.</p>
<pre>    void compile(string src)
    {                           
        exec(&quot;g++ -c &quot; + src);      // compile ’src’
    }
    void inspect(string src)
    {                               // get the obj-file’s name:
                                    // only compile if necessary
        if (src younger change_ext(src, &quot;.o&quot;))
            compile(src);
    }
    int main()
    {                               // find all .cc source files
        list sources = makelist(&quot;*.cc&quot;);
        for (                       // visit all source files
            int idx = 0, end = listlen(sources); 
                idx != end;
                    ++idx
        )
            inspect(sources[idx]);  // compile if needed
    }</pre>
 <h2>SEE ALSO</h2>
<p><b>icmake</b>(1), <b>icmbuild</b>(1), <b>icmconf</b>(7), <b>icmstart</b>(1), <b>icmstart.rc</b>(7)</p> <h2>BUGS</h2>
<p>Standard comment starting on lines containing preprocessor directives may not extend over multiple lines.</p>
<p>Path names containing blanks are not supported.</p> <h2>COPYRIGHT</h2>
<p>This is free software, distributed under the terms of the GNU General Public License (GPL).</p> <h2>AUTHOR</h2>
<p>Frank B. Brokken (<b>f.b.brokken@rug.nl</b>).</p>
