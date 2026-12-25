---

title: "jq(1)"
name: "jq"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jq/"
description: "jq – Command-line JSON processor"
---

<p><b>jq</b> - Command-line JSON processor</p> <h2>SYNOPSIS</h2>
<p>jq [options...] filter [files...]</p><p>jq can transform JSON in various ways, by selecting, iterating, reducing and otherwise mangling JSON documents. For instance, running the command jq ´map(.price) | add´ will take an array of JSON objects as input and return the sum of their "price" fields.</p><p>jq can accept text input as well, but by default, jq reads a stream of JSON entities (including numbers and other literals) from stdin. Whitespace is only needed to separate entities such as 1 and 2, and true and false. One or more files may be specified, in which case jq will read input from those instead.</p><p>The options are described in the [INVOKING JQ] section; they mostly concern input and output formatting. The filter is written in the jq language and specifies how to transform the input file or document.</p><h2>FILTERS</h2>
<p>A jq program is a &quot;filter&quot;: it takes an input, and produces an output. There are a lot of builtin filters for extracting a particular field of an object, or converting a number to a string, or various other standard tasks.</p>
<p>Filters can be combined in various ways - you can pipe the output of one filter into another filter, or collect the output of a filter into an array.</p>
<p>Some filters produce multiple results, for instance there´s one that produces all the elements of its input array. Piping that filter into a second runs the second filter for each element of the array. Generally, things that would be done with loops and iteration in other languages are just done by gluing filters together in jq.</p>
<p>It´s important to remember that every filter has an input and an output. Even literals like &quot;hello&quot; or 42 are filters - they take an input but always produce the same literal as output. Operations that combine two filters, like addition, generally feed the same input to both and combine the results. So, you can implement an averaging filter as <b>add / length</b> - feeding the input array both to the <b>add</b> filter and the <b>length</b> filter and then performing the division.</p>
<p>But that´s getting ahead of ourselves. :) Let´s start with something simpler:</p> <h2>INVOKING JQ</h2>
<p>jq filters run on a stream of JSON data. The input to jq is parsed as a sequence of whitespace-separated JSON values which are passed through the provided filter one at a time. The output(s) of the filter are written to standard output, as a sequence of newline-separated JSON data.</p>
<p>The simplest and most common filter (or jq program) is <b>.</b>, which is the identity operator, copying the inputs of the jq processor to the output stream. Because the default behavior of the jq processor is to read JSON texts from the input stream, and to pretty-print outputs, the <b>.</b> program´s main use is to validate and pretty-print the inputs. The jq programming language is quite rich and allows for much more than just validation and pretty-printing.</p>
<p>Note: it is important to mind the shell´s quoting rules. As a general rule it´s best to always quote (with single-quote characters on Unix shells) the jq program, as too many characters with special meaning to jq are also shell meta-characters. For example, <b>jq &quot;foo&quot;</b> will fail on most Unix shells because that will be the same as <b>jq foo</b>, which will generally fail because <b>foo is not defined</b>. When using the Windows command shell (cmd.exe) it´s best to use double quotes around your jq program when given on the command-line (instead of the <b>-f program-file</b> option), but then double-quotes in the jq program need backslash escaping. When using the Powershell (<b>powershell.exe</b>) or the Powershell Core (<b>pwsh</b>/<b>pwsh.exe</b>), use single-quote characters around the jq program and backslash-escaped double-quotes (<b>\&quot;</b>) inside the jq program.</p>
<ul> <li>Unix shells: <b>jq ´.[&quot;foo&quot;]´</b></li> <li>Powershell: <b>jq ´.[\&quot;foo\&quot;]´</b></li> <li>Windows command shell: <b>jq &quot;.[\&quot;foo\&quot;]&quot;</b></li>
</ul>
<dl> 
 

</dl>
<p>Note: jq allows user-defined functions, but every jq program must have a top-level expression.</p>
<p>You can affect how jq reads and writes its input and output using some command-line options:</p>
<dl> 
<dt><b>--null-input</b> / <b>-n</b>:</dt> 

<dd>Don´t read any input at all. Instead, the filter is run once using <b>null</b> as the input. This is useful when using jq as a simple calculator or to construct JSON data from scratch.</dd></dl>
<dl> 
<dt><b>--raw-input</b> / <b>-R</b>:</dt> 

<dd>Don´t parse the input as JSON. Instead, each line of text is passed to the filter as a string. If combined with <b>--slurp</b>, then the entire input is passed to the filter as a single long string.</dd></dl>
<dl> 
<dt><b>--slurp</b> / <b>-s</b>:</dt> 

<dd>Instead of running the filter for each JSON object in the input, read the entire input stream into a large array and run the filter just once.</dd></dl>
<dl> 
<dt><b>--compact-output</b> / <b>-c</b>:</dt> 

<dd>By default, jq pretty-prints JSON output. Using this option will result in more compact output by instead putting each JSON object on a single line.</dd></dl>
<dl> 
<dt><b>--raw-output</b> / <b>-r</b>:</dt> 

<dd>With this option, if the filter´s result is a string then it will be written directly to standard output rather than being formatted as a JSON string with quotes. This can be useful for making jq filters talk to non-JSON-based systems.</dd></dl>
<dl> 
<dt><b>--raw-output0</b>:</dt> 

<dd>Like <b>-r</b> but jq will print NUL instead of newline after each output. This can be useful when the values being output can contain newlines. When the output value contains NUL, jq exits with non-zero code.</dd></dl>
<dl> 
<dt><b>--join-output</b> / <b>-j</b>:</dt> 

<dd>Like <b>-r</b> but jq won´t print a newline after each output.</dd></dl>
<dl> 
<dt><b>--ascii-output</b> / <b>-a</b>:</dt> 

<dd>jq usually outputs non-ASCII Unicode codepoints as UTF-8, even if the input specified them as escape sequences (like &quot;\u03bc&quot;). Using this option, you can force jq to produce pure ASCII output with every non-ASCII character replaced with the equivalent escape sequence.</dd></dl>
<dl> 
<dt><b>--sort-keys</b> / <b>-S</b>:</dt> 

<dd>Output the fields of each object with the keys in sorted order.</dd></dl>
<dl> 
<dt><b>--color-output</b> / <b>-C</b> and <b>--monochrome-output</b> / <b>-M</b>:</dt> 

<dd>By default, jq outputs colored JSON if writing to a terminal. You can force it to produce color even if writing to a pipe or a file using <b>-C</b>, and disable color with <b>-M</b>. When the <b>NO_COLOR</b> environment variable is not empty, jq disables colored output by default, but you can enable it by <b>-C</b>.</dd> 
 
<dd>Colors can be configured with the <b>JQ_COLORS</b> environment variable (see below).</dd></dl>
<dl> 
<dt><b>--tab</b>:</dt> 

<dd>Use a tab for each indentation level instead of two spaces.</dd></dl>
<dl> 
<dt><b>--indent n</b>:</dt> 

<dd>Use the given number of spaces (no more than 7) for indentation.</dd></dl>
<dl> 
<dt><b>--unbuffered</b>:</dt> 

<dd>Flush the output after each JSON object is printed (useful if you´re piping a slow data source into jq and piping jq´s output elsewhere).</dd></dl>
<dl> 
<dt><b>--stream</b>:</dt> 

<dd>Parse the input in streaming fashion, outputting arrays of path and leaf values (scalars and empty arrays or empty objects). For example, <b>&quot;a&quot;</b> becomes <b>[[],&quot;a&quot;]</b>, and <b>[[],&quot;a&quot;,[&quot;b&quot;]]</b> becomes <b>[[0],[]]</b>, <b>[[1],&quot;a&quot;]</b>, and <b>[[2,0],&quot;b&quot;]</b>.</dd> 
 
<dd>This is useful for processing very large inputs. Use this in conjunction with filtering and the <b>reduce</b> and <b>foreach</b> syntax to reduce large inputs incrementally.</dd></dl>
<dl> 
<dt><b>--stream-errors</b>:</dt> 

<dd>Like <b>--stream</b>, but invalid JSON inputs yield array values where the first element is the error and the second is a path. For example, <b>[&quot;a&quot;,n]</b> produces <b>[&quot;Invalid literal at line 1, column 7&quot;,[1]]</b>.</dd> 
 
<dd>Implies <b>--stream</b>. Invalid JSON inputs produce no error values when <b>--stream</b> without <b>--stream-errors</b>.</dd></dl>
<dl> 
<dt><b>--seq</b>:</dt> 

<dd>Use the <b>application/json-seq</b> MIME type scheme for separating JSON texts in jq´s input and output. This means that an ASCII RS (record separator) character is printed before each value on output and an ASCII LF (line feed) is printed after every output. Input JSON texts that fail to parse are ignored (but warned about), discarding all subsequent input until the next RS. This mode also parses the output of jq without the <b>--seq</b> option.</dd></dl>
<dl> 
<dt><b>-f</b> / <b>--from-file</b>:</dt> 

<dd>Read the filter from a file rather than from a command line, like awk´s -f option. This changes the filter argument to be interpreted as a filename, instead of the source of a program.</dd></dl>
<dl> 
<dt><b>-L directory</b> / <b>--library-path directory</b>:</dt> 

<dd>Prepend <b>directory</b> to the search list for modules. If this option is used then no builtin search list is used. See the section on modules below.</dd></dl>
<dl> 
<dt><b>--arg name value</b>:</dt> 

<dd>This option passes a value to the jq program as a predefined variable. If you run jq with <b>--arg foo bar</b>, then <b>$foo</b> is available in the program and has the value <b>&quot;bar&quot;</b>. Note that <b>value</b> will be treated as a string, so <b>--arg foo 123</b> will bind <b>$foo</b> to <b>&quot;123&quot;</b>.</dd> 
 
<dd>Named arguments are also available to the jq program as <b>$ARGS.named</b>. When the name is not a valid identifier, this is the only way to access it.</dd></dl>
<dl> 
<dt><b>--argjson name JSON-text</b>:</dt> 

<dd>This option passes a JSON-encoded value to the jq program as a predefined variable. If you run jq with <b>--argjson foo 123</b>, then <b>$foo</b> is available in the program and has the value <b>123</b>.</dd></dl>
<dl> 
<dt><b>--slurpfile variable-name filename</b>:</dt> 

<dd>This option reads all the JSON texts in the named file and binds an array of the parsed JSON values to the given global variable. If you run jq with <b>--slurpfile foo bar</b>, then <b>$foo</b> is available in the program and has an array whose elements correspond to the texts in the file named <b>bar</b>.</dd></dl>
<dl> 
<dt><b>--rawfile variable-name filename</b>:</dt> 

<dd>This option reads in the named file and binds its content to the given global variable. If you run jq with <b>--rawfile foo bar</b>, then <b>$foo</b> is available in the program and has a string whose content is set to the text in the file named <b>bar</b>.</dd></dl>
<dl> 
<dt><b>--args</b>:</dt> 

<dd>Remaining arguments are positional string arguments. These are available to the jq program as <b>$ARGS.positional[]</b>.</dd></dl>
<dl> 
<dt><b>--jsonargs</b>:</dt> 

<dd>Remaining arguments are positional JSON text arguments. These are available to the jq program as <b>$ARGS.positional[]</b>.</dd></dl>
<dl> 
<dt><b>--exit-status</b> / <b>-e</b>:</dt> 

<dd>Sets the exit status of jq to 0 if the last output value was neither <b>false</b> nor <b>null</b>, 1 if the last output value was either <b>false</b> or <b>null</b>, or 4 if no valid result was ever produced. Normally jq exits with 2 if there was any usage problem or system error, 3 if there was a jq program compile error, or 0 if the jq program ran.</dd> 
 
<dd>Another way to set the exit status is with the <b>halt_error</b> builtin function.</dd></dl>
<dl> 
<dt><b>--binary</b> / <b>-b</b>:</dt> 

<dd>Windows users using WSL, MSYS2, or Cygwin, should use this option when using a native jq.exe, otherwise jq will turn newlines (LFs) into carriage-return-then-newline (CRLF).</dd></dl>
<dl> 
<dt><b>--version</b> / <b>-V</b>:</dt> 

<dd>Output the jq version and exit with zero.</dd></dl>
<dl> 
<dt><b>--build-configuration</b>:</dt> 

<dd>Output the build configuration of jq and exit with zero. This output has no supported format or structure and may change without notice in future releases.</dd></dl>
<dl> 
<dt><b>--help</b> / <b>-h</b>:</dt> 

<dd>Output the jq help and exit with zero.</dd></dl>
<dl> 
<dt><b>--</b>:</dt> 

<dd>Terminates argument processing. Remaining arguments are not interpreted as options.</dd></dl>
<dl> 
<dt><b>--run-tests [filename]</b>:</dt> 

<dd>Runs the tests in the given file or standard input. This must be the last option given and does not honor all preceding options. The input consists of comment lines, empty lines, and program lines followed by one input line, as many lines of output as are expected (one per output), and a terminating empty line. Compilation failure tests start with a line containing only <b>%%FAIL</b>, then a line containing the program to compile, then a line containing an error message to compare to the actual.</dd> 
 
<dd>Be warned that this option can change backwards-incompatibly.</dd></dl> <h2>BASIC FILTERS</h2> <h3>Identity: .</h3>
<p>The absolute simplest filter is <b>.</b> . This filter takes its input and produces the same value as output. That is, this is the identity operator.</p>
<p>Since jq by default pretty-prints all output, a trivial program consisting of nothing but <b>.</b> can be used to format JSON output from, say, <b>curl</b>.</p>
<p>Although the identity filter never modifies the value of its input, jq processing can sometimes make it appear as though it does. For example, using the current implementation of jq, we would see that the expression:</p>
<dl> 
 
<dd> <pre>1E1234567890 | .</pre> </dd> 
 

</dl>
<p>produces <b>1.7976931348623157e+308</b> on at least one platform. This is because, in the process of parsing the number, this particular version of jq has converted it to an IEEE754 double-precision representation, losing precision.</p>
<p>The way in which jq handles numbers has changed over time and further changes are likely within the parameters set by the relevant JSON standards. Moreover, build configuration options can alter how jq processes numbers.</p>
<p>The following remarks are therefore offered with the understanding that they are intended to be descriptive of the current version of jq and should not be interpreted as being prescriptive:</p>
<p>(1) Any arithmetic operation on a number that has not already been converted to an IEEE754 double precision representation will trigger a conversion to the IEEE754 representation.</p>
<p>(2) jq will attempt to maintain the original decimal precision of number literals (if the <b>--disable-decnum</b> build configuration option was not used), but in expressions such <b>1E1234567890</b>, precision will be lost if the exponent is too large.</p>
<p>(3) Comparisons are carried out using the untruncated big decimal representation of numbers if available, as illustrated in one of the following examples.</p>
<p>The examples below use the builtin function <b>have_decnum</b> in order to demonstrate the expected effects of using / not using the <b>--disable-decnum</b> build configuration option, and also to allow automated tests derived from these examples to pass regardless of whether that option is used.</p>
<dl> 
 
<dd> <pre>jq ´.´
   &quot;Hello, world!&quot;
=&gt; &quot;Hello, world!&quot;
jq ´.´
   0.12345678901234567890123456789
=&gt; 0.12345678901234567890123456789
jq ´[., tojson] == if have_decnum then [12345678909876543212345,&quot;12345678909876543212345&quot;] else [12345678909876543000000,&quot;12345678909876543000000&quot;] end´
   12345678909876543212345
=&gt; true
jq ´[1234567890987654321,-1234567890987654321 | tojson] == if have_decnum then [&quot;1234567890987654321&quot;,&quot;-1234567890987654321&quot;] else [&quot;1234567890987654400&quot;,&quot;-1234567890987654400&quot;] end´
   null
=&gt; true
jq ´. &lt; 0.12345678901234567890123456788´
   0.12345678901234567890123456789
=&gt; false
jq ´map([., . == 1]) | tojson == if have_decnum then &quot;[[1,true],[1.000,true],[1.0,true],[1.00,true]]&quot; else &quot;[[1,true],[1,true],[1,true],[1,true]]&quot; end´
   [1, 1.000, 1.0, 100e-2]
=&gt; true
jq ´. as $big | [$big, $big + 1] | map(. &gt; 10000000000000000000000000000000) | . == if have_decnum then [true, false] else [false, false] end´
   10000000000000000000000000000001
=&gt; true</pre> </dd> 
 

</dl> <h3>Object Identifier-Index: .foo, .foo.bar</h3>
<p>The simplest <i>useful</i> filter has the form <b>.foo</b>. When given a JSON object (aka dictionary or hash) as input, <b>.foo</b> produces the value at the key &quot;foo&quot; if the key is present, or null otherwise.</p>
<p>A filter of the form <b>.foo.bar</b> is equivalent to <b>.foo | .bar</b>.</p>
<p>The <b>.foo</b> syntax only works for simple, identifier-like keys, that is, keys that are all made of alphanumeric characters and underscore, and which do not start with a digit.</p>
<p>If the key contains special characters or starts with a digit, you need to surround it with double quotes like this: <b>.&quot;foo$&quot;</b>, or else <b>.[&quot;foo$&quot;]</b>.</p>
<p>For example <b>.[&quot;foo::bar&quot;]</b> and <b>.[&quot;foo.bar&quot;]</b> work while <b>.foo::bar</b> does not.</p>
<dl> 
 
<dd> <pre>jq ´.foo´
   {&quot;foo&quot;: 42, &quot;bar&quot;: &quot;less interesting data&quot;}
=&gt; 42
jq ´.foo´
   {&quot;notfoo&quot;: true, &quot;alsonotfoo&quot;: false}
=&gt; null
jq ´.[&quot;foo&quot;]´
   {&quot;foo&quot;: 42}
=&gt; 42</pre> </dd> 
 

</dl> <h3>Optional Object Identifier-Index: .foo?</h3>
<p>Just like <b>.foo</b>, but does not output an error when <b>.</b> is not an object.</p>
<dl> 
 
<dd> <pre>jq ´.foo?´
   {&quot;foo&quot;: 42, &quot;bar&quot;: &quot;less interesting data&quot;}
=&gt; 42
jq ´.foo?´
   {&quot;notfoo&quot;: true, &quot;alsonotfoo&quot;: false}
=&gt; null
jq ´.[&quot;foo&quot;]?´
   {&quot;foo&quot;: 42}
=&gt; 42
jq ´[.foo?]´
   [1,2]
=&gt; []</pre> </dd> 
 

</dl> <h3>Object Index: .[&lt;string&gt;]</h3>
<p>You can also look up fields of an object using syntax like <b>.[&quot;foo&quot;]</b> (<b>.foo</b> above is a shorthand version of this, but only for identifier-like strings).</p> <h3>Array Index: .[&lt;number&gt;]</h3>
<p>When the index value is an integer, <b>.[&lt;number&gt;]</b> can index arrays. Arrays are zero-based, so <b>.[2]</b> returns the third element.</p>
<p>Negative indices are allowed, with -1 referring to the last element, -2 referring to the next to last element, and so on.</p>
<dl> 
 
<dd> <pre>jq ´.[0]´
   [{&quot;name&quot;:&quot;JSON&quot;, &quot;good&quot;:true}, {&quot;name&quot;:&quot;XML&quot;, &quot;good&quot;:false}]
=&gt; {&quot;name&quot;:&quot;JSON&quot;, &quot;good&quot;:true}
jq ´.[2]´
   [{&quot;name&quot;:&quot;JSON&quot;, &quot;good&quot;:true}, {&quot;name&quot;:&quot;XML&quot;, &quot;good&quot;:false}]
=&gt; null
jq ´.[-2]´
   [1,2,3]
=&gt; 2</pre> </dd> 
 

</dl> <h3>Array/String Slice: .[&lt;number&gt;:&lt;number&gt;]</h3>
<p>The <b>.[&lt;number&gt;:&lt;number&gt;]</b> syntax can be used to return a subarray of an array or substring of a string. The array returned by <b>.[10:15]</b> will be of length 5, containing the elements from index 10 (inclusive) to index 15 (exclusive). Either index may be negative (in which case it counts backwards from the end of the array), or omitted (in which case it refers to the start or end of the array). Indices are zero-based.</p>
<dl> 
 
<dd> <pre>jq ´.[2:4]´
   [&quot;a&quot;,&quot;b&quot;,&quot;c&quot;,&quot;d&quot;,&quot;e&quot;]
=&gt; [&quot;c&quot;, &quot;d&quot;]
jq ´.[2:4]´
   &quot;abcdefghi&quot;
=&gt; &quot;cd&quot;
jq ´.[:3]´
   [&quot;a&quot;,&quot;b&quot;,&quot;c&quot;,&quot;d&quot;,&quot;e&quot;]
=&gt; [&quot;a&quot;, &quot;b&quot;, &quot;c&quot;]
jq ´.[-2:]´
   [&quot;a&quot;,&quot;b&quot;,&quot;c&quot;,&quot;d&quot;,&quot;e&quot;]
=&gt; [&quot;d&quot;, &quot;e&quot;]</pre> </dd> 
 

</dl> <h3>Array/Object Value Iterator: .[]</h3>
<p>If you use the <b>.[index]</b> syntax, but omit the index entirely, it will return <i>all</i> of the elements of an array. Running <b>.[]</b> with the input <b>[1,2,3]</b> will produce the numbers as three separate results, rather than as a single array. A filter of the form <b>.foo[]</b> is equivalent to <b>.foo | .[]</b>.</p>
<p>You can also use this on an object, and it will return all the values of the object.</p>
<p>Note that the iterator operator is a generator of values.</p>
<dl> 
 
<dd> <pre>jq ´.[]´
   [{&quot;name&quot;:&quot;JSON&quot;, &quot;good&quot;:true}, {&quot;name&quot;:&quot;XML&quot;, &quot;good&quot;:false}]
=&gt; {&quot;name&quot;:&quot;JSON&quot;, &quot;good&quot;:true}, {&quot;name&quot;:&quot;XML&quot;, &quot;good&quot;:false}
jq ´.[]´
   []
=&gt; 
jq ´.foo[]´
   {&quot;foo&quot;:[1,2,3]}
=&gt; 1, 2, 3
jq ´.[]´
   {&quot;a&quot;: 1, &quot;b&quot;: 1}
=&gt; 1, 1</pre> </dd> 
 

</dl> <h3>.[]?</h3>
<p>Like <b>.[]</b>, but no errors will be output if . is not an array or object. A filter of the form <b>.foo[]?</b> is equivalent to <b>.foo | .[]?</b>.</p> <h3>Comma: ,</h3>
<p>If two filters are separated by a comma, then the same input will be fed into both and the two filters´ output value streams will be concatenated in order: first, all of the outputs produced by the left expression, and then all of the outputs produced by the right. For instance, filter <b>.foo, .bar</b>, produces both the &quot;foo&quot; fields and &quot;bar&quot; fields as separate outputs.</p>
<p>The <b>,</b> operator is one way to construct generators.</p>
<dl> 
 
<dd> <pre>jq ´.foo, .bar´
   {&quot;foo&quot;: 42, &quot;bar&quot;: &quot;something else&quot;, &quot;baz&quot;: true}
=&gt; 42, &quot;something else&quot;
jq ´.user, .projects[]´
   {&quot;user&quot;:&quot;stedolan&quot;, &quot;projects&quot;: [&quot;jq&quot;, &quot;wikiflow&quot;]}
=&gt; &quot;stedolan&quot;, &quot;jq&quot;, &quot;wikiflow&quot;
jq ´.[4,2]´
   [&quot;a&quot;,&quot;b&quot;,&quot;c&quot;,&quot;d&quot;,&quot;e&quot;]
=&gt; &quot;e&quot;, &quot;c&quot;</pre> </dd> 
 

</dl> <h3>Pipe: |</h3>
<p>The | operator combines two filters by feeding the output(s) of the one on the left into the input of the one on the right. It´s similar to the Unix shell´s pipe, if you´re used to that.</p>
<p>If the one on the left produces multiple results, the one on the right will be run for each of those results. So, the expression <b>.[] | .foo</b> retrieves the &quot;foo&quot; field of each element of the input array. This is a cartesian product, which can be surprising.</p>
<p>Note that <b>.a.b.c</b> is the same as <b>.a | .b | .c</b>.</p>
<p>Note too that <b>.</b> is the input value at the particular stage in a &quot;pipeline&quot;, specifically: where the <b>.</b> expression appears. Thus <b>.a | . | .b</b> is the same as <b>.a.b</b>, as the <b>.</b> in the middle refers to whatever value <b>.a</b> produced.</p>
<dl> 
 
<dd> <pre>jq ´.[] | .name´
   [{&quot;name&quot;:&quot;JSON&quot;, &quot;good&quot;:true}, {&quot;name&quot;:&quot;XML&quot;, &quot;good&quot;:false}]
=&gt; &quot;JSON&quot;, &quot;XML&quot;</pre> </dd> 
 

</dl> <h3>Parenthesis</h3>
<p>Parenthesis work as a grouping operator just as in any typical programming language.</p>
<dl> 
 
<dd> <pre>jq ´(. + 2) * 5´
   1
=&gt; 15</pre> </dd> 
 

</dl> <h2>TYPES AND VALUES</h2>
<p>jq supports the same set of datatypes as JSON - numbers, strings, booleans, arrays, objects (which in JSON-speak are hashes with only string keys), and &quot;null&quot;.</p>
<p>Booleans, null, strings and numbers are written the same way as in JSON. Just like everything else in jq, these simple values take an input and produce an output - <b>42</b> is a valid jq expression that takes an input, ignores it, and returns 42 instead.</p>
<p>Numbers in jq are internally represented by their IEEE754 double precision approximation. Any arithmetic operation with numbers, whether they are literals or results of previous filters, will produce a double precision floating point result.</p>
<p>However, when parsing a literal jq will store the original literal string. If no mutation is applied to this value then it will make to the output in its original form, even if conversion to double would result in a loss.</p> <h3>Array construction: []</h3>
<p>As in JSON, <b>[]</b> is used to construct arrays, as in <b>[1,2,3]</b>. The elements of the arrays can be any jq expression, including a pipeline. All of the results produced by all of the expressions are collected into one big array. You can use it to construct an array out of a known quantity of values (as in <b>[.foo, .bar, .baz]</b>) or to &quot;collect&quot; all the results of a filter into an array (as in <b>[.items[].name]</b>)</p>
<p>Once you understand the &quot;,&quot; operator, you can look at jq´s array syntax in a different light: the expression <b>[1,2,3]</b> is not using a built-in syntax for comma-separated arrays, but is instead applying the <b>[]</b> operator (collect results) to the expression 1,2,3 (which produces three different results).</p>
<p>If you have a filter <b>X</b> that produces four results, then the expression <b>[X]</b> will produce a single result, an array of four elements.</p>
<dl> 
 
<dd> <pre>jq ´[.user, .projects[]]´
   {&quot;user&quot;:&quot;stedolan&quot;, &quot;projects&quot;: [&quot;jq&quot;, &quot;wikiflow&quot;]}
=&gt; [&quot;stedolan&quot;, &quot;jq&quot;, &quot;wikiflow&quot;]
jq ´[ .[] | . * 2]´
   [1, 2, 3]
=&gt; [2, 4, 6]</pre> </dd> 
 

</dl> <h3>Object Construction: {}</h3>
<p>Like JSON, <b>{}</b> is for constructing objects (aka dictionaries or hashes), as in: <b>{&quot;a&quot;: 42, &quot;b&quot;: 17}</b>.</p>
<p>If the keys are &quot;identifier-like&quot;, then the quotes can be left off, as in <b>{a:42, b:17}</b>. Variable references as key expressions use the value of the variable as the key. Key expressions other than constant literals, identifiers, or variable references, need to be parenthesized, e.g., <b>{(&quot;a&quot;+&quot;b&quot;):59}</b>.</p>
<p>The value can be any expression (although you may need to wrap it in parentheses if, for example, it contains colons), which gets applied to the {} expression´s input (remember, all filters have an input and an output).</p>
<dl> 
 
<dd> <pre>{foo: .bar}</pre> </dd> 
 

</dl>
<p>will produce the JSON object <b>{&quot;foo&quot;: 42}</b> if given the JSON object <b>{&quot;bar&quot;:42, &quot;baz&quot;:43}</b> as its input. You can use this to select particular fields of an object: if the input is an object with &quot;user&quot;, &quot;title&quot;, &quot;id&quot;, and &quot;content&quot; fields and you just want &quot;user&quot; and &quot;title&quot;, you can write</p>
<dl> 
 
<dd> <pre>{user: .user, title: .title}</pre> </dd> 
 

</dl>
<p>Because that is so common, there´s a shortcut syntax for it: <b>{user, title}</b>.</p>
<p>If one of the expressions produces multiple results, multiple dictionaries will be produced. If the input´s</p>
<dl> 
 
<dd> <pre>{&quot;user&quot;:&quot;stedolan&quot;,&quot;titles&quot;:[&quot;JQ Primer&quot;, &quot;More JQ&quot;]}</pre> </dd> 
 

</dl>
<p>then the expression</p>
<dl> 
 
<dd> <pre>{user, title: .titles[]}</pre> </dd> 
 

</dl>
<p>will produce two outputs:</p>
<dl> 
 
<dd> <pre>{&quot;user&quot;:&quot;stedolan&quot;, &quot;title&quot;: &quot;JQ Primer&quot;}
{&quot;user&quot;:&quot;stedolan&quot;, &quot;title&quot;: &quot;More JQ&quot;}</pre> </dd> 
 

</dl>
<p>Putting parentheses around the key means it will be evaluated as an expression. With the same input as above,</p>
<dl> 
 
<dd> <pre>{(.user): .titles}</pre> </dd> 
 

</dl>
<p>produces</p>
<dl> 
 
<dd> <pre>{&quot;stedolan&quot;: [&quot;JQ Primer&quot;, &quot;More JQ&quot;]}</pre> </dd> 
 

</dl>
<p>Variable references as keys use the value of the variable as the key. Without a value then the variable´s name becomes the key and its value becomes the value,</p>
<dl> 
 
<dd> <pre>&quot;f o o&quot; as $foo | &quot;b a r&quot; as $bar | {$foo, $bar:$foo}</pre> </dd> 
 

</dl>
<p>produces</p>
<dl> 
 
<dd> <pre>{&quot;foo&quot;:&quot;f o o&quot;,&quot;b a r&quot;:&quot;f o o&quot;}
jq ´{user, title: .titles[]}´
   {&quot;user&quot;:&quot;stedolan&quot;,&quot;titles&quot;:[&quot;JQ Primer&quot;, &quot;More JQ&quot;]}
=&gt; {&quot;user&quot;:&quot;stedolan&quot;, &quot;title&quot;: &quot;JQ Primer&quot;}, {&quot;user&quot;:&quot;stedolan&quot;, &quot;title&quot;: &quot;More JQ&quot;}
jq ´{(.user): .titles}´
   {&quot;user&quot;:&quot;stedolan&quot;,&quot;titles&quot;:[&quot;JQ Primer&quot;, &quot;More JQ&quot;]}
=&gt; {&quot;stedolan&quot;: [&quot;JQ Primer&quot;, &quot;More JQ&quot;]}</pre> </dd> 
 

</dl> <h3>Recursive Descent: ..</h3>
<p>Recursively descends <b>.</b>, producing every value. This is the same as the zero-argument <b>recurse</b> builtin (see below). This is intended to resemble the XPath <b>//</b> operator. Note that <b>..a</b> does not work; use <b>.. | .a</b> instead. In the example below we use <b>.. | .a?</b> to find all the values of object keys &quot;a&quot; in any object found &quot;below&quot; <b>.</b>.</p>
<p>This is particularly useful in conjunction with <b>path(EXP)</b> (also see below) and the <b>?</b> operator.</p>
<dl> 
 
<dd> <pre>jq ´.. | .a?´
   [[{&quot;a&quot;:1}]]
=&gt; 1</pre> </dd> 
 

</dl> <h2>BUILTIN OPERATORS AND FUNCTIONS</h2>
<p>Some jq operators (for instance, <b>+</b>) do different things depending on the type of their arguments (arrays, numbers, etc.). However, jq never does implicit type conversions. If you try to add a string to an object you´ll get an error message and no result.</p>
<p>Please note that all numbers are converted to IEEE754 double precision floating point representation. Arithmetic and logical operators are working with these converted doubles. Results of all such operations are also limited to the double precision.</p>
<p>The only exception to this behaviour of number is a snapshot of original number literal. When a number which originally was provided as a literal is never mutated until the end of the program then it is printed to the output in its original literal form. This also includes cases when the original literal would be truncated when converted to the IEEE754 double precision floating point number.</p> <h3>Addition: +</h3>
<p>The operator <b>+</b> takes two filters, applies them both to the same input, and adds the results together. What &quot;adding&quot; means depends on the types involved:</p>
<ul> <li><b>Numbers</b> are added by normal arithmetic.</li> <li><b>Arrays</b> are added by being concatenated into a larger array.</li> <li><b>Strings</b> are added by being joined into a larger string.</li> <li><b>Objects</b> are added by merging, that is, inserting all the key-value pairs from both objects into a single combined object. If both objects contain a value for the same key, the object on the right of the <b>+</b> wins. (For recursive merge use the <b>*</b> operator.)</li>
</ul>
<dl> 
 

</dl>
<p><b>null</b> can be added to any value, and returns the other value unchanged.</p>
<dl> 
 
<dd> <pre>jq ´.a + 1´
   {&quot;a&quot;: 7}
=&gt; 8
jq ´.a + .b´
   {&quot;a&quot;: [1,2], &quot;b&quot;: [3,4]}
=&gt; [1,2,3,4]
jq ´.a + null´
   {&quot;a&quot;: 1}
=&gt; 1
jq ´.a + 1´
   {}
=&gt; 1
jq ´{a: 1} + {b: 2} + {c: 3} + {a: 42}´
   null
=&gt; {&quot;a&quot;: 42, &quot;b&quot;: 2, &quot;c&quot;: 3}</pre> </dd> 
 

</dl> <h3>Subtraction: -</h3>
<p>As well as normal arithmetic subtraction on numbers, the <b>-</b> operator can be used on arrays to remove all occurrences of the second array´s elements from the first array.</p>
<dl> 
 
<dd> <pre>jq ´4 - .a´
   {&quot;a&quot;:3}
=&gt; 1
jq ´. - [&quot;xml&quot;, &quot;yaml&quot;]´
   [&quot;xml&quot;, &quot;yaml&quot;, &quot;json&quot;]
=&gt; [&quot;json&quot;]</pre> </dd> 
 

</dl> <h3>Multiplication, division, modulo: *, /, %</h3>
<p>These infix operators behave as expected when given two numbers. Division by zero raises an error. <b>x % y</b> computes x modulo y.</p>
<p>Multiplying a string by a number produces the concatenation of that string that many times. <b>&quot;x&quot; * 0</b> produces <b>&quot;&quot;</b>.</p>
<p>Dividing a string by another splits the first using the second as separators.</p>
<p>Multiplying two objects will merge them recursively: this works like addition but if both objects contain a value for the same key, and the values are objects, the two are merged with the same strategy.</p>
<dl> 
 
<dd> <pre>jq ´10 / . * 3´
   5
=&gt; 6
jq ´. / &quot;, &quot;´
   &quot;a, b,c,d, e&quot;
=&gt; [&quot;a&quot;,&quot;b,c,d&quot;,&quot;e&quot;]
jq ´{&quot;k&quot;: {&quot;a&quot;: 1, &quot;b&quot;: 2}} * {&quot;k&quot;: {&quot;a&quot;: 0,&quot;c&quot;: 3}}´
   null
=&gt; {&quot;k&quot;: {&quot;a&quot;: 0, &quot;b&quot;: 2, &quot;c&quot;: 3}}
jq ´.[] | (1 / .)?´
   [1,0,-1]
=&gt; 1, -1</pre> </dd> 
 

</dl> <h3>abs</h3>
<p>The builtin function <b>abs</b> is defined naively as: <b>if . &lt; 0 then - . else . end</b>.</p>
<p>For numeric input, this is the absolute value. See the section on the identity filter for the implications of this definition for numeric input.</p>
<p>To compute the absolute value of a number as a floating point number, you may wish use <b>fabs</b>.</p>
<dl> 
 
<dd> <pre>jq ´map(abs)´
   [-10, -1.1, -1e-1]
=&gt; [10,1.1,1e-1]</pre> </dd> 
 

</dl> <h3>length</h3>
<p>The builtin function <b>length</b> gets the length of various different types of value:</p>
<ul> <li>The length of a <b>string</b> is the number of Unicode codepoints it contains (which will be the same as its JSON-encoded length in bytes if it´s pure ASCII).</li> <li>The length of a <b>number</b> is its absolute value.</li> <li>The length of an <b>array</b> is the number of elements.</li> <li>The length of an <b>object</b> is the number of key-value pairs.</li> <li>The length of <b>null</b> is zero.</li> <li>It is an error to use <b>length</b> on a <b>boolean</b>.</li>
</ul>
<dl> 
 
<dd> <pre>jq ´.[] | length´
   [[1,2], &quot;string&quot;, {&quot;a&quot;:2}, null, -5]
=&gt; 2, 6, 1, 0, 5</pre> </dd> 
 

</dl> <h3>utf8bytelength</h3>
<p>The builtin function <b>utf8bytelength</b> outputs the number of bytes used to encode a string in UTF-8.</p>
<dl> 
 
<dd> <pre>jq ´utf8bytelength´
   &quot;\u03bc&quot;
=&gt; 2</pre> </dd> 
 

</dl> <h3>keys, keys_unsorted</h3>
<p>The builtin function <b>keys</b>, when given an object, returns its keys in an array.</p>
<p>The keys are sorted &quot;alphabetically&quot;, by unicode codepoint order. This is not an order that makes particular sense in any particular language, but you can count on it being the same for any two objects with the same set of keys, regardless of locale settings.</p>
<p>When <b>keys</b> is given an array, it returns the valid indices for that array: the integers from 0 to length-1.</p>
<p>The <b>keys_unsorted</b> function is just like <b>keys</b>, but if the input is an object then the keys will not be sorted, instead the keys will roughly be in insertion order.</p>
<dl> 
 
<dd> <pre>jq ´keys´
   {&quot;abc&quot;: 1, &quot;abcd&quot;: 2, &quot;Foo&quot;: 3}
=&gt; [&quot;Foo&quot;, &quot;abc&quot;, &quot;abcd&quot;]
jq ´keys´
   [42,3,35]
=&gt; [0,1,2]</pre> </dd> 
 

</dl> <h3>has(key)</h3>
<p>The builtin function <b>has</b> returns whether the input object has the given key, or the input array has an element at the given index.</p>
<p><b>has($key)</b> has the same effect as checking whether <b>$key</b> is a member of the array returned by <b>keys</b>, although <b>has</b> will be faster.</p>
<dl> 
 
<dd> <pre>jq ´map(has(&quot;foo&quot;))´
   [{&quot;foo&quot;: 42}, {}]
=&gt; [true, false]
jq ´map(has(2))´
   [[0,1], [&quot;a&quot;,&quot;b&quot;,&quot;c&quot;]]
=&gt; [false, true]</pre> </dd> 
 

</dl> <h3>in</h3>
<p>The builtin function <b>in</b> returns whether or not the input key is in the given object, or the input index corresponds to an element in the given array. It is, essentially, an inversed version of <b>has</b>.</p>
<dl> 
 
<dd> <pre>jq ´.[] | in({&quot;foo&quot;: 42})´
   [&quot;foo&quot;, &quot;bar&quot;]
=&gt; true, false
jq ´map(in([0,1]))´
   [2, 0]
=&gt; [false, true]</pre> </dd> 
 

</dl> <h3>map(f), map_values(f)</h3>
<p>For any filter <b>f</b>, <b>map(f)</b> and <b>map_values(f)</b> apply <b>f</b> to each of the values in the input array or object, that is, to the values of <b>.[]</b>.</p>
<p>In the absence of errors, <b>map(f)</b> always outputs an array whereas <b>map_values(f)</b> outputs an array if given an array, or an object if given an object.</p>
<p>When the input to <b>map_values(f)</b> is an object, the output object has the same keys as the input object except for those keys whose values when piped to <b>f</b> produce no values at all.</p>
<p>The key difference between <b>map(f)</b> and <b>map_values(f)</b> is that the former simply forms an array from all the values of <b>($x|f)</b> for each value, <b>$x</b>, in the input array or object, but <b>map_values(f)</b> only uses <b>first($x|f)</b>.</p>
<p>Specifically, for object inputs, <b>map_values(f)</b> constructs the output object by examining in turn the value of <b>first(.[$k]|f)</b> for each key, <b>$k</b>, of the input. If this expression produces no values, then the corresponding key will be dropped; otherwise, the output object will have that value at the key, <b>$k</b>.</p>
<p>Here are some examples to clarify the behavior of <b>map</b> and <b>map_values</b> when applied to arrays. These examples assume the input is <b>[1]</b> in all cases:</p>
<dl> 
 
<dd> <pre>map(.+1)          #=&gt;  [2]
map(., .)         #=&gt;  [1,1]
map(empty)        #=&gt;  []
map_values(.+1)   #=&gt;  [2]
map_values(., .)  #=&gt;  [1]
map_values(empty) #=&gt;  []</pre> </dd> 
 

</dl>
<p><b>map(f)</b> is equivalent to <b>[.[] | f]</b> and <b>map_values(f)</b> is equivalent to <b>.[] |= f</b>.</p>
<p>In fact, these are their implementations.</p>
<dl> 
 
<dd> <pre>jq ´map(.+1)´
   [1,2,3]
=&gt; [2,3,4]
jq ´map_values(.+1)´
   {&quot;a&quot;: 1, &quot;b&quot;: 2, &quot;c&quot;: 3}
=&gt; {&quot;a&quot;: 2, &quot;b&quot;: 3, &quot;c&quot;: 4}
jq ´map(., .)´
   [1,2]
=&gt; [1,1,2,2]
jq ´map_values(. // empty)´
   {&quot;a&quot;: null, &quot;b&quot;: true, &quot;c&quot;: false}
=&gt; {&quot;b&quot;:true}</pre> </dd> 
 

</dl> <h3>pick(pathexps)</h3>
<p>Emit the projection of the input object or array defined by the specified sequence of path expressions, such that if <b>p</b> is any one of these specifications, then <b>(. | p)</b> will evaluate to the same value as <b>(. | pick(pathexps) | p)</b>. For arrays, negative indices and <b>.[m:n]</b> specifications should not be used.</p>
<dl> 
 
<dd> <pre>jq ´pick(.a, .b.c, .x)´
   {&quot;a&quot;: 1, &quot;b&quot;: {&quot;c&quot;: 2, &quot;d&quot;: 3}, &quot;e&quot;: 4}
=&gt; {&quot;a&quot;:1,&quot;b&quot;:{&quot;c&quot;:2},&quot;x&quot;:null}
jq ´pick(.[2], .[0], .[0])´
   [1,2,3,4]
=&gt; [1,null,3]</pre> </dd> 
 

</dl> <h3>path(path_expression)</h3>
<p>Outputs array representations of the given path expression in <b>.</b>. The outputs are arrays of strings (object keys) and/or numbers (array indices).</p>
<p>Path expressions are jq expressions like <b>.a</b>, but also <b>.[]</b>. There are two types of path expressions: ones that can match exactly, and ones that cannot. For example, <b>.a.b.c</b> is an exact match path expression, while <b>.a[].b</b> is not.</p>
<p><b>path(exact_path_expression)</b> will produce the array representation of the path expression even if it does not exist in <b>.</b>, if <b>.</b> is <b>null</b> or an array or an object.</p>
<p><b>path(pattern)</b> will produce array representations of the paths matching <b>pattern</b> if the paths exist in <b>.</b>.</p>
<p>Note that the path expressions are not different from normal expressions. The expression <b>path(..|select(type==&quot;boolean&quot;))</b> outputs all the paths to boolean values in <b>.</b>, and only those paths.</p>
<dl> 
 
<dd> <pre>jq ´path(.a[0].b)´
   null
=&gt; [&quot;a&quot;,0,&quot;b&quot;]
jq ´[path(..)]´
   {&quot;a&quot;:[{&quot;b&quot;:1}]}
=&gt; [[],[&quot;a&quot;],[&quot;a&quot;,0],[&quot;a&quot;,0,&quot;b&quot;]]</pre> </dd> 
 

</dl> <h3>del(path_expression)</h3>
<p>The builtin function <b>del</b> removes a key and its corresponding value from an object.</p>
<dl> 
 
<dd> <pre>jq ´del(.foo)´
   {&quot;foo&quot;: 42, &quot;bar&quot;: 9001, &quot;baz&quot;: 42}
=&gt; {&quot;bar&quot;: 9001, &quot;baz&quot;: 42}
jq ´del(.[1, 2])´
   [&quot;foo&quot;, &quot;bar&quot;, &quot;baz&quot;]
=&gt; [&quot;foo&quot;]</pre> </dd> 
 

</dl> <h3>getpath(PATHS)</h3>
<p>The builtin function <b>getpath</b> outputs the values in <b>.</b> found at each path in <b>PATHS</b>.</p>
<dl> 
 
<dd> <pre>jq ´getpath([&quot;a&quot;,&quot;b&quot;])´
   null
=&gt; null
jq ´[getpath([&quot;a&quot;,&quot;b&quot;], [&quot;a&quot;,&quot;c&quot;])]´
   {&quot;a&quot;:{&quot;b&quot;:0, &quot;c&quot;:1}}
=&gt; [0, 1]</pre> </dd> 
 

</dl> <h3>setpath(PATHS; VALUE)</h3>
<p>The builtin function <b>setpath</b> sets the <b>PATHS</b> in <b>.</b> to <b>VALUE</b>.</p>
<dl> 
 
<dd> <pre>jq ´setpath([&quot;a&quot;,&quot;b&quot;]; 1)´
   null
=&gt; {&quot;a&quot;: {&quot;b&quot;: 1}}
jq ´setpath([&quot;a&quot;,&quot;b&quot;]; 1)´
   {&quot;a&quot;:{&quot;b&quot;:0}}
=&gt; {&quot;a&quot;: {&quot;b&quot;: 1}}
jq ´setpath([0,&quot;a&quot;]; 1)´
   null
=&gt; [{&quot;a&quot;:1}]</pre> </dd> 
 

</dl> <h3>delpaths(PATHS)</h3>
<p>The builtin function <b>delpaths</b> deletes the <b>PATHS</b> in <b>.</b>. <b>PATHS</b> must be an array of paths, where each path is an array of strings and numbers.</p>
<dl> 
 
<dd> <pre>jq ´delpaths([[&quot;a&quot;,&quot;b&quot;]])´
   {&quot;a&quot;:{&quot;b&quot;:1},&quot;x&quot;:{&quot;y&quot;:2}}
=&gt; {&quot;a&quot;:{},&quot;x&quot;:{&quot;y&quot;:2}}</pre> </dd> 
 

</dl> <h3>to_entries, from_entries, with_entries(f)</h3>
<p>These functions convert between an object and an array of key-value pairs. If <b>to_entries</b> is passed an object, then for each <b>k: v</b> entry in the input, the output array includes <b>{&quot;key&quot;: k, &quot;value&quot;: v}</b>.</p>
<p><b>from_entries</b> does the opposite conversion, and <b>with_entries(f)</b> is a shorthand for <b>to_entries | map(f) | from_entries</b>, useful for doing some operation to all keys and values of an object. <b>from_entries</b> accepts <b>&quot;key&quot;</b>, <b>&quot;Key&quot;</b>, <b>&quot;name&quot;</b>, <b>&quot;Name&quot;</b>, <b>&quot;value&quot;</b>, and <b>&quot;Value&quot;</b> as keys.</p>
<dl> 
 
<dd> <pre>jq ´to_entries´
   {&quot;a&quot;: 1, &quot;b&quot;: 2}
=&gt; [{&quot;key&quot;:&quot;a&quot;, &quot;value&quot;:1}, {&quot;key&quot;:&quot;b&quot;, &quot;value&quot;:2}]
jq ´from_entries´
   [{&quot;key&quot;:&quot;a&quot;, &quot;value&quot;:1}, {&quot;key&quot;:&quot;b&quot;, &quot;value&quot;:2}]
=&gt; {&quot;a&quot;: 1, &quot;b&quot;: 2}
jq ´with_entries(.key |= &quot;KEY_&quot; + .)´
   {&quot;a&quot;: 1, &quot;b&quot;: 2}
=&gt; {&quot;KEY_a&quot;: 1, &quot;KEY_b&quot;: 2}</pre> </dd> 
 

</dl> <h3>select(boolean_expression)</h3>
<p>The function <b>select(f)</b> produces its input unchanged if <b>f</b> returns true for that input, and produces no output otherwise.</p>
<p>It´s useful for filtering lists: <b>[1,2,3] | map(select(. &gt;= 2))</b> will give you <b>[2,3]</b>.</p>
<dl> 
 
<dd> <pre>jq ´map(select(. &gt;= 2))´
   [1,5,3,0,7]
=&gt; [5,3,7]
jq ´.[] | select(.id == &quot;second&quot;)´
   [{&quot;id&quot;: &quot;first&quot;, &quot;val&quot;: 1}, {&quot;id&quot;: &quot;second&quot;, &quot;val&quot;: 2}]
=&gt; {&quot;id&quot;: &quot;second&quot;, &quot;val&quot;: 2}</pre> </dd> 
 

</dl> <h3>arrays, objects, iterables, booleans, numbers, normals, finites, strings, nulls, values, scalars</h3>
<p>These built-ins select only inputs that are arrays, objects, iterables (arrays or objects), booleans, numbers, normal numbers, finite numbers, strings, null, non-null values, and non-iterables, respectively.</p>
<dl> 
 
<dd> <pre>jq ´.[]|numbers´
   [[],{},1,&quot;foo&quot;,null,true,false]
=&gt; 1</pre> </dd> 
 

</dl> <h3>empty</h3>
<p><b>empty</b> returns no results. None at all. Not even <b>null</b>.</p>
<p>It´s useful on occasion. You´ll know if you need it :)</p>
<dl> 
 
<dd> <pre>jq ´1, empty, 2´
   null
=&gt; 1, 2
jq ´[1,2,empty,3]´
   null
=&gt; [1,2,3]</pre> </dd> 
 

</dl> <h3>error, error(message)</h3>
<p>Produces an error with the input value, or with the message given as the argument. Errors can be caught with try/catch; see below.</p>
<dl> 
 
<dd> <pre>jq ´try error catch .´
   &quot;error message&quot;
=&gt; &quot;error message&quot;
jq ´try error(&quot;invalid value: \(.)&quot;) catch .´
   42
=&gt; &quot;invalid value: 42&quot;</pre> </dd> 
 

</dl> <h3>halt</h3>
<p>Stops the jq program with no further outputs. jq will exit with exit status <b>0</b>.</p> <h3>halt_error, halt_error(exit_code)</h3>
<p>Stops the jq program with no further outputs. The input will be printed on <b>stderr</b> as raw output (i.e., strings will not have double quotes) with no decoration, not even a newline.</p>
<p>The given <b>exit_code</b> (defaulting to <b>5</b>) will be jq´s exit status.</p>
<p>For example, <b>&quot;Error: something went wrong\n&quot;|halt_error(1)</b>.</p> <h3>$__loc__</h3>
<p>Produces an object with a &quot;file&quot; key and a &quot;line&quot; key, with the filename and line number where <b>$__loc__</b> occurs, as values.</p>
<dl> 
 
<dd> <pre>jq ´try error(&quot;\($__loc__)&quot;) catch .´
   null
=&gt; &quot;{\&quot;file\&quot;:\&quot;&lt;top-level&gt;\&quot;,\&quot;line\&quot;:1}&quot;</pre> </dd> 
 

</dl> <h3>paths, paths(node_filter)</h3>
<p><b>paths</b> outputs the paths to all the elements in its input (except it does not output the empty list, representing . itself).</p>
<p><b>paths(f)</b> outputs the paths to any values for which <b>f</b> is <b>true</b>. That is, <b>paths(type == &quot;number&quot;)</b> outputs the paths to all numeric values.</p>
<dl> 
 
<dd> <pre>jq ´[paths]´
   [1,[[],{&quot;a&quot;:2}]]
=&gt; [[0],[1],[1,0],[1,1],[1,1,&quot;a&quot;]]
jq ´[paths(type == &quot;number&quot;)]´
   [1,[[],{&quot;a&quot;:2}]]
=&gt; [[0],[1,1,&quot;a&quot;]]</pre> </dd> 
 

</dl> <h3>add, add(generator)</h3>
<p>The filter <b>add</b> takes as input an array, and produces as output the elements of the array added together. This might mean summed, concatenated or merged depending on the types of the elements of the input array - the rules are the same as those for the <b>+</b> operator (described above).</p>
<p>If the input is an empty array, <b>add</b> returns <b>null</b>.</p>
<p><b>add(generator)</b> operates on the given generator rather than the input.</p>
<dl> 
 
<dd> <pre>jq ´add´
   [&quot;a&quot;,&quot;b&quot;,&quot;c&quot;]
=&gt; &quot;abc&quot;
jq ´add´
   [1, 2, 3]
=&gt; 6
jq ´add´
   []
=&gt; null
jq ´add(.[].a)´
   [{&quot;a&quot;:3}, {&quot;a&quot;:5}, {&quot;b&quot;:6}]
=&gt; 8</pre> </dd> 
 

</dl> <h3>any, any(condition), any(generator; condition)</h3>
<p>The filter <b>any</b> takes as input an array of boolean values, and produces <b>true</b> as output if any of the elements of the array are <b>true</b>.</p>
<p>If the input is an empty array, <b>any</b> returns <b>false</b>.</p>
<p>The <b>any(condition)</b> form applies the given condition to the elements of the input array.</p>
<p>The <b>any(generator; condition)</b> form applies the given condition to all the outputs of the given generator.</p>
<dl> 
 
<dd> <pre>jq ´any´
   [true, false]
=&gt; true
jq ´any´
   [false, false]
=&gt; false
jq ´any´
   []
=&gt; false</pre> </dd> 
 

</dl> <h3>all, all(condition), all(generator; condition)</h3>
<p>The filter <b>all</b> takes as input an array of boolean values, and produces <b>true</b> as output if all of the elements of the array are <b>true</b>.</p>
<p>The <b>all(condition)</b> form applies the given condition to the elements of the input array.</p>
<p>The <b>all(generator; condition)</b> form applies the given condition to all the outputs of the given generator.</p>
<p>If the input is an empty array, <b>all</b> returns <b>true</b>.</p>
<dl> 
 
<dd> <pre>jq ´all´
   [true, false]
=&gt; false
jq ´all´
   [true, true]
=&gt; true
jq ´all´
   []
=&gt; true</pre> </dd> 
 

</dl> <h3>flatten, flatten(depth)</h3>
<p>The filter <b>flatten</b> takes as input an array of nested arrays, and produces a flat array in which all arrays inside the original array have been recursively replaced by their values. You can pass an argument to it to specify how many levels of nesting to flatten.</p>
<p><b>flatten(2)</b> is like <b>flatten</b>, but going only up to two levels deep.</p>
<dl> 
 
<dd> <pre>jq ´flatten´
   [1, [2], [[3]]]
=&gt; [1, 2, 3]
jq ´flatten(1)´
   [1, [2], [[3]]]
=&gt; [1, 2, [3]]
jq ´flatten´
   [[]]
=&gt; []
jq ´flatten´
   [{&quot;foo&quot;: &quot;bar&quot;}, [{&quot;foo&quot;: &quot;baz&quot;}]]
=&gt; [{&quot;foo&quot;: &quot;bar&quot;}, {&quot;foo&quot;: &quot;baz&quot;}]</pre> </dd> 
 

</dl> <h3>range(upto), range(from; upto), range(from; upto; by)</h3>
<p>The <b>range</b> function produces a range of numbers. <b>range(4; 10)</b> produces 6 numbers, from 4 (inclusive) to 10 (exclusive). The numbers are produced as separate outputs. Use <b>[range(4; 10)]</b> to get a range as an array.</p>
<p>The one argument form generates numbers from 0 to the given number, with an increment of 1.</p>
<p>The two argument form generates numbers from <b>from</b> to <b>upto</b> with an increment of 1.</p>
<p>The three argument form generates numbers <b>from</b> to <b>upto</b> with an increment of <b>by</b>.</p>
<dl> 
 
<dd> <pre>jq ´range(2; 4)´
   null
=&gt; 2, 3
jq ´[range(2; 4)]´
   null
=&gt; [2,3]
jq ´[range(4)]´
   null
=&gt; [0,1,2,3]
jq ´[range(0; 10; 3)]´
   null
=&gt; [0,3,6,9]
jq ´[range(0; 10; -1)]´
   null
=&gt; []
jq ´[range(0; -5; -1)]´
   null
=&gt; [0,-1,-2,-3,-4]</pre> </dd> 
 

</dl> <h3>floor</h3>
<p>The <b>floor</b> function returns the floor of its numeric input.</p>
<dl> 
 
<dd> <pre>jq ´floor´
   3.14159
=&gt; 3</pre> </dd> 
 

</dl> <h3>sqrt</h3>
<p>The <b>sqrt</b> function returns the square root of its numeric input.</p>
<dl> 
 
<dd> <pre>jq ´sqrt´
   9
=&gt; 3</pre> </dd> 
 

</dl> <h3>tonumber</h3>
<p>The <b>tonumber</b> function parses its input as a number. It will convert correctly-formatted strings to their numeric equivalent, leave numbers alone, and give an error on all other input.</p>
<dl> 
 
<dd> <pre>jq ´.[] | tonumber´
   [1, &quot;1&quot;]
=&gt; 1, 1</pre> </dd> 
 

</dl> <h3>toboolean</h3>
<p>The <b>toboolean</b> function parses its input as a boolean. It will convert correctly-formatted strings to their boolean equivalent, leave booleans alone, and give an error on all other input.</p>
<dl> 
 
<dd> <pre>jq ´.[] | toboolean´
   [&quot;true&quot;, &quot;false&quot;, true, false]
=&gt; true, false, true, false</pre> </dd> 
 

</dl> <h3>tostring</h3>
<p>The <b>tostring</b> function prints its input as a string. Strings are left unchanged, and all other values are JSON-encoded.</p>
<dl> 
 
<dd> <pre>jq ´.[] | tostring´
   [1, &quot;1&quot;, [1]]
=&gt; &quot;1&quot;, &quot;1&quot;, &quot;[1]&quot;</pre> </dd> 
 

</dl> <h3>type</h3>
<p>The <b>type</b> function returns the type of its argument as a string, which is one of null, boolean, number, string, array or object.</p>
<dl> 
 
<dd> <pre>jq ´map(type)´
   [0, false, [], {}, null, &quot;hello&quot;]
=&gt; [&quot;number&quot;, &quot;boolean&quot;, &quot;array&quot;, &quot;object&quot;, &quot;null&quot;, &quot;string&quot;]</pre> </dd> 
 

</dl> <h3>infinite, nan, isinfinite, isnan, isfinite, isnormal</h3>
<p>Some arithmetic operations can yield infinities and &quot;not a number&quot; (NaN) values. The <b>isinfinite</b> builtin returns <b>true</b> if its input is infinite. The <b>isnan</b> builtin returns <b>true</b> if its input is a NaN. The <b>infinite</b> builtin returns a positive infinite value. The <b>nan</b> builtin returns a NaN. The <b>isnormal</b> builtin returns true if its input is a normal number.</p>
<p>Note that division by zero raises an error.</p>
<p>Currently most arithmetic operations operating on infinities, NaNs, and sub-normals do not raise errors.</p>
<dl> 
 
<dd> <pre>jq ´.[] | (infinite * .) &lt; 0´
   [-1, 1]
=&gt; true, false
jq ´infinite, nan | type´
   null
=&gt; &quot;number&quot;, &quot;number&quot;</pre> </dd> 
 

</dl> <h3>sort, sort_by(path_expression)</h3>
<p>The <b>sort</b> functions sorts its input, which must be an array. Values are sorted in the following order:</p>
<ul> <li><b>null</b></li> <li><b>false</b></li> <li><b>true</b></li> <li>numbers</li> <li>strings, in alphabetical order (by unicode codepoint value)</li> <li>arrays, in lexical order</li> <li>objects</li>
</ul>
<dl> 
 

</dl>
<p>The ordering for objects is a little complex: first they´re compared by comparing their sets of keys (as arrays in sorted order), and if their keys are equal then the values are compared key by key.</p>
<p><b>sort_by</b> may be used to sort by a particular field of an object, or by applying any jq filter. <b>sort_by(f)</b> compares two elements by comparing the result of <b>f</b> on each element. When <b>f</b> produces multiple values, it firstly compares the first values, and the second values if the first values are equal, and so on.</p>
<dl> 
 
<dd> <pre>jq ´sort´
   [8,3,null,6]
=&gt; [null,3,6,8]
jq ´sort_by(.foo)´
   [{&quot;foo&quot;:4, &quot;bar&quot;:10}, {&quot;foo&quot;:3, &quot;bar&quot;:10}, {&quot;foo&quot;:2, &quot;bar&quot;:1}]
=&gt; [{&quot;foo&quot;:2, &quot;bar&quot;:1}, {&quot;foo&quot;:3, &quot;bar&quot;:10}, {&quot;foo&quot;:4, &quot;bar&quot;:10}]
jq ´sort_by(.foo, .bar)´
   [{&quot;foo&quot;:4, &quot;bar&quot;:10}, {&quot;foo&quot;:3, &quot;bar&quot;:20}, {&quot;foo&quot;:2, &quot;bar&quot;:1}, {&quot;foo&quot;:3, &quot;bar&quot;:10}]
=&gt; [{&quot;foo&quot;:2, &quot;bar&quot;:1}, {&quot;foo&quot;:3, &quot;bar&quot;:10}, {&quot;foo&quot;:3, &quot;bar&quot;:20}, {&quot;foo&quot;:4, &quot;bar&quot;:10}]</pre> </dd> 
 

</dl> <h3>group_by(path_expression)</h3>
<p><b>group_by(.foo)</b> takes as input an array, groups the elements having the same <b>.foo</b> field into separate arrays, and produces all of these arrays as elements of a larger array, sorted by the value of the <b>.foo</b> field.</p>
<p>Any jq expression, not just a field access, may be used in place of <b>.foo</b>. The sorting order is the same as described in the <b>sort</b> function above.</p>
<dl> 
 
<dd> <pre>jq ´group_by(.foo)´
   [{&quot;foo&quot;:1, &quot;bar&quot;:10}, {&quot;foo&quot;:3, &quot;bar&quot;:100}, {&quot;foo&quot;:1, &quot;bar&quot;:1}]
=&gt; [[{&quot;foo&quot;:1, &quot;bar&quot;:10}, {&quot;foo&quot;:1, &quot;bar&quot;:1}], [{&quot;foo&quot;:3, &quot;bar&quot;:100}]]</pre> </dd> 
 

</dl> <h3>min, max, min_by(path_exp), max_by(path_exp)</h3>
<p>Find the minimum or maximum element of the input array.</p>
<p>The <b>min_by(path_exp)</b> and <b>max_by(path_exp)</b> functions allow you to specify a particular field or property to examine, e.g. <b>min_by(.foo)</b> finds the object with the smallest <b>foo</b> field.</p>
<dl> 
 
<dd> <pre>jq ´min´
   [5,4,2,7]
=&gt; 2
jq ´max_by(.foo)´
   [{&quot;foo&quot;:1, &quot;bar&quot;:14}, {&quot;foo&quot;:2, &quot;bar&quot;:3}]
=&gt; {&quot;foo&quot;:2, &quot;bar&quot;:3}</pre> </dd> 
 

</dl> <h3>unique, unique_by(path_exp)</h3>
<p>The <b>unique</b> function takes as input an array and produces an array of the same elements, in sorted order, with duplicates removed.</p>
<p>The <b>unique_by(path_exp)</b> function will keep only one element for each value obtained by applying the argument. Think of it as making an array by taking one element out of every group produced by <b>group</b>.</p>
<dl> 
 
<dd> <pre>jq ´unique´
   [1,2,5,3,5,3,1,3]
=&gt; [1,2,3,5]
jq ´unique_by(.foo)´
   [{&quot;foo&quot;: 1, &quot;bar&quot;: 2}, {&quot;foo&quot;: 1, &quot;bar&quot;: 3}, {&quot;foo&quot;: 4, &quot;bar&quot;: 5}]
=&gt; [{&quot;foo&quot;: 1, &quot;bar&quot;: 2}, {&quot;foo&quot;: 4, &quot;bar&quot;: 5}]
jq ´unique_by(length)´
   [&quot;chunky&quot;, &quot;bacon&quot;, &quot;kitten&quot;, &quot;cicada&quot;, &quot;asparagus&quot;]
=&gt; [&quot;bacon&quot;, &quot;chunky&quot;, &quot;asparagus&quot;]</pre> </dd> 
 

</dl> <h3>reverse</h3>
<p>This function reverses an array.</p>
<dl> 
 
<dd> <pre>jq ´reverse´
   [1,2,3,4]
=&gt; [4,3,2,1]</pre> </dd> 
 

</dl> <h3>contains(element)</h3>
<p>The filter <b>contains(b)</b> will produce true if b is completely contained within the input. A string B is contained in a string A if B is a substring of A. An array B is contained in an array A if all elements in B are contained in any element in A. An object B is contained in object A if all of the values in B are contained in the value in A with the same key. All other types are assumed to be contained in each other if they are equal.</p>
<dl> 
 
<dd> <pre>jq ´contains(&quot;bar&quot;)´
   &quot;foobar&quot;
=&gt; true
jq ´contains([&quot;baz&quot;, &quot;bar&quot;])´
   [&quot;foobar&quot;, &quot;foobaz&quot;, &quot;blarp&quot;]
=&gt; true
jq ´contains([&quot;bazzzzz&quot;, &quot;bar&quot;])´
   [&quot;foobar&quot;, &quot;foobaz&quot;, &quot;blarp&quot;]
=&gt; false
jq ´contains({foo: 12, bar: [{barp: 12}]})´
   {&quot;foo&quot;: 12, &quot;bar&quot;:[1,2,{&quot;barp&quot;:12, &quot;blip&quot;:13}]}
=&gt; true
jq ´contains({foo: 12, bar: [{barp: 15}]})´
   {&quot;foo&quot;: 12, &quot;bar&quot;:[1,2,{&quot;barp&quot;:12, &quot;blip&quot;:13}]}
=&gt; false</pre> </dd> 
 

</dl> <h3>indices(s)</h3>
<p>Outputs an array containing the indices in <b>.</b> where <b>s</b> occurs. The input may be an array, in which case if <b>s</b> is an array then the indices output will be those where all elements in <b>.</b> match those of <b>s</b>.</p>
<dl> 
 
<dd> <pre>jq ´indices(&quot;, &quot;)´
   &quot;a,b, cd, efg, hijk&quot;
=&gt; [3,7,12]
jq ´indices(1)´
   [0,1,2,1,3,1,4]
=&gt; [1,3,5]
jq ´indices([1,2])´
   [0,1,2,3,1,4,2,5,1,2,6,7]
=&gt; [1,8]</pre> </dd> 
 

</dl> <h3>index(s), rindex(s)</h3>
<p>Outputs the index of the first (<b>index</b>) or last (<b>rindex</b>) occurrence of <b>s</b> in the input.</p>
<dl> 
 
<dd> <pre>jq ´index(&quot;, &quot;)´
   &quot;a,b, cd, efg, hijk&quot;
=&gt; 3
jq ´index(1)´
   [0,1,2,1,3,1,4]
=&gt; 1
jq ´index([1,2])´
   [0,1,2,3,1,4,2,5,1,2,6,7]
=&gt; 1
jq ´rindex(&quot;, &quot;)´
   &quot;a,b, cd, efg, hijk&quot;
=&gt; 12
jq ´rindex(1)´
   [0,1,2,1,3,1,4]
=&gt; 5
jq ´rindex([1,2])´
   [0,1,2,3,1,4,2,5,1,2,6,7]
=&gt; 8</pre> </dd> 
 

</dl> <h3>inside</h3>
<p>The filter <b>inside(b)</b> will produce true if the input is completely contained within b. It is, essentially, an inversed version of <b>contains</b>.</p>
<dl> 
 
<dd> <pre>jq ´inside(&quot;foobar&quot;)´
   &quot;bar&quot;
=&gt; true
jq ´inside([&quot;foobar&quot;, &quot;foobaz&quot;, &quot;blarp&quot;])´
   [&quot;baz&quot;, &quot;bar&quot;]
=&gt; true
jq ´inside([&quot;foobar&quot;, &quot;foobaz&quot;, &quot;blarp&quot;])´
   [&quot;bazzzzz&quot;, &quot;bar&quot;]
=&gt; false
jq ´inside({&quot;foo&quot;: 12, &quot;bar&quot;:[1,2,{&quot;barp&quot;:12, &quot;blip&quot;:13}]})´
   {&quot;foo&quot;: 12, &quot;bar&quot;: [{&quot;barp&quot;: 12}]}
=&gt; true
jq ´inside({&quot;foo&quot;: 12, &quot;bar&quot;:[1,2,{&quot;barp&quot;:12, &quot;blip&quot;:13}]})´
   {&quot;foo&quot;: 12, &quot;bar&quot;: [{&quot;barp&quot;: 15}]}
=&gt; false</pre> </dd> 
 

</dl> <h3>startswith(str)</h3>
<p>Outputs <b>true</b> if . starts with the given string argument.</p>
<dl> 
 
<dd> <pre>jq ´[.[]|startswith(&quot;foo&quot;)]´
   [&quot;fo&quot;, &quot;foo&quot;, &quot;barfoo&quot;, &quot;foobar&quot;, &quot;barfoob&quot;]
=&gt; [false, true, false, true, false]</pre> </dd> 
 

</dl> <h3>endswith(str)</h3>
<p>Outputs <b>true</b> if . ends with the given string argument.</p>
<dl> 
 
<dd> <pre>jq ´[.[]|endswith(&quot;foo&quot;)]´
   [&quot;foobar&quot;, &quot;barfoo&quot;]
=&gt; [false, true]</pre> </dd> 
 

</dl> <h3>combinations, combinations(n)</h3>
<p>Outputs all combinations of the elements of the arrays in the input array. If given an argument <b>n</b>, it outputs all combinations of <b>n</b> repetitions of the input array.</p>
<dl> 
 
<dd> <pre>jq ´combinations´
   [[1,2], [3, 4]]
=&gt; [1, 3], [1, 4], [2, 3], [2, 4]
jq ´combinations(2)´
   [0, 1]
=&gt; [0, 0], [0, 1], [1, 0], [1, 1]</pre> </dd> 
 

</dl> <h3>ltrimstr(str)</h3>
<p>Outputs its input with the given prefix string removed, if it starts with it.</p>
<dl> 
 
<dd> <pre>jq ´[.[]|ltrimstr(&quot;foo&quot;)]´
   [&quot;fo&quot;, &quot;foo&quot;, &quot;barfoo&quot;, &quot;foobar&quot;, &quot;afoo&quot;]
=&gt; [&quot;fo&quot;,&quot;&quot;,&quot;barfoo&quot;,&quot;bar&quot;,&quot;afoo&quot;]</pre> </dd> 
 

</dl> <h3>rtrimstr(str)</h3>
<p>Outputs its input with the given suffix string removed, if it ends with it.</p>
<dl> 
 
<dd> <pre>jq ´[.[]|rtrimstr(&quot;foo&quot;)]´
   [&quot;fo&quot;, &quot;foo&quot;, &quot;barfoo&quot;, &quot;foobar&quot;, &quot;foob&quot;]
=&gt; [&quot;fo&quot;,&quot;&quot;,&quot;bar&quot;,&quot;foobar&quot;,&quot;foob&quot;]</pre> </dd> 
 

</dl> <h3>trimstr(str)</h3>
<p>Outputs its input with the given string removed at both ends, if it starts or ends with it.</p>
<dl> 
 
<dd> <pre>jq ´[.[]|trimstr(&quot;foo&quot;)]´
   [&quot;fo&quot;, &quot;foo&quot;, &quot;barfoo&quot;, &quot;foobarfoo&quot;, &quot;foob&quot;]
=&gt; [&quot;fo&quot;,&quot;&quot;,&quot;bar&quot;,&quot;bar&quot;,&quot;b&quot;]</pre> </dd> 
 

</dl> <h3>trim, ltrim, rtrim</h3>
<p><b>trim</b> trims both leading and trailing whitespace.</p>
<p><b>ltrim</b> trims only leading (left side) whitespace.</p>
<p><b>rtrim</b> trims only trailing (right side) whitespace.</p>
<p>Whitespace characters are the usual <b>&quot; &quot;</b>, <b>&quot;\n&quot;</b> <b>&quot;\t&quot;</b>, <b>&quot;\r&quot;</b> and also all characters in the Unicode character database with the whitespace property. Note that what considers whitespace might change in the future.</p>
<dl> 
 
<dd> <pre>jq ´trim, ltrim, rtrim´
   &quot; abc &quot;
=&gt; &quot;abc&quot;, &quot;abc &quot;, &quot; abc&quot;</pre> </dd> 
 

</dl> <h3>explode</h3>
<p>Converts an input string into an array of the string´s codepoint numbers.</p>
<dl> 
 
<dd> <pre>jq ´explode´
   &quot;foobar&quot;
=&gt; [102,111,111,98,97,114]</pre> </dd> 
 

</dl> <h3>implode</h3>
<p>The inverse of explode.</p>
<dl> 
 
<dd> <pre>jq ´implode´
   [65, 66, 67]
=&gt; &quot;ABC&quot;</pre> </dd> 
 

</dl> <h3>split(str)</h3>
<p>Splits an input string on the separator argument.</p>
<p><b>split</b> can also split on regex matches when called with two arguments (see the regular expressions section below).</p>
<dl> 
 
<dd> <pre>jq ´split(&quot;, &quot;)´
   &quot;a, b,c,d, e, &quot;
=&gt; [&quot;a&quot;,&quot;b,c,d&quot;,&quot;e&quot;,&quot;&quot;]</pre> </dd> 
 

</dl> <h3>join(str)</h3>
<p>Joins the array of elements given as input, using the argument as separator. It is the inverse of <b>split</b>: that is, running <b>split(&quot;foo&quot;) | join(&quot;foo&quot;)</b> over any input string returns said input string.</p>
<p>Numbers and booleans in the input are converted to strings. Null values are treated as empty strings. Arrays and objects in the input are not supported.</p>
<dl> 
 
<dd> <pre>jq ´join(&quot;, &quot;)´
   [&quot;a&quot;,&quot;b,c,d&quot;,&quot;e&quot;]
=&gt; &quot;a, b,c,d, e&quot;
jq ´join(&quot; &quot;)´
   [&quot;a&quot;,1,2.3,true,null,false]
=&gt; &quot;a 1 2.3 true  false&quot;</pre> </dd> 
 

</dl> <h3>ascii_downcase, ascii_upcase</h3>
<p>Emit a copy of the input string with its alphabetic characters (a-z and A-Z) converted to the specified case.</p>
<dl> 
 
<dd> <pre>jq ´ascii_upcase´
   &quot;useful but not for é&quot;
=&gt; &quot;USEFUL BUT NOT FOR é&quot;</pre> </dd> 
 

</dl> <h3>while(cond; update)</h3>
<p>The <b>while(cond; update)</b> function allows you to repeatedly apply an update to <b>.</b> until <b>cond</b> is false.</p>
<p>Note that <b>while(cond; update)</b> is internally defined as a recursive jq function. Recursive calls within <b>while</b> will not consume additional memory if <b>update</b> produces at most one output for each input. See advanced topics below.</p>
<dl> 
 
<dd> <pre>jq ´[while(.&lt;100; .*2)]´
   1
=&gt; [1,2,4,8,16,32,64]</pre> </dd> 
 

</dl> <h3>repeat(exp)</h3>
<p>The <b>repeat(exp)</b> function allows you to repeatedly apply expression <b>exp</b> to <b>.</b> until an error is raised.</p>
<p>Note that <b>repeat(exp)</b> is internally defined as a recursive jq function. Recursive calls within <b>repeat</b> will not consume additional memory if <b>exp</b> produces at most one output for each input. See advanced topics below.</p>
<dl> 
 
<dd> <pre>jq ´[repeat(.*2, error)?]´
   1
=&gt; [2]</pre> </dd> 
 

</dl> <h3>until(cond; next)</h3>
<p>The <b>until(cond; next)</b> function allows you to repeatedly apply the expression <b>next</b>, initially to <b>.</b> then to its own output, until <b>cond</b> is true. For example, this can be used to implement a factorial function (see below).</p>
<p>Note that <b>until(cond; next)</b> is internally defined as a recursive jq function. Recursive calls within <b>until()</b> will not consume additional memory if <b>next</b> produces at most one output for each input. See advanced topics below.</p>
<dl> 
 
<dd> <pre>jq ´[.,1]|until(.[0] &lt; 1; [.[0] - 1, .[1] * .[0]])|.[1]´
   4
=&gt; 24</pre> </dd> 
 

</dl> <h3>recurse(f), recurse, recurse(f; condition)</h3>
<p>The <b>recurse(f)</b> function allows you to search through a recursive structure, and extract interesting data from all levels. Suppose your input represents a filesystem:</p>
<dl> 
 
<dd> <pre>{&quot;name&quot;: &quot;/&quot;, &quot;children&quot;: [
  {&quot;name&quot;: &quot;/bin&quot;, &quot;children&quot;: [
    {&quot;name&quot;: &quot;/bin/ls&quot;, &quot;children&quot;: []},
    {&quot;name&quot;: &quot;/bin/sh&quot;, &quot;children&quot;: []}]},
  {&quot;name&quot;: &quot;/home&quot;, &quot;children&quot;: [
    {&quot;name&quot;: &quot;/home/stephen&quot;, &quot;children&quot;: [
      {&quot;name&quot;: &quot;/home/stephen/jq&quot;, &quot;children&quot;: []}]}]}]}</pre> </dd> 
 

</dl>
<p>Now suppose you want to extract all of the filenames present. You need to retrieve <b>.name</b>, <b>.children[].name</b>, <b>.children[].children[].name</b>, and so on. You can do this with:</p>
<dl> 
 
<dd> <pre>recurse(.children[]) | .name</pre> </dd> 
 

</dl>
<p>When called without an argument, <b>recurse</b> is equivalent to <b>recurse(.[]?)</b>.</p>
<p><b>recurse(f)</b> is identical to <b>recurse(f; true)</b> and can be used without concerns about recursion depth.</p>
<p><b>recurse(f; condition)</b> is a generator which begins by emitting . and then emits in turn .|f, .|f|f, .|f|f|f, ... so long as the computed value satisfies the condition. For example, to generate all the integers, at least in principle, one could write <b>recurse(.+1; true)</b>.</p>
<p>The recursive calls in <b>recurse</b> will not consume additional memory whenever <b>f</b> produces at most a single output for each input.</p>
<dl> 
 
<dd> <pre>jq ´recurse(.foo[])´
   {&quot;foo&quot;:[{&quot;foo&quot;: []}, {&quot;foo&quot;:[{&quot;foo&quot;:[]}]}]}
=&gt; {&quot;foo&quot;:[{&quot;foo&quot;:[]},{&quot;foo&quot;:[{&quot;foo&quot;:[]}]}]}, {&quot;foo&quot;:[]}, {&quot;foo&quot;:[{&quot;foo&quot;:[]}]}, {&quot;foo&quot;:[]}
jq ´recurse´
   {&quot;a&quot;:0,&quot;b&quot;:[1]}
=&gt; {&quot;a&quot;:0,&quot;b&quot;:[1]}, 0, [1], 1
jq ´recurse(. * .; . &lt; 20)´
   2
=&gt; 2, 4, 16</pre> </dd> 
 

</dl> <h3>walk(f)</h3>
<p>The <b>walk(f)</b> function applies f recursively to every component of the input entity. When an array is encountered, f is first applied to its elements and then to the array itself; when an object is encountered, f is first applied to all the values and then to the object. In practice, f will usually test the type of its input, as illustrated in the following examples. The first example highlights the usefulness of processing the elements of an array of arrays before processing the array itself. The second example shows how all the keys of all the objects within the input can be considered for alteration.</p>
<dl> 
 
<dd> <pre>jq ´walk(if type == &quot;array&quot; then sort else . end)´
   [[4, 1, 7], [8, 5, 2], [3, 6, 9]]
=&gt; [[1,4,7],[2,5,8],[3,6,9]]
jq ´walk( if type == &quot;object&quot; then with_entries( .key |= sub( &quot;^_+&quot;; &quot;&quot;) ) else . end )´
   [ { &quot;_a&quot;: { &quot;__b&quot;: 2 } } ]
=&gt; [{&quot;a&quot;:{&quot;b&quot;:2}}]</pre> </dd> 
 

</dl> <h3>have_literal_numbers</h3>
<p>This builtin returns true if jq´s build configuration includes support for preservation of input number literals.</p> <h3>have_decnum</h3>
<p>This builtin returns true if jq was built with &quot;decnum&quot;, which is the current literal number preserving numeric backend implementation for jq.</p> <h3>$JQ_BUILD_CONFIGURATION</h3>
<p>This builtin binding shows the jq executable´s build configuration. Its value has no particular format, but it can be expected to be at least the <b>./configure</b> command-line arguments, and may be enriched in the future to include the version strings for the build tooling used.</p>
<p>Note that this can be overridden in the command-line with <b>--arg</b> and related options.</p> <h3>$ENV, env</h3>
<p><b>$ENV</b> is an object representing the environment variables as set when the jq program started.</p>
<p><b>env</b> outputs an object representing jq´s current environment.</p>
<p>At the moment there is no builtin for setting environment variables.</p>
<dl> 
 
<dd> <pre>jq ´$ENV.PAGER´
   null
=&gt; &quot;less&quot;
jq ´env.PAGER´
   null
=&gt; &quot;less&quot;</pre> </dd> 
 

</dl> <h3>transpose</h3>
<p>Transpose a possibly jagged matrix (an array of arrays). Rows are padded with nulls so the result is always rectangular.</p>
<dl> 
 
<dd> <pre>jq ´transpose´
   [[1], [2,3]]
=&gt; [[1,2],[null,3]]</pre> </dd> 
 

</dl> <h3>bsearch(x)</h3>
<p><b>bsearch(x)</b> conducts a binary search for x in the input array. If the input is sorted and contains x, then <b>bsearch(x)</b> will return its index in the array; otherwise, if the array is sorted, it will return (-1 - ix) where ix is an insertion point such that the array would still be sorted after the insertion of x at ix. If the array is not sorted, <b>bsearch(x)</b> will return an integer that is probably of no interest.</p>
<dl> 
 
<dd> <pre>jq ´bsearch(0)´
   [0,1]
=&gt; 0
jq ´bsearch(0)´
   [1,2,3]
=&gt; -1
jq ´bsearch(4) as $ix | if $ix &lt; 0 then .[-(1+$ix)] = 4 else . end´
   [1,2,3]
=&gt; [1,2,3,4]</pre> </dd> 
 

</dl> <h3>String interpolation: \(exp)</h3>
<p>Inside a string, you can put an expression inside parens after a backslash. Whatever the expression returns will be interpolated into the string.</p>
<dl> 
 
<dd> <pre>jq ´&quot;The input was \(.), which is one less than \(.+1)&quot;´
   42
=&gt; &quot;The input was 42, which is one less than 43&quot;</pre> </dd> 
 

</dl> <h3>Convert to/from JSON</h3>
<p>The <b>tojson</b> and <b>fromjson</b> builtins dump values as JSON texts or parse JSON texts into values, respectively. The <b>tojson</b> builtin differs from <b>tostring</b> in that <b>tostring</b> returns strings unmodified, while <b>tojson</b> encodes strings as JSON strings.</p>
<dl> 
 
<dd> <pre>jq ´[.[]|tostring]´
   [1, &quot;foo&quot;, [&quot;foo&quot;]]
=&gt; [&quot;1&quot;,&quot;foo&quot;,&quot;[\&quot;foo\&quot;]&quot;]
jq ´[.[]|tojson]´
   [1, &quot;foo&quot;, [&quot;foo&quot;]]
=&gt; [&quot;1&quot;,&quot;\&quot;foo\&quot;&quot;,&quot;[\&quot;foo\&quot;]&quot;]
jq ´[.[]|tojson|fromjson]´
   [1, &quot;foo&quot;, [&quot;foo&quot;]]
=&gt; [1,&quot;foo&quot;,[&quot;foo&quot;]]</pre> </dd> 
 

</dl> <h3>Format strings and escaping</h3>
<p>The <b>@foo</b> syntax is used to format and escape strings, which is useful for building URLs, documents in a language like HTML or XML, and so forth. <b>@foo</b> can be used as a filter on its own, the possible escapings are:</p>
<dl> 
<dt><b>@text</b>:</dt> 

<dd>Calls <b>tostring</b>, see that function for details.</dd></dl>
<dl> 
<dt><b>@json</b>:</dt> 

<dd>Serializes the input as JSON.</dd></dl>
<dl> 
<dt><b>@html</b>:</dt> 

<dd>Applies HTML/XML escaping, by mapping the characters <b>&lt;&gt;&amp;´&quot;</b> to their entity equivalents <b>&amp;lt;</b>, <b>&amp;gt;</b>, <b>&amp;amp;</b>, <b>&amp;apos;</b>, <b>&amp;quot;</b>.</dd></dl>
<dl> 
<dt><b>@uri</b>:</dt> 

<dd>Applies percent-encoding, by mapping all reserved URI characters to a <b>%XX</b> sequence.</dd></dl>
<dl> 
<dt><b>@urid</b>:</dt> 

<dd>The inverse of <b>@uri</b>, applies percent-decoding, by mapping all <b>%XX</b> sequences to their corresponding URI characters.</dd></dl>
<dl> 
<dt><b>@csv</b>:</dt> 

<dd>The input must be an array, and it is rendered as CSV with double quotes for strings, and quotes escaped by repetition.</dd></dl>
<dl> 
<dt><b>@tsv</b>:</dt> 

<dd>The input must be an array, and it is rendered as TSV (tab-separated values). Each input array will be printed as a single line. Fields are separated by a single tab (ascii <b>0x09</b>). Input characters line-feed (ascii <b>0x0a</b>), carriage-return (ascii <b>0x0d</b>), tab (ascii <b>0x09</b>) and backslash (ascii <b>0x5c</b>) will be output as escape sequences <b>\n</b>, <b>\r</b>, <b>\t</b>, <b>\\</b> respectively.</dd></dl>
<dl> 
<dt><b>@sh</b>:</dt> 

<dd>The input is escaped suitable for use in a command-line for a POSIX shell. If the input is an array, the output will be a series of space-separated strings.</dd></dl>
<dl> 
<dt><b>@base64</b>:</dt> 

<dd>The input is converted to base64 as specified by RFC 4648.</dd></dl>
<dl> 
<dt><b>@base64d</b>:</dt> 

<dd>The inverse of <b>@base64</b>, input is decoded as specified by RFC 4648. Note\: If the decoded string is not UTF-8, the results are undefined.</dd></dl>
<p>This syntax can be combined with string interpolation in a useful way. You can follow a <b>@foo</b> token with a string literal. The contents of the string literal will <i>not</i> be escaped. However, all interpolations made inside that string literal will be escaped. For instance,</p>
<dl> 
 
<dd> <pre>@uri &quot;https://www.google.com/search?q=\(.search)&quot;</pre> </dd> 
 

</dl>
<p>will produce the following output for the input <b>{&quot;search&quot;:&quot;what is jq?&quot;}</b>:</p>
<dl> 
 
<dd> <pre>&quot;https://www.google.com/search?q=what%20is%20jq%3F&quot;</pre> </dd> 
 

</dl>
<p>Note that the slashes, question mark, etc. in the URL are not escaped, as they were part of the string literal.</p>
<dl> 
 
<dd> <pre>jq ´@html´
   &quot;This works if x &lt; y&quot;
=&gt; &quot;This works if x &amp;lt; y&quot;
jq ´@sh &quot;echo \(.)&quot;´
   &quot;O´Hara´s Ale&quot;
=&gt; &quot;echo ´O´\\´´Hara´\\´´s Ale´&quot;
jq ´@base64´
   &quot;This is a message&quot;
=&gt; &quot;VGhpcyBpcyBhIG1lc3NhZ2U=&quot;
jq ´@base64d´
   &quot;VGhpcyBpcyBhIG1lc3NhZ2U=&quot;
=&gt; &quot;This is a message&quot;</pre> </dd> 
 

</dl> <h3>Dates</h3>
<p>jq provides some basic date handling functionality, with some high-level and low-level builtins. In all cases these builtins deal exclusively with time in UTC.</p>
<p>The <b>fromdateiso8601</b> builtin parses datetimes in the ISO 8601 format to a number of seconds since the Unix epoch (1970-01-01T00:00:00Z). The <b>todateiso8601</b> builtin does the inverse.</p>
<p>The <b>fromdate</b> builtin parses datetime strings. Currently <b>fromdate</b> only supports ISO 8601 datetime strings, but in the future it will attempt to parse datetime strings in more formats.</p>
<p>The <b>todate</b> builtin is an alias for <b>todateiso8601</b>.</p>
<p>The <b>now</b> builtin outputs the current time, in seconds since the Unix epoch.</p>
<p>Low-level jq interfaces to the C-library time functions are also provided: <b>strptime</b>, <b>strftime</b>, <b>strflocaltime</b>, <b>mktime</b>, <b>gmtime</b>, and <b>localtime</b>. Refer to your host operating system´s documentation for the format strings used by <b>strptime</b> and <b>strftime</b>. Note: these are not necessarily stable interfaces in jq, particularly as to their localization functionality.</p>
<p>The <b>gmtime</b> builtin consumes a number of seconds since the Unix epoch and outputs a &quot;broken down time&quot; representation of Greenwich Mean Time as an array of numbers representing (in this order): the year, the month (zero-based), the day of the month (one-based), the hour of the day, the minute of the hour, the second of the minute, the day of the week, and the day of the year -- all one-based unless otherwise stated. The day of the week number may be wrong on some systems for dates before March 1st 1900, or after December 31 2099.</p>
<p>The <b>localtime</b> builtin works like the <b>gmtime</b> builtin, but using the local timezone setting.</p>
<p>The <b>mktime</b> builtin consumes &quot;broken down time&quot; representations of time output by <b>gmtime</b> and <b>strptime</b>.</p>
<p>The <b>strptime(fmt)</b> builtin parses input strings matching the <b>fmt</b> argument. The output is in the &quot;broken down time&quot; representation consumed by <b>mktime</b> and output by <b>gmtime</b>.</p>
<p>The <b>strftime(fmt)</b> builtin formats a time (GMT) with the given format. The <b>strflocaltime</b> does the same, but using the local timezone setting.</p>
<p>The format strings for <b>strptime</b> and <b>strftime</b> are described in typical C library documentation. The format string for ISO 8601 datetime is <b>&quot;%Y-%m-%dT%H:%M:%SZ&quot;</b>.</p>
<p>jq may not support some or all of this date functionality on some systems. In particular, the <b>%u</b> and <b>%j</b> specifiers for <b>strptime(fmt)</b> are not supported on macOS.</p>
<dl> 
 
<dd> <pre>jq ´fromdate´
   &quot;2015-03-05T23:51:47Z&quot;
=&gt; 1425599507
jq ´strptime(&quot;%Y-%m-%dT%H:%M:%SZ&quot;)´
   &quot;2015-03-05T23:51:47Z&quot;
=&gt; [2015,2,5,23,51,47,4,63]
jq ´strptime(&quot;%Y-%m-%dT%H:%M:%SZ&quot;)|mktime´
   &quot;2015-03-05T23:51:47Z&quot;
=&gt; 1425599507</pre> </dd> 
 

</dl> <h3>SQL-Style Operators</h3>
<p>jq provides a few SQL-style operators.</p>
<dl> 
<dt><b>INDEX(stream; index_expression)</b>:</dt> 

<dd>This builtin produces an object whose keys are computed by the given index expression applied to each value from the given stream.</dd></dl>
<dl> 
<dt><b>JOIN($idx; stream; idx_expr; join_expr)</b>:</dt> 

<dd>This builtin joins the values from the given stream to the given index. The index´s keys are computed by applying the given index expression to each value from the given stream. An array of the value in the stream and the corresponding value from the index is fed to the given join expression to produce each result.</dd></dl>
<dl> 
<dt><b>JOIN($idx; stream; idx_expr)</b>:</dt> 

<dd>Same as <b>JOIN($idx; stream; idx_expr; .)</b>.</dd></dl>
<dl> 
<dt><b>JOIN($idx; idx_expr)</b>:</dt> 

<dd>This builtin joins the input <b>.</b> to the given index, applying the given index expression to <b>.</b> to compute the index key. The join operation is as described above.</dd></dl>
<dl> 
<dt><b>IN(s)</b>:</dt> 

<dd>This builtin outputs <b>true</b> if <b>.</b> appears in the given stream, otherwise it outputs <b>false</b>.</dd></dl>
<dl> 
<dt><b>IN(source; s)</b>:</dt> 

<dd>This builtin outputs <b>true</b> if any value in the source stream appears in the second stream, otherwise it outputs <b>false</b>.</dd></dl> <h3>builtins</h3>
<p>Returns a list of all builtin functions in the format <b>name/arity</b>. Since functions with the same name but different arities are considered separate functions, <b>all/0</b>, <b>all/1</b>, and <b>all/2</b> would all be present in the list.</p> <h2>CONDITIONALS AND COMPARISONS</h2> <h3>==, !=</h3>
<p>The expression ´a == b´ will produce ´true´ if the results of evaluating a and b are equal (that is, if they represent equivalent JSON values) and ´false´ otherwise. In particular, strings are never considered equal to numbers. In checking for the equality of JSON objects, the ordering of keys is irrelevant. If you´re coming from JavaScript, please note that jq´s <b>==</b> is like JavaScript´s <b>===</b>, the &quot;strict equality&quot; operator.</p>
<p>!= is &quot;not equal&quot;, and ´a != b´ returns the opposite value of ´a == b´</p>
<dl> 
 
<dd> <pre>jq ´. == false´
   null
=&gt; false
jq ´. == {&quot;b&quot;: {&quot;d&quot;: (4 + 1e-20), &quot;c&quot;: 3}, &quot;a&quot;:1}´
   {&quot;a&quot;:1, &quot;b&quot;: {&quot;c&quot;: 3, &quot;d&quot;: 4}}
=&gt; true
jq ´.[] == 1´
   [1, 1.0, &quot;1&quot;, &quot;banana&quot;]
=&gt; true, true, false, false</pre> </dd> 
 

</dl> <h3>if-then-else-end</h3>
<p><b>if A then B else C end</b> will act the same as <b>B</b> if <b>A</b> produces a value other than false or null, but act the same as <b>C</b> otherwise.</p>
<p><b>if A then B end</b> is the same as <b>if A then B else . end</b>. That is, the <b>else</b> branch is optional, and if absent is the same as <b>.</b>. This also applies to <b>elif</b> with absent ending <b>else</b> branch.</p>
<p>Checking for false or null is a simpler notion of &quot;truthiness&quot; than is found in JavaScript or Python, but it means that you´ll sometimes have to be more explicit about the condition you want. You can´t test whether, e.g. a string is empty using <b>if .name then A else B end</b>; you´ll need something like <b>if .name == &quot;&quot; then A else B end</b> instead.</p>
<p>If the condition <b>A</b> produces multiple results, then <b>B</b> is evaluated once for each result that is not false or null, and <b>C</b> is evaluated once for each false or null.</p>
<p>More cases can be added to an if using <b>elif A then B</b> syntax.</p>
<dl> 
 
<dd> <pre>jq ´if . == 0 then
  &quot;zero&quot;
elif . == 1 then
  &quot;one&quot;
else
  &quot;many&quot;
end´
   2
=&gt; &quot;many&quot;</pre> </dd> 
 

</dl> <h3>&gt;, &gt;=, &lt;=, &lt;</h3>
<p>The comparison operators <b>&gt;</b>, <b>&gt;=</b>, <b>&lt;=</b>, <b>&lt;</b> return whether their left argument is greater than, greater than or equal to, less than or equal to or less than their right argument (respectively).</p>
<p>The ordering is the same as that described for <b>sort</b>, above.</p>
<dl> 
 
<dd> <pre>jq ´. &lt; 5´
   2
=&gt; true</pre> </dd> 
 

</dl> <h3>and, or, not</h3>
<p>jq supports the normal Boolean operators <b>and</b>, <b>or</b>, <b>not</b>. They have the same standard of truth as if expressions - <b>false</b> and <b>null</b> are considered &quot;false values&quot;, and anything else is a &quot;true value&quot;.</p>
<p>If an operand of one of these operators produces multiple results, the operator itself will produce a result for each input.</p>
<p><b>not</b> is in fact a builtin function rather than an operator, so it is called as a filter to which things can be piped rather than with special syntax, as in <b>.foo and .bar | not</b>.</p>
<p>These three only produce the values <b>true</b> and <b>false</b>, and so are only useful for genuine Boolean operations, rather than the common Perl/Python/Ruby idiom of &quot;value_that_may_be_null or default&quot;. If you want to use this form of &quot;or&quot;, picking between two values rather than evaluating a condition, see the <b>//</b> operator below.</p>
<dl> 
 
<dd> <pre>jq ´42 and &quot;a string&quot;´
   null
=&gt; true
jq ´(true, false) or false´
   null
=&gt; true, false
jq ´(true, true) and (true, false)´
   null
=&gt; true, false, true, false
jq ´[true, false | not]´
   null
=&gt; [false, true]</pre> </dd> 
 

</dl> <h3>Alternative operator: //</h3>
<p>The <b>//</b> operator produces all the values of its left-hand side that are neither <b>false</b> nor <b>null</b>. If the left-hand side produces no values other than <b>false</b> or <b>null</b>, then <b>//</b> produces all the values of its right-hand side.</p>
<p>A filter of the form <b>a // b</b> produces all the results of <b>a</b> that are not <b>false</b> or <b>null</b>. If <b>a</b> produces no results, or no results other than <b>false</b> or <b>null</b>, then <b>a // b</b> produces the results of <b>b</b>.</p>
<p>This is useful for providing defaults: <b>.foo // 1</b> will evaluate to <b>1</b> if there´s no <b>.foo</b> element in the input. It´s similar to how <b>or</b> is sometimes used in Python (jq´s <b>or</b> operator is reserved for strictly Boolean operations).</p>
<p>Note: <b>some_generator // defaults_here</b> is not the same as <b>some_generator | . // defaults_here</b>. The latter will produce default values for all non-<b>false</b>, non-<b>null</b> values of the left-hand side, while the former will not. Precedence rules can make this confusing. For example, in <b>false, 1 // 2</b> the left-hand side of <b>//</b> is <b>1</b>, not <b>false, 1</b> -- <b>false, 1 // 2</b> parses the same way as <b>false, (1 // 2)</b>. In <b>(false, null, 1) | . // 42</b> the left-hand side of <b>//</b> is <b>.</b>, which always produces just one value, while in <b>(false, null, 1) // 42</b> the left-hand side is a generator of three values, and since it produces a value other <b>false</b> and <b>null</b>, the default <b>42</b> is not produced.</p>
<dl> 
 
<dd> <pre>jq ´empty // 42´
   null
=&gt; 42
jq ´.foo // 42´
   {&quot;foo&quot;: 19}
=&gt; 19
jq ´.foo // 42´
   {}
=&gt; 42
jq ´(false, null, 1) // 42´
   null
=&gt; 1
jq ´(false, null, 1) | . // 42´
   null
=&gt; 42, 42, 1</pre> </dd> 
 

</dl> <h3>try-catch</h3>
<p>Errors can be caught by using <b>try EXP catch EXP</b>. The first expression is executed, and if it fails then the second is executed with the error message. The output of the handler, if any, is output as if it had been the output of the expression to try.</p>
<p>The <b>try EXP</b> form uses <b>empty</b> as the exception handler.</p>
<dl> 
 
<dd> <pre>jq ´try .a catch &quot;. is not an object&quot;´
   true
=&gt; &quot;. is not an object&quot;
jq ´[.[]|try .a]´
   [{}, true, {&quot;a&quot;:1}]
=&gt; [null, 1]
jq ´try error(&quot;some exception&quot;) catch .´
   true
=&gt; &quot;some exception&quot;</pre> </dd> 
 

</dl> <h3>Breaking out of control structures</h3>
<p>A convenient use of try/catch is to break out of control structures like <b>reduce</b>, <b>foreach</b>, <b>while</b>, and so on.</p>
<p>For example:</p>
<dl> 
 
<dd> <pre># Repeat an expression until it raises &quot;break&quot; as an
# error, then stop repeating without re-raising the error.
# But if the error caught is not &quot;break&quot; then re-raise it.
try repeat(exp) catch if .==&quot;break&quot; then empty else error</pre> </dd> 
 

</dl>
<p>jq has a syntax for named lexical labels to &quot;break&quot; or &quot;go (back) to&quot;:</p>
<dl> 
 
<dd> <pre>label $out | ... break $out ...</pre> </dd> 
 

</dl>
<p>The <b>break $label_name</b> expression will cause the program to act as though the nearest (to the left) <b>label $label_name</b> produced <b>empty</b>.</p>
<p>The relationship between the <b>break</b> and corresponding <b>label</b> is lexical: the label has to be &quot;visible&quot; from the break.</p>
<p>To break out of a <b>reduce</b>, for example:</p>
<dl> 
 
<dd> <pre>label $out | reduce .[] as $item (null; if .==false then break $out else ... end)</pre> </dd> 
 

</dl>
<p>The following jq program produces a syntax error:</p>
<dl> 
 
<dd> <pre>break $out</pre> </dd> 
 

</dl>
<p>because no label <b>$out</b> is visible.</p> <h3>Error Suppression / Optional Operator: ?</h3>
<p>The <b>?</b> operator, used as <b>EXP?</b>, is shorthand for <b>try EXP</b>.</p>
<dl> 
 
<dd> <pre>jq ´[.[] | .a?]´
   [{}, true, {&quot;a&quot;:1}]
=&gt; [null, 1]
jq ´[.[] | tonumber?]´
   [&quot;1&quot;, &quot;invalid&quot;, &quot;3&quot;, 4]
=&gt; [1, 3, 4]</pre> </dd> 
 

</dl> <h2>REGULAR EXPRESSIONS</h2>
<p>jq uses the Oniguruma regular expression library, as do PHP, TextMate, Sublime Text, etc, so the description here will focus on jq specifics.</p>

<p>Oniguruma supports several flavors of regular expression, so it is important to know that jq uses the &quot;Perl NG&quot; (Perl with named groups) flavor.</p>

<p>The jq regex filters are defined so that they can be used using one of these patterns:</p>
<dl> 
 
<dd> <pre>STRING | FILTER(REGEX)
STRING | FILTER(REGEX; FLAGS)
STRING | FILTER([REGEX])
STRING | FILTER([REGEX, FLAGS])</pre> </dd> 
 

</dl>
<p>where:</p>
<ul> <li>STRING, REGEX, and FLAGS are jq strings and subject to jq string interpolation;</li> <li>REGEX, after string interpolation, should be a valid regular expression;</li> <li>FILTER is one of <b>test</b>, <b>match</b>, or <b>capture</b>, as described below.</li>
</ul>
<dl> 
 

</dl>
<p>Since REGEX must evaluate to a JSON string, some characters that are needed to form a regular expression must be escaped. For example, the regular expression <b>\s</b> signifying a whitespace character would be written as <b>&quot;\\s&quot;</b>.</p>
<p>FLAGS is a string consisting of one of more of the supported flags:</p>
<ul> <li><b>g</b> - Global search (find all matches, not just the first)</li> <li><b>i</b> - Case insensitive search</li> <li><b>m</b> - Multi line mode (<b>.</b> will match newlines)</li> <li><b>n</b> - Ignore empty matches</li> <li><b>p</b> - Both s and m modes are enabled</li> <li><b>s</b> - Single line mode (<b>^</b> -&gt; <b>\A</b>, <b>$</b> -&gt; <b>\Z</b>)</li> <li><b>l</b> - Find longest possible matches</li> <li><b>x</b> - Extended regex format (ignore whitespace and comments)</li>
</ul>
<dl> 
 

</dl>
<p>To match a whitespace with the <b>x</b> flag, use <b>\s</b>, e.g.</p>
<dl> 
 
<dd> <pre>jq -n ´&quot;a b&quot; | test(&quot;a\\sb&quot;; &quot;x&quot;)´</pre> </dd> 
 

</dl>
<p>Note that certain flags may also be specified within REGEX, e.g.</p>
<dl> 
 
<dd> <pre>jq -n ´(&quot;test&quot;, &quot;TEst&quot;, &quot;teST&quot;, &quot;TEST&quot;) | test(&quot;(?i)te(?-i)st&quot;)´</pre> </dd> 
 

</dl>
<p>evaluates to: <b>true</b>, <b>true</b>, <b>false</b>, <b>false</b>.</p> <h3>test(val), test(regex; flags)</h3>
<p>Like <b>match</b>, but does not return match objects, only <b>true</b> or <b>false</b> for whether or not the regex matches the input.</p>
<dl> 
 
<dd> <pre>jq ´test(&quot;foo&quot;)´
   &quot;foo&quot;
=&gt; true
jq ´.[] | test(&quot;a b c # spaces are ignored&quot;; &quot;ix&quot;)´
   [&quot;xabcd&quot;, &quot;ABC&quot;]
=&gt; true, true</pre> </dd> 
 

</dl> <h3>match(val), match(regex; flags)</h3>
<p><b>match</b> outputs an object for each match it finds. Matches have the following fields:</p>
<ul> <li><b>offset</b> - offset in UTF-8 codepoints from the beginning of the input</li> <li><b>length</b> - length in UTF-8 codepoints of the match</li> <li><b>string</b> - the string that it matched</li> <li><b>captures</b> - an array of objects representing capturing groups.</li>
</ul>
<dl> 
 

</dl>
<p>Capturing group objects have the following fields:</p>
<ul> <li><b>offset</b> - offset in UTF-8 codepoints from the beginning of the input</li> <li><b>length</b> - length in UTF-8 codepoints of this capturing group</li> <li><b>string</b> - the string that was captured</li> <li><b>name</b> - the name of the capturing group (or <b>null</b> if it was unnamed)</li>
</ul>
<dl> 
 

</dl>
<p>Capturing groups that did not match anything return an offset of -1</p>
<dl> 
 
<dd> <pre>jq ´match(&quot;(abc)+&quot;; &quot;g&quot;)´
   &quot;abc abc&quot;
=&gt; {&quot;offset&quot;: 0, &quot;length&quot;: 3, &quot;string&quot;: &quot;abc&quot;, &quot;captures&quot;: [{&quot;offset&quot;: 0, &quot;length&quot;: 3, &quot;string&quot;: &quot;abc&quot;, &quot;name&quot;: null}]}, {&quot;offset&quot;: 4, &quot;length&quot;: 3, &quot;string&quot;: &quot;abc&quot;, &quot;captures&quot;: [{&quot;offset&quot;: 4, &quot;length&quot;: 3, &quot;string&quot;: &quot;abc&quot;, &quot;name&quot;: null}]}
jq ´match(&quot;foo&quot;)´
   &quot;foo bar foo&quot;
=&gt; {&quot;offset&quot;: 0, &quot;length&quot;: 3, &quot;string&quot;: &quot;foo&quot;, &quot;captures&quot;: []}
jq ´match([&quot;foo&quot;, &quot;ig&quot;])´
   &quot;foo bar FOO&quot;
=&gt; {&quot;offset&quot;: 0, &quot;length&quot;: 3, &quot;string&quot;: &quot;foo&quot;, &quot;captures&quot;: []}, {&quot;offset&quot;: 8, &quot;length&quot;: 3, &quot;string&quot;: &quot;FOO&quot;, &quot;captures&quot;: []}
jq ´match(&quot;foo (?&lt;bar123&gt;bar)? foo&quot;; &quot;ig&quot;)´
   &quot;foo bar foo foo  foo&quot;
=&gt; {&quot;offset&quot;: 0, &quot;length&quot;: 11, &quot;string&quot;: &quot;foo bar foo&quot;, &quot;captures&quot;: [{&quot;offset&quot;: 4, &quot;length&quot;: 3, &quot;string&quot;: &quot;bar&quot;, &quot;name&quot;: &quot;bar123&quot;}]}, {&quot;offset&quot;: 12, &quot;length&quot;: 8, &quot;string&quot;: &quot;foo  foo&quot;, &quot;captures&quot;: [{&quot;offset&quot;: -1, &quot;length&quot;: 0, &quot;string&quot;: null, &quot;name&quot;: &quot;bar123&quot;}]}
jq ´[ match(&quot;.&quot;; &quot;g&quot;)] | length´
   &quot;abc&quot;
=&gt; 3</pre> </dd> 
 

</dl> <h3>capture(val), capture(regex; flags)</h3>
<p>Collects the named captures in a JSON object, with the name of each capture as the key, and the matched string as the corresponding value.</p>
<dl> 
 
<dd> <pre>jq ´capture(&quot;(?&lt;a&gt;[a-z]+)-(?&lt;n&gt;[0-9]+)&quot;)´
   &quot;xyzzy-14&quot;
=&gt; { &quot;a&quot;: &quot;xyzzy&quot;, &quot;n&quot;: &quot;14&quot; }</pre> </dd> 
 

</dl> <h3>scan(regex), scan(regex; flags)</h3>
<p>Emit a stream of the non-overlapping substrings of the input that match the regex in accordance with the flags, if any have been specified. If there is no match, the stream is empty. To capture all the matches for each input string, use the idiom <b>[ expr ]</b>, e.g. <b>[ scan(regex) ]</b>. If the regex contains capturing groups, the filter emits a stream of arrays, each of which contains the captured strings.</p>
<dl> 
 
<dd> <pre>jq ´scan(&quot;c&quot;)´
   &quot;abcdefabc&quot;
=&gt; &quot;c&quot;, &quot;c&quot;
jq ´scan(&quot;(a+)(b+)&quot;)´
   &quot;abaabbaaabbb&quot;
=&gt; [&quot;a&quot;,&quot;b&quot;], [&quot;aa&quot;,&quot;bb&quot;], [&quot;aaa&quot;,&quot;bbb&quot;]</pre> </dd> 
 

</dl> <h3>split(regex; flags)</h3>
<p>Splits an input string on each regex match.</p>
<p>For backwards compatibility, when called with a single argument, <b>split</b> splits on a string, not a regex.</p>
<dl> 
 
<dd> <pre>jq ´split(&quot;, *&quot;; null)´
   &quot;ab,cd, ef&quot;
=&gt; [&quot;ab&quot;,&quot;cd&quot;,&quot;ef&quot;]</pre> </dd> 
 

</dl> <h3>splits(regex), splits(regex; flags)</h3>
<p>These provide the same results as their <b>split</b> counterparts, but as a stream instead of an array.</p>
<dl> 
 
<dd> <pre>jq ´splits(&quot;, *&quot;)´
   &quot;ab,cd,   ef, gh&quot;
=&gt; &quot;ab&quot;, &quot;cd&quot;, &quot;ef&quot;, &quot;gh&quot;
jq ´splits(&quot;,? *&quot;; &quot;n&quot;)´
   &quot;ab,cd ef,  gh&quot;
=&gt; &quot;ab&quot;, &quot;cd&quot;, &quot;ef&quot;, &quot;gh&quot;</pre> </dd> 
 

</dl> <h3>sub(regex; tostring), sub(regex; tostring; flags)</h3>
<p>Emit the string obtained by replacing the first match of regex in the input string with <b>tostring</b>, after interpolation. <b>tostring</b> should be a jq string or a stream of such strings, each of which may contain references to named captures. The named captures are, in effect, presented as a JSON object (as constructed by <b>capture</b>) to <b>tostring</b>, so a reference to a captured variable named &quot;x&quot; would take the form: <b>&quot;\(.x)&quot;</b>.</p>
<dl> 
 
<dd> <pre>jq ´sub(&quot;[^a-z]*(?&lt;x&gt;[a-z]+)&quot;; &quot;Z\(.x)&quot;; &quot;g&quot;)´
   &quot;123abc456def&quot;
=&gt; &quot;ZabcZdef&quot;
jq ´[sub(&quot;(?&lt;a&gt;.)&quot;; &quot;\(.a|ascii_upcase)&quot;, &quot;\(.a|ascii_downcase)&quot;)]´
   &quot;aB&quot;
=&gt; [&quot;AB&quot;,&quot;aB&quot;]</pre> </dd> 
 

</dl> <h3>gsub(regex; tostring), gsub(regex; tostring; flags)</h3>
<p><b>gsub</b> is like <b>sub</b> but all the non-overlapping occurrences of the regex are replaced by <b>tostring</b>, after interpolation. If the second argument is a stream of jq strings, then <b>gsub</b> will produce a corresponding stream of JSON strings.</p>
<dl> 
 
<dd> <pre>jq ´gsub(&quot;(?&lt;x&gt;.)[^a]*&quot;; &quot;+\(.x)-&quot;)´
   &quot;Abcabc&quot;
=&gt; &quot;+A-+a-&quot;
jq ´[gsub(&quot;p&quot;; &quot;a&quot;, &quot;b&quot;)]´
   &quot;p&quot;
=&gt; [&quot;a&quot;,&quot;b&quot;]</pre> </dd> 
 

</dl> <h2>ADVANCED FEATURES</h2>
<p>Variables are an absolute necessity in most programming languages, but they´re relegated to an &quot;advanced feature&quot; in jq.</p>
<p>In most languages, variables are the only means of passing around data. If you calculate a value, and you want to use it more than once, you´ll need to store it in a variable. To pass a value to another part of the program, you´ll need that part of the program to define a variable (as a function parameter, object member, or whatever) in which to place the data.</p>
<p>It is also possible to define functions in jq, although this is is a feature whose biggest use is defining jq´s standard library (many jq functions such as <b>map</b> and <b>select</b> are in fact written in jq).</p>
<p>jq has reduction operators, which are very powerful but a bit tricky. Again, these are mostly used internally, to define some useful bits of jq´s standard library.</p>
<p>It may not be obvious at first, but jq is all about generators (yes, as often found in other languages). Some utilities are provided to help deal with generators.</p>
<p>Some minimal I/O support (besides reading JSON from standard input, and writing JSON to standard output) is available.</p>
<p>Finally, there is a module/library system.</p> <h3>Variable / Symbolic Binding Operator: ... as $identifier | ...</h3>
<p>In jq, all filters have an input and an output, so manual plumbing is not necessary to pass a value from one part of a program to the next. Many expressions, for instance <b>a + b</b>, pass their input to two distinct subexpressions (here <b>a</b> and <b>b</b> are both passed the same input), so variables aren´t usually necessary in order to use a value twice.</p>
<p>For instance, calculating the average value of an array of numbers requires a few variables in most languages - at least one to hold the array, perhaps one for each element or for a loop counter. In jq, it´s simply <b>add / length</b> - the <b>add</b> expression is given the array and produces its sum, and the <b>length</b> expression is given the array and produces its length.</p>
<p>So, there´s generally a cleaner way to solve most problems in jq than defining variables. Still, sometimes they do make things easier, so jq lets you define variables using <b>expression as $variable</b>. All variable names start with <b>$</b>. Here´s a slightly uglier version of the array-averaging example:</p>
<dl> 
 
<dd> <pre>length as $array_length | add / $array_length</pre> </dd> 
 

</dl>
<p>We´ll need a more complicated problem to find a situation where using variables actually makes our lives easier.</p>
<p>Suppose we have an array of blog posts, with &quot;author&quot; and &quot;title&quot; fields, and another object which is used to map author usernames to real names. Our input looks like:</p>
<dl> 
 
<dd> <pre>{&quot;posts&quot;: [{&quot;title&quot;: &quot;First post&quot;, &quot;author&quot;: &quot;anon&quot;},
           {&quot;title&quot;: &quot;A well-written article&quot;, &quot;author&quot;: &quot;person1&quot;}],
 &quot;realnames&quot;: {&quot;anon&quot;: &quot;Anonymous Coward&quot;,
               &quot;person1&quot;: &quot;Person McPherson&quot;}}</pre> </dd> 
 

</dl>
<p>We want to produce the posts with the author field containing a real name, as in:</p>
<dl> 
 
<dd> <pre>{&quot;title&quot;: &quot;First post&quot;, &quot;author&quot;: &quot;Anonymous Coward&quot;}
{&quot;title&quot;: &quot;A well-written article&quot;, &quot;author&quot;: &quot;Person McPherson&quot;}</pre> </dd> 
 

</dl>
<p>We use a variable, <b>$names</b>, to store the realnames object, so that we can refer to it later when looking up author usernames:</p>
<dl> 
 
<dd> <pre>.realnames as $names | .posts[] | {title, author: $names[.author]}</pre> </dd> 
 

</dl>
<p>The expression <b>exp as $x | ...</b> means: for each value of expression <b>exp</b>, run the rest of the pipeline with the entire original input, and with <b>$x</b> set to that value. Thus <b>as</b> functions as something of a foreach loop.</p>
<p>Just as <b>{foo}</b> is a handy way of writing <b>{foo: .foo}</b>, so <b>{$foo}</b> is a handy way of writing <b>{foo: $foo}</b>.</p>
<p>Multiple variables may be declared using a single <b>as</b> expression by providing a pattern that matches the structure of the input (this is known as &quot;destructuring&quot;):</p>
<dl> 
 
<dd> <pre>. as {realnames: $names, posts: [$first, $second]} | ...</pre> </dd> 
 

</dl>
<p>The variable declarations in array patterns (e.g., <b>. as [$first, $second]</b>) bind to the elements of the array in from the element at index zero on up, in order. When there is no value at the index for an array pattern element, <b>null</b> is bound to that variable.</p>
<p>Variables are scoped over the rest of the expression that defines them, so</p>
<dl> 
 
<dd> <pre>.realnames as $names | (.posts[] | {title, author: $names[.author]})</pre> </dd> 
 

</dl>
<p>will work, but</p>
<dl> 
 
<dd> <pre>(.realnames as $names | .posts[]) | {title, author: $names[.author]}</pre> </dd> 
 

</dl>
<p>won´t.</p>
<p>For programming language theorists, it´s more accurate to say that jq variables are lexically-scoped bindings. In particular there´s no way to change the value of a binding; one can only setup a new binding with the same name, but which will not be visible where the old one was.</p>
<dl> 
 
<dd> <pre>jq ´.bar as $x | .foo | . + $x´
   {&quot;foo&quot;:10, &quot;bar&quot;:200}
=&gt; 210
jq ´. as $i|[(.*2|. as $i| $i), $i]´
   5
=&gt; [10,5]
jq ´. as [$a, $b, {c: $c}] | $a + $b + $c´
   [2, 3, {&quot;c&quot;: 4, &quot;d&quot;: 5}]
=&gt; 9
jq ´.[] as [$a, $b] | {a: $a, b: $b}´
   [[0], [0, 1], [2, 1, 0]]
=&gt; {&quot;a&quot;:0,&quot;b&quot;:null}, {&quot;a&quot;:0,&quot;b&quot;:1}, {&quot;a&quot;:2,&quot;b&quot;:1}</pre> </dd> 
 

</dl> <h3>Destructuring Alternative Operator: ?//</h3>
<p>The destructuring alternative operator provides a concise mechanism for destructuring an input that can take one of several forms.</p>
<p>Suppose we have an API that returns a list of resources and events associated with them, and we want to get the user_id and timestamp of the first event for each resource. The API (having been clumsily converted from XML) will only wrap the events in an array if the resource has multiple events:</p>
<dl> 
 
<dd> <pre>{&quot;resources&quot;: [{&quot;id&quot;: 1, &quot;kind&quot;: &quot;widget&quot;, &quot;events&quot;: {&quot;action&quot;: &quot;create&quot;, &quot;user_id&quot;: 1, &quot;ts&quot;: 13}},
               {&quot;id&quot;: 2, &quot;kind&quot;: &quot;widget&quot;, &quot;events&quot;: [{&quot;action&quot;: &quot;create&quot;, &quot;user_id&quot;: 1, &quot;ts&quot;: 14}, {&quot;action&quot;: &quot;destroy&quot;, &quot;user_id&quot;: 1, &quot;ts&quot;: 15}]}]}</pre> </dd> 
 

</dl>
<p>We can use the destructuring alternative operator to handle this structural change simply:</p>
<dl> 
 
<dd> <pre>.resources[] as {$id, $kind, events: {$user_id, $ts}} ?// {$id, $kind, events: [{$user_id, $ts}]} | {$user_id, $kind, $id, $ts}</pre> </dd> 
 

</dl>
<p>Or, if we aren´t sure if the input is an array of values or an object:</p>
<dl> 
 
<dd> <pre>.[] as [$id, $kind, $user_id, $ts] ?// {$id, $kind, $user_id, $ts} | ...</pre> </dd> 
 

</dl>
<p>Each alternative need not define all of the same variables, but all named variables will be available to the subsequent expression. Variables not matched in the alternative that succeeded will be <b>null</b>:</p>
<dl> 
 
<dd> <pre>.resources[] as {$id, $kind, events: {$user_id, $ts}} ?// {$id, $kind, events: [{$first_user_id, $first_ts}]} | {$user_id, $first_user_id, $kind, $id, $ts, $first_ts}</pre> </dd> 
 

</dl>
<p>Additionally, if the subsequent expression returns an error, the alternative operator will attempt to try the next binding. Errors that occur during the final alternative are passed through.</p>
<dl> 
 
<dd> <pre>[[3]] | .[] as [$a] ?// [$b] | if $a != null then error(&quot;err: \($a)&quot;) else {$a,$b} end
jq ´.[] as {$a, $b, c: {$d, $e}} ?// {$a, $b, c: [{$d, $e}]} | {$a, $b, $d, $e}´
   [{&quot;a&quot;: 1, &quot;b&quot;: 2, &quot;c&quot;: {&quot;d&quot;: 3, &quot;e&quot;: 4}}, {&quot;a&quot;: 1, &quot;b&quot;: 2, &quot;c&quot;: [{&quot;d&quot;: 3, &quot;e&quot;: 4}]}]
=&gt; {&quot;a&quot;:1,&quot;b&quot;:2,&quot;d&quot;:3,&quot;e&quot;:4}, {&quot;a&quot;:1,&quot;b&quot;:2,&quot;d&quot;:3,&quot;e&quot;:4}
jq ´.[] as {$a, $b, c: {$d}} ?// {$a, $b, c: [{$e}]} | {$a, $b, $d, $e}´
   [{&quot;a&quot;: 1, &quot;b&quot;: 2, &quot;c&quot;: {&quot;d&quot;: 3, &quot;e&quot;: 4}}, {&quot;a&quot;: 1, &quot;b&quot;: 2, &quot;c&quot;: [{&quot;d&quot;: 3, &quot;e&quot;: 4}]}]
=&gt; {&quot;a&quot;:1,&quot;b&quot;:2,&quot;d&quot;:3,&quot;e&quot;:null}, {&quot;a&quot;:1,&quot;b&quot;:2,&quot;d&quot;:null,&quot;e&quot;:4}
jq ´.[] as [$a] ?// [$b] | if $a != null then error(&quot;err: \($a)&quot;) else {$a,$b} end´
   [[3]]
=&gt; {&quot;a&quot;:null,&quot;b&quot;:3}</pre> </dd> 
 

</dl> <h3>Defining Functions</h3>
<p>You can give a filter a name using &quot;def&quot; syntax:</p>
<dl> 
 
<dd> <pre>def increment: . + 1;</pre> </dd> 
 

</dl>
<p>From then on, <b>increment</b> is usable as a filter just like a builtin function (in fact, this is how many of the builtins are defined). A function may take arguments:</p>
<dl> 
 
<dd> <pre>def map(f): [.[] | f];</pre> </dd> 
 

</dl>
<p>Arguments are passed as <i>filters</i> (functions with no arguments), <i>not</i> as values. The same argument may be referenced multiple times with different inputs (here <b>f</b> is run for each element of the input array). Arguments to a function work more like callbacks than like value arguments. This is important to understand. Consider:</p>
<dl> 
 
<dd> <pre>def foo(f): f|f;
5|foo(.*2)</pre> </dd> 
 

</dl>
<p>The result will be 20 because <b>f</b> is <b>.*2</b>, and during the first invocation of <b>f</b> <b>.</b> will be 5, and the second time it will be 10 (5 * 2), so the result will be 20. Function arguments are filters, and filters expect an input when invoked.</p>
<p>If you want the value-argument behaviour for defining simple functions, you can just use a variable:</p>
<dl> 
 
<dd> <pre>def addvalue(f): f as $f | map(. + $f);</pre> </dd> 
 

</dl>
<p>Or use the short-hand:</p>
<dl> 
 
<dd> <pre>def addvalue($f): ...;</pre> </dd> 
 

</dl>
<p>With either definition, <b>addvalue(.foo)</b> will add the current input´s <b>.foo</b> field to each element of the array. Do note that calling <b>addvalue(.[])</b> will cause the <b>map(. + $f)</b> part to be evaluated once per value in the value of <b>.</b> at the call site.</p>
<p>Multiple definitions using the same function name are allowed. Each re-definition replaces the previous one for the same number of function arguments, but only for references from functions (or main program) subsequent to the re-definition. See also the section below on scoping.</p>
<dl> 
 
<dd> <pre>jq ´def addvalue(f): . + [f]; map(addvalue(.[0]))´
   [[1,2],[10,20]]
=&gt; [[1,2,1], [10,20,10]]
jq ´def addvalue(f): f as $x | map(. + $x); addvalue(.[0])´
   [[1,2],[10,20]]
=&gt; [[1,2,1,2], [10,20,1,2]]</pre> </dd> 
 

</dl> <h3>Scoping</h3>
<p>There are two types of symbols in jq: value bindings (a.k.a., &quot;variables&quot;), and functions. Both are scoped lexically, with expressions being able to refer only to symbols that have been defined &quot;to the left&quot; of them. The only exception to this rule is that functions can refer to themselves so as to be able to create recursive functions.</p>
<p>For example, in the following expression there is a binding which is visible &quot;to the right&quot; of it, <b>... | .*3 as $times_three | [. + $times_three] | ...</b>, but not &quot;to the left&quot;. Consider this expression now, <b>... | (.*3 as $times_three | [. + $times_three]) | ...</b>: here the binding <b>$times_three</b> is <i>not</i> visible past the closing parenthesis.</p> <h3>isempty(exp)</h3>
<p>Returns true if <b>exp</b> produces no outputs, false otherwise.</p>
<dl> 
 
<dd> <pre>jq ´isempty(empty)´
   null
=&gt; true
jq ´isempty(.[])´
   []
=&gt; true
jq ´isempty(.[])´
   [1,2,3]
=&gt; false</pre> </dd> 
 

</dl> <h3>limit(n; expr)</h3>
<p>The <b>limit</b> function extracts up to <b>n</b> outputs from <b>expr</b>.</p>
<dl> 
 
<dd> <pre>jq ´[limit(3; .[])]´
   [0,1,2,3,4,5,6,7,8,9]
=&gt; [0,1,2]</pre> </dd> 
 

</dl> <h3>skip(n; expr)</h3>
<p>The <b>skip</b> function skips the first <b>n</b> outputs from <b>expr</b>.</p>
<dl> 
 
<dd> <pre>jq ´[skip(3; .[])]´
   [0,1,2,3,4,5,6,7,8,9]
=&gt; [3,4,5,6,7,8,9]</pre> </dd> 
 

</dl> <h3>first(expr), last(expr), nth(n; expr)</h3>
<p>The <b>first(expr)</b> and <b>last(expr)</b> functions extract the first and last values from <b>expr</b>, respectively.</p>
<p>The <b>nth(n; expr)</b> function extracts the nth value output by <b>expr</b>. Note that <b>nth(n; expr)</b> doesn´t support negative values of <b>n</b>.</p>
<dl> 
 
<dd> <pre>jq ´[first(range(.)), last(range(.)), nth(5; range(.))]´
   10
=&gt; [0,9,5]
jq ´[first(empty), last(empty), nth(5; empty)]´
   null
=&gt; []</pre> </dd> 
 

</dl> <h3>first, last, nth(n)</h3>
<p>The <b>first</b> and <b>last</b> functions extract the first and last values from any array at <b>.</b>.</p>
<p>The <b>nth(n)</b> function extracts the nth value of any array at <b>.</b>.</p>
<dl> 
 
<dd> <pre>jq ´[range(.)]|[first, last, nth(5)]´
   10
=&gt; [0,9,5]</pre> </dd> 
 

</dl> <h3>reduce</h3>
<p>The <b>reduce</b> syntax allows you to combine all of the results of an expression by accumulating them into a single answer. The form is <b>reduce EXP as $var (INIT; UPDATE)</b>. As an example, we´ll pass <b>[1,2,3]</b> to this expression:</p>
<dl> 
 
<dd> <pre>reduce .[] as $item (0; . + $item)</pre> </dd> 
 

</dl>
<p>For each result that <b>.[]</b> produces, <b>. + $item</b> is run to accumulate a running total, starting from 0 as the input value. In this example, <b>.[]</b> produces the results <b>1</b>, <b>2</b>, and <b>3</b>, so the effect is similar to running something like this:</p>
<dl> 
 
<dd> <pre>0 | 1 as $item | . + $item |
    2 as $item | . + $item |
    3 as $item | . + $item
jq ´reduce .[] as $item (0; . + $item)´
   [1,2,3,4,5]
=&gt; 15
jq ´reduce .[] as [$i,$j] (0; . + $i * $j)´
   [[1,2],[3,4],[5,6]]
=&gt; 44
jq ´reduce .[] as {$x,$y} (null; .x += $x | .y += [$y])´
   [{&quot;x&quot;:&quot;a&quot;,&quot;y&quot;:1},{&quot;x&quot;:&quot;b&quot;,&quot;y&quot;:2},{&quot;x&quot;:&quot;c&quot;,&quot;y&quot;:3}]
=&gt; {&quot;x&quot;:&quot;abc&quot;,&quot;y&quot;:[1,2,3]}</pre> </dd> 
 

</dl> <h3>foreach</h3>
<p>The <b>foreach</b> syntax is similar to <b>reduce</b>, but intended to allow the construction of <b>limit</b> and reducers that produce intermediate results.</p>
<p>The form is <b>foreach EXP as $var (INIT; UPDATE; EXTRACT)</b>. As an example, we´ll pass <b>[1,2,3]</b> to this expression:</p>
<dl> 
 
<dd> <pre>foreach .[] as $item (0; . + $item; [$item, . * 2])</pre> </dd> 
 

</dl>
<p>Like the <b>reduce</b> syntax, <b>. + $item</b> is run for each result that <b>.[]</b> produces, but <b>[$item, . * 2]</b> is run for each intermediate values. In this example, since the intermediate values are <b>1</b>, <b>3</b>, and <b>6</b>, the <b>foreach</b> expression produces <b>[1,2]</b>, <b>[2,6]</b>, and <b>[3,12]</b>. So the effect is similar to running something like this:</p>
<dl> 
 
<dd> <pre>0 | 1 as $item | . + $item | [$item, . * 2],
    2 as $item | . + $item | [$item, . * 2],
    3 as $item | . + $item | [$item, . * 2]</pre> </dd> 
 

</dl>
<p>When <b>EXTRACT</b> is omitted, the identity filter is used. That is, it outputs the intermediate values as they are.</p>
<dl> 
 
<dd> <pre>jq ´foreach .[] as $item (0; . + $item)´
   [1,2,3,4,5]
=&gt; 1, 3, 6, 10, 15
jq ´foreach .[] as $item (0; . + $item; [$item, . * 2])´
   [1,2,3,4,5]
=&gt; [1,2], [2,6], [3,12], [4,20], [5,30]
jq ´foreach .[] as $item (0; . + 1; {index: ., $item})´
   [&quot;foo&quot;, &quot;bar&quot;, &quot;baz&quot;]
=&gt; {&quot;index&quot;:1,&quot;item&quot;:&quot;foo&quot;}, {&quot;index&quot;:2,&quot;item&quot;:&quot;bar&quot;}, {&quot;index&quot;:3,&quot;item&quot;:&quot;baz&quot;}</pre> </dd> 
 

</dl> <h3>Recursion</h3>
<p>As described above, <b>recurse</b> uses recursion, and any jq function can be recursive. The <b>while</b> builtin is also implemented in terms of recursion.</p>
<p>Tail calls are optimized whenever the expression to the left of the recursive call outputs its last value. In practice this means that the expression to the left of the recursive call should not produce more than one output for each input.</p>
<p>For example:</p>
<dl> 
 
<dd> <pre>def recurse(f): def r: ., (f | select(. != null) | r); r;
def while(cond; update):
  def _while:
    if cond then ., (update | _while) else empty end;
  _while;
def repeat(exp):
  def _repeat:
    exp, _repeat;
  _repeat;</pre> </dd> 
 

</dl> <h3>Generators and iterators</h3>
<p>Some jq operators and functions are actually generators in that they can produce zero, one, or more values for each input, just as one might expect in other programming languages that have generators. For example, <b>.[]</b> generates all the values in its input (which must be an array or an object), <b>range(0; 10)</b> generates the integers between 0 and 10, and so on.</p>
<p>Even the comma operator is a generator, generating first the values generated by the expression to the left of the comma, then the values generated by the expression on the right of the comma.</p>
<p>The <b>empty</b> builtin is the generator that produces zero outputs. The <b>empty</b> builtin backtracks to the preceding generator expression.</p>
<p>All jq functions can be generators just by using builtin generators. It is also possible to construct new generators using only recursion and the comma operator. If recursive calls are &quot;in tail position&quot; then the generator will be efficient. In the example below the recursive call by <b>_range</b> to itself is in tail position. The example shows off three advanced topics: tail recursion, generator construction, and sub-functions.</p>
<dl> 
 
<dd> <pre>jq ´def range(init; upto; by): def _range: if (by &gt; 0 and . &lt; upto) or (by &lt; 0 and . &gt; upto) then ., ((.+by)|_range) else empty end; if init == upto then empty elif by == 0 then init else init|_range end; range(0; 10; 3)´
   null
=&gt; 0, 3, 6, 9
jq ´def while(cond; update): def _while: if cond then ., (update | _while) else empty end; _while; [while(.&lt;100; .*2)]´
   1
=&gt; [1,2,4,8,16,32,64]</pre> </dd> 
 

</dl> <h2>MATH</h2>
<p>jq currently only has IEEE754 double-precision (64-bit) floating point number support.</p>
<p>Besides simple arithmetic operators such as <b>+</b>, jq also has most standard math functions from the C math library. C math functions that take a single input argument (e.g., <b>sin()</b>) are available as zero-argument jq functions. C math functions that take two input arguments (e.g., <b>pow()</b>) are available as two-argument jq functions that ignore <b>.</b>. C math functions that take three input arguments are available as three-argument jq functions that ignore <b>.</b>.</p>
<p>Availability of standard math functions depends on the availability of the corresponding math functions in your operating system and C math library. Unavailable math functions will be defined but will raise an error.</p>
<p>One-input C math functions: <b>acos</b> <b>acosh</b> <b>asin</b> <b>asinh</b> <b>atan</b> <b>atanh</b> <b>cbrt</b> <b>ceil</b> <b>cos</b> <b>cosh</b> <b>erf</b> <b>erfc</b> <b>exp</b> <b>exp10</b> <b>exp2</b> <b>expm1</b> <b>fabs</b> <b>floor</b> <b>gamma</b> <b>j0</b> <b>j1</b> <b>lgamma</b> <b>log</b> <b>log10</b> <b>log1p</b> <b>log2</b> <b>logb</b> <b>nearbyint</b> <b>rint</b> <b>round</b> <b>significand</b> <b>sin</b> <b>sinh</b> <b>sqrt</b> <b>tan</b> <b>tanh</b> <b>tgamma</b> <b>trunc</b> <b>y0</b> <b>y1</b>.</p>
<p>Two-input C math functions: <b>atan2</b> <b>copysign</b> <b>drem</b> <b>fdim</b> <b>fmax</b> <b>fmin</b> <b>fmod</b> <b>frexp</b> <b>hypot</b> <b>jn</b> <b>ldexp</b> <b>modf</b> <b>nextafter</b> <b>nexttoward</b> <b>pow</b> <b>remainder</b> <b>scalb</b> <b>scalbln</b> <b>yn</b>.</p>
<p>Three-input C math functions: <b>fma</b>.</p>
<p>See your system´s manual for more information on each of these.</p> <h2>I/O</h2>
<p>At this time jq has minimal support for I/O, mostly in the form of control over when inputs are read. Two builtins functions are provided for this, <b>input</b> and <b>inputs</b>, that read from the same sources (e.g., <b>stdin</b>, files named on the command-line) as jq itself. These two builtins, and jq´s own reading actions, can be interleaved with each other. They are commonly used in combination with the null input option <b>-n</b> to prevent one input from being read implicitly.</p>
<p>Two builtins provide minimal output capabilities, <b>debug</b>, and <b>stderr</b>. (Recall that a jq program´s output values are always output as JSON texts on <b>stdout</b>.) The <b>debug</b> builtin can have application-specific behavior, such as for executables that use the libjq C API but aren´t the jq executable itself. The <b>stderr</b> builtin outputs its input in raw mode to stderr with no additional decoration, not even a newline.</p>
<p>Most jq builtins are referentially transparent, and yield constant and repeatable value streams when applied to constant inputs. This is not true of I/O builtins.</p> <h3>input</h3>
<p>Outputs one new input.</p>
<p>Note that when using <b>input</b> it is generally necessary to invoke jq with the <b>-n</b> command-line option, otherwise the first entity will be lost.</p>
<dl> 
 
<dd> <pre>echo 1 2 3 4 | jq ´[., input]´ # [1,2] [3,4]</pre> </dd> 
 

</dl> <h3>inputs</h3>
<p>Outputs all remaining inputs, one by one.</p>
<p>This is primarily useful for reductions over a program´s inputs. Note that when using <b>inputs</b> it is generally necessary to invoke jq with the <b>-n</b> command-line option, otherwise the first entity will be lost.</p>
<dl> 
 
<dd> <pre>echo 1 2 3 | jq -n ´reduce inputs as $i (0; . + $i)´ # 6</pre> </dd> 
 

</dl> <h3>debug, debug(msgs)</h3>
<p>These two filters are like <b>.</b> but have as a side-effect the production of one or more messages on stderr.</p>
<p>The message produced by the <b>debug</b> filter has the form</p>
<dl> 
 
<dd> <pre>[&quot;DEBUG:&quot;,&lt;input-value&gt;]</pre> </dd> 
 

</dl>
<p>where <b>&lt;input-value&gt;</b> is a compact rendition of the input value. This format may change in the future.</p>
<p>The <b>debug(msgs)</b> filter is defined as <b>(msgs | debug | empty), .</b> thus allowing great flexibility in the content of the message, while also allowing multi-line debugging statements to be created.</p>
<p>For example, the expression:</p>
<dl> 
 
<dd> <pre>1 as $x | 2 | debug(&quot;Entering function foo with $x == \($x)&quot;, .) | (.+1)</pre> </dd> 
 

</dl>
<p>would produce the value 3 but with the following two lines being written to stderr:</p>
<dl> 
 
<dd> <pre>[&quot;DEBUG:&quot;,&quot;Entering function foo with $x == 1&quot;]
[&quot;DEBUG:&quot;,2]</pre> </dd> 
 

</dl> <h3>stderr</h3>
<p>Prints its input in raw and compact mode to stderr with no additional decoration, not even a newline.</p> <h3>input_filename</h3>
<p>Returns the name of the file whose input is currently being filtered. Note that this will not work well unless jq is running in a UTF-8 locale.</p> <h3>input_line_number</h3>
<p>Returns the line number of the input currently being filtered.</p> <h2>STREAMING</h2>
<p>With the <b>--stream</b> option jq can parse input texts in a streaming fashion, allowing jq programs to start processing large JSON texts immediately rather than after the parse completes. If you have a single JSON text that is 1GB in size, streaming it will allow you to process it much more quickly.</p>
<p>However, streaming isn´t easy to deal with as the jq program will have <b>[&lt;path&gt;, &lt;leaf-value&gt;]</b> (and a few other forms) as inputs.</p>
<p>Several builtins are provided to make handling streams easier.</p>
<p>The examples below use the streamed form of <b>[&quot;a&quot;,[&quot;b&quot;]]</b>, which is <b>[[0],&quot;a&quot;],[[1,0],&quot;b&quot;],[[1,0]],[[1]]</b>.</p>
<p>Streaming forms include <b>[&lt;path&gt;, &lt;leaf-value&gt;]</b> (to indicate any scalar value, empty array, or empty object), and <b>[&lt;path&gt;]</b> (to indicate the end of an array or object). Future versions of jq run with <b>--stream</b> and <b>--seq</b> may output additional forms such as <b>[&quot;error message&quot;]</b> when an input text fails to parse.</p> <h3>truncate_stream(stream_expression)</h3>
<p>Consumes a number as input and truncates the corresponding number of path elements from the left of the outputs of the given streaming expression.</p>
<dl> 
 
<dd> <pre>jq ´truncate_stream([[0],&quot;a&quot;],[[1,0],&quot;b&quot;],[[1,0]],[[1]])´
   1
=&gt; [[0],&quot;b&quot;], [[0]]</pre> </dd> 
 

</dl> <h3>fromstream(stream_expression)</h3>
<p>Outputs values corresponding to the stream expression´s outputs.</p>
<dl> 
 
<dd> <pre>jq ´fromstream(1|truncate_stream([[0],&quot;a&quot;],[[1,0],&quot;b&quot;],[[1,0]],[[1]]))´
   null
=&gt; [&quot;b&quot;]</pre> </dd> 
 

</dl> <h3>tostream</h3>
<p>The <b>tostream</b> builtin outputs the streamed form of its input.</p>
<dl> 
 
<dd> <pre>jq ´. as $dot|fromstream($dot|tostream)|.==$dot´
   [0,[1,{&quot;a&quot;:1},{&quot;b&quot;:2}]]
=&gt; true</pre> </dd> 
 

</dl> <h2>ASSIGNMENT</h2>
<p>Assignment works a little differently in jq than in most programming languages. jq doesn´t distinguish between references to and copies of something - two objects or arrays are either equal or not equal, without any further notion of being &quot;the same object&quot; or &quot;not the same object&quot;.</p>
<p>If an object has two fields which are arrays, <b>.foo</b> and <b>.bar</b>, and you append something to <b>.foo</b>, then <b>.bar</b> will not get bigger, even if you´ve previously set <b>.bar = .foo</b>. If you´re used to programming in languages like Python, Java, Ruby, JavaScript, etc. then you can think of it as though jq does a full deep copy of every object before it does the assignment (for performance it doesn´t actually do that, but that´s the general idea).</p>
<p>This means that it´s impossible to build circular values in jq (such as an array whose first element is itself). This is quite intentional, and ensures that anything a jq program can produce can be represented in JSON.</p>
<p>All the assignment operators in jq have path expressions on the left-hand side (LHS). The right-hand side (RHS) provides values to set to the paths named by the LHS path expressions.</p>
<p>Values in jq are always immutable. Internally, assignment works by using a reduction to compute new, replacement values for <b>.</b> that have had all the desired assignments applied to <b>.</b>, then outputting the modified value. This might be made clear by this example: <b>{a:{b:{c:1}}} | (.a.b|=3), .</b>. This will output <b>{&quot;a&quot;:{&quot;b&quot;:3}}</b> and <b>{&quot;a&quot;:{&quot;b&quot;:{&quot;c&quot;:1}}}</b> because the last sub-expression, <b>.</b>, sees the original value, not the modified value.</p>
<p>Most users will want to use modification assignment operators, such as <b>|=</b> or <b>+=</b>, rather than <b>=</b>.</p>
<p>Note that the LHS of assignment operators refers to a value in <b>.</b>. Thus <b>$var.foo = 1</b> won´t work as expected (<b>$var.foo</b> is not a valid or useful path expression in <b>.</b>); use <b>$var | .foo = 1</b> instead.</p>
<p>Note too that <b>.a,.b=0</b> does not set <b>.a</b> and <b>.b</b>, but <b>(.a,.b)=0</b> sets both.</p> <h3>Update-assignment: |=</h3>
<p>This is the &quot;update&quot; operator <b>|=</b>. It takes a filter on the right-hand side and works out the new value for the property of <b>.</b> being assigned to by running the old value through this expression. For instance, <b>(.foo, .bar) |= .+1</b> will build an object with the <b>foo</b> field set to the input´s <b>foo</b> plus 1, and the <b>bar</b> field set to the input´s <b>bar</b> plus 1.</p>
<p>The left-hand side can be any general path expression; see <b>path()</b>.</p>
<p>Note that the left-hand side of <b>|=</b> refers to a value in <b>.</b>. Thus <b>$var.foo |= . + 1</b> won´t work as expected (<b>$var.foo</b> is not a valid or useful path expression in <b>.</b>); use <b>$var | .foo |= . + 1</b> instead.</p>
<p>If the right-hand side outputs no values (i.e., <b>empty</b>), then the left-hand side path will be deleted, as with <b>del(path)</b>.</p>
<p>If the right-hand side outputs multiple values, only the first one will be used (COMPATIBILITY NOTE: in jq 1.5 and earlier releases, it used to be that only the last one was used).</p>
<dl> 
 
<dd> <pre>jq ´(..|select(type==&quot;boolean&quot;)) |= if . then 1 else 0 end´
   [true,false,[5,true,[true,[false]],false]]
=&gt; [1,0,[5,1,[1,[0]],0]]</pre> </dd> 
 

</dl> <h3>Arithmetic update-assignment: +=, -=, *=, /=, %=, //=</h3>
<p>jq has a few operators of the form <b>a op= b</b>, which are all equivalent to <b>a |= . op b</b>. So, <b>+= 1</b> can be used to increment values, being the same as <b>|= . + 1</b>.</p>
<dl> 
 
<dd> <pre>jq ´.foo += 1´
   {&quot;foo&quot;: 42}
=&gt; {&quot;foo&quot;: 43}</pre> </dd> 
 

</dl> <h3>Plain assignment: =</h3>
<p>This is the plain assignment operator. Unlike the others, the input to the right-hand side (RHS) is the same as the input to the left-hand side (LHS) rather than the value at the LHS path, and all values output by the RHS will be used (as shown below).</p>
<p>If the RHS of <b>=</b> produces multiple values, then for each such value jq will set the paths on the left-hand side to the value and then it will output the modified <b>.</b>. For example, <b>(.a,.b) = range(2)</b> outputs <b>{&quot;a&quot;:0,&quot;b&quot;:0}</b>, then <b>{&quot;a&quot;:1,&quot;b&quot;:1}</b>. The &quot;update&quot; assignment forms (see above) do not do this.</p>
<p>This example should show the difference between <b>=</b> and <b>|=</b>:</p>
<p>Provide input <b>{&quot;a&quot;: {&quot;b&quot;: 10}, &quot;b&quot;: 20}</b> to the programs</p>
<dl> 
 
<dd> <pre>.a = .b</pre> </dd> 
 

</dl>
<p>and</p>
<dl> 
 
<dd> <pre>.a |= .b</pre> </dd> 
 

</dl>
<p>The former will set the <b>a</b> field of the input to the <b>b</b> field of the input, and produce the output <b>{&quot;a&quot;: 20, &quot;b&quot;: 20}</b>. The latter will set the <b>a</b> field of the input to the <b>a</b> field´s <b>b</b> field, producing <b>{&quot;a&quot;: 10, &quot;b&quot;: 20}</b>.</p>
<dl> 
 
<dd> <pre>jq ´.a = .b´
   {&quot;a&quot;: {&quot;b&quot;: 10}, &quot;b&quot;: 20}
=&gt; {&quot;a&quot;:20,&quot;b&quot;:20}
jq ´.a |= .b´
   {&quot;a&quot;: {&quot;b&quot;: 10}, &quot;b&quot;: 20}
=&gt; {&quot;a&quot;:10,&quot;b&quot;:20}
jq ´(.a, .b) = range(3)´
   null
=&gt; {&quot;a&quot;:0,&quot;b&quot;:0}, {&quot;a&quot;:1,&quot;b&quot;:1}, {&quot;a&quot;:2,&quot;b&quot;:2}
jq ´(.a, .b) |= range(3)´
   null
=&gt; {&quot;a&quot;:0,&quot;b&quot;:0}</pre> </dd> 
 

</dl> <h3>Complex assignments</h3>
<p>Lots more things are allowed on the left-hand side of a jq assignment than in most languages. We´ve already seen simple field accesses on the left hand side, and it´s no surprise that array accesses work just as well:</p>
<dl> 
 
<dd> <pre>.posts[0].title = &quot;JQ Manual&quot;</pre> </dd> 
 

</dl>
<p>What may come as a surprise is that the expression on the left may produce multiple results, referring to different points in the input document:</p>
<dl> 
 
<dd> <pre>.posts[].comments |= . + [&quot;this is great&quot;]</pre> </dd> 
 

</dl>
<p>That example appends the string &quot;this is great&quot; to the &quot;comments&quot; array of each post in the input (where the input is an object with a field &quot;posts&quot; which is an array of posts).</p>
<p>When jq encounters an assignment like ´a = b´, it records the &quot;path&quot; taken to select a part of the input document while executing a. This path is then used to find which part of the input to change while executing the assignment. Any filter may be used on the left-hand side of an equals - whichever paths it selects from the input will be where the assignment is performed.</p>
<p>This is a very powerful operation. Suppose we wanted to add a comment to blog posts, using the same &quot;blog&quot; input above. This time, we only want to comment on the posts written by &quot;stedolan&quot;. We can find those posts using the &quot;select&quot; function described earlier:</p>
<dl> 
 
<dd> <pre>.posts[] | select(.author == &quot;stedolan&quot;)</pre> </dd> 
 

</dl>
<p>The paths provided by this operation point to each of the posts that &quot;stedolan&quot; wrote, and we can comment on each of them in the same way that we did before:</p>
<dl> 
 
<dd> <pre>(.posts[] | select(.author == &quot;stedolan&quot;) | .comments) |=
    . + [&quot;terrible.&quot;]</pre> </dd> 
 

</dl> <h2>COMMENTS</h2>
<p>You can write comments in your jq filters using <b>#</b>.</p>
<p>A <b>#</b> character (not part of a string) starts a comment. All characters from <b>#</b> to the end of the line are ignored.</p>
<p>If the end of the line is preceded by an odd number of backslash characters, the following line is also considered part of the comment and is ignored.</p>
<p>For example, the following code outputs <b>[1,3,4,7]</b></p>
<dl> 
 
<dd> <pre>[
  1,
  # foo \
  2,
  # bar \\
  3,
  4, # baz \\\
  5, \
  6,
  7
  # comment \
    comment \
    comment
]</pre> </dd> 
 

</dl>
<p>Backslash continuing the comment on the next line can be useful when writing the &quot;shebang&quot; for a jq script:</p>
<dl> 
 
<dd> <pre>#!/bin/sh --
# total - Output the sum of the given arguments (or stdin)
# usage: total [numbers...]
# \
exec jq --args -MRnf -- &quot;$0&quot; &quot;$@&quot;
$ARGS.positional |
reduce (
  if . == []
    then inputs
    else .[]
  end |
  . as $dot |
  try tonumber catch false |
  if not or isnan then
    @json &quot;total: Invalid number \($dot).\n&quot; | halt_error(1)
  end
) as $n (0; . + $n)</pre> </dd> 
 

</dl>
<p>The <b>exec</b> line is considered a comment by jq, so it is ignored. But it is not ignored by <b>sh</b>, since in <b>sh</b> a backslash at the end of the line does not continue the comment. With this trick, when the script is invoked as <b>total 1 2</b>, <b>/bin/sh -- /path/to/total 1 2</b> will be run, and <b>sh</b> will then run <b>exec jq --args -MRnf -- /path/to/total 1 2</b> replacing itself with a <b>jq</b> interpreter invoked with the specified options (<b>-M</b>, <b>-R</b>, <b>-n</b>, <b>--args</b>), that evaluates the current file (<b>$0</b>), with the arguments (<b>$@</b>) that were passed to <b>sh</b>.</p> <h2>MODULES</h2>
<p>jq has a library/module system. Modules are files whose names end in <b>.jq</b>.</p>
<p>Modules imported by a program are searched for in a default search path (see below). The <b>import</b> and <b>include</b> directives allow the importer to alter this path.</p>
<p>Paths in the search path are subject to various substitutions.</p>
<p>For paths starting with <b>~/</b>, the user´s home directory is substituted for <b>~</b>.</p>
<p>For paths starting with <b>$ORIGIN/</b>, the directory where the jq executable is located is substituted for <b>$ORIGIN</b>.</p>
<p>For paths starting with <b>./</b> or paths that are <b>.</b>, the path of the including file is substituted for <b>.</b>. For top-level programs given on the command-line, the current directory is used.</p>
<p>Import directives can optionally specify a search path to which the default is appended.</p>
<p>The default search path is the search path given to the <b>-L</b> command-line option, else <b>[&quot;~/.jq&quot;, &quot;$ORIGIN/../lib/jq&quot;, &quot;$ORIGIN/../lib&quot;]</b>.</p>
<p>Null and empty string path elements terminate search path processing.</p>
<p>A dependency with relative path <b>foo/bar</b> would be searched for in <b>foo/bar.jq</b> and <b>foo/bar/bar.jq</b> in the given search path. This is intended to allow modules to be placed in a directory along with, for example, version control files, README files, and so on, but also to allow for single-file modules.</p>
<p>Consecutive components with the same name are not allowed to avoid ambiguities (e.g., <b>foo/foo</b>).</p>
<p>For example, with <b>-L$HOME/.jq</b> a module <b>foo</b> can be found in <b>$HOME/.jq/foo.jq</b> and <b>$HOME/.jq/foo/foo.jq</b>.</p>
<p>If <b>.jq</b> exists in the user´s home directory, and is a file (not a directory), it is automatically sourced into the main program.</p> <h3>import RelativePathString as NAME [&lt;metadata&gt;];</h3>
<p>Imports a module found at the given path relative to a directory in a search path. A <b>.jq</b> suffix will be added to the relative path string. The module´s symbols are prefixed with <b>NAME::</b>.</p>
<p>The optional metadata must be a constant jq expression. It should be an object with keys like <b>homepage</b> and so on. At this time jq only uses the <b>search</b> key/value of the metadata. The metadata is also made available to users via the <b>modulemeta</b> builtin.</p>
<p>The <b>search</b> key in the metadata, if present, should have a string or array value (array of strings); this is the search path to be prefixed to the top-level search path.</p> <h3>include RelativePathString [&lt;metadata&gt;];</h3>
<p>Imports a module found at the given path relative to a directory in a search path as if it were included in place. A <b>.jq</b> suffix will be added to the relative path string. The module´s symbols are imported into the caller´s namespace as if the module´s content had been included directly.</p>
<p>The optional metadata must be a constant jq expression. It should be an object with keys like <b>homepage</b> and so on. At this time jq only uses the <b>search</b> key/value of the metadata. The metadata is also made available to users via the <b>modulemeta</b> builtin.</p> <h3>import RelativePathString as $NAME [&lt;metadata&gt;];</h3>
<p>Imports a JSON file found at the given path relative to a directory in a search path. A <b>.json</b> suffix will be added to the relative path string. The file´s data will be available as <b>$NAME::NAME</b>.</p>
<p>The optional metadata must be a constant jq expression. It should be an object with keys like <b>homepage</b> and so on. At this time jq only uses the <b>search</b> key/value of the metadata. The metadata is also made available to users via the <b>modulemeta</b> builtin.</p>
<p>The <b>search</b> key in the metadata, if present, should have a string or array value (array of strings); this is the search path to be prefixed to the top-level search path.</p> <h3>module &lt;metadata&gt;;</h3>
<p>This directive is entirely optional. It´s not required for proper operation. It serves only the purpose of providing metadata that can be read with the <b>modulemeta</b> builtin.</p>
<p>The metadata must be a constant jq expression. It should be an object with keys like <b>homepage</b>. At this time jq doesn´t use this metadata, but it is made available to users via the <b>modulemeta</b> builtin.</p> <h3>modulemeta</h3>
<p>Takes a module name as input and outputs the module´s metadata as an object, with the module´s imports (including metadata) as an array value for the <b>deps</b> key and the module´s defined functions as an array value for the <b>defs</b> key.</p>
<p>Programs can use this to query a module´s metadata, which they could then use to, for example, search for, download, and install missing dependencies.</p> <h2>COLORS</h2>
<p>To configure alternative colors just set the <b>JQ_COLORS</b> environment variable to colon-delimited list of partial terminal escape sequences like <b>&quot;1;31&quot;</b>, in this order:</p>
<ul> <li>color for <b>null</b></li> <li>color for <b>false</b></li> <li>color for <b>true</b></li> <li>color for numbers</li> <li>color for strings</li> <li>color for arrays</li> <li>color for objects</li> <li>color for object keys</li>
</ul>
<dl> 
 

</dl>
<p>The default color scheme is the same as setting <b>JQ_COLORS=&quot;0;90:0;39:0;39:0;39:0;32:1;39:1;39:1;34&quot;</b>.</p>
<p>This is not a manual for VT100/ANSI escapes. However, each of these color specifications should consist of two numbers separated by a semi-colon, where the first number is one of these:</p>
<ul> <li>1 (bright)</li> <li>2 (dim)</li> <li>4 (underscore)</li> <li>5 (blink)</li> <li>7 (reverse)</li> <li>8 (hidden)</li>
</ul>
<dl> 
 

</dl>
<p>and the second is one of these:</p>
<ul> <li>30 (black)</li> <li>31 (red)</li> <li>32 (green)</li> <li>33 (yellow)</li> <li>34 (blue)</li> <li>35 (magenta)</li> <li>36 (cyan)</li> <li>37 (white)</li>
</ul>
<dl> 
 

</dl> <h2>BUGS</h2>
<p>Presumably. Report them or discuss them at:</p>
<dl> 
 
<dd> <pre>https://github.com/jqlang/jq/issues</pre> </dd> 
 

</dl> <h2>AUTHOR</h2>
<p>Stephen Dolan <b>&lt;mu@netsoc.tcd.ie&gt;</b></p>
