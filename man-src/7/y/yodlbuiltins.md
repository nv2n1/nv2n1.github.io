---
title: "yodlbuiltins(7)"
name: "yodlbuiltins"
section: "7"
letter: "y"
url: "/docs/linux/man/7-yodlbuiltins/"
description: "yodlbuiltins – Builtins for the Yodl converters"
---

<p>yodlbuiltins – Builtins for the Yodl converters</p> <h2>SYNOPSIS</h2>
<pre><code>This manual page lists the standard builtins of the Yodl package.</code></pre><h2>DESCRIPTION</h2>
<p>The following list shows the builtins defined by the Yodl converters define and which can be used in Yodl documents. Refer to the Yodl user guide, distributed with the Yodl package, for a full description.</p>
<p>The following list shows all builtins of the package in alphabetical order.</p>
<dl> 
<dt>`Yodl’s builtin commands’</dt> 
<dd>As mentioned previously, YODL’s input consists of text and of commands. YODL supports a number of built-in commands which may either be used in a YODL document, or which can be used to create a macro package.</dd> 
 
<dd>Don’t despair if you find that the description of this section is too technical. Exactly for this reason, YODL supports the macro packages to make the life of a documentation writer easier. E.g., see chapter `[MACROPACKAGE]’ that describes a macro package for YODL.</dd> 
 
<dd>Most built-in functions and macros expand the information they receive the way they receive the information. I.e., the information itself is only evaluated by the time it is eventually inserted into an output medium (usually a file). However, some builtin functions <i>evaluate</i> their argument(s) once the argument is processed. They are:</dd> 
<dt>o</dt> 
<dd>The `ERROR’ built-in function (see section `[ERROR]’);</dd> 
<dt>o</dt> 
<dd>The `EVAL’ built-in function (see section `[EVAL]’);</dd> 
<dt>o</dt> 
<dd>The `FPUTS’ built-in function (see section `[FPUTS]’);</dd> 
<dt>o</dt> 
<dd>The `INTERNALINDEX’ built-in function (see section `[INTERNALINDEX]’);</dd> 
<dt>o</dt> 
<dd>The `PUSHSUBST’ built-in function (see section `[PUSHSUBST]’);</dd> 
<dt>o</dt> 
<dd>The `TYPEOUT’ built-in function (see section `[TYPEOUT]’);</dd> 
<dt>o</dt> 
<dd>The `UPPERCASE’ built-in function (see section `[UPPERCASE]’);</dd> 
<dt>o</dt> 
<dd>The `WARNING’ built-in function (see section `[WARNING]’);</dd> 
<dt>o</dt> 
<dd>The `XXSUBST’ internal use only built-in function; All other built-in functions will <i>not</i> evaluate their arguments. See the mentioned functions for details, and in particular `EVAL()’ for a description of this evaluation process.</dd> 
<dt>`ADDTOCOUNTER’</dt> 
<dd>The `ADDTOCOUNTER’ function adds a given value to a counter. It expects two arguments: the counter name, and an additive expression defining the value to add. The counter must be previously created with `DEFINECOUNTER’.</dd> 
 
<dd>The additive expression may not contain blank spaces and may use + and - operators, its operands may either be integral numeric values or names of (defined) counters. The resulting value can be negative; in that case, a value is subtracted from the destination counter.</dd> 
 
<dd>For example, if `one’ and `two’ are counters, then <pre>    ADDTOCOUNTER(one)(-two)\//    subtracts two’s value from one
    ADDTOCOUNTER(one)(two+two)\// adds 2 x two’s value to one
        </pre>  </dd> 
 
<dd>See further section `[COUNTERS]’.</dd> 
<dt>`ADDTOSYMBOL’</dt> 
<dd>Since Yodl version 2.00 symbols can be manipulated. To add text to an existing symbol the builtin `ADDTOSYMBOL’ is available. It expects two parameter lists: the symbol’s name, and the text to add to the symbol. The symbol must have been created earlier using DEFINECOUNTER (see section `[DEFINECOUNTER]’). The macro’s second argument is not evaluated while `ADDTOSYMBOL’ is processed. Therefore, it is easy to add the text of another symbol or the expansion of a macro to a symbol value. E.g., <pre>    ADDTOSYMBOL(one)(SYMBOLVALUE(two)XXnl())
        </pre> This adds the text of symbol `two’, followed by a new line, to the contents of symbol `one’ only when symbol `one’ is evaluated, not when `ADDTOSYMBOL’ is evaluated.</dd> 
 
<dd>Example: <pre>    ADDTOSYMBOL(LOCATION)(this is appended to LOCATION)
        </pre>  </dd> 
<dt>`ATEXIT’</dt> 
<dd>`ATEXIT’ expects one argument. The argument is appended to the output file. Note that this text is subject to character table translations etc..</dd> 
 
<dd>An example using this function is the following. A document in the LaTeX typesetting language requires `\end{document}’ to occur at the end of the document. To automatically append this string to the output file, the following specification can be used: <pre>    ATEXIT(NOEXPAND(\end{document}))
        </pre> Several `ATEXIT’ lists can be defined. They are appended to the output file in the <b>reverse</b> order of specification; i.e., the first `ATEXIT’ list is appended to the output file last. That means that in general the `ATEXIT’ text should be specified when a `matching’ starting command is sent to the output file; as in: <pre>    COMMENT(Start the LaTeX document.)
    NOEXPAND(\begin{document})
    
    COMMENT(Ensure its proper ending.)
    ATEXIT(NOEXPAND(\end{document}))
        </pre>  </dd> 
<dt>`CHAR’</dt> 
<dd>The command `CHAR’ takes one argument, a number or a character, and outputs its corresponding ASCII character to the final output file. This command is built for `emergency situations’, where you need to typeset a character despite the fact that it may be redefined in the current character table (for a discussion of character tables, see `[CHARTABLES]’). Also, the `CHAR’ function can be used to circumvent Yodl’s requirement that open- and close-parentheses must match.</dd> 
 
<dd>The following arguments may be specified with `CHAR’ (attempted in this order):</dd> 
<dt>o</dt> 
<dd>A decimal number indicating the number of the character in the ascii-table (for example `CHAR’`(41)’);</dd> 
<dt>o</dt> 
<dd>A plain, single character (for example `CHAR’`(#)’).  </dd> 
 
<dd>So, when you’re sure that you want to send a printable character that is not a closing parenthesis to the output file, you can use the form `CHAR’`(c)’, `c’ being the character (as in, `CHAR’`(;)’). To send a non-printable character or a closing parenthesis to the output file, look up the ASCII number of the character, and supply that number as argument to the `CHAR’ command.</dd> 
 
<dd>Example: The following two statements send an `A’ to the output file. <pre>    CHAR(65)
    CHAR(A)
        </pre> The following statement sends a closing parenthesis: <pre>    CHAR(41)
        </pre> Another way to send a string to the output file without expansion by character tables or by macro interpretation, is by using the function `NOTRANS’ (see section `[NOTRANS]’). If you want to send a string to the output <b>without</b> macro interpretation, but <b>with</b> character table translation, use `NOEXPAND’ (see section `[NOEXPAND]’).</dd> 
<dt>`CHDIR’</dt> 
<dd>The command `CHDIR’ takes one argument, a directory to change to. This command is implemented to simplify the working with `includefile’ (see `includefile’ in `yodlmacros(7)’). As a demonstration, consider the following fragment: <pre>    includefile(subdir/onefile)
    includefile(subdir/anotherfile)
    includefile(subdir/yetanotherfile)
        </pre> This fragment can be changed to: <pre>    CHDIR(subdir)
    includefile(onefile)
    includefile(anotherfile)
    includefile(yetanotherfile)
    CHDIR(..)
        </pre> The current directory, as given to `CHDIR’, only affects how `includefile’ searches for its files.</dd> 
 
<dd>Note that this example assumes that the current working directory is a member of Yodl’s include-path specification (cf., Yodl’s `--include’ option).</dd> 
<dt>`COMMENT’</dt> 
<dd>The `COMMENT’ function defines one parameter list. The text that is passed as argument is treated as comment. I.e., it is ignored; it is not copied to the final output file.</dd> 
 
<dd>As an alternative to (short) `COMMENT’ the triplet `\’`//’ can be used. It starts `end of line’ comment, ignoring all characters on a line starting at `\’`//’ up to the first non-blank character encountered on the next line. If the next line’s first non-blank characters are `\’`//’, then that begins another end of line comment, which will therefore also be skipped.</dd> 
 
<dd>To actually write `\’`//’ or, using the current font: \// in a yodl-converted document, write, e.g., `tt(\)tt(//)’ or, using the current font: nop(/)// in a yodl-source file, and write `\CHAR’`(/)/’ in `verb’ sections.</dd> 
 
<dd>Example: <pre>    Hello world\// producess Hello world, skipping the rest
        \// this line is completely ignored
       s\// at this point Hello worlds has been produced.
        </pre>  </dd> 
<dt>`COUNTERVALUE’</dt> 
<dd>`COUNTERVALUE’s’ argument expands to the value of a counter. Its single argument must contain the name of a counter. The counter must have been created earlier using the builtin `DEFINECOUNTER’. <br/> Example: <pre>    The counter has value COUNTERVALUE(MYCOUNTER).
        </pre> See also section `[COUNTERS]’.</dd> 
<dt>`DECWSLEVEL’</dt> 
<dd>`DECWSLEVEL’ requires one (empty) argument. It reduces the current white-space level. The white-space level typically is used in files that only define Yodl macros. When no output should be generated while processing these files, the white-space level can be used to check for this. If the white-space level exceeds zero, a warning is generated if the file produces non-whitespace output. The builtin function `DECWSLEVEL’ is used to reduce the whitespace level following a previous call of `INCWSLEVEL’.</dd> 
 
<dd>Once the white space level exceeds zero, no output will be generated. White space, therefore effectively is ignored. The white space level cannot be reduced to negative values. A warning is issued if that would have happened if it were allowed.</dd> 
 
<dd>Example: <pre>    INCWSLEVEL()
    DEFINESYMBOL(....)
    DEFINEMACRO(...)(...)(...)
    DECWSLEVEL()
        </pre> Without the `INCWSLEVEL’ and `DECWSLEVEL’, calls, the above definition would generate four empty lines to the output stream.</dd> 
 
<dd>The `INCWSLEVEL’ and `DECWSLEVEL’ calls may be nested. The best approach is to put an `INCWSLEVEL’ at the first line of a macro-defining Yodl-file, and a matching `DECWSLEVEL’ call at the very last line.</dd> 
<dt>`DEFINECHARTABLE’</dt> 
<dd>`DEFINECHARTABLE’ is used to define a character translation table. The function expects two parameterlists, containing the name of the character table and character table translations on separate lines. These character table translations are of the form <pre>    character = quoted-string
        </pre> Here, character is always a value within single quotes. It may be a single character, an octal character value or a hexadecimal character value. The single character may be prefixed by a \-character (e.g., `’\\’’). The octal character value must start with a backslash, followed by three octal digits (e.g., `’\045’’. The hexadecimal character value starts with `0x’, followed by two hexadecimal characters. E.g., `’0xbe’’. The double quoted string may contain anything (but the string must be on one line), possibly containing escape-sequences as well: in the double quoted string the standard <b>C</b> escape sequences `\a’ (alert), `\b’ (beep), `\f’ (formfeed), `\n’ (newline), `\r’ (carriage return), `\t’ (tab), and `\v’ (vertical tab) are recognized and automatically converted to their special meanings. Starting with Yodl 2.14.0 octal and hexadecimal constants may also be used. E.g., character `Y’ may also be specified using the octal value `\131’ or the hexadecimal value `\x59’. Any other character following a backslash character (`\’) defines itself: `\\’ represents a single backslash character.</dd> 
 
<dd>Example: <pre>    DEFINECHARTABLE(demotable)(
        ’&amp;’     = &quot;&amp;amp;&quot;
        ’\\’    = &quot;\\backslash&quot;
        ’\045’  = &quot;oct(45)&quot;
        ’0xa4’  = &quot;hex(a4)&quot;
    )
        </pre> The builtin function `DEFINECHARTABLE’ does not <i>activate</i> the table. The table is merely defined. To activate the character translation table, use `USECHARTABLE’. The discussion of character tables is postponed to section `[CHARTABLES]’.</dd> 
<dt>`DEFINECOUNTER’</dt> 
<dd>`DEFINECOUNTER’ creates a new counter. This builtin function expects two arguments: the name of the counter and an additive expression whose value is used to initialize the counter.</dd> 
 
<dd>The additive expression may not contain blank spaces and may use + and - operators, its operands may either be integral numeric values or names of (defined) counters. The resulting value can be negative; in that case, a value is subtracted from the destination counter.</dd> 
 
<dd>Examples: <pre>    DEFINECOUNTER(year)(1950)
    DEFINECOUNTER(nTimes)(year+12)\// initializes nTimes to 1962
        </pre>  </dd> 
 
<dd>See also section `[COUNTERS]’ and the `USECOUNTER’ and `ADDTOCOUNTER’ builtin functions.</dd> 
<dt>`DEFINEMACRO’</dt> 
<dd>`DEFINEMACRO’ is used to define new macros. This function expects three arguments:</dd> 
<dt>o</dt> 
<dd>An identifier, being the name of the macro to define. This identifier may only consist of uppercase or lowercase characters. Note that it can <i>not</i> contain numbers, nor underscore characters.</dd> 
<dt>o</dt> 
<dd>A number, stating the number of arguments that the macro will require once it’s used. The number must be in the range 0 to 61.</dd> 
<dt>o</dt> 
<dd>The text that the macro expands to, once used. This text may contain the strings `ARG’<i>x</i>, <i>x</i> being 1, 2, etc.. At these places the arguments to the macro are pasted in. The numbers that identify the arguments are 1 to 9, then A to Z and finally a to z. This gives a range of 61 expandable arguments, which is enough for all real-life applications. For example, the following fragment defines a macro `bookref’, which can be used to typeset a reference to a book. It requires three arguments; say, an author, a title and the name of a publisher: <pre>    DEFINEMACRO(bookref)(3)(
        Author(s):           ARG1
        Book title:          ARG2
        Published by:        ARG3
    )
        </pre> Such a macro could be used as follows: <pre>    bookref(Sobotta/Becher)
           (Atlas der Anatomie des Menschen)
           (Urban und Schwarzenberg, Berlin, 1972)
        </pre> When called, it would produce the following output: <pre>        Author(s):           Sobotta/Becher
        Book title:          Atlas der Anatomie des Menschen
        Published by:        Urban und Schwarzenberg, Berlin, 1972
        </pre> While applying a macro, the values of the three arguments are pasted to the places where `ARG1’, `ARG2’ etc. occur in the definition.</dd> 
 
<dd>Note the following when defining new macros:</dd> 
<dt>o</dt> 
<dd>The argument containing the name of the new macro, `(bookref)’ in the above example, must occur right after `DEFINEMACRO’. No spaces are allowed in between. Space characters and newlines may however occur following this first argument.</dd> 
 
<dd>This behavior of the `yodl’ program is similar to the usage of the defined macro: the author information must, enclosed in parentheses, follow right after the `bookref’ identifier. I implemented this feature to improve the distinguishing between macros and real text. E.g., a macro `me’ might be defined, but the text <pre>    I like me (but so do you)
        </pre> still is simple text; the macro `me’ only is activated when a parenthesis immediately follows it.</dd> 
<dt>o</dt> 
<dd>Be careful when placing newlines or spaces in the definition of a new macro. E.g., the definition, as given: <pre>    DEFINEMACRO(bookref)(3)(
        Author(s):           ARG1
        Book title:          ARG2
        Published by:        ARG3
    )
        </pre> introduces extra newlines at the beginning and ending of the macro, which are copied to the output each time the macro is used. The extra newline occurs, of course, right before the sequence `Author(s):’ and following the evaluation of `ARG3’. A simple backslash character at the end of the `DEFINEMACRO’ line would prevent the insertion of extra newline characters: <pre>    DEFINEMACRO(bookref)(3)(\ 
        Author(s):           ARG1
        Book title:          ARG2
        Published by:        ARG3
    )
        </pre>  </dd> 
<dt>o</dt> 
<dd>Note that when a macro is used which requires no arguments at all, one empty argument still must be specified. E.g., my macro package (see chapter `[MACROPACKAGE]’) defines a macro `it’ that starts a bullet item in a list. The macro takes no arguments, but still must be typed as `it()’.</dd> 
 
<dd>This behavior is consistent: it helps distinguish which identifiers are macros and which are simple text.</dd> 
<dt>o</dt> 
<dd>Macro arguments may evaluate to text. When a \ is appended to the macro-argument, or in the default input handling within a non-zero white-space level (see section `[INCWSLEVEL]’) this may invalidate a subsequent macro call. E.g., the macro <pre>    DEFINEMACRO(oops)(1)(
        ARG1
        XXnl()
    )
        </pre> when called as `oops(hello world)’, produces the output: <pre>    hello worldXXnl()
        </pre> To prevent this gluing to arguments to subsequent macros, a single `+’ should be prepended to the macro call: <pre>    DEFINEMACRO(oops)(1)(
        ARG1
        +XXnl()
    )
        </pre> See also section `[PLUSIDENT]’ obout the `+identifier’-sequence.</dd> 
<dt>o</dt> 
<dd>Note the preferred layout of macro definitions and macro calls. Adhere to this form, to prevent drowning in too many parentheses. In particular:</dd> 
<dt>o</dt> 
<dd>Put all elements of the macro definition on one line, except for the macro-expansion itself. Each expansion element should be on a line by itself.</dd> 
<dt>o</dt> 
<dd>When calling macros put the macro’s arguments underneath each other. If the macrolists themselves contain macro-calls, put each call again on a line of its own, indenting one tab-position beyond the location of the opening parenthesis of the argument.</dd> 
<dt>o</dt> 
<dd>No continnuation backslashes are required between arguments.</dd> 
<dt>o</dt> 
<dd>With complex calls, indent just the arguments, and put the parentheses in their required of logical locations. Example of a complex call: <pre>        complex(
            first(
                ARG1
            )(
                ARG2
                +XXnl()
            )
            ARG3
            +nop()
            ARG4
            +XXnl()
        )
            </pre> </dd> 
<dt>o</dt> 
<dd>Macro expansion proceeds as follows:</dd> 
<dt>o</dt> 
<dd>The arguments are read from the input</dd> 
<dt>o</dt> 
<dd>The contents of the arguments then replace their `ARGx’ references in the macro’s definition (in some exceptional cases, clearly indicated as such when applicable, the arguments themselves are evaluated first, and then these evaluated arguments are used as replacements for their corresponding `ARGx’ references).</dd> 
<dt>o</dt> 
<dd>The now modified macro is read by Yodl’s lexical scanner. This may result in yet another macro expansion, which will then be evaluated recursively.</dd> 
<dt>o</dt> 
<dd>Eventually, all expansion is completed (well, should complete, since Yodl doesn’t test for eternal recursion) and scanning of the input continues beyond the original macro call. For example, assume we have the following two macros: <pre>    DEFINEMACRO(First)(1)( 
        Hello ARG1 
        +XXnl() 
    )
    DEFINEMACRO(Second)(1)( 
        First(ARG1) 
        First(ARG1) 
    )
        </pre> and the following call is issued: <pre>    Second(Yodl)
        </pre> then the following happens:</dd> 
<dt>o</dt> 
<dd>`Second(Yodl)’ is read as encountered.</dd> 
<dt>o</dt> 
<dd>`ARG1’ in `Second’ is replaced by YODL, and the resulting macro body is sent to the lexical scanner for evaluation: It will see: <pre>    First(Yodl)First(Yodl)
        </pre> </dd> 
<dt>o</dt> 
<dd>The first call to `First()’ is now evaluated. This puts (after replacing `ARG1’ by YODL) the following on the scanner’s input: <pre>    Hello Yodl+XXnl()First(Yodl)
        </pre> </dd> 
<dt>o</dt> 
<dd>`Hello Yodl’ contains no macro call, so it is written to the output stream. Remains: <pre>    +XXnl()First(Yodl)
        </pre> </dd> 
<dt>o</dt> 
<dd>Assume `XXnl()’ merely contains a newline (represented by `\n’, here), so `+XXnl()’ is now replaced by `\n’. This results in the following input for the lexical scanner: <pre>    \nFirst(Yodl)
        </pre> </dd> 
<dt>o</dt> 
<dd>The `\n’ is now written to the output stream, and the scanner sees: <pre>    First(Yodl)
        </pre> </dd> 
<dt>o</dt> 
<dd>The second call to `First()’ is now evaluated. This puts the following on the scanner’s input: <pre>    Hello Yodl+XXnl()
        </pre> </dd> 
<dt>o</dt> 
<dd>`Hello Yodl’ is written to the output stream. Remains: <pre>    +XXnl()
        </pre> </dd> 
<dt>o</dt> 
<dd>`+XXnl()’ is now replaced by `\n’. The lexical scanner sees: <pre>    \n
        </pre> </dd> 
<dt>o</dt> 
<dd>The newline is printed and we’re done.  </dd> 
<dt>`DEFINESYMBOL’</dt> 
<dd>`DEFINESYMBOL’ expects two arguments. An identifier, which is the name of the symbol to define, and the textual value of the symbol. If the second argument is empty, the symbol is defined, but has an empty value.</dd> 
 
<dd>The earlier interpretation of a Yodl symbol as a logical flag can still be used, but allowing it to obtain textual values greatly simplifies various Yodl macros.</dd> 
 
<dd>Example: <pre>    DEFINESYMBOL(Yodl)(Your own document language)
    DEFINESYMBOL(Options)()
        </pre>  </dd> 
<dt>`DELETECHARTABLE’</dt> 
<dd>`DELETECHARTABLE’ removes a definition of a character table that was defined by `DEFINECHARTABLE’. This function expects one argument: the name of the character table remove.</dd> 
 
<dd>It’s an error to attempt to delete a character table that is currently in use or to attempt to delete a non-existing character table.</dd> 
 
<dd>Example: <pre>    DELETECHARTABLE(mytable)
        </pre>  </dd> 
<dt>`DELETECOUNTER’</dt> 
<dd>`DELETECOUNTER’ removes a definition of a counter that was defined by `DEFINECOUNTER’. This function expects one argument: the name of the counter to remove.</dd> 
 
<dd>If the counter does not exist, a warning is issued. It is not considered an error to try to delete a counter that has not been defined earlier.</dd> 
 
<dd>Example: <pre>    DELETECOUNTER(mycounter)
        </pre>  </dd> 
<dt>`DELETEMACRO’</dt> 
<dd>`DELETEMACRO’ removes a definition of a macro that was defined by `DEFINEMACRO’. This function takes one argument: the macro name to remove.</dd> 
 
<dd>There is no error condition (except for syntax errors): when no macro with a matching name was previously defined, no action is taken.</dd> 
 
<dd>For example, the safe way to define a macro is by first undefining it. This ensures that possible previous definitions are removed first:</dd> 
 
<dd>Example: <pre>DELETEMACRO(mymacro)
        </pre>  </dd> 
<dt>`DELETENOUSERMACRO’</dt> 
<dd>`DELETENOUSERMACRO’ removes a `nousermacro’ definition. The function expects one argument: the name of the `nousermacro’ identifier to be removed from the nousermacro-set.</dd> 
 
<dd>There is no error condition (except for syntax errors): when the identifier wasn’t stored as a `nousermacro’ no action is taken.</dd> 
 
<dd>Example: <pre>DELETENOUSERMACRO(mymacro)
        </pre>  </dd> 
<dt>`DELETESYMBOL’</dt> 
<dd>`DELETESYMBOL’ removes the definition of a symbol variable. It expects one argument, holding the name of the variable to deleted.</dd> 
 
<dd>This macro has no error condition (except for syntax errors): the symbol in question may be previously defined, but that is not necessary.</dd> 
 
<dd>Example: <pre>    DELETESYMBOL(Options)
        </pre>  </dd> 
<dt>`ERROR’</dt> 
<dd>The `ERROR’ function takes one argument: text to display to the standard error stream. The current input file and line number are also displayed. After displaying the text, the `yodl’ program aborts with an exit status of 1.</dd> 
 
<dd>The text passed to the function is expanded first. See the example.</dd> 
 
<dd>The `ERROR’ function is an example of a function that evaluates its argument itself.</dd> 
 
<dd>This command can be used, e.g., in a macro package when an incorrect macro is expanded. In my macro package (see chapter `[MACROPACKAGE]’) the `ERROR’ function is used when the sectioning command `chapter()’ is used in an `article’ document (in the package, `chapter’’s are only available in `book’s or `report’s).</dd> 
 
<dd>An analogous builtin function is `WARNING’, which also prints a message but does not exit (see section `[WARNING]’).</dd> 
 
<dd>Example: In the following call, `COUNTERVALUE(NTRIES)’ is replaced by its actual value: <pre>    ERROR(Stopping after COUNTERVALUE(NTRIES) attempts)
        </pre>  </dd> 
<dt>`EVAL’</dt> 
<dd>The `EVAL’ function takes one argument: the text to be evaluated. This function allows you to perform an indirect evaluation of Yodl commands. Assume that there is a symbol `varnam’ containing the name of a counter variable, then the following displays the counter’s value, after having incremented it: <pre>    EVAL(NOTRANS(USECOUNTER)(SYMBOLVALUE(varnam)))
        </pre>  </dd> 
 
<dd>Here, `EVAL’ performs the following steps:</dd> 
<dt>o</dt> 
<dd>First, `NOTRANS(USECOUNTER)’ is evaluated, producing `USECOUNTER’.</dd> 
<dt>o</dt> 
<dd>Next, the open parenthesis is processed, producing the open parenthesis itself</dd> 
<dt>o</dt> 
<dd>Then, `SYMBOLVALUE(varnam)’ is evaluated, producing the name of a counter, e.g. ``counter’’.</dd> 
<dt>o</dt> 
<dd>The closing parentheis is processed, producing the closing parenthesis itself.</dd> 
<dt>o</dt> 
<dd>All this results in the <i>text</i> <pre>    USECOUNTER(counter)
        </pre> </dd> 
<dt>o</dt> 
<dd>This text is presented to Yodl’s lexical scanner, resulting in incrementing the counter, and displaying its incremented value.  </dd> 
 
<dd>b(Caveat): macro arguments themselves are usually not evaluated. So, a construction like <pre>    USECOUNTER(EVAL(SYMBOLVALUE(varnam)))
        </pre> fails, as ``EVAL(SYMBOLVALUE(varnam))’’ is not a legal name for a counter. Here the `EVAL()’ call is used as an argument, and is therefore not expanded.</dd> 
 
<dd>The distinction is subtle, and is a consequence of the fact that builtin functions receive unprocessed arguments. Builtin functions may impose certain requirements on their arguments (like `USECOUNTER’ requiring the name of a counter) and these requirements are checked on the arguments as received.</dd> 
 
<dd>Summarizing: `EVAL’ acts as follows:</dd> 
<dt>o</dt> 
<dd>Its argument is presented to Yodl’s lexical scanner</dd> 
<dt>o</dt> 
<dd>The output produced by the processing of the argument is then inserted into the input stream <i>in lieu of</i> the original `EVAL’ call.  </dd> 
 
<dd>Most built-in functions do <i>not</i> evaluate their arguments. In fact, only `ERROR, EVAL, FPUTS, INTERNALINDEX, PUSHSUBST, TYPEOUT, UPPERCASE, WARNING’ and the iinternally used `XXSUBST’ functions evaluate their arguments.</dd> 
 
<dd>Postponing evaluations allows you to write: <pre>    DEFINESYMBOL(later)(SYMBOLVALUE(earlier))
        </pre> Eventually, and not when `later’ is defined, a statement like <pre>    SYMBOLVALUE(later)
        </pre> produces the value of `earlier’ at the moment `SYMBOLVALUE(later)’ is processed. This is, in all its complex consequences, what would be expected in most cases. It allows us to write general macros producing output that is only evaluated when the text of symbols and values of arguments become eventually, rather than when the macro is defined, available.</dd> 
 
<dd>Decisions like these invariably result in questions like `what if I have to define variables using values of other variables?’ In those cases `EVAL()’ must be used. The following example shows the definition of three symbols: `one’ receives an initial value, `two’ returns `one’’s actual value when `two’’s value is displayed, `three’, using `EVAL()’, stores `one’’s initial value.</dd> 
 
<dd>The example also shows yet another way to suppress macro calls, using the macro `nop()’ which is defined in the all standard conversion types: <pre>    DEFINESYMBOL(one)(One’s first value)
    DEFINESYMBOL(two)(SYMBOLVALUE(one))
    EVAL(DEFINESYMBOL+nop()(three)(SYMBOLVALUE(one)))
    SETSYMBOL(one)(One’s second value)
    &quot;SYMBOLVALUE(two)&quot;      COMMENT(displays &quot;One’s second value&quot;)
    &quot;SYMBOLVALUE(three)&quot;    COMMENT(displays &quot;One’s first value&quot;)
        </pre>  </dd> 
<dt>`FILENAME’</dt> 
<dd>The function `FILENAME()’ produces an absolute path to the currently processed Yodl file. This is not necessarily the <i>canonical</i> path name, as it may contain current- and parent-path directories.</dd> 
<dt>`FPUTS’</dt> 
<dd>The function `FPUTS’ expects two arguments: the first argument is information to be appended to a file, whose name is given as the second argument. The first argument is processed by Yodl before it is appended to the requested filename, so it may contain macro calls.</dd> 
 
<dd>For example, the following statement appends a countervalue to the mentioned file: <pre>    FPUTS(There have been COUNTERVALUE(attempts) attempts)(/tmp/logfile)
        </pre> The second argument (name of the file) is not evaluated, but is used as received.</dd> 
<dt>`IFBUILTIN’</dt> 
<dd>The `IFBUILTIN’ function tests whether its first argument is the name of a builtin function. If so, the second argument is evaluated, else, the third argument is evaluated. All three arguments (the variable, the true-list and the false-list) must be present; though the true-list and/or the false-list may be empty.</dd> 
 
<dd>Example: <pre>    IFBUILTIN(IFBUILTIN)(\ 
        `BUILTIN’ is a builtin - function
    )(\ 
        `BUILTIN’ is NOT a builtin - function
    )
        </pre> Please note the preferred layout: The first argument immediately follows the function name, then the second argument (the <i>true list</i>) is indented, as is the <i>false list</i>. The layout closely follows the preferred layout of `if-else’ statements of many programming languages.</dd> 
<dt>`IFCHARTABLE’</dt> 
<dd>The `IFCHARTABLE’ function tests whether its first argument is the name of a character table. The character table needs not be active. If the name is the name of a character table, the second argument is evaluated, else, the third argument is evaluated. All three arguments (the name, the true list and the false list) must be present; though the true list and/or the false list may be empty.</dd> 
 
<dd>Example: <pre>    IFCHARTABLE(standard)(\ 
        `standard’ is a character tablebuiltin - function
    )(\ 
        `standard’ is NOT a character tablebuiltin - function
    )
        </pre> Please note the preferred layout: The first argument immediately follows the function name, then the second argument (the <i>true list</i>) is indented, as is the <i>false list</i>. The layout closely follows the preferred layout of `if-else’ statements of many programming languages.</dd> 
<dt>`IFDEF’</dt> 
<dd>The `IFDEF’ function tests for the definition status of the argument in its first argument. If it is a defined entity, the second argument is evaluated, else, the third argument is evaluated. All three arguments (the entity, the true list and the false list) must be present; though the true list and/or the false list may be empty.</dd> 
 
<dd>The true list is evaluated if the first argument is the name of:</dd> 
<dt>o</dt> 
<dd>a built-in function, or</dd> 
<dt>o</dt> 
<dd>a character table, or</dd> 
<dt>o</dt> 
<dd>a counter, or</dd> 
<dt>o</dt> 
<dd>a no-user-macro symbol, or</dd> 
<dt>o</dt> 
<dd>a symbol, or</dd> 
<dt>o</dt> 
<dd>a user-defined macro, or Example: <pre>    IFDEF(someName)(\ 
        `someName’ is a defined entity
    )(\ 
        `someName is not defined.
    )
        </pre> Please note the preferred layout: The first argument immediately follows the function name, then the second argument (the <i>true list</i>) is indented, as is the <i>false list</i>. The layout closely follows the preferred layout of `if-else’ statements of many programming languages.</dd> 
<dt>`IFEMPTY’</dt> 
<dd>`IFEMPTY’ expects three arguments: a symbol, a true-list and a false-list. `IFEMPTY’ evaluates to the true-list if the symbol is an empty string; otherwise, it evaluates to the false-list.</dd> 
 
<dd>The function does not further evaluate its argument. Its use is primarily to test whether a macro has received an argument or not. If the intent is to check whether a symbol’s value is empty or not, IFSTREQUAL `[IFSTREQUAL]’ should be used, where the first argument is the name of a symbol, and the second argument is empty.</dd> 
 
<dd>Example: <pre>    IFEMPTY(something)(\ 
        `something’ is empty...
    )(\ 
        `something’ is not an empty string
    )
        </pre> In the same way, `IFEMPTY’ can be used to test whether an argument expands to a non-empty string. A more elaborate example follows below. Say you want to define a `bookref’ macro to typeset information about an author, a book title and about the publisher. The publisher information may be absent, the macro then typesets `unknown’: <pre>\ 
    DEFINEMACRO(bookref)(3)(\  
        Author(s):      ARG1
        Title:          ARG2
        Published by:   \ 
        IFEMPTY(ARG3)
        (\ 
            Unknown\ 
        )(\ 
            ARG3\ 
        )
    )
        </pre> Using the macro, as in: <pre>\ 
    bookref(Helmut Leonhardt)
           (Histologie, Zytologie und Microanatomie des Menschen)
           ()
        </pre> would now result in the text `Unknown’ behind the `Published by:’ line.</dd> 
 
<dd>Please note the preferred layout: The first argument immediately follows the function name, then the second argument (the <i>true list</i>) is indented, as is the <i>false list</i>. The layout closely follows the preferred layout of `if-else’ statements of many programming languages.</dd> 
<dt>`IFEQUAL’</dt> 
<dd>`IFEQUAL’ expects four argument lists. It tests whether its first argument is equal to its second argument. If so, the third argument is evaluated, else, the fourth argument is evaluated. All four argument lists must be present, though all can be empty.</dd> 
 
<dd>The first two arguments of `IFEQUAL’ should be integral numeric arguments. In order to determine whether the first two arguments are equal, their values are determined:</dd> 
<dt>o</dt> 
<dd>If the argument starts with an integral numerical value, that value is the value of the argument.</dd> 
<dt>o</dt> 
<dd>If the argument is the name of a counter, the counter’s value is the value of the argument</dd> 
<dt>o</dt> 
<dd>If the values of the first two arguments van be determined accordingly, their equality determines whether the true list (when the values are equal) or the false list (when the values are unequal) will be evaluated.</dd> 
<dt>o</dt> 
<dd>Otherwise, `IFEQUAL’ evaluates the false list.  </dd> 
 
<dd>Example: <pre>    IFEQUAL(0)()(\ 
        0 and an empty string are equal
    )(\ 
        0 and an empty string are not equal
    )
        </pre> Please note the preferred layout: The first argument immediately follows the function name, then the second argument (the <i>true list</i>) is indented, as is the <i>false list</i>. The layout closely follows the preferred layout of `if-else’ statements of many programming languages.</dd> 
<dt>`IFGREATER’</dt> 
<dd>`IFGREATER’ expects four argument lists. It tests whether its first argument is greater than its second argument. If so, the third parameter list is evaluated, otherwise its fourth argument is evaluated. All four argument lists must be present, though all can be empty.</dd> 
 
<dd>The first two arguments of `IFGREATER’ should be integral numeric arguments. In order to determine whether the first two arguments are equal, their values are determined:</dd> 
<dt>o</dt> 
<dd>If the argument starts with an integral numerical value, that value is the value of the argument.</dd> 
<dt>o</dt> 
<dd>If the argument is the name of a counter, the counter’s value is the value of the argument</dd> 
<dt>o</dt> 
<dd>If the values of the first two arguments van be determined accordingly, their order relation determines whether the true list (when the first value is greater than the second value) or the false list (when the first value is smaller or equal than the second value) is evaluated.</dd> 
<dt>o</dt> 
<dd>Otherwise, `IFGREATER’ evaluates the false list.  </dd> 
 
<dd>Example: <pre>    IFGREATER(counter)(5)(\ 
        counter exceeds the value 5
    )(\ 
        counter does not exceeds the value 5, or counter is no Yodl-counter.
    )
        </pre> Please note the preferred layout: The first argument immediately follows the function name, then the second argument (the <i>true list</i>) is indented, as is the <i>false list</i>. The layout closely follows the preferred layout of `if-else’ statements of many programming languages.</dd> 
<dt>`IFMACRO’</dt> 
<dd>The `IFMACRO’ function tests whether its first argument is the name of a macro. If the name is the name of a macro, the second argument is evaluated, else, the third argument is evaluated. All three arguments (the name, the true list and the false list) must be present; though the true list and/or the false list may be empty.</dd> 
 
<dd>Example: <pre>    IFMACRO(nested)(\ 
        `nested’ is the name of a macro
    )(\ 
        There is no macro named `nested’
    )
        </pre> Please note the preferred layout: The first argument immediately follows the function name, then the second argument (the <i>true list</i>) is indented, as is the <i>false list</i>. The layout closely follows the preferred layout of `if-else’ statements of many programming languages.</dd> 
<dt>`IFSMALLER’</dt> 
<dd>`IFSMALLER’ expects four argument lists. It tests whether its first argument is smaller than its second argument. If so, the third parameter list is evaluated, otherwise its fourth argument is evaluated. All four argument lists must be present, though all can be empty.</dd> 
 
<dd>The first two arguments of `IFSMALLER’ should be integral numeric arguments. In order to determine whether the first two arguments are equal, their values are determined:</dd> 
<dt>o</dt> 
<dd>If the argument starts with an integral numerical value, that value is the value of the argument.</dd> 
<dt>o</dt> 
<dd>If the argument is the name of a counter, the counter’s value is the value of the argument</dd> 
<dt>o</dt> 
<dd>If the values of the first two arguments van be determined accordingly, their order relation determines whether the true list (when the first value is smaller than the second value) or the false list (when the first value is greater than or equal to the second value) is evaluated.</dd> 
<dt>o</dt> 
<dd>Otherwise, `IFSMALLER’ evaluates the false list.  </dd> 
 
<dd>Example: <pre>    IFSMALLER(counter)(5)(\ 
        counter is smaller than the value 5, or counter is no Yodl-counter
    )(\ 
        counter exceeds the value 5
    )
        </pre> Please note the preferred layout: The first argument immediately follows the function name, then the second argument (the <i>true list</i>) is indented, as is the <i>false list</i>. The layout closely follows the preferred layout of `if-else’ statements of many programming languages.</dd> 
<dt>`IFSTREQUAL’</dt> 
<dd>`IFSTREQUAL’ tests for the equality of two strings. It expects four arguments: two strings to match, a true list and a false list. The true list is only evaluated when the contents of the two string arguments exactly match.</dd> 
 
<dd>The first two arguments of `IFSTREQUAL’ are partially evaluated:</dd> 
<dt>o</dt> 
<dd>If the argument is the name of a symbol, the symbol’s value is the value of the argument</dd> 
<dt>o</dt> 
<dd>Otherwise, the argument itself is used.  </dd> 
 
<dd>In the degenerate case where the string to be compared is actually the name of a `SYMBOL’, use a temporary `SYMBOL’ variable containing the name of that symbol, and compare it to whatever you want to compare it with. Alternatively, write a blank space behind the arguments, since the arguments are then interpreted `as is’. In practice, the need for these constructions seem to arise seldom, however.</dd> 
 
<dd>Example: <pre>    IFSTREQUAL(MYSYMBOL)(Hello world)(
        The symbol `MYSYMBOL’ holds the value `Hello world’
    )(
        The symbol `MYSYMBOL’ doesn’t hold the value `Hello world’
    )
        </pre>  </dd> 
<dt>`IFSTRSUB’</dt> 
<dd>`IFSTRSUB’ tests whether a string is a sub-string of another string. It acts similar to IFSTREQUAL, but it tests whether the second string is part of the first one.</dd> 
 
<dd>The first two arguments of `IFSTREQULA’ are partially evaluated:</dd> 
<dt>o</dt> 
<dd>If the argument is the name of a symbol, the symbol’s value is the value of the argument</dd> 
<dt>o</dt> 
<dd>Otherwise, the argument itself is used.  </dd> 
 
<dd>In the degenerate case where the string to be compared is actually the name of a `SYMBOL’, use a temporary `SYMBOL’ variable containing the name of that symbol, and compare it to whatever you want to compare it with. Alternatively, write a blank space behind the arguments, since the arguments are then interpreted `as is’. In practice, the need for these constructions seem to arise seldom, however.</dd> 
 
<dd>Example: <pre>        IFSTRSUB(haystack)(needle)(
            `needle’ was found in `haystack’
        )(
            `needle’ was not found in `haystack’
        )
    </pre> Note that both `haystack’ and `needle’ may be the names of symbols. If they are, their contents are is compared, rather than the literal names `haystack’ and `needle’</dd> 
<dt>`IFSYMBOL’</dt> 
<dd>The `IFSYMBOL’ function tests whether its first argument is the name of a symbol. If it is the name of a symbol, the second argument is evaluated, otherwise the third argument is evaluated. All three arguments (the name, the true list and the false list) must be present; though the true list and/or the false list may be empty.</dd> 
 
<dd>Example: <pre>    IFSYMBOL(nested)(\ 
        `nested’ is the name of a symbol
    )(\ 
        There is no symbol named `nested’
    )
        </pre> Please note the preferred layout: The first argument immediately follows the function name, then the second argument (the <i>true list</i>) is indented, as is the <i>false list</i>. The layout closely follows the preferred layout of `if-else’ statements of many programming languages.</dd> 
 
<dd>C( FBB consider additive expressions )</dd> 
<dt>`IFZERO’</dt> 
<dd>`IFZERO’ expects three arguments. If the first argument is zero (0) the function expands to the true list (the second argument). Otherwise it expands to the false list (the third argument).</dd> 
 
<dd>The first argument of `IFZERO’ should be an integral numeric value. Its value is determined as follows:</dd> 
<dt>o</dt> 
<dd>If the argument starts with an integral numerical value, that value is the value of the argument.</dd> 
<dt>o</dt> 
<dd>If the argument is the name of a counter, the counter’s value is the value of the argument</dd> 
<dt>o</dt> 
<dd>Otherwise, the first arguments evaluates as 0, and the false list is used.  </dd> 
 
<dd>Note that, starting with Yodl version 2.00 the first argument is not evaluated. So `COUNTERVALUE(somecounter)’ always evaluates as 0. If the value of a counter is required, simply provide its name as the first argument of the `IFZERO’ function.</dd> 
 
<dd>Example: <pre>    DEFINEMACRO(environment)(2)(\ 
        IFZERO(ARG2)(\ 
            NOEXPAND(\end{ARG1})\ 
        )(\  
            NOEXPAND(\begin{ARG1})\ 
        )\ 
    )    
        </pre> Such a macro may be used as follows: <pre>    environment(center)(1)
        Now comes centered text.
    environment(center)(0)
        </pre> which would of course lead to `\begin’ and `\end{center}’. The numeric second argument is used here as a on/off switch.</dd> 
<dt>`INCLUDEFILE’</dt> 
<dd>`INCLUDEFILE’ takes one argument, a filename. The file is processed by Yodl. If a file should be inserted without processing the builtin function NOEXPANDINCLUDE `[NOEXPANDINCLUDE]’ or NOEXPANDPATHINCLUDE `[NOEXPANDPATHINCLUDE]’ should be used.</dd> 
 
<dd>The `yodl’ program supplies, when necessary, an extension to the filename. The supplied extension is `.yo’, unless defined otherwise during the compilation of the program.</dd> 
 
<dd>Furthermore, Yodl tries to locate the file in the Yodl’s include path (which may be set using the `--include’ option). The actual value of the include path is shown in the usage information, displayed when Yodl is started without arguments.</dd> 
 
<dd>Example: <pre>    INCLUDEFILE(latex)
        </pre> Here, Yodl attempts to include the file `latex’ or `latex.yo’ from the current include path. When the file is not found, Yodl aborts.</dd> 
<dt>`INCWSLEVEL’</dt> 
<dd>`INCWSLEVEL’ requires one (empty) argument.</dd> 
 
<dd>It increments the current white-space level. The white-space level typically is used in files that only define Yodl macros. When no output should be generated while processing these files, the white-space level can be used to check for this. If the white-space level exceeds zero, a warning is generated if the file produces non-whitespace output. The builtin function `DECWSLEVEL’ is used to decrement the whitespace level following a previous `INCWSLEVEL’ call.</dd> 
 
<dd>Once the white space level exceeds zero, no output is generated. White space, therefore is effectively ignored. The white space level cannot be reduced to negative values. A warning is issued if that would have happened if it were allowed.</dd> 
 
<dd>Example: <pre>    INCWSLEVEL()
    DEFINESYMBOL(....)
    DEFINEMACRO(...)(...)(...)
    DECWSLEVEL()
        </pre> Without the `INCWSLEVEL’ and `DECWSLEVEL’, calls, the above definition would generate four empty lines to the output stream.</dd> 
 
<dd>The `INCWSLEVEL’ and `DECWSLEVEL’ calls may be nested. The best approach is to put an `INCWSLEVEL’ at the first line of a macro-defining Yodl-file, and a matching `DECWSLEVEL’ call at the very last line.</dd> 
<dt>`INTERNALINDEX’</dt> 
<dd>`INTERNALINDEX’ expects one argument list. The argument list is evaluated and written to the index file.</dd> 
 
<dd>The index file is defined since Yodl version 2.00, and contains the fixup information which was previously written to Yodl’s output as the `.YODLTAGSTART. ... .YODLTAGEND.’ sequence.</dd> 
 
<dd>The index file allows for greater processing speed, at the expense of an additional file. The associated `yodlpost’ postprocessing program reads and processes the index file, and modifies the corresponding yodl-output accordingly.</dd> 
 
<dd>The index file is not created when output is written to the standard output name, since Yodl is unable to request the system for the current file offset.</dd> 
 
<dd>The entries of the index file always fit on one line. `INTERNALINDEX’ changes newline characters in its argument into single blank spaces. Each line starts with the current offset of Yodl’s output file, thus indicating the exact location where a fixup is requested. An example of a produced fixup line could be <pre>    3004 ref MACROPACKAGE
        </pre> indicating that at offset 3004 in the produced output file a reference to the label `MACROPACKAGE’ is requested. Assuming a html conversion, The postprocessor thereupon writes something like <pre>    &lt;a href=&quot;outfile04.html#MACROPACKAGE&quot;&gt;4.3.2.&lt;/a&gt;
        </pre> into the actual output file while processing Yodl’s output up to offset location 3004.</dd> 
 
<dd>Consequently, producing Yodl-output normally consists of two steps:</dd> 
<dt>o</dt> 
<dd>First, Yodl itself is started, producing, e.g., `out.idx’ (the index file) and `out.yodl’ (Yodl’s raw output).</dd> 
<dt>o</dt> 
<dd>Then, Yodl’s post-processor processes `out.idx’ and `out.yodl’, producing one or more final output files, in which the elements of the index file have been properly handled. This may result in multiple output file, like `report.html, report01.html, report02.html’ etc.  </dd> 
<dt>`NOEXPAND’</dt> 
<dd>`NOEXPAND’ is used to send text to the final output file without being expanded by Yodl (the other methods are the `CHAR’ macro, see section `[CHAR]’, and the `NOTRANS’ macro, see section `[NOTRANS]’). `NOEXPAND’ takes one argument, the text in question. Whatever occurs in the argument is not subject to parsing or expansion by Yodl, but is simply copied to the output file (except for `CHAR’ and (iinternally used) `XXSUBST’ functions in the argument, which <i>are</i> expanded. If `CHAR’-expansion is not required either NOTRANS `[NOTRANS]’ can be used).</dd> 
 
<dd>Furthermore, the contents of the argument are also subject to character table translations, using the currently active table. This should come as no surprise. Ignoring character tables would make both the processing of `CHAR’ calls and the `NOTRANS’ function superfluous.</dd> 
 
<dd>So, the following situations are recognized: <table> <tr> </tr> <tr> <td></td> <td colspan="2" style="text-align: center;">support chartables</td> </tr> <tr> <td></td> <td colspan="2" style="text-align: center;">and CHAR</td> </tr> <tr> </tr> <tr> <td>Macro expansion</td> <td>yes</td> <td>no</td> </tr> <tr> </tr> <tr> <td>Yes</td> <td>(standard)</td> <td>Push chartable</td> </tr> <tr> <td></td> <td></td> <td>(standard)</td> </tr> <tr> <td></td> <td></td> <td>Pop chartable</td> </tr> <tr> <td>No</td> <td>NOEXPAND</td> <td>NOTRANS</td> </tr> <tr> </tr> <tr> </tr> </table> E.g., let’s assume that you need to write in your document the following text: <pre>    INCLUDEFILE(something or the other)
    IFDEF(onething)(
        ...
    )(
        ....
    )
    NOEXPAND(whatever)
        </pre>  </dd> 
 
<dd>The way to accomplish this is by prefixing the text by `NOEXPAND’ followed by an open parenthesis, and by postfixing it by a closing parenthesis. Otherwise, the text would be expanded by Yodl while processing it (and would lead to syntax errors, since the text isn’t correct in the sense of the Yodl language).</dd> 
 
<dd>For this function, keep the following caveats in mind:</dd> 
<dt>o</dt> 
<dd>There is only one thing that a `NOEXPAND’ cannot protect from expansion: an `ARG’<i>x</i> in a macro definition. The argument specifier is always processed. E.g., after <pre>    DEFINEMACRO(thatsit)(1)(
        That is --&gt; NOEXPAND(ARG1) &lt;-- it!
    )
    thatsit(after all)
        </pre> the `ARG1’ inside the `NOEXPAND’ statement is replaced with `after all’.</dd> 
<dt>o</dt> 
<dd>The `NOEXPAND’ function must, as all functions, be followed by a argument. The parentheses of the list must therefore be `balanced’. For unbalanced lists, use `CHAR(40)’ to set an open parenthesis, or `CHAR(41)’ to typeset a closing parenthesis.  </dd> 
<dt>`NOEXPANDINCLUDE’</dt> 
<dd>`NOEXPANDINCLUDE’ takes one argument, a filename. The file is included.</dd> 
 
<dd>The filename is uses as specified. The include path is not used when locating this file.</dd> 
 
<dd>The argument to `NOEXPANDINCLUDE’ is partially evaluated:</dd> 
<dt>o</dt> 
<dd>If the argument is the name of a symbol, the symbol’s value is the value of the argument</dd> 
<dt>o</dt> 
<dd>Otherwise, the argument itself is used. The thus obtained file name is not further evaluated: in particular, it is not affected by available character translations.</dd> 
 
<dd>The contents of the file are included literally, not subject to macro expansion. Character translations are performed, though. If character translations are not appropriate, PUSHCHARTABLE can be used to suppress character table translations temporarily.</dd> 
 
<dd>The purpose of NOEXPANDINCLUDE is to include source code literally in the document, as in: <pre>    NOEXPANDINCLUDE(literal.c)
        </pre> The function NOEXPANDPATHINCLUDE can be used to insert a file which <i>is</i> located in one of the directories specified in Yodl’s include path.</dd> 
<dt>`NOEXPANDPATHINCLUDE’</dt> 
<dd>`NOEXPANDPATHINCLUDE’ takes one argument, a filename. The file is included. The file is searched for in the directories specified in Yodl’s includepath.</dd> 
 
<dd>The argument to `NOEXPANDPATHINCLUDE’ is partially evaluated:</dd> 
<dt>o</dt> 
<dd>If the argument is the name of a symbol, the symbol’s value is the value of the argument</dd> 
<dt>o</dt> 
<dd>Otherwise, the argument itself is used. The thus obtained file name is not further evaluated: in particular, it is not affected by available character translations.</dd> 
 
<dd>Like the `NOEXPANDINCLUDE’ function, the contents of the file are included literally, not subject to macro expansion. Character translations are performed, though. If character translations are not appropriate, PUSHCHARTABLE `[PUSHCHARTABLE]’ can be used to suppress character table translations temporarily.</dd> 
 
<dd>The purpose of NOEXPANDPATHINCLUDE is to include source code as defined in a macro package literally into the document, as in: <pre>    NOEXPANDPATHINCLUDE(rug-menubegin.xml)
        </pre>  </dd> 
<dt>`NOTRANS’</dt> 
<dd>`NOTRANS’ copies its one argument literally to the output file, without expanding macros in it and without translating the characters with the current translation table. The `NOTRANS’ function is typically used to send commands for the output format to the output file.</dd> 
 
<dd>For example, consider the following code fragment: <pre>    COMMENT(--- Define character translations for \, { and } in LaTeX. ---)
    DEFINECHARTABLE(standard)(
        ’\\’    =    &quot;$\\backslash$&quot;
        ’{’     =    &quot;\\verb+{+&quot;
        ’}’     =    &quot;\\verb+}+&quot;
    )
    
    COMMENT(--- Activate the translation table. ---)
    USECHARTABLE(standard)
    
    COMMENT(--- Now two tests: ---)
    
    NOEXPAND(\input{epsf.tex})
    NOTRANS(\input{epsf.tex})
        </pre> `NOEXPAND’ sends <pre>    $\backslash$input\verb+{+epsf.tex\verb+}+
        </pre> since the characters in its argument are translated with the `standard’ translation table. In contrast, `NOTRANS’ sends `\input{epsf.tex}’.</dd> 
 
<dd>The argument of `NOTRANS’ <i>must</i> be balanced with respect to its parentheses. When using an unbalanced set of parentheses, use `CHAR(40)’ to send a literal (, or `CHAR(41)’ to send a `)’.</dd> 
 
<dd>While converting Yodl-documents to target document types Yodl frequently uses the (not further documented) builtin function `XXSUBST’. In the unlikely event that the text `XXSUBST(...)’ must be written in a document, the sequence <pre>    XXSUBST+CHAR(40)...CHAR(41)
    </pre> can be used.</dd> 
 
<dd>The NOEXPAND description summarizes all combinations of character translations and/or macro expansion, and how they are handled and realized by Yodl.</dd> 
<dt>`NOUSERMACRO’</dt> 
<dd>`NOUSERMACRO’ controls `yodl’’s warnings in the following way: When Yodl is started with the `-w’ flag on the command line, warnings are generated when Yodl encounters a possible macro name, i.e., a name that is followed by a parenthesized argument, while no macro by that name has been defined. Yodl then prints something like `cannot expand possible user macro’.</dd> 
 
<dd>Examples of such sequences are, `The necessary file(s) are in /usr/local/lib/yodl’, or `see the manual page for <a href="/docs/linux/man/1-sed/">sed</a>(1)’. The candidate macros are `file’ and `sed’; these names could just as well be `valid’ user macros followed by their argument.</dd> 
 
<dd>When a corresponding `NOUSERMACRO’ statement appears <i>before</i> `yodl’ encounters the candidate macros, no warning is generated. A fragment might therefore be: <pre>    NOUSERMACRO(file sed)
    The necessary file(s) are in ...
    See the manual page for sed(1).
        </pre> The `NOUSERMACRO’ accepts one or more names in its argument, separated by white space, commas, colons, or semi-colons.</dd> 
<dt>`OUTBASE’</dt> 
<dd>`OUTBASE’ inserts the current basename of the output file into the output file. The basename is the name of the file of which the directory components and extension were stripped.</dd> 
 
<dd>If the output file is the standard output file, `-’ is inserted.</dd> 
<dt>`OUTDIR’</dt> 
<dd>`OUTDIR’ inserts the current path name of the output file into the output file. The path name is a, not necessarily absolute, designator of the directory in which the output file is located. If the output file is indicated as, e.g., `-o out’, then `OUTDIR’ simply inserts a dot.</dd> 
 
<dd>If the output file is the standard output file, a dot is inserted too.</dd> 
<dt>`OUTFILENAME’</dt> 
<dd>`OUTFILENAME’ inserts the current filename of the output file into the output file. The filename is the name of the file of which the directory components were stripped.</dd> 
 
<dd>If the output file is the standard output file, `-’ is inserted.</dd> 
<dt>`PARAGRAPH’</dt> 
<dd>`PARAGRAPH’ isn’t really a builtin function, but as Yodl handles paragraphs in a special way it is probably useful to describe paragraph handling here nonetheless. Starting with Yodl 2.00 `PARAGRAPH’ operates as follows:</dd> 
 
<dd>If the macro is not defined, new paragraphs, defined as series of consecutive empty lines written to the output stream, are not handled different from any other series of characters sent to the output stream. I.e., they are inserted into that stream.</dd> 
 
<dd>However, if the macro has been defined, Yodl calls it whenever a new paragraph (defined as a series of at least two blank lines) has been recognized.</dd> 
 
<dd>The empty lines that were actually recognized may be obtained inside the `PARAGRAPH’ macro from the `XXparagraph’ symbol, <i>if</i> this symbol has been be defined by that time. If defined, it contains the white space that caused Yodl to call the `PARAGRAPH’ macro.</dd> 
 
<dd>Note that, in order to inspect `XXparagraph’ it must have been defined first. Yodl itself does <i>not</i> define this symbol itself.</dd> 
 
<dd>The `PARAGRAPH’ macro should be defined as a macro not expecting arguments. The macro is thus given a chance to process the paragraph in a way that’s fitting for the particular conversion type. If the `PARAGRAPH’ macro produces series of empty lines itself, then those empty lines do <i>not</i> cause Yodl to activate `PARAGRAPH’. So, Yodl itself will not recursively call `PARAGRAPH’, although the macro could call itself recursively. Of course, such recursive activcation of `PARAGRAPH’ is then the sole responsibility of the macro’s author, and not Yodl’s.</dd> 
 
<dd>Some document languages do not need paragraph starts; e.g., LaTeX handles its own paragraphs. Other document languages do need it: typically, `PARAGRAPH’ is then defined in a macro file to trigger some special action. E.g., a HTML converter might define a paragraph as: <pre>    DEFINEMACRO(PARAGRAPH)(0)(
        XXnl()
        NOTRANS(&lt;p&gt;)
    )
        </pre> A system like `xml’ has more strict requirements. Paragraphs here must be opened and closed using pairs of `&lt;p&gt;’ and `&lt;/p&gt;’ tags. In those cases an auxiliary counter can be used to indicate whether there is an open paragraph or not. The `PARAGRAPH’ macro could check for this as follows, assuming the availability of a counter `XXp’: <pre>    DEFINEMACRO(PARAGRAPH)(0)(
        XXnl()
        IFZERO(XXp)(
        )(
            NOTRANS(&lt;/p&gt;)
        )
        NOTRANS(&lt;p&gt;)
        SETCOUNTER(XXp)(1)
    )
        </pre> Note that the above fragment exemplifies an approach, not necessarily <i>the</i> implementation of the `PARAGRAPH’ macro for an xml-converter.</dd> 
<dt>`PIPETHROUGH’</dt> 
<dd>The builtin function `PIPETHROUGH’ is, besides `SYSTEM’, the second function with which a Yodl document can affect its environment. `PIPETHROUGH’ can be very useful. It uses an external program to accomplish special features. The idea is that an external command is started, to which a block of text from within a Yodl document is `piped’. The output of that child program is piped back into the Yodl document; hence, a block of text is `piped through’ an external program. Whatever is received again in the Yodl run, is further processed.</dd> 
 
<dd>The `PIPETHROUGH’ function takes two arguments:</dd> 
<dt>o</dt> 
<dd>the command to run, and</dd> 
<dt>o</dt> 
<dd>the text to send to that command.</dd> 
 
<dd>Functionally, the occurrence of the `PIPETHROUGH’ function and of its two arguments is replaced by whatever the child program produces on its standard output.</dd> 
 
<dd>An example might be the inclusion of the current date, as in:</dd> 
 
<dd> <pre>The current date is:
PIPETHROUGH(date)()</pre>  </dd> 
 
<dd>In this example the command is `date’ and the text to send to that program is empty.</dd> 
 
<dd>The main purpose of this function is to provide a way by which external programs can be used to create, e.g., tables or figures for a given output format. Further releases of Yodl may contain such dedicated programs for the output formats.</dd> 
<dt>`POPCHARTABLE’</dt> 
<dd>Character tables which are pushed onto the table stack using `PUSHCHARTABLE()’ are restored (popped) using `POPCHARTABLE()’. For a description of this mechanism please refer to section `[PUSHINGTABLES]’.</dd> 
<dt>`POPCOUNTER’</dt> 
<dd>`POPCOUNTER’ is used to remove the topmost counter from the counter stack. The values of counters may be pushed on a stack using PUSHCOUNTER `[PUSHCOUNTER]’. To remove the topmost element of a counter’s stack `POPCOUNTER’ is available. `POPCOUNTER’ expects one argument: the name of the counter to pop. The previously pushed value then becomes the new value of the counter. A counter’s value may be popped after defining it, whereafter the stack is empty, but the counter will still be defined. In that case, using the counter’s value is considered an error.</dd> 
 
<dd>Examples: <pre>    DEFINECOUNTER(YEAR)(1950)
    POPCOUNTER(YEAR)
    COMMENT(YEAR now has an undefined value)
        </pre> See also section `[COUNTERS]’.</dd> 
<dt>`POPMACRO’</dt> 
<dd>`POPMACRO’ is used to remove the actual macro definition, restoring a previously pushed definition. The values of macros may be pushed on a stack using PUSHMACRO.</dd> 
 
<dd>To remove the topmost element of a macro’s stack `POPMACRO’ is available. `POPMACRO’ expects one argument: the name of the macro to pop. The previously pushed value then becomes the new value of the macro.</dd> 
 
<dd>A macro’s value may be popped after defining it, after which its stack is empty. In that case, using the macro (although the macro’s name is still defined) is considered an error.</dd> 
 
<dd>Example: <pre>    DEFINEMACRO(Hello)(1)(Hello, ARG1, this is a macro definition)
    Hello(Karel)
    PUSHMACRO(Hello)(1)(Hello, ARG1, this is the new definition)
    Hello(Karel)
    POPMACRO(Hello)
    Hello(Karel)
    COMMENT(The third activation of Hello() produces the same output
            as the first activation)
        </pre>  </dd> 
<dt>`POPSUBST’</dt> 
<dd>`POPSUBST’ is used to revert to a previous level of interpretation of `SUBST’ definitions. Refer to the descriptions of the `PUSHSUBST’ and `SUBST’ builtin commands below for details.</dd> 
 
<dd>There is no limit to the number of times `POPSUBST’ can be called. Once the ``PUSHSUBST’ stack’ is empty `SUBST’ definitions are automatically interpreted (so no stack-underflow error is ever encountered).</dd> 
<dt>`POPSYMBOL’</dt> 
<dd>`POPSYMBOL’ is used to remove the topmost symbol from the symbol stack. The values of symbols may be pushed on a stack using PUSHSYMBOL `[PUSHSYMBOL]’. To remove the topmost element of a symbol’s stack `POPSYMBOL’ is available.</dd> 
 
<dd>`POPSYMBOL’ expects one argument: the name of the symbol to pop. The previously pushed value then becomes the new value of the symbol.</dd> 
 
<dd>A symbol’s value may be popped after defining it, after which its stack is empty. In that case, using the symbol (although the symbol’s name is still defined) is considered an error.</dd> 
 
<dd>Example: <pre>    DEFINESYMBOL(YEAR)(This happened in 1950)
    POPSYMBOL(YEAR)
    COMMENT(YEAR now has an undefined value)
        </pre>  </dd> 
<dt>`POPWSLEVEL’</dt> 
<dd>`POPWSLEVEL’ is used to remove the topmost wslevel from the wslevel stack. The values of wslevels may be pushed on a stack using PUSHWSLEVEL `[PUSHWSLEVEL]’. See also section DECWSLEVEL `[DECWSLEVEL]’</dd> 
 
<dd>To remove the topmost element of a wslevel’s stack `POPWSLEVEL’ is available. `POPWSLEVEL’ expects one argument: the name of the wslevel to pop. The previously pushed value then becomes the new value of the wslevel. A wslevel’s value may be popped after defining it, emptying the stack, but the wslevel will still be defined. In that case, using the wslevel’s value is considered an error.</dd> 
 
<dd>Example: <pre>    COMMENT(Assume WS level is zero)
    
    PUSHWSLEVEL(1)
    COMMENT(WS level now equals 1)
    POPWSLEVEL()
    COMMENT(WS level now equals 0 again)
        </pre>  </dd> 
<dt>`PUSHCHARTABLE’</dt> 
<dd>Once a character table has been defined, it can be <i>pushed</i> onto a stack using `PUSHCHARTABLE’. The pushed chartable may be <i>popped</i> later. `PUSHCHARTABLE’ is described in more detail in section `[PUSHINGTABLES]’.</dd> 
<dt>`PUSHCOUNTER’</dt> 
<dd>`PUSHCOUNTER’ is used to start another lifetime for a counter, pushing its current value on a stack. A stack is available for each individual counter.</dd> 
 
<dd>`PUSHCOUNTER’ expects two arguments: the name of the counter to push and an additive expression whose value becomes the counter’s new value (after pushing the current value)</dd> 
 
<dd>The additive expression may not contain blank spaces and may use + and - operators, its operands may either be integral numeric values or names of (defined) counters. The resulting value can be negative; in that case, a value is subtracted from the destination counter.</dd> 
 
<dd>When the second argument is empty, then the new value will be zero. Specify the name of the counter twice to merely push its value, without modifying its current value.</dd> 
 
<dd>Examples: <pre>    DEFINECOUNTER(YEAR)(1950)
    PUSHCOUNTER(YEAR)(1962)
    COMMENT(YEAR now has the value 1962, and a pushed value of 1950)
        </pre> See also section `[COUNTERS]’.</dd> 
<dt>`PUSHMACRO’</dt> 
<dd>`PUSHMACRO’ is used to start another lifetime for a macro, pushing its current definition on a stack. A stack is available for each individual macro.</dd> 
 
<dd>`PUSHMACRO’ expects three arguments: the name of the macro to push, the number of its arguments after pushing (which may be different from the number of arguments interpreted by the pushed macro) and its new definition.</dd> 
 
<dd>So, `PUSHMACRO’ is used exactly like DEFINEMACRO, but redefines a current macro (or define a new macro if no macro was defined by the name specified as its first argument.</dd> 
 
<dd>Example: <pre>    DEFINEMACRO(Hello)(1)(Hello, ARG1, this is a macro definition)
    Hello(Karel)
    PUSHMACRO(Hello)(1)(Hello, ARG1, this is the new definition)
    Hello(Karel)
    POPMACRO(Hello)
    Hello(Karel)
    COMMENT(The third activation of Hello() produces the same output
            as the first activation)
        </pre>  </dd> 
<dt>`PUSHSUBST’</dt> 
<dd>`PUSHSUBST’ can be used to (temporarily) suppress the interpretation of `SUBST’ definitions (the `SUBST’ built-in command is covered below, refer to its description for an example).</dd> 
 
<dd>`PUSHSUBST’ expects one argument: an integral number which is either 0 or non-zero (commonly: 1). After calling `PUSHSUBST’`(0)’ `SUBST’ definitions are not interpreted anymore; use `POPSUBST’`()’ to revert to the previous type of interpretation. Alternatively, `PUSHSUBST’`(0)’ can be used to stack another level of `SUBST’ interpretations on top of the last-used one.</dd> 
 
<dd>On a 64-bit computer the `PUSHSUBST’ stack can hold slightly more than 60 `SUBST’ interpretation levels. When more levels are pushed, the oldest levels are silently forgotten. Calling `POPSUBST’ once the `PUSHSUBST’ stack is empty results in activating the `SUBST’ interpretations (and so a stack-underflow error will not be encountered).</dd> 
<dt>`PUSHSYMBOL’</dt> 
<dd>`PUSHSYMBOL’ is used to start another lifetime for a symbol, pushing its current value on a stack. A stack is available for each individual symbol.</dd> 
 
<dd>`PUSHSYMBOL’ expects two arguments: the name of the symbol to push and its new text after pushing. When the second argument is an empty argument, the new text will be empty. The new text may be specified as a literal text, or as the name of an existing symbol. Specify the name of the symbol twice to merely push its value, without modifying its current value.</dd> 
 
<dd>Examples: <pre>    DEFINESYMBOL(YEAR)(This happened in 1950)
    PUSHSYMBOL(YEAR)(This happened in 1962)
    COMMENT(YEAR now has the value `This happened in 1962’ and a 
            pushed value of `This happened in 1950’)
        </pre>  </dd> 
<dt>`PUSHWSLEVEL’</dt> 
<dd>`PUSHWSLEVEL’ is used to start another lifetime of the white-space level pushing the level’s current value on a stack. See also section INCWSLEVEL `[INCWSLEVEL]’</dd> 
 
<dd>`PUSHWSLEVEL’ expects one argument, the new value of the white-space level. This value may be specified as a numerical value or as the name of a counter. The argument may be empty, in which case the new value will be zero.</dd> 
 
<dd>Example: <pre>    COMMENT(Assume WS level is zero)
    
    PUSHWSLEVEL(1)
    COMMENT(WS level now equals 1)
    POPWSLEVEL()
    COMMENT(WS level now equals 0 again)
        </pre>  </dd> 
<dt>`RENAMEMACRO’</dt> 
<dd>`RENAMEMACRO’ takes two arguments: the name of a built-in macro (such as `INCLUDEFILE’) and its new name.</dd> 
 
<dd>E.g., after <pre>    RENAMEMACRO(INCLUDEFILE)(include)
        </pre>  </dd> 
 
<dd>a file <i>must</i> be included by `include(file)’. `INCLUDEFILE’ can no longer be used for this: following the `RENAMEMACRO’ action, the old name can no longer be used; it becomes an undefined symbol.</dd> 
 
<dd>If you want to make an <i>alias</i> for a built-in command, do it with `DEFINEMACRO’. E.g., after: <pre>    DEFINEMACRO(include)(1)(INCLUDEFILE(ARG1))
        </pre> both `INCLUDEFILE’ and `include’ can be used to include a file.</dd> 
<dt>`SETCOUNTER’</dt> 
<dd>`SETCOUNTER’ expects two arguments: the name of a counter, and an additive expression defining the value to assign. The counter must be previously created with `DEFINECOUNTER’.</dd> 
 
<dd>The additive expression may not contain blank spaces and may use + and - operators, its operands may either be integral numeric values or names of (defined) counters. The resulting value can be negative; in that case, a negative value is assigned to the destination counter.</dd> 
 
<dd>For example, if `one’ and `two’ are counters, then <pre>    SETTOCOUNTER(one)(-two)\//    assigns -two’s value to one
    SETTOCOUNTER(one)(two+two)\// assigns 2 x two’s value to one
        </pre>  </dd> 
 
<dd>See also section `[COUNTERS]’.</dd> 
<dt>`SETSYMBOL’</dt> 
<dd>`SETSYMBOL’ expects two arguments: the name of a symbol, and the text to assign to the named symbol. The symbol must previously have been defined by `DEFINESYMBOL’.</dd> 
<dt>`SUBST’</dt> 
<dd>`SUBST’ is a general-purpose substitution mechanism for strings appearing in the input. `SUBST’ takes two arguments: a search string and a substitution string. E.g., after <pre>    SUBST(VERSION)(1.00)
        </pre> YODL transforms all occurrences of `VERSION’ in its input into `1.00’.</dd> 
 
<dd>`SUBST’ is also useful in situations where multi-character sequences should be converted to accented characters. E.g., a LaTeX converter might define: <pre>    SUBST(’e)(+NOTRANS(\’{e}))
        </pre> Each `’e’ in the input will subsequently be converted to `e’.</dd> 
 
<dd>`SUBST’ may be used in combination with the command line flag `-P’, as in a invocation <pre>    yodl2html -P’SUBST(VERSION)(1.00)’ myfile.yo
        </pre>  </dd> 
 
<dd>Another useful substitution might be: <pre>    SUBST(_OP_)(CHAR(40))
    SUBST(_CP_)(CHAR(41))
        </pre>  </dd> 
 
<dd>which defines an opening parenthesis (`_OP_’) and a closing parenthesis (`_CP_’) as mapped to the `CHAR’ function. The strings `_OP_’ and `_CP_’ might then be used to produce unbalanced arguments.</dd> 
 
<dd>Note that:</dd> 
<dt>o</dt> 
<dd>The first argument of the `SUBST’ command, the search string, is taken literally. Yodl does not expand it; the string must be literally matched in the input.</dd> 
<dt>o</dt> 
<dd>The second argument, the replacement, is further processed by Yodl. Protect this text by `NOTRANS’ or `NOEXPAND’ where appropriate.  </dd> 
 
<dd>Substitutions occur extremely early while YODL processes its input files. In order to process its input files, YODL takes the following steps:</dd> 
<dt>1.</dt> 
<dd>It requests input from its lexical scanner (so-called <i>tokens</i>)</dd> 
<dt>2.</dt> 
<dd>Its parser processes the tokens produced by the lexical scanner</dd> 
<dt>3.</dt> 
<dd>Its parser may send text to an output `object’, which eventually appears in the output file generated by YODL. YODL performs all macro substitutions in step 2, and all character table conversions in step 3. However, the lexical scanner has access to the `SUBST’ definitions: as soon as its lexical analyzer detects a series of characters matching the defining sequence of a `SUBST’ definition, it replaces that defining sequence by its definition. That definition is then again read by the lexical scanner. Of course, this definition may, in turn, contain defining sequences of other `SUBST’ definitions: these are then replaced by their definitions as well. This implies:</dd> 
<dt>o</dt> 
<dd>Circular definitions may cause the lexical scanner to get stuck in a replacement loop. It is the responsibility of the author defining `SUBST’ definitions to make sure that this doesn’t happen.</dd> 
<dt>o</dt> 
<dd>Neither the parser, nor the output object ever sees the `SUBST’ defining character sequences: they only see their definitions.  </dd> 
 
<dd>In some cases substitutions must be suppressed. Consider double quoted text strings that are frequently used in programming languages. E.g., `&quot;hello world&quot;’. The text inside the string should not be converted by Yodl, but unless substitutions can be suppressed the string <pre>&quot;\&quot;evil code&quot;
    </pre> appears as <pre>&quot;evil code&quot;
    </pre> To suppress the interpretation of `SUBST’ definitions `PUSHSUBST’, introduced earlier, can be used. The predefined macro `verb’ suppresses the interpretation of `SUBST’ definitions by starting with `PUSHSUBST’`(0)’ and ending with `POPSUBST’`()’.</dd> 
<dt>`SYMBOLVALUE’</dt> 
<dd>`SYMBOLVALUE’ expands to the value of a symbol. Its single argument must be the name of a symbol. The symbol must have been created earlier using `DEFINESYMBOL’. <br/> Example: <pre>    The symbol has value SYMBOLVALUE(MYSYMBOL).
        </pre>  </dd> 
<dt>`SYSTEM’</dt> 
<dd>`SYSTEM’ takes one argument: a command to execute. The command is run via the standard C function `system’.</dd> 
 
<dd>`SYSTEM’ can be useful in many ways. E.g., you might want to log when someone processes your document, as in: <pre>    SYSTEM(echo Document processed! | mail myself@my.host)
        </pre> Note that `SYSTEM’ merely performs an system-related task. It’s a process that is separated from the YODL process itself. One of the consequences of this is that any output generated by `SYSTEM’ not normally appears into YODL’s output file. If the output of a subprocess should be inserted into YODL’s output file, either use PIPETHROUGH `[PIPETHROUGH]’, or insert a temporary file as shown in the following example: <pre>    SYSTEM(date &gt; datefile)
    The current date is: 
    INCLUDEFILE(datefile)
    SYSTEM(rm datefile)
        </pre>  </dd> 
<dt>`TYPEOUT’</dt> 
<dd>`TYPEOUT’ requires one argument. The text of the list is sent to the standard error stream, followed by a newline. This feature can be handy to show, e.g., messages such as version numbers in macro package files.</dd> 
 
<dd>Example: The following macro includes a file and writes to the screen that this file is currently processed. <pre>    DEFINEMACRO(includefile)(1)(
        TYPEOUT(About to process document: ARG1)
        INCLUDEFILE(ARG1)
    )
        </pre>  </dd> 
<dt>`UPPERCASE’</dt> 
<dd>`UPPERCASE’ converts a string or a part of it to upper case. It has two arguments:</dd> 
<dt>o</dt> 
<dd>The string to convert;</dd> 
<dt>o</dt> 
<dd>A length, indicating how many characters (starting from the beginning of the string) should be converted. The length indicator can be smaller than one or larger than the length of the string; in that case, the whole string is convertered.</dd> 
 
<dd>Example: <pre>    UPPERCASE(hello world)(1)
    UPPERCASE(hello world)(5)
    UPPERCASE(hello world)(0)
        </pre> This code sample expands to: <pre>    Hello world
    HELLO world
    HELLO WORLD
        </pre>  </dd> 
<dt>`USECHARTABLE’</dt> 
<dd>`USECHARTABLE’ takes one argument: the name of a translation table to activate. The table must previously have been defined using `DEFINECHARTABLE’. See section `[CHARTABLES]’ for a description of character translation tables.</dd> 
 
<dd>Alternatively, the name may be empty in which case the default character mapping is restored.</dd> 
<dt>`USECOUNTER’</dt> 
<dd>`USECOUNTER’ is a combination of `ADDTOCOUNTER’ and `COUNTERVALUE’. It expects one argument: the name of an defined counter (see DEFINECOUNTER `[DEFINECOUNTER]’).</dd> 
 
<dd>The counter is first incremented by 1. Then the function expands to the counter’s value.</dd> 
 
<dd>See also section `[COUNTERS]’.</dd> 
<dt>`VERBOSITY’</dt> 
<dd>`VERBOSITY’ expects two arguments, and may be used to change the verbosity level inside YODL files. The function may be used profitably for debugging purposes, to debug the expansion of a macro or the processing of a YODL input file.</dd> 
 
<dd>The first argument indicates the processing mode of the second argument, and it may be:</dd> 
<dt>o</dt> 
<dd>Empty, in which case the message-level is set to the value specified in the second argument;</dd> 
<dt>o</dt> 
<dd>`+’, in which case the value specified in the second argument augments the current message level;</dd> 
<dt>o</dt> 
<dd>`-’, in which case the value specified in the second argument augments is removed from the current message level  </dd> 
 
<dd>The second argument specifies one or more, separated by blanks, message level names or it may be set to a hexadecimal value (starting with `0x’), using hexadecimal values to represent message levels. Also, `NONE’ may be used, to specify no message level, or `ALL’ can be used to specify all message levels.</dd> 
 
<dd>The following message levels are defined:</dd> 
<dt>o</dt> 
<dd>ALERT (0x40). When an alert-error occurs, Yodl terminates. Here Yodl requests something of the system (like a `get_cwd()’), but the system fails.</dd> 
<dt>o</dt> 
<dd>CRITICAL (0x20). When a critical error occurs, Yodl terminates. The message itself can be suppressed, but exiting can’t. A critical condition is, e.g., the omission of an open parenthesis at a location where a parenthesized argument should appear, or a non-existing file in an `INCLUDEFILE’ specification (as this file should be parsed). A non-existing file with a `NOEXPANDINCLUDE’ specification is a plain (non-critical) error.</dd> 
<dt>o</dt> 
<dd>DEBUG (0x01). Probably too much info, like getting information about each character that was read by Yodl.</dd> 
<dt>o</dt> 
<dd>ERROR (0x10). An error (like doubly defined symbols). Error messages will not stop the parsing of the input (up to a maximum number of errors), but no output is generated.</dd> 
<dt>o</dt> 
<dd>INFO (0x02). Not as detailed as `debug’, but still very much info, like information about media switches.</dd> 
<dt>o</dt> 
<dd>NOTICE (0x04). Information about, e.g., calls to the builtin function calls.</dd> 
<dt>o</dt> 
<dd>WARNING (0x08). Something you should know about, but probably not affecting Yodl’s proper functioning  </dd> 
 
<dd>There also exists a level EMERG (0x80) which cannot be suppressed.</dd> 
 
<dd>The value `0x00’ represents `NONE’, the value `0xff’ represents `ALL’.</dd> 
 
<dd>When specifying multiple message levels using the hexadecimal form, their hexadecimal values should be binary-or-ed: adding them is ok, as long as you don’t specify `ALL’: <pre>    VERBOSITY()(0x06)
    COMMENT(this specifies `INFO’ and `NOTICE’)
        </pre> When specifying message levels by their names, the names may be truncated at a unique point. However, the message level names are interpreted case sensitively, so `INF’ for `INFO’ is recognized as such, but `info’ for `INFO’ isn’t. The following examples all specify verbosity levels INFO and NOTICE: <pre>    VERBOSITY()(I N)
    VERBOSITY()(N I)
    VERBOSITY()(NOT IN)
    VERBOSITY()(INFO NOTICE)
        </pre>  </dd> 
<dt>`WARNING’</dt> 
<dd>`WARNING’ takes one argument: text to display as a warning. The `yodl’ program makes sure that before showing the text, the current file and line number are printed. Other than this, `WARNING’ works just as `TYPEOUT’ (see section `[TYPEOUT]’).</dd> 
 
<dd>Note that an analogous function `ERROR’ exists, which prints a message and then terminates the program (see section `[ERROR]’).</dd>
</dl> <h2>FILES</h2>
<p>The files in <b>tmp/wip/macros</b> define the converter’s macro packages. The scripts <b>yodl2tex</b>, <b>yodl2html</b>, <b>yodl2man</b> etc. perform the conversions.</p> <h2>SEE ALSO</h2>
<p><b>yodl</b>(1), <b>yodlconverters</b>(1), <b>yodlletter</b>(7), <b>yodlmacros</b>(7), <b>yodlmanpage</b>(7), <b>yodlpost</b>(1), <b>yodlstriproff</b>(1), <b>yodltables</b>(7), <b>yodlverbinsert</b>(1).</p> <h2>BUGS</h2>
<p>--</p> <h2>AUTHOR</h2>
<p>Frank B. Brokken (f.b.brokken@rug.nl),</p>
