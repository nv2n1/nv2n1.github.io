---
title: "meson.build(5)"
name: "meson-build"
section: "5"
letter: "m"
url: "/docs/linux/man/5-meson-build/"
description: "meson.build – a build system dsl"
---

<p>meson.build – a build system dsl</p> <h2>DESCRIPTION</h2>
<p>The meson dsl is a dynamically typed language, similar to other interpreted languages like python and ruby. All objects are immutable. Functions cannot be defined, only built-in functions are available.</p>

<ul> <li><b>STRUCTURE</b> - overview of source and project layout</li> <li><b>TYPES</b> - information on all primitive types</li> <li><b>SYNTAX</b> - description of syntax and keywords</li>
</ul> <h2>STRUCTURE</h2>
<p>All meson projects must have a file called `meson.build` at the project root. This is the root build file. This file must have a call to the `project()` function as its first statement. Additional `meson.build` files may reside in any subdirectories of the project. These build files are then executed with the `subdir()` function.</p> <h2>TYPES</h2>
<p>The meson build system dsl contains most of the common types that would be expected:</p>

<ul> <li>booleans (written as `true` and `false`)</li> <li>integers</li> <li>strings</li> <li>arrays</li> <li>dictionaries</li>
</ul> <h3>Booleans</h3>
<p>Booleans are either `true` or `false`.</p>
<p><b>OPERATORS</b></p>
<ul> <li>`and` - logical and</li> <li>`or` - logical or</li> <li>`not` - logical and</li>
</ul> <h3>Integers</h3>
<p>You can specify an integer literal using decimal, hexadecimal, octal, and binary.</p>
 <pre>int_1 = 1
int_42 = 42
int_255 = 0xFF
int_493 = 0o755
int_1365 = 0b10101010101</pre> <p>All common arithmetic operations are implemented for integers: addition, subtraction, division, multiplication, and modulo.</p>
<p><b>OPERATORS</b></p>
<ul> <li>`*` - multiplication</li> <li>`/` - integer division</li> <li>`%` - modulo (remainder)</li> <li>`+` - addition</li> <li>`-` - subtraction</li> <li>`==` - equal to</li> <li>`!=` - not equal to</li> <li>`&lt;` - less than</li> <li>`&gt;` - greater than</li> <li>`&lt;=` - less than or equal to</li> <li>`&gt;=` - greater than or equal to</li>
</ul> <h3>Strings</h3>
<p>Strings in Meson are declared with single quotes. `` is the escape character.</p>
<p>The full list of escape sequences is:</p>

<ul> <li>`\` Backslash</li> <li>`'` Single quote</li> <li>`a` Bell</li> <li>`b` Backspace</li> <li>`f` Formfeed</li> <li>`n` Newline</li> <li>`r` Carriage Return</li> <li>`t` Horizontal Tab</li> <li>`v` Vertical Tab</li> <li>`ooo` Character with octal value ooo, up to 3 digits long</li> <li>`xhh` Character with hex value hh</li> <li>`uxxxx` Character with 16-bit hex value xxxx</li> <li>`Uxxxxxxxx` Character with 32-bit hex value xxxxxxxx</li> <li>`N{name}` Character named name in Unicode database</li>
</ul>
<p>Multi-line strings are surrounded by 3 consecutive quotes. These are raw strings that do not support the escape sequences listed above.</p>
<p>Format strings are expressed by a placing leading `f` before the first opening quote. Inside of a format string, sequences of the form `@[a-z_]+@` will be substituted with the value of the matching variable. This variable can be of type bool, int, or str.</p>
 <pre>name = 'Alice'
# prints &quot;Hello Alice&quot;
message(f'Hello @name@')</pre> <p><b>OPERATORS</b></p>
<ul> <li>`+` - concatenate two strings</li> <li>`/` - concatenate two strings as if `join_paths()` was called</li> <li>`[int]` - access the character at index</li> <li>`&lt;str&gt; in &lt;str&gt;` - check if str is a substring</li> <li>`&lt;str&gt; not in &lt;str&gt;` - check if str is not a substring</li> <li>`==` - equal to</li> <li>`!=` - not equal to</li>
</ul> <h3>Arrays</h3>
<p>Arrays are delimited by brackets. An array can contain an arbitrary number of objects of any type.</p>
<p><b>OPERATORS</b></p>
<ul> <li>`+` - If the rhs operand is an array, it will be joined to the lhs array. If it is a scalar, it will be appended to the lhs array.</li> <li>`[int]` - access the object at index</li> <li>`&lt;any&gt; in &lt;array&gt;` - check if object is in `array`</li> <li>`&lt;any&gt; not in &lt;array&gt;` - check if object is not in `array`</li> <li>`==` - equal to</li> <li>`!=` - not equal to</li>
</ul> <h3>Dictionaries</h3>
<p>Dictionaries are delimited by curly braces. A dictionary can contain an arbitrary number of key: value pairs. Keys are required to be strings, but values can be objects of any type. Dictionaries are immutable and do not have a guaranteed order.</p>
<p><b>OPERATORS</b></p>
<ul> <li>`+` - merge two dictionaries. In case of a conflicting key, the value from the rhs dictionary will be taken.</li> <li>`[str]` - access the object with key `key`</li> <li>`&lt;str&gt; in &lt;dict&gt;` - check if key is in `dict`</li> <li>`&lt;str&gt; not in &lt;dict&gt;` - check if key is not in `dict`</li> <li>`==` - equal to</li> <li>`!=` - not equal to</li>
</ul> <h2>SYNTAX</h2>
<p>A meson build file is composed of statements, which are terminated by newlines. Other than the statement-terminating newline, white space has no syntactic meaning.</p> <h3>Comments</h3>
<p>A comment starts with the `#` character and extends until the end of the line.</p> <h3>Variables</h3>
<p>A variable can contain a value of any type, and does not need to be predeclared.</p>
 <pre>var1 = 'hello'
var2 = 102</pre> <p>One important difference in how variables work in the dsl is that all objects are immutable. When you see an operation which appears like a mutation, actually a new object is created and assigned to the name.</p>
 <pre>var1 = [1, 2, 3]
var2 = var1
var2 += [4]
# var2 is now [1, 2, 3, 4]
# var1 is still [1, 2, 3]</pre> <h3>Function and method calls</h3>
<p>Builtin functions are called by their name followed by parenthesis containing optional, comma-separated arguments. Arguments are either positional or keyword. Keyword arguments are expressed using the keyword without quotes, followed by a colon.</p>
 <pre>foo()
foo('bar')
foo('bar', baz: true)</pre> <p>Method calls are expressed by a `.` followed by the same function call syntax as above.</p>
 <pre>foo.bar()
foo.bar('baz', qux: false)</pre> <p>For a complete list of functions and methods, please see `meson-reference(3)`.</p> <h3>If statements</h3>
<p>Start an if statement with the `if` keyword followed by a boolean expression. Further conditions can be expressed using the `elif` keyword followed by a boolean expression. The `else` keyword can be used to handle the case when no conditions are matched. An if statement is terminated with the `endif` keyword.</p>
 <pre>if conditon1
	...
elif condition2
	...
else condition3
	...
endif</pre> <h3>Foreach statements</h3>
<p>To loop over values in an iterable, use the `foreach` keyword followed by a comma separated list of names to assign the values of the iterable to, a colon, and an iterable expression. Only arrays and dictionaries are iterable. A foreach statement is terminated with the `endforeach` keyword.</p>
<p>Arrays have one value to assign to.</p>
 <pre>foreach value : array
	foo(value)
endforeach</pre> <p>Dictionaries have one two values to assign to.</p>
 <pre>foreach key, value : dictionary
	foo(key)
	bar(value)
endforeach</pre> <p>Inside a `foreach` block you may use the `break` and `continue` keywords. `break` exits the loop immediately. `continue` skips the rest of the current iteration.</p> <h2>SEE ALSO</h2>
<p>meson-reference(3) <a href="/docs/linux/man/1-meson/">meson</a>(1) muon(1)</p>
