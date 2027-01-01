---
title: "Stdlib.Scanf(3)"
name: "stdlib-scanf"
section: "3"
letter: "s"
url: "/docs/linux/man/3-stdlib-scanf/"
description: "Stdlib.Scanf – no description"
---

<p>Stdlib.Scanf – no description</p> <h2>Module</h2>
<p>Module Stdlib.Scanf</p> <h2>Documentation</h2>
<p>Module <b>Scanf</b> <br/> : <b>(module Stdlib__Scanf)</b></p>

 <h3>Introduction</h3> <h3>Functional input with format strings</h3>
<p>The module <b>Scanf</b> provides formatted input functions or scanners.</p>
<p>The formatted input functions can read from any kind of input, including strings, files, or anything that can return characters. The more general source of characters is named a formatted input channel (or scanning buffer) and has type <b>Scanf.Scanning.in_channel</b> . The more general formatted input function reads from any scanning buffer and is named <b>bscanf</b> .</p>
<p>Generally speaking, the formatted input functions have 3 arguments:</p>
<p>-the first argument is a source of characters for the input,</p>
<p>-the second argument is a format string that specifies the values to read,</p>
<p>-the third argument is a receiver function that is applied to the values read.</p>
<p>Hence, a typical call to the formatted input function <b>Scanf.bscanf</b> is <b>bscanf ic fmt f</b> , where:</p>

<p>- <b>ic</b> is a source of characters (typically a formatted input channel with type <b>Scanf.Scanning.in_channel</b> ),</p>

<p>- <b>fmt</b> is a format string (the same format strings as those used to print material with module <b>Printf</b> or <b>Format</b> ),</p>

<p>- <b>f</b> is a function that has as many arguments as the number of values to read in the input according to <b>fmt</b> .</p>
 <h3>A simple example</h3>
<p>As suggested above, the expression <b>bscanf ic &quot;%d&quot; f</b> reads a decimal integer <b>n</b> from the source of characters <b>ic</b> and returns <b>f n</b> .</p>
<p>For instance,</p>

<p>-if we use <b>stdin</b> as the source of characters ( <b>Scanf.Scanning.stdin</b> is the predefined formatted input channel that reads from standard input),</p>

<p>-if we define the receiver <b>f</b> as <b>let f x = x + 1</b> ,</p>
<p>then <b>bscanf Scanning.stdin &quot;%d&quot; f</b> reads an integer <b>n</b> from the standard input and returns <b>f n</b> (that is <b>n + 1</b> ). Thus, if we evaluate <b>bscanf stdin &quot;%d&quot; f</b> , and then enter <b>41</b> at the keyboard, the result we get is <b>42</b> .</p> <h3>Formatted input as a functional feature</h3>
<p>The OCaml scanning facility is reminiscent of the corresponding C feature. However, it is also largely different, simpler, and yet more powerful: the formatted input functions are higher-order functionals and the parameter passing mechanism is just the regular function application not the variable assignment based mechanism which is typical for formatted input in imperative languages; the OCaml format strings also feature useful additions to easily define complex tokens; as expected within a functional programming language, the formatted input functions also support polymorphism, in particular arbitrary interaction with polymorphic user-defined scanners. Furthermore, the OCaml formatted input facility is fully type-checked at compile time.</p>
<p>Unsynchronized accesses</p>
<p>Unsynchronized accesses to a <b>Scanf.Scanning.in_channel</b> may lead to an invalid <b>Scanf.Scanning.in_channel</b> state. Thus, concurrent accesses to <b>Scanf.Scanning.in_channel</b> s must be synchronized (for instance with a <b>Mutex.t</b> ).</p> <h3>Formatted input channel</h3>
<p><i>module Scanning :</i> <b>sig end</b></p>

 <h3>Type of formatted input functions</h3>
<p><i>type</i> <b>('a, 'b, 'c, 'd)</b> <i>scanner</i> = <b>('a, Scanning.in_channel, 'b, 'c, 'a -&gt; 'd, 'd) format6 -&gt; 'c</b></p>

<p>The type of formatted input scanners: <b>('a, 'b, 'c, 'd) scanner</b> is the type of a formatted input function that reads from some formatted input channel according to some format string; more precisely, if <b>scan</b> is some formatted input function, then <b>scan</b> <br/> ic fmt f applies <b>f</b> to all the arguments specified by format string <b>fmt</b> , when <b>scan</b> has read those arguments from the <b>Scanf.Scanning.in_channel</b> formatted input channel <b>ic</b> .</p>
<p>For instance, the <b>Scanf.scanf</b> function below has type <b>('a, 'b, 'c, 'd) scanner</b> , since it is a formatted input function that reads from <b>Scanf.Scanning.stdin</b> : <b>scanf fmt f</b> applies <b>f</b> to the arguments specified by <b>fmt</b> , reading those arguments from <b>stdin</b> as expected.</p>
<p>If the format <b>fmt</b> has some <b>%r</b> indications, the corresponding formatted input functions must be provided before receiver function <b>f</b> . For instance, if <b>read_elem</b> is an input function for values of type <b>t</b> , then <b>bscanf ic &quot;%r;&quot; read_elem f</b> reads a value <b>v</b> of type <b>t</b> followed by a <b>';'</b> character, and returns <b>f v</b> .</p>

<p><b>Since</b> 3.10</p>

<p><i>type</i> <b>('a, 'b, 'c, 'd)</b> <i>scanner_opt</i> = <b>('a, Scanning.in_channel, 'b, 'c, 'a -&gt; 'd option, 'd) format6 -&gt;</b> <b>'c</b></p>

<p><i>exception Scan_failure</i> <b>of</b> <b>string</b></p>

<p>When the input can not be read according to the format string specification, formatted input functions typically raise exception <b>Scan_failure</b> .</p>

 <h3>The general formatted input function</h3>
<p><i>val bscanf</i> : <b>Scanning.in_channel -&gt; ('a, 'b, 'c, 'd) scanner</b></p>

<p><b>bscanf ic fmt r1 ... rN f</b> reads characters from the <b>Scanf.Scanning.in_channel</b> formatted input channel <b>ic</b> and converts them to values according to format string <b>fmt</b> . As a final step, receiver function <b>f</b> is applied to the values read and gives the result of the <b>bscanf</b> call.</p>
<p>For instance, if <b>f</b> is the function <b>fun s i -&gt; i + 1</b> , then <b>Scanf.sscanf &quot;x = 1&quot; &quot;%s = %i&quot; f</b> returns <b>2</b> .</p>
<p>Arguments <b>r1</b> to <b>rN</b> are user-defined input functions that read the argument corresponding to the <b>%r</b> conversions specified in the format string.</p>
<p><i>val bscanf_opt</i> : <b>Scanning.in_channel -&gt; ('a, 'b, 'c, 'd) scanner_opt</b></p>
<p>Same as <b>Scanf.bscanf</b> , but returns <b>None</b> in case of scanning failure.</p>

<p><b>Since</b> 5.0</p>

 <h3>Format string description</h3>
<p>The format string is a character string which contains three types of objects:</p>
<p>-plain characters, which are simply matched with the characters of the input (with a special case for space and line feed, see <b>Scanf.space</b> ),</p>
<p>-conversion specifications, each of which causes reading and conversion of one argument for the function <b>f</b> (see <b>Scanf.conversion</b> ),</p>
<p>-scanning indications to specify boundaries of tokens (see scanning <b>Scanf.indication</b> ).</p>
 <h3>The space character in format strings</h3>
<p>As mentioned above, a plain character in the format string is just matched with the next character of the input; however, two characters are special exceptions to this rule: the space character ( <b>' '</b> or ASCII code 32) and the line feed character ( <b>'\n'</b> or ASCII code 10). A space does not match a single space character, but any amount of 'whitespace' in the input. More precisely, a space inside the format string matches any number of tab, space, line feed and carriage return characters. Similarly, a line feed character in the format string matches either a single line feed or a carriage return followed by a line feed.</p>
<p>Matching any amount of whitespace, a space in the format string also matches no amount of whitespace at all; hence, the call <b>bscanf ib</b> <br/> &quot;Price = %d $&quot; (fun p -&gt; p) succeeds and returns <b>1</b> when reading an input with various whitespace in it, such as <b>Price = 1 $</b> , <b>Price = 1 $</b> , or even <b>Price=1$</b> .</p> <h3>Conversion specifications in format strings</h3>
<p>Conversion specifications consist in the <b>%</b> character, followed by an optional flag, an optional field width, and followed by one or two conversion characters.</p>
<p>The conversion characters and their meanings are:</p>

<p>- <b>d</b> : reads an optionally signed decimal integer ( <b>0-9</b> +).</p>
<p>- <b>i</b> : reads an optionally signed integer (usual input conventions for decimal ( <b>0-9</b> +), hexadecimal ( <b>0x[0-9a-f]+</b> and <b>0X[0-9A-F]+</b> ), octal ( <b>0o[0-7]+</b> ), and binary ( <b>0b[0-1]+</b> ) notations are understood).</p>
<p>- <b>u</b> : reads an unsigned decimal integer.</p>
<p>- <b>x</b> or <b>X</b> : reads an unsigned hexadecimal integer ( <b>[0-9a-fA-F]+</b> ).</p>
<p>- <b>o</b> : reads an unsigned octal integer ( <b>[0-7]+</b> ).</p>
<p>- <b>s</b> : reads a string argument that spreads as much as possible, until the following bounding condition holds:</p>
<p>-a whitespace has been found (see <b>Scanf.space</b> ),</p>
<p>-a scanning indication (see scanning <b>Scanf.indication</b> ) has been encountered,</p>
<p>-the end-of-input has been reached.</p>
<p>Hence, this conversion always succeeds: it returns an empty string if the bounding condition holds when the scan begins.</p>
<p>- <b>S</b> : reads a delimited string argument (delimiters and special escaped characters follow the lexical conventions of OCaml).</p>
<p>- <b>c</b> : reads a single character. To test the current input character without reading it, specify a null field width, i.e. use specification <b>%0c</b> . Raise <b>Invalid_argument</b> , if the field width specification is greater than 1.</p>
<p>- <b>C</b> : reads a single delimited character (delimiters and special escaped characters follow the lexical conventions of OCaml).</p>
<p>- <b>f</b> , <b>e</b> , <b>E</b> , <b>g</b> , <b>G</b> : reads an optionally signed floating-point number in decimal notation, in the style <b>dddd.ddd</b> <br/> e/E+-dd .</p>
<p>- <b>h</b> , <b>H</b> : reads an optionally signed floating-point number in hexadecimal notation.</p>
<p>- <b>F</b> : reads a floating point number according to the lexical conventions of OCaml (hence the decimal point is mandatory if the exponent part is not mentioned).</p>
<p>- <b>B</b> : reads a boolean argument ( <b>true</b> or <b>false</b> ).</p>
<p>- <b>b</b> : reads a boolean argument (for backward compatibility; do not use in new programs).</p>
<p>- <b>ld</b> , <b>li</b> , <b>lu</b> , <b>lx</b> , <b>lX</b> , <b>lo</b> : reads an <b>int32</b> argument to the format specified by the second letter for regular integers.</p>
<p>- <b>nd</b> , <b>ni</b> , <b>nu</b> , <b>nx</b> , <b>nX</b> , <b>no</b> : reads a <b>nativeint</b> argument to the format specified by the second letter for regular integers.</p>
<p>- <b>Ld</b> , <b>Li</b> , <b>Lu</b> , <b>Lx</b> , <b>LX</b> , <b>Lo</b> : reads an <b>int64</b> argument to the format specified by the second letter for regular integers.</p>
<p>- <b>[ range ]</b> : reads characters that matches one of the characters mentioned in the range of characters <b>range</b> (or not mentioned in it, if the range starts with <b>^</b> ). Reads a <b>string</b> that can be empty, if the next input character does not match the range. The set of characters from <b>c1</b> to <b>c2</b> (inclusively) is denoted by <b>c1-c2</b> . Hence, <b>%[0-9]</b> returns a string representing a decimal number or an empty string if no decimal digit is found; similarly, <b>%[0-9a-f]</b> returns a string of hexadecimal digits. If a closing bracket appears in a range, it must occur as the first character of the range (or just after the <b>^</b> in case of range negation); hence <b>[]]</b> matches a <b>]</b> character and <b>[^]]</b> matches any character that is not <b>]</b> . Use <b>%%</b> and <b>%@</b> to include a <b>%</b> or a <b>@</b> in a range.</p>
<p>- <b>r</b> : user-defined reader. Takes the next <b>ri</b> formatted input function and applies it to the scanning buffer <b>ib</b> to read the next argument. The input function <b>ri</b> must therefore have type <b>Scanning.in_channel -&gt; 'a</b> and the argument read has type <b>'a</b> .</p>
<p>- <b>{ fmt %}</b> : reads a format string argument. The format string read must have the same type as the format string specification <b>fmt</b> . For instance, <b>&quot;%{ %i %}&quot;</b> reads any format string that can read a value of type <b>int</b> ; hence, if <b>s</b> is the string <b>&quot;fmt:\&quot;number is %u\&quot;&quot;</b> , then <b>Scanf.sscanf s &quot;fmt: %{%i%}&quot;</b> succeeds and returns the format string <b>&quot;number is %u&quot;</b> .</p>
<p>- <b>( fmt %)</b> : scanning sub-format substitution. Reads a format string <b>rf</b> in the input, then goes on scanning with <b>rf</b> instead of scanning with <b>fmt</b> . The format string <b>rf</b> must have the same type as the format string specification <b>fmt</b> that it replaces. For instance, <b>&quot;%( %i %)&quot;</b> reads any format string that can read a value of type <b>int</b> . The conversion returns the format string read <b>rf</b> , and then a value read using <b>rf</b> . Hence, if <b>s</b> is the string <b>&quot;\&quot;%4d\&quot;1234.00&quot;</b> , then <b>Scanf.sscanf s &quot;%(%i%)&quot; (fun fmt i -&gt; fmt, i)</b> evaluates to <b>(&quot;%4d&quot;, 1234)</b> . This behaviour is not mere format substitution, since the conversion returns the format string read as additional argument. If you need pure format substitution, use special flag <b>_</b> to discard the extraneous argument: conversion <b>%_( fmt %)</b> reads a format string <b>rf</b> and then behaves the same as format string <b>rf</b> . Hence, if <b>s</b> is the string <b>&quot;\&quot;%4d\&quot;1234.00&quot;</b> , then <b>Scanf.sscanf s &quot;%_(%i%)&quot;</b> is simply equivalent to <b>Scanf.sscanf &quot;1234.00&quot; &quot;%4d&quot;</b> .</p>
<p>- <b>l</b> : returns the number of lines read so far.</p>
<p>- <b>n</b> : returns the number of characters read so far.</p>
<p>- <b>N</b> or <b>L</b> : returns the number of tokens read so far.</p>
<p>- <b>!</b> : matches the end of input condition.</p>
<p>- <b>%</b> : matches one <b>%</b> character in the input.</p>
<p>- <b>@</b> : matches one <b>@</b> character in the input.</p>
<p>- <b>,</b> : does nothing.</p>
<p>Following the <b>%</b> character that introduces a conversion, there may be the special flag <b>_</b> : the conversion that follows occurs as usual, but the resulting value is discarded. For instance, if <b>f</b> is the function <b>fun i -&gt; i + 1</b> , and <b>s</b> is the string <b>&quot;x = 1&quot;</b> , then <b>Scanf.sscanf s &quot;%_s = %i&quot; f</b> returns <b>2</b> .</p>
<p>The field width is composed of an optional integer literal indicating the maximal width of the token to read. For instance, <b>%6d</b> reads an integer, having at most 6 decimal digits; <b>%4f</b> reads a float with at most 4 characters; and <b>%8[\000-\255]</b> returns the next 8 characters (or all the characters still available, if fewer than 8 characters are available in the input).</p>
<p>Notes:</p>

<p>-as mentioned above, a <b>%s</b> conversion always succeeds, even if there is nothing to read in the input: in this case, it simply returns <b>&quot;&quot;</b> .</p>

<p>-in addition to the relevant digits, <b>'_'</b> characters may appear inside numbers (this is reminiscent to the usual OCaml lexical conventions). If stricter scanning is desired, use the range conversion facility instead of the number conversions.</p>

<p>-the <b>scanf</b> facility is not intended for heavy duty lexical analysis and parsing. If it appears not expressive enough for your needs, several alternative exists: regular expressions (module <b>Str</b> ), stream parsers, <b>ocamllex</b> -generated lexers, <b>ocamlyacc</b> -generated parsers.</p>
 <h3>Scanning indications in format strings</h3>
<p>Scanning indications appear just after the string conversions <b>%s</b> and <b>%[ range ]</b> to delimit the end of the token. A scanning indication is introduced by a <b>@</b> character, followed by some plain character <b>c</b> . It means that the string token should end just before the next matching <b>c</b> (which is skipped). If no <b>c</b> character is encountered, the string token spreads as much as possible. For instance, <b>&quot;%s@\t&quot;</b> reads a string up to the next tab character or to the end of input. If a <b>@</b> character appears anywhere else in the format string, it is treated as a plain character.</p>
<p>Note:</p>

<p>-As usual in format strings, <b>%</b> and <b>@</b> characters must be escaped using <b>%%</b> and <b>%@</b> ; this rule still holds within range specifications and scanning indications. For instance, format <b>&quot;%s@%%&quot;</b> reads a string up to the next <b>%</b> character, and format <b>&quot;%s@%@&quot;</b> reads a string up to the next <b>@</b> .</p>
<p>-The scanning indications introduce slight differences in the syntax of <b>Scanf</b> format strings, compared to those used for the <b>Printf</b> module. However, the scanning indications are similar to those used in the <b>Format</b> module; hence, when producing formatted text to be scanned by <b>Scanf.bscanf</b> , it is wise to use printing functions from the <b>Format</b> module (or, if you need to use functions from <b>Printf</b> , banish or carefully double check the format strings that contain <b>'@'</b> characters).</p>
 <h3>Exceptions during scanning</h3>
<p>Scanners may raise the following exceptions when the input cannot be read according to the format string:</p>

<p>-Raise <b>Scanf.Scan_failure</b> if the input does not match the format.</p>

<p>-Raise <b>Failure</b> if a conversion to a number is not possible.</p>

<p>-Raise <b>End_of_file</b> if the end of input is encountered while some more characters are needed to read the current conversion specification.</p>

<p>-Raise <b>Invalid_argument</b> if the format string is invalid.</p>
<p>Note:</p>

<p>-as a consequence, scanning a <b>%s</b> conversion never raises exception <b>End_of_file</b> : if the end of input is reached the conversion succeeds and simply returns the characters read so far, or <b>&quot;&quot;</b> if none were ever read.</p>
 <h3>Specialised formatted input functions</h3>
<p><i>val sscanf</i> : <b>string -&gt; ('a, 'b, 'c, 'd) scanner</b></p>
<p>Same as <b>Scanf.bscanf</b> , but reads from the given string.</p>

<p><i>val sscanf_opt</i> : <b>string -&gt; ('a, 'b, 'c, 'd) scanner_opt</b></p>
<p>Same as <b>Scanf.sscanf</b> , but returns <b>None</b> in case of scanning failure.</p>

<p><b>Since</b> 5.0</p>

<p><i>val scanf</i> : <b>('a, 'b, 'c, 'd) scanner</b></p>
<p>Same as <b>Scanf.bscanf</b> , but reads from the predefined formatted input channel <b>Scanf.Scanning.stdin</b> that is connected to <b>stdin</b> .</p>

<p><i>val scanf_opt</i> : <b>('a, 'b, 'c, 'd) scanner_opt</b></p>
<p>Same as <b>Scanf.scanf</b> , but returns <b>None</b> in case of scanning failure.</p>

<p><b>Since</b> 5.0</p>

<p><i>val kscanf</i> : <b>Scanning.in_channel -&gt;</b> <b>(Scanning.in_channel -&gt; exn -&gt; 'd) -&gt; ('a, 'b, 'c, 'd) scanner</b></p>
<p>Same as <b>Scanf.bscanf</b> , but takes an additional function argument <b>ef</b> that is called in case of error: if the scanning process or some conversion fails, the scanning function aborts and calls the error handling function <b>ef</b> with the formatted input channel and the exception that aborted the scanning process as arguments.</p>

<p><i>val ksscanf</i> : <b>string -&gt;</b> <b>(Scanning.in_channel -&gt; exn -&gt; 'd) -&gt; ('a, 'b, 'c, 'd) scanner</b></p>
<p>Same as <b>Scanf.kscanf</b> but reads from the given string.</p>

<p><b>Since</b> 4.02</p>

 <h3>Reading format strings from input</h3>
<p><i>val bscanf_format</i> : <b>Scanning.in_channel -&gt;</b> <b>('a, 'b, 'c, 'd, 'e, 'f) format6 -&gt;</b> <b>(('a, 'b, 'c, 'd, 'e, 'f) format6 -&gt; 'g) -&gt; 'g</b></p>

<p><b>bscanf_format ic fmt f</b> reads a format string token from the formatted input channel <b>ic</b> , according to the given format string <b>fmt</b> , and applies <b>f</b> to the resulting format string value.</p>

<p><b>Since</b> 3.09</p>

<p><b>Raises Scan_failure</b> if the format string value read does not have the same type as <b>fmt</b> .</p>

<p><i>val sscanf_format</i> : <b>string -&gt;</b> <b>('a, 'b, 'c, 'd, 'e, 'f) format6 -&gt;</b> <b>(('a, 'b, 'c, 'd, 'e, 'f) format6 -&gt; 'g) -&gt; 'g</b></p>
<p>Same as <b>Scanf.bscanf_format</b> , but reads from the given string.</p>

<p><b>Since</b> 3.09</p>

<p><i>val format_from_string</i> : <b>string -&gt;</b> <b>('a, 'b, 'c, 'd, 'e, 'f) format6 -&gt;</b> <b>('a, 'b, 'c, 'd, 'e, 'f) format6</b></p>

<p><b>format_from_string s fmt</b> converts a string argument to a format string, according to the given format string <b>fmt</b> .</p>

<p><b>Since</b> 3.10</p>

<p><b>Raises Scan_failure</b> if <b>s</b> , considered as a format string, does not have the same type as <b>fmt</b> .</p>

<p><i>val unescaped</i> : <b>string -&gt; string</b></p>

<p><b>unescaped s</b> return a copy of <b>s</b> with escape sequences (according to the lexical conventions of OCaml) replaced by their corresponding special characters. More precisely, <b>Scanf.unescaped</b> has the following property: for all string <b>s</b> , <b>Scanf.unescaped (String.escaped s) = s</b> .</p>
<p>Always return a copy of the argument, even if there is no escape sequence in the argument.</p>

<p><b>Since</b> 4.00</p>

<p><b>Raises Scan_failure</b> if <b>s</b> is not properly escaped (i.e. <b>s</b> has invalid escape sequences or special characters that are not properly escaped). For instance, <b>Scanf.unescaped &quot;\&quot;&quot;</b> will fail.</p>
