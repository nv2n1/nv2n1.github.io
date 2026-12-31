---

title: "states(1)"
name: "states"
section: "1"
letter: "s"
url: "/docs/linux/man/1-states/"
description: "states – awk alike text processing tool"
---

<p>states – awk alike text processing tool</p>
 <h2>SYNOPSIS</h2>
<pre><code>states [-hvV] [-D var=val] [-f file] [-o outputfile] [-p path] [-s startstate] [-W level] [filename ...]</code></pre><h2>DESCRIPTION</h2>
<p><b>States</b> is an awk-alike text processing tool with some state machine extensions. It is designed for program source code highlighting and to similar tasks where state information helps input processing.</p>
<p>At a single point of time, <b>States</b> is in one state, each quite similar to awk's work environment, they have regular expressions which are matched from the input and actions which are executed when a match is found. From the action blocks, <b>states</b> can perform state transitions; it can move to another state from which the processing is continued. State transitions are recorded so <b>states</b> can return to the calling state once the current state has finished.</p>
<p>The biggest difference between <b>states</b> and awk, besides state machine extensions, is that <b>states</b> is not line-oriented. It matches regular expression tokens from the input and once a match is processed, it continues processing from the current position, not from the beginning of the next input line.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-D <i>var</i><b>=</b><i>val</i><b>, --define=</b><i>var</i><b>=</b><i>val</i><b></b></b></dt> 
<dd>Define variable <i>var</i> to have string value <i>val</i>. Command line definitions overwrite variable definitions found from the config file.</dd> 
<dt><b>-f <i>file</i><b>, --file=</b><i>file</i><b></b></b></dt> 
<dd>Read state definitions from file <i>file</i>. As a default, <b>states</b> tries to read state definitions from file <b>states.st</b> in the current working directory.</dd> 
<dt><b>-h, --help</b></dt> 
<dd>Print short help message and exit.</dd> 
<dt><b>-o <i>file</i><b>, --output=</b><i>file</i><b></b></b></dt> 
<dd>Save output to file <i>file</i> instead of printing it to <b>stdout</b>.</dd> 
<dt><b>-p <i>path</i><b>, --path=</b><i>path</i><b></b></b></dt> 
<dd>Set the load path to <i>path</i>. The load path defaults to the directory, from which the state definitions file is loaded.</dd> 
<dt><b>-s <i>state</i><b>, --state=</b><i>state</i><b></b></b></dt> 
<dd>Start execution from state <b>state</b>. This definition overwrites start state resolved from the <b>start</b> block.</dd> 
<dt><b>-v, --verbose</b></dt> 
<dd>Increase the program verbosity.</dd> 
<dt><b>-V, --version</b></dt> 
<dd>Print <b>states</b> version and exit.</dd> 
<dt><b>-W <i>level</i><b>, --warning=</b><i>level</i><b></b></b></dt> 
<dd>Set the warning level to <i>level</i>. Possible values for <i>level</i> are:</dd>
</dl> <dl> 
<dt><b>light</b></dt> 
<dd>light warnings (default)</dd> 
<dt><b>all</b></dt> 
<dd>all warnings</dd>
</dl>  <h2>STATES PROGRAM FILES</h2>
<p><b>States</b> program files can contain on <i>start</i> block, <i>startrules</i> and <i>namerules</i> blocks to specify the initial state, <i>state</i> definitions and <i>expressions</i>.</p>
<p>The <i>start</i> block is the main() of the <b>states</b> program, it is executed on script startup for each input file and it can perform any initialization the script needs. It normally also calls the <b>check_startrules()</b> and <b>check_namerules()</b> primitives which resolve the initial state from the input file name or the data found from the beginning of the input file. Here is a sample start block which initializes two variables and does the standard start state resolving:</p>
 <pre>start
{
  a = 1;
  msg = &quot;Hello, world!&quot;;
  check_startrules ();
  check_namerules ();
}</pre> <p>Once the start block is processed, the input processing is continued from the initial state.</p>
<p>The initial state is resolved by the information found from the <i>startrules</i> and <i>namerules</i> blocks. Both blocks contain regular expression - symbol pairs, when the regular expression is matched from the name of from the beginning of the input file, the initial state is named by the corresponding symbol. For example, the following start and name rules can distinguish C and Fortran files:</p>
 <pre>namerules
{
  /\.(c|h)$/    c;
  /\.[fF]$/     fortran;
}
startrules
{
  /-\*- [cC] -\*-/      c;
  /-\*- fortran -\*-/   fortran;
}</pre> <p>If these rules are used with the previously shown start block, <b>states</b> first check the beginning of input file. If it has string <b>-*- c -*-</b>, the file is assumed to contain C code and the processing is started from state called <b>c</b>. If the beginning of the input file has string <b>-*- fortran -*-</b>, the initial state is <b>fortran</b>. If none of the start rules matched, the name of the input file is matched with the namerules. If the name ends to suffix <b>c</b> or <b>C</b>, we go to state <b>c</b>. If the suffix is <b>f</b> or <b>F</b>, the initial state is fortran.</p>
<p>If both start and name rules failed to resolve the start state, <b>states</b> just copies its input to output unmodified.</p>
<p>The start state can also be specified from the command line with option <b>-s</b>, <b>--state</b>.</p>
<p>State definitions have the following syntax:</p>
<p><b>state { <i>expr</i> {<i>statements</i>} ... }</b></p>
<p>where <i>expr</i> is: a regular expression, special expression or symbol and <i>statements</i> is a list of statements. When the expression <i>expr</i> is matched from the input, the statement block is executed. The statement block can call <b>states</b>' primitives, user-defined subroutines, call other states, etc. Once the block is executed, the input processing is continued from the current intput position (which might have been changed if the statement block called other states).</p>
<p>Special expressions <b>BEGIN</b> and <b>END</b> can be used in the place of <i>expr</i>. Expression <b>BEGIN</b> matches the beginning of the state, its block is called when the state is entered. Expression <b>END</b> matches the end of the state, its block is executed when <b>states</b> leaves the state.</p>
<p>If <i>expr</i> is a symbol, its value is looked up from the global environment and if it is a regular expression, it is matched to the input, otherwise that rule is ignored.</p>
<p>The <b>states</b> program file can also have top-level expressions, they are evaluated after the program file is parsed but before any input files are processed or the <i>start</i> block is evaluated.</p>
 <h2>PRIMITIVE FUNCTIONS</h2>
<dl> 
<dt><b>call (<i>symbol</i><b>)</b></b></dt> 
<dd>Move to state <i>symbol</i> and continue input file processing from that state. Function returns whatever the <b>symbol</b> state's terminating <b>return</b> statement returned.</dd> 
<dt><b>calln (<i>name</i><b>)</b></b></dt> 
<dd>Like <b>call</b> but the argument <i>name</i> is evaluated and its value must be string. For example, this function can be used to call a state which name is stored to a variable.</dd> 
<dt><b>check_namerules ()</b></dt> 
<dd>Try to resolve start state from <b>namerules</b> rules. Function returns <b>1</b> if start state was resolved or <b>0</b> otherwise.</dd> 
<dt><b>check_startrules ()</b></dt> 
<dd>Try to resolve start state from <b>startrules</b> rules. Function returns <b>1</b> if start state was resolved or <b>0</b> otherwise.</dd> 
<dt><b>concat (<i>str</i><b>, ...)</b></b></dt> 
<dd>Concanate argument strings and return result as a new string.</dd> 
<dt><b>float (<i>any</i><b>)</b></b></dt> 
<dd>Convert argument to a floating point number.</dd> 
<dt><b>getenv (<i>str</i><b>)</b></b></dt> 
<dd>Get value of environment variable <i>str</i>. Returns an empty string if variable <i>var</i> is undefined.</dd> 
<dt><b>int (<i>any</i><b>)</b></b></dt> 
<dd>Convert argument to an integer number.</dd> 
<dt><b>length (<i>item</i><b>, ...)</b></b></dt> 
<dd>Count the length of argument strings or lists.</dd> 
<dt><b>list (<i>any</i><b>, ...)</b></b></dt> 
<dd>Create a new list which contains items <i>any</i>, ...</dd> 
<dt><b>panic (<i>any</i><b>, ...)</b></b></dt> 
<dd>Report a non-recoverable error and exit with status <b>1</b>. Function never returns.</dd> 
<dt><b>print (<i>any</i><b>, ...)</b></b></dt> 
<dd>Convert arguments to strings and print them to the output.</dd> 
<dt><b>range (<i>source</i><b>, </b><i>start</i><b>, </b><i>end</i><b>)</b></b></dt> 
<dd>Return a sub-range of <i>source</i> starting from position <i>start</i> (inclusively) to <i>end</i> (exclusively). Argument <i>source</i> can be string or list.</dd> 
<dt><b>regexp (<i>string</i><b>)</b></b></dt> 
<dd>Convert string <i>string</i> to a new regular expression.</dd> 
<dt><b>regexp_syntax (<i>char</i><b>, </b><i>syntax</i><b>)</b></b></dt> 
<dd>Modify regular expression character syntaxes by assigning new syntax <i>syntax</i> for character <i>char</i>. Possible values for <i>syntax</i> are:</dd>
</dl> <dl> 
<dt><b>'w'</b></dt> 
<dd>character is a word constituent</dd> 
<dt><b>' '</b></dt> 
<dd>character isn't a word constituent</dd>
</dl> <dl> 
<dt><b>regmatch (<i>string</i><b>, </b><i>regexp</i><b>)</b></b></dt> 
<dd>Check if string <i>string</i> matches regular expression <i>regexp</i>. Functions returns a boolean success status and sets sub-expression registers <b>$</b><i>n</i>.</dd> 
<dt><b>regsub (<i>string</i>, <i>regexp</i><b>, </b><i>subst</i><b>)</b></b></dt> 
<dd>Search regular expression <i>regexp</i> from string <i>string</i> and replace the matching substring with string <i>subst</i>. Returns the resulting string. The substitution string <i>subst</i> can contain <b>$</b><i>n</i> references to the <i>n</i>:th parenthesized sup-expression.</dd> 
<dt><b>regsuball (<i>string</i>, <i>regexp</i><b>, </b><i>subst</i><b>)</b></b></dt> 
<dd>Like <b>regsub</b> but replace all matches of regular expression <i>regexp</i> from string <i>string</i> with string <i>subst</i>.</dd> 
<dt><b>require_state (<i>symbol</i><b>)</b></b></dt> 
<dd>Check that the state <i>symbol</i> is defined. If the required state is undefined, the function tries to autoload it. If the loading fails, the program will terminate with an error message.</dd> 
<dt><b>split (<i>regexp</i><b>, </b><i>string</i><b>)</b></b></dt> 
<dd>Split string <i>string</i> to list considering matches of regular rexpression <i>regexp</i> as item separator.</dd> 
<dt><b>sprintf (<i>fmt</i>, ...)</b></dt> 
<dd>Format arguments according to <i>fmt</i> and return result as a string.</dd> 
<dt><b>strcmp (<i>str1</i><b>, </b><i>str2</i><b>)</b></b></dt> 
<dd>Perform a case-sensitive comparision for strings <i>str1</i> and <i>str2</i>. Function returns a value that is:</dd>
</dl> <dl> 
<dt><b>-1</b></dt> 
<dd>string <i>str1</i> is less than <i>str2</i></dd> 
<dt><b>0</b></dt> 
<dd>strings are equal</dd> 
<dt><b>1</b></dt> 
<dd>string <i>str1</i> is greater than <i>str2</i></dd>
</dl> <dl> 
<dt><b>string (<i>any</i><b>)</b></b></dt> 
<dd>Convert argument to string.</dd> 
<dt><b>strncmp (<i>str1</i><b>, </b><i>str2</i><b>, </b><i>num</i><b>)</b></b></dt> 
<dd>Perform a case-sensitive comparision for strings <i>str1</i> and <i>str2</i> comparing at maximum <i>num</i><b> characters.</b></dd> 
<dt><b>substring (<i>str</i><b>, </b><i>start</i><b>, </b><i>end</i><b>)</b></b></dt> 
<dd>Return a substring of string <i>str</i> starting from position <i>start</i> (inclusively) to <i>end</i> (exclusively).</dd>
</dl>
 <h2>BUILTIN VARIABLES</h2>
<dl> 
<dt><b>$.</b></dt> 
<dd>current input line number</dd> 
<dt><b>$<i>n</i><b></b></b></dt> 
<dd>the <i>n</i>:th parenthesized regular expression sub-expression from the latest state regular expression or from the <b>regmatch</b> primitive</dd> 
<dt><b>$`</b></dt> 
<dd>everything before the matched regular rexpression. This is usable when used with the <b>regmatch</b> primitive; the contents of this variable is undefined when used in action blocks to refer the data before the block's regular expression.</dd> 
<dt><b>$B</b></dt> 
<dd>an alias for <b>$`</b></dd> 
<dt><b>argv</b></dt> 
<dd>list of input file names</dd> 
<dt><b>filename</b></dt> 
<dd>name of the current input file</dd> 
<dt><b>program</b></dt> 
<dd>name of the program (usually <b>states</b>)</dd> 
<dt><b>version</b></dt> 
<dd>program version string</dd>
</dl>
 <h2>FILES</h2>
<pre>/usr/share/enscript/hl/*.st	enscript's states definitions</pre>
 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-awk/">awk</a>(1), <a href="/docs/linux/man/1-enscript/">enscript</a>(1)</p>
 <h2>AUTHOR</h2>
<p>Markku Rossi &lt;mtr@iki.fi&gt; &lt;http://www.iki.fi/~mtr/&gt;</p>
<p>GNU Enscript WWW home page: &lt;http://www.iki.fi/~mtr/genscript/&gt;</p>
