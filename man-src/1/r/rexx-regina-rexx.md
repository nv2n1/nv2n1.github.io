---
title: "rexx-regina-rexx(1)"
name: "rexx-regina-rexx"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rexx-regina-rexx/"
description: "regina – The Regina Rexx Interpreter"
---

<p>regina - The Regina Rexx Interpreter</p> <h2>Syntax</h2>
<p><b>regina</b> [ <i>options</i> ] [ <i>script</i> [ <i>scriptparams</i> ]]</p>
<p><b>rexx</b> [ <i>options</i> ] [ <i>script</i> [ <i>scriptparams</i> ]]</p> <h2>Description</h2>
<p><b>regina</b> will read the file named as <i>script</i> and will assume the contents of that file to be a Rexx program and will interpret that program. Any parameters following <i>script</i> will be interpreted as the parameters to the Rexx program. If <i>script</i> is not specified, or is specified as `-', the Rexx program to interpret will be read from standard input, and interpretation will start when the whole program has been read.</p>
<p>The <b>regina</b> executable supports the use of external function packages written to the SAA API, and loaded with the <b>RxFuncAdd</b> BIF.</p>
<p>The <b>rexx</b> executable does <b>not</b> support the use of external function packages written to the SAA API, but executes slightly faster than the <b>regina</b> executable.</p>
 <h2>Options</h2>
<dl> 
<dt>-tx</dt> 
<dd>Sets tracing of the program to the option(s); &quot;x&quot; specified. Any <b>TRACE</b> commands in the program will be ignored. If you want to run your program with tracing set to &quot;Intermediate&quot;, you can use the option <b>-ti.</b> If only <b>-t</b> is specified, &quot;All&quot; is the trace mode set. Multiple tracing options can be specified. eg. To specify &quot;intermediate&quot;, &quot;interactive&quot; tracing, specify <b>-ti -t?.</b>  </dd> 
<dt>-i</dt> 
<dd>Starts Regina in interactive mode. No script will be executed.  </dd> 
<dt>-v</dt> 
<dd>Displays Regina version and exits.  </dd> 
<dt>-a</dt> 
<dd>Changes the way that arguments passed on the command line are made available to the called Rexx program. With this switch each parameter on the command line is available as a separate argument, rather then the normal behaviour of only making the combined command line arguments available as one internal argument.  </dd> 
<dt>-l[locale]</dt> 
<dd>Allows the user to specify the <i>locale</i> to be used. Normally this switch is specified without the optional <i>locale string which uses the system's locale.</i>  </dd> 
<dt>-p</dt> 
<dd>Relevant only on Win32 platforms. Results in a `Press ENTER key to exit...' prompt to be displayed at the end of execution. This is useful when a Rexx program is run from Windows Explorer.  </dd> 
<dt>-r</dt> 
<dd>Runs a Rexx program is a restricted mode where any no changes to the external environment are allowed. Writing to files, loading external function packages, and running external commands are prohibited.  </dd> 
<dt>-ooptions</dt> 
<dd>Allows Regina OPTIONS to be passed to the Rexx program. The value of <i>options</i> is in the same format as the OPTIONS instruction.  </dd> 
<dt>-c</dt> 
<dd><i>Compiles</i> the specified <i>script</i> to a tokenised image and writes the image to an output file which is the the only other parameter allowed to be supplied.  </dd> 
<dt>-e</dt> 
<dd>Executes the specified <i>script</i> as a tokenised image. All other switches above are allowed. The tokenised image is not allowed to be supplied via stdin.   </dd>
</dl> <h2>Built-ins</h2>
<p>Below is a list of all the standard built-in functions in Rexx. For a more complete description of each function, see the documentation accompanying Regina.</p>

<dl> 
<dt>ABBREV(long,short[,length])</dt> 
<dd>Returns `1' or 0', depending on whether <i>short</i> is an abbreviation of <i>long</i> , or at least <i>length</i> characters.  </dd> 
<dt>ABS(number)</dt> 
<dd>Returns the absolute value of <i>number.</i>  </dd> 
<dt>ADDRESS()</dt> 
<dd>Returns the name of the current environment.  </dd> 
<dt>ARG([argno[,option]])</dt> 
<dd>Without parameters, it returns the number of parameters. If only `argno' is specified, it must be a number, and that parameter is returned. `Option' can be `E', `N' or `O', and then either `0' or `1' is returned, depending on whether the numbered parameter existed or was omitted. The option `N' is the same as not specifying an option.  </dd> 
<dt>B2X(binstring)</dt> 
<dd>Converts the binary string `binstring' to a hex string.  </dd> 
<dt>BITAND(string1[,[string2][,padchar]])</dt> 
<dd>Returns a string which is the bitwise AND of its two first parameters. The shorter string is padded with `padchar'.  </dd> 
<dt>BITOR(string1[,[string2][,padchar]])</dt> 
<dd>Like `BITAND' but uses logical OR.  </dd> 
<dt>BITXOR(string1[,[string2][,padchar]])</dt> 
<dd>Like `BITAND' but uses logical XOR.  </dd> 
<dt>C2D(string[,length])</dt> 
<dd>Converts the character string `string' to a decimal number. `Length' specifies the number of characters in `string' to convert.  </dd> 
<dt>C2X(string)</dt> 
<dd>Converts the character string `string' to a hex string.  </dd> 
<dt>CENTER(string,length[,padchar])</dt> 
 
<dt>CENTRE(string,length[,padchar])</dt> 
<dd>Centers `string' in a string of `length' characters, using `padchar' for padding, if necessary.  </dd> 
<dt>CHARIN([streamid][,[start][,length]])</dt> 
<dd>Read `length' (default is 1) characters from an input stream (default is the standard input stream), optionally starting at position `start' (default is the current read position).  </dd> 
<dt>CHANGESTR(string1,string,string2)</dt> 
<dd>Changes all occurrences of `string1' in the string `string' to `string2'.  </dd> 
<dt>CHAROUT([streamid][,[string][,start]])</dt> 
<dd>Writes `stream' to an output stream (default is the standard output stream), starting at position `start' (default is the current write position).  </dd> 
<dt>CHARS([streamid])</dt> 
<dd>Returns the number of characters left in the input stream (default is the standard input stream).  </dd> 
<dt>COMPARE(string1,string2[,padchar])</dt> 
<dd>Returns `0' or `1', depending on whether the two strings are equal. The shorter string is padded with `padchar', or space if padchar is omitted.  </dd> 
<dt>CONDITION([option])</dt> 
<dd>Performs various operations on streams, see other documentation.  </dd> 
<dt>COPIES(string,copies)</dt> 
<dd>Returns `copies' copies of the string `string'.  </dd> 
<dt>COUNTSTR(string1,string)</dt> 
<dd>Returns the number of occurrences of `string1' in the string `string'.  </dd> 
<dt>DATATYPE(string[,option])</dt> 
<dd>Returns the datatype of `string': `NUM' if it is a number, `LIT' if it is as valid literal that does not have a variable value, `VAR' if it is a variable, and `BAD' otherwise. If `option' is specified, it must be one of these four, and then `0' or `1' is returned, depending on whether `string' is of the named type.  </dd> 
<dt>DATE([option-out,[date,[option-in]]])</dt> 
<dd>Returns the date, in various formats, which can be Base, Century, Days, European, Month, Normal, Ordered, Standard, USA, UnixTime, or Weekday. Can also be used to convert a date `date' from one format `option-in' to another; `option-out'.  </dd> 
<dt>DELSTR(string,start[,length])</dt> 
<dd>Deletes the substring of `string' starting at position `start' and having a length of `length' (default is the rest of the string).  </dd> 
<dt>DELWORD(string,start[,length])</dt> 
<dd>Deletes `length' words (default is the rest of the string) from `string', starting at word number `start'  </dd> 
<dt>DIGITS()</dt> 
<dd>Returns the current setting of NUMERIC DIGITS.  </dd> 
<dt>D2C(integer[,length])</dt> 
<dd>Converts the decimal number `integer' to a character string of length `length'.  </dd> 
<dt>D2X(integer[,length])</dt> 
<dd>Converts the decimal number `integer' to a hex string of length `length'.  </dd> 
<dt>ERRORTEXT(errno)</dt> 
<dd>Returns the error text associated with error number `errno'. `errno' can specify a sub-error number in the format n.n. eg. 40.1  </dd> 
<dt>FORM()</dt> 
<dd>Returns the current setting of NUMERIC FORM.  </dd> 
<dt>FORMAT(number[,[before][,[after][,[expp][,[expt]]]]])</dt> 
<dd>Formats `number' into a string having `before' digits before and `after' digits after the decimal point. The `expp' and `expt' governs how and when to use exponential form.  </dd> 
<dt>FUZZ()</dt> 
<dd>Returns the current setting of NUMERIC FUZZ.  </dd> 
<dt>INSERT(string1,string2[,position[,length[,padchar]]])</dt> 
<dd>Inserts `string1' into `string2' at position `position' and with a length of `length'.  </dd> 
<dt>LASTPOS(needle,haystack[,start])</dt> 
<dd>Seeks for `needle' in `haystack', from the end towards the start.  </dd> 
<dt>LEFT(string,length[,padchar])</dt> 
<dd>Returns the `length' leftmost characters in `string'  </dd> 
<dt>LENGTH(string)</dt> 
<dd>Returns the number of characters in `string'.  </dd> 
<dt>LINEIN([streamid][,[line][,count]])</dt> 
<dd>Reads a line from an input stream (default is the standard input stream), optionally starting at `line'. If `count' is zero, no reading is performed (only repositioning).  </dd> 
<dt>LINEOUT([streamid][,[string][,line]])</dt> 
<dd>Writes the line `string' to an output stream (default is the standard output stream, optionally starting at `line'.  </dd> 
<dt>LINES([streamid])</dt> 
<dd>Returns the number of complete lines left in an input stream.  </dd> 
<dt>MAX(number1[,number2]...)</dt> 
<dd>Returns the maximum of its parameters.  </dd> 
<dt>MIN(number[,number]...)</dt> 
<dd>Returns the minimum of its parameters.  </dd> 
<dt>OVERLAY(string1,string2[,[start][,[length][,padchar]]])</dt> 
<dd>Overwrites `string2' with contents of `string1'.  </dd> 
<dt>POS(needle,haystack[,start])</dt> 
<dd>Seeks for first occurrence of `needle' in `haystack'.  </dd> 
<dt>QUEUED()</dt> 
<dd>Returns the number of lines in the external data queue (stack).  </dd> 
<dt>RANDOM(max)</dt> 
 
<dt>RANDOM([min][,[max][,seed]])</dt> 
<dd> <p>Returns a random number in the range `min' to `max' (default is 0 and 100000).</p>  </dd> 
<dt>REVERSE(string)</dt> 
<dd>Reverses the order of the characters in `string'.  </dd> 
<dt>RIGHT(string,length[,padchar])</dt> 
<dd>Returns the `length' rightmost characters in `string'.  </dd> 
<dt>rxfuncadd(external,library,internal)</dt> 
<dd>Loads an external function called; `internal' residing in the `library' shared library. `external' is the name of the function as known to the interpreter.  </dd> 
<dt>SIGN(number)</dt> 
<dd>Returns `-1', `0', or `1', depending on the sign of `number'.  </dd> 
<dt>SOURCELINE([lineno])</dt> 
<dd>Returns the number of lines in the source for the current script, or the line specified by `lineno'.  </dd> 
<dt>SPACE(string[,[length][,padchar]])</dt> 
<dd>Transform any sequence of spaces in `string' into exactly `length' spaces, and strips off leading and trailing spaces.  </dd> 
<dt>STREAM(streamid[,option[,command]])</dt> 
<dd>Returns information about a stream, valid options are `Command', `Description', and `State'. See other documentation for more information.  </dd> 
<dt>STRIP(string[,[option][,char]])</dt> 
<dd>Strips leading and trailing `char's off `string'. `Option' can be Leading, Trailing, or Both.  </dd> 
<dt>SUBSTR(string,start[,[length][,padchar]])</dt> 
<dd>Returns the substring of `string' starting at `start' and having length `length'.  </dd> 
<dt>SUBWORD(string,start[,length])</dt> 
<dd>Returns a subsequence of `length' words from `string' starting at `start'.  </dd> 
<dt>SYMBOL(name)</dt> 
<dd>Test whether `name' is a numbol, variable, literal.  </dd> 
<dt>TIME([option-out,[time,[option-in]]])</dt> 
<dd>Returns the time, options are Civil, Elapsed, Hours, Long, Minutes, Normal, Reset, and Seconds. Can also be used to convert a time `time' from one format `option-in' to another; `option-out'.  </dd> 
<dt>TRACE([setting])</dt> 
<dd>Returns the current trace setting, and optionally sets a new one.  </dd> 
<dt>TRANSLATE(string[,[tableout][,[tablein][,padchar]]])</dt> 
<dd>Translates characters in `string' from `tablein' to `tableout'.  </dd> 
<dt>TRUNC(number[,length])</dt> 
<dd>Truncates `number' to `length' decimals.  </dd> 
<dt>VALUE(symbol[,[value],[pool]])</dt> 
<dd>Returns the value of `symbol', optionally setting it to `value' afterwards.  </dd> 
<dt>VERIFY(string,ref[,[option][,start]])</dt> 
<dd>Verifies that `strings' consists of characters from `ref', and returns the first character that does not match. `Option' can be Match or Nomatch.  </dd> 
<dt>WORD(string,wordno)</dt> 
<dd>Returns word number `wordno' in `string'.  </dd> 
<dt>WORDINDEX(string,wordno)</dt> 
<dd>Returns the character position of word nun  </dd> 
<dt>WORDLENGTH(string,wordno)</dt> 
<dd>Returns the length of word number `wordno' in `string'.  </dd> 
<dt>WORDPOS(phrase,string[,start])</dt> 
<dd>Returns the word position of the start of `phrase' in `string'.  </dd> 
<dt>WORDS(string)</dt> 
<dd>Returns the number of words in `string'.  </dd> 
<dt>XRANGE([start][,end])</dt> 
<dd>Returns in alphabetic order all the characters in the character set from the character `start' to the character `end'.  </dd> 
<dt>X2B(hexstring)</dt> 
<dd>Converts the hex string `hexstring' to a binary string.  </dd> 
<dt>X2C(hexstring)</dt> 
<dd>Converts the hex string `hexstring' to a character string.  </dd> 
<dt>X2D(hexstring[,length])</dt> 
<dd>Converts the `length' rightmost characters of the hex string `hexstring' to a decimal number.    </dd>
</dl> <h2>Copyright</h2>
<p>The Regina Rexx interpreter is distributed under the GNU Library General Public License, see the file `COPYING-LIB' in the source code distribution.</p>
 <h2>Author</h2>
<p>Anders Christensen, University of Trondheim, Norway &lt;anders@pvv.unit.no&gt;.</p>
 <h2>Maintainer</h2>
<p>Changes to Regina since 0.07a, Mark Hessling &lt;mark (at) rexx.org&gt; with significant assistance from Florian Grosse-Coosmann.</p>
 <h2>See Also</h2>
<p>There are several good reference books on Rexx. The most famous is &quot;The Rexx Language&quot; by Mike Cowlishaw. Visit https://www.rexxla.org (The Rexx Language Association) for any Rexx related information.</p>
