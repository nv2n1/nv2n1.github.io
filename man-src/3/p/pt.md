---
title: "pt(3)"
name: "pt"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pt/"
description: "pt – Parser Tools Application"
---

<p>pt – Parser Tools Application</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>pt generate resultformat ?options...? resultfile inputformat inputfile</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>Are you lost ? Do you have trouble understanding this document ? In that case please read the overview provided by the <i>Introduction to Parser Tools</i>. This document is the entrypoint to the whole system the current package is a part of.</p>
<p>This document describes <b>pt</b>, the main application of the module, a <i>parser generator</i>. Its intended audience are people who wish to create a parser for some language of theirs. Should you wish to modify the application instead, please see the section about the application's <b>Internals</b> for the basic references.</p>
<p>It resides in the User Application Layer of Parser Tools.</p>
<p>IMAGE: arch_user_app</p> <h2>COMMAND LINE</h2>
<dl> 
<dt><b>pt</b> <b>generate</b> <i>resultformat</i> ?<i>options...</i>? <i>resultfile</i> <i>inputformat</i> <i>inputfile</i></dt> 
<dd>This sub-command of the application reads the parsing expression grammar stored in the <i>inputfile</i> in the format <i>inputformat</i>, converts it to the <i>resultformat</i> under the direction of the (format-specific) set of options specified by the user and stores the result in the <i>resultfile</i>. <p>The <i>inputfile</i> has to exist, while the <i>resultfile</i> may be created, overwriting any pre-existing content of the file. Any missing directory in the path to the <i>resultfile</i> will be created as well.</p> <p>The exact form of the result for, and the set of options supported by the known result-formats, are explained in the upcoming sections of this document, with the list below providing an index mapping between format name and its associated section. In alphabetical order:</p>  </dd>
</dl> <dl> 
<dt><b>c</b></dt> 
<dd>A <i>resultformat</i>. See section <b>C Parser</b>.</dd> 
<dt><b>container</b></dt> 
<dd>A <i>resultformat</i>. See section <b>Grammar Container</b>.</dd> 
<dt><b>critcl</b></dt> 
<dd>A <i>resultformat</i>. See section <b>C Parser Embedded In Tcl</b>.</dd> 
<dt><b>json</b></dt> 
<dd>A <i>input</i>- and <i>resultformat</i>. See section <b>JSON Grammar Exchange</b>.</dd> 
<dt><b>oo</b></dt> 
<dd>A <i>resultformat</i>. See section <b>TclOO Parser</b>.</dd> 
<dt><b>peg</b></dt> 
<dd>A <i>input</i>- and <i>resultformat</i>. See section <b>PEG Specification Language</b>.</dd> 
<dt><b>snit</b></dt> 
<dd>A <i>resultformat</i>. See section <b>Snit Parser</b>.</dd>
</dl> <p>Of the seven possible results four are parsers outright (<b>c</b>, <b>critcl</b>, <b>oo</b>, and <b>snit</b>), one (<b>container</b>) provides code which can be used in conjunction with a generic parser (also known as a grammar interpreter), and the last two (<b>json</b> and <b>peg</b>) are doing double-duty as input formats, allowing the transformation of grammars for exchange, reformatting, and the like.</p>
<p>The created parsers fall into three categories:</p>
<p>.nf + --- C ---&gt; critcl, c | + --- specialized -+ | | ---+ + --- Tcl -&gt; snit, oo | + --- interpreted (Tcl) ------&gt; container .fi</p>
<dl> 
<dt><b>Specialized parsers implemented in C</b></dt> 
<dd>The fastest parsers are created when using the result formats <b>c</b> and <b>critcl</b>. The first returns the raw C code for the parser, while the latter wraps it into a Tcl package using <i>CriTcl</i>. <p>This makes the latter much easier to use than the former. On the other hand, the former can be adapted to the users' requirements through a multitude of options, allowing for things like usage of the parser outside of a Tcl environment, something the <b>critcl</b> format doesn't support. As such the <b>c</b> format is meant for more advanced users, or users with special needs.</p> <p>A disadvantage of all the parsers in this section is the need to run them through a C compiler to make them actually executable. This is not something everyone has the necessary tools for. The parsers in the next section are for people under such restrictions.</p> </dd> 
<dt><b>Specialized parsers implemented in Tcl</b></dt> 
<dd>As the parsers in this section are implemented in Tcl they are quite a bit slower than anything from the previous section. On the other hand this allows them to be used in pure-Tcl environments, or in environments which allow only a limited set of binary packages. In the latter case it will be advantageous to lobby for the inclusion of the C-based runtime support (notes below) into the environment to reduce the impact of Tcl's on the speed of these parsers. <p>The relevant formats are <b>snit</b> and <b>oo</b>. Both place their result into a Tcl package containing a <b>snit::type</b>, or TclOO <b>class</b> respectively.</p> <p>Of the supporting runtime, which is the package <b>pt::rde</b>, the user has to know nothing but that it does exist and that the parsers are dependent on it. Knowledge of the API exported by the runtime for the parsers' consumption is <i>not</i> required by the parsers' users.</p> </dd> 
<dt><b>Interpreted parsing implemented in Tcl</b></dt> 
<dd>The last category, grammar interpretation. This means that an interpreter for parsing expression grammars takes the description of the grammar to parse input for, and uses it guide the parsing process. This is the slowest of the available options, as the interpreter has to continually run through the configured grammar, whereas the specialized parsers of the previous sections have the relevant knowledge about the grammar baked into them. <p>The only places where using interpretation make sense is where the grammar for some input may be changed interactively by the user, as the interpretation allows for quick turnaround after each change, whereas the previous methods require the generation of a whole new parser, which is not as fast. On the other hand, wherever the grammar to use is fixed, the previous methods are much more advantageous as the time to generate the parser is minuscule compared to the time the parser code is in use.</p> <p>The relevant result format is <b>container</b>. It (quickly) generates grammar descriptions (instead of a full parser) which match the API expected by ParserTools' grammar interpreter. The latter is provided by the package <b>pt::peg::interp</b>.</p> </dd>
</dl>
<p>All the parsers generated by <b>critcl</b>, <b>snit</b>, and <b>oo</b>, and the grammar interpreter share a common API for access to the actual parsing functionality, making them all plug-compatible. It is described in the <i>Parser API</i> specification document.</p> <h2>PEG SPECIFICATION LANGUAGE</h2>
<p><b>peg</b>, a language for the specification of parsing expression grammars is meant to be human readable, and writable as well, yet strict enough to allow its processing by machine. Like any computer language. It was defined to make writing the specification of a grammar easy, something the other formats found in the Parser Tools do not lend themselves too.</p>
<p>For either an introduction to or the formal specification of the language, please go and read the <i>PEG Language Tutorial</i>.</p>
<p>When used as a result-format this format supports the following options:</p>
<dl> 
<dt><b>-file</b> string</dt> 
<dd>The value of this option is the name of the file or other entity from which the grammar came, for which the command is run. The default value is <b>unknown</b>.</dd> 
<dt><b>-name</b> string</dt> 
<dd>The value of this option is the name of the grammar we are processing. The default value is <b>a_pe_grammar</b>.</dd> 
<dt><b>-user</b> string</dt> 
<dd>The value of this option is the name of the user for which the command is run. The default value is <b>unknown</b>.</dd> 
<dt><b>-template</b> string</dt> 
<dd>The value of this option is a string into which to put the generated text and the values of the other options. The various locations for user-data are expected to be specified with the placeholders listed below. The default value is &quot;<b>@code@</b>&quot;.</dd>
</dl> <dl> 
<dt><b>@user@</b></dt> 
<dd>To be replaced with the value of the option <b>-user</b>.</dd> 
<dt><b>@format@</b></dt> 
<dd>To be replaced with the the constant <b>PEG</b>.</dd> 
<dt><b>@file@</b></dt> 
<dd>To be replaced with the value of the option <b>-file</b>.</dd> 
<dt><b>@name@</b></dt> 
<dd>To be replaced with the value of the option <b>-name</b>.</dd> 
<dt><b>@code@</b></dt> 
<dd>To be replaced with the generated text.</dd>
</dl> <h2>JSON GRAMMAR EXCHANGE</h2>
<p>The <b>json</b> format for parsing expression grammars was written as a data exchange format not bound to Tcl. It was defined to allow the exchange of grammars with PackRat/PEG based parser generators for other languages.</p>
<p>For the formal specification of the JSON grammar exchange format, please go and read <i>The JSON Grammar Exchange Format</i>.</p>
<p>When used as a result-format this format supports the following options:</p>
<dl> 
<dt><b>-file</b> string</dt> 
<dd>The value of this option is the name of the file or other entity from which the grammar came, for which the command is run. The default value is <b>unknown</b>.</dd> 
<dt><b>-name</b> string</dt> 
<dd>The value of this option is the name of the grammar we are processing. The default value is <b>a_pe_grammar</b>.</dd> 
<dt><b>-user</b> string</dt> 
<dd>The value of this option is the name of the user for which the command is run. The default value is <b>unknown</b>.</dd> 
<dt><b>-indented</b> boolean</dt> 
<dd>If this option is set the system will break the generated JSON across lines and indent it according to its inner structure, with each key of a dictionary on a separate line. <p>If the option is not set (the default), the whole JSON object will be written on a single line, with minimum spacing between all elements.</p> </dd> 
<dt><b>-aligned</b> boolean</dt> 
<dd>If this option is set the system will ensure that the values for the keys in a dictionary are vertically aligned with each other, for a nice table effect. To make this work this also implies that <b>-indented</b> is set. <p>If the option is not set (the default), the output is formatted as per the value of <b>indented</b>, without trying to align the values for dictionary keys.</p> </dd>
</dl> <h2>C PARSER EMBEDDED IN TCL</h2>
<p>The <b>critcl</b> format is executable code, a parser for the grammar. It is a Tcl package with the actual parser implementation written in C and embedded in Tcl via the <b>critcl</b> package.</p>
<p>This result-format supports the following options:</p>
<dl> 
<dt><b>-file</b> string</dt> 
<dd>The value of this option is the name of the file or other entity from which the grammar came, for which the command is run. The default value is <b>unknown</b>.</dd> 
<dt><b>-name</b> string</dt> 
<dd>The value of this option is the name of the grammar we are processing. The default value is <b>a_pe_grammar</b>.</dd> 
<dt><b>-user</b> string</dt> 
<dd>The value of this option is the name of the user for which the command is run. The default value is <b>unknown</b>.</dd> 
<dt><b>-class</b> string</dt> 
<dd>The value of this option is the name of the class to generate, without leading colons. The default value is <b>CLASS</b>. <p>For a simple value <b>X</b> without colons, like CLASS, the parser command will be <b>X</b>::<b>X</b>. Whereas for a namespaced value <b>X::Y</b> the parser command will be <b>X::Y</b>.</p> </dd> 
<dt><b>-package</b> string</dt> 
<dd>The value of this option is the name of the package to generate. The default value is <b>PACKAGE</b>.</dd> 
<dt><b>-version</b> string</dt> 
<dd>The value of this option is the version of the package to generate. The default value is <b>1</b>.</dd>
</dl> <h2>C PARSER</h2>
<p>The <b>c</b> format is executable code, a parser for the grammar. The parser implementation is written in C and can be tweaked to the users' needs through a multitude of options.</p>
<p>The <b>critcl</b> format, for example, is implemented as a canned configuration of these options on top of the generator for <b>c</b>.</p>
<p>This result-format supports the following options:</p>
<dl> 
<dt><b>-file</b> string</dt> 
<dd>The value of this option is the name of the file or other entity from which the grammar came, for which the command is run. The default value is <b>unknown</b>.</dd> 
<dt><b>-name</b> string</dt> 
<dd>The value of this option is the name of the grammar we are processing. The default value is <b>a_pe_grammar</b>.</dd> 
<dt><b>-user</b> string</dt> 
<dd>The value of this option is the name of the user for which the command is run. The default value is <b>unknown</b>.</dd> 
<dt><b>-template</b> string</dt> 
<dd>The value of this option is a string into which to put the generated text and the other configuration settings. The various locations for user-data are expected to be specified with the placeholders listed below. The default value is &quot;<b>@code@</b>&quot;.</dd>
</dl> <dl> 
<dt><b>@user@</b></dt> 
<dd>To be replaced with the value of the option <b>-user</b>.</dd> 
<dt><b>@format@</b></dt> 
<dd>To be replaced with the the constant <b>C/PARAM</b>.</dd> 
<dt><b>@file@</b></dt> 
<dd>To be replaced with the value of the option <b>-file</b>.</dd> 
<dt><b>@name@</b></dt> 
<dd>To be replaced with the value of the option <b>-name</b>.</dd> 
<dt><b>@code@</b></dt> 
<dd>To be replaced with the generated Tcl code.</dd>
<dd>The following options are special, in that they will occur within the generated code, and are replaced there as well.</dd></dl> <dl> 
<dt><b>@statedecl@</b></dt> 
<dd>To be replaced with the value of the option <b>state-decl</b>.</dd> 
<dt><b>@stateref@</b></dt> 
<dd>To be replaced with the value of the option <b>state-ref</b>.</dd> 
<dt><b>@strings@</b></dt> 
<dd>To be replaced with the value of the option <b>string-varname</b>.</dd> 
<dt><b>@self@</b></dt> 
<dd>To be replaced with the value of the option <b>self-command</b>.</dd> 
<dt><b>@def@</b></dt> 
<dd>To be replaced with the value of the option <b>fun-qualifier</b>.</dd> 
<dt><b>@ns@</b></dt> 
<dd>To be replaced with the value of the option <b>namespace</b>.</dd> 
<dt><b>@main@</b></dt> 
<dd>To be replaced with the value of the option <b>main</b>.</dd> 
<dt><b>@prelude@</b></dt> 
<dd>To be replaced with the value of the option <b>prelude</b>.</dd>
</dl> <dl> 
<dt><b>-state-decl</b> string</dt> 
<dd>A C string representing the argument declaration to use in the generated parsing functions to refer to the parsing state. In essence type and argument name. The default value is the string <b>RDE_PARAM p</b>.</dd> 
<dt><b>-state-ref</b> string</dt> 
<dd>A C string representing the argument named used in the generated parsing functions to refer to the parsing state. The default value is the string <b>p</b>.</dd> 
<dt><b>-self-command</b> string</dt> 
<dd>A C string representing the reference needed to call the generated parser function (methods ...) from another parser fonction, per the chosen framework (template). The default value is the empty string.</dd> 
<dt><b>-fun-qualifier</b> string</dt> 
<dd>A C string containing the attributes to give to the generated functions (methods ...), per the chosen framework (template). The default value is <b>static</b>.</dd> 
<dt><b>-namespace</b> string</dt> 
<dd>The name of the C namespace the parser functions (methods, ...) shall reside in, or a general prefix to add to the function names. The default value is the empty string.</dd> 
<dt><b>-main</b> string</dt> 
<dd>The name of the main function (method, ...) to be called by the chosen framework (template) to start parsing input. The default value is <b>__main</b>.</dd> 
<dt><b>-string-varname</b> string</dt> 
<dd>The name of the variable used for the table of strings used by the generated parser, i.e. error messages, symbol names, etc. The default value is <b>p_string</b>.</dd> 
<dt><b>-prelude</b> string</dt> 
<dd>A snippet of code to be inserted at the head of each generated parsing function. The default value is the empty string.</dd> 
<dt><b>-indent</b> integer</dt> 
<dd>The number of characters to indent each line of the generated code by. The default value is <b>0</b>.</dd> 
<dt><b>-comments</b> boolean</dt> 
<dd>A flag controlling the generation of code comments containing the original parsing expression a parsing function is for. The default value is <b>on</b>.</dd>
</dl> <h2>SNIT PARSER</h2>
<p>The <b>snit</b> format is executable code, a parser for the grammar. It is a Tcl package holding a <b>snit::type</b>, i.e. a class, whose instances are parsers for the input grammar.</p>
<p>This result-format supports the following options:</p>
<dl> 
<dt><b>-file</b> string</dt> 
<dd>The value of this option is the name of the file or other entity from which the grammar came, for which the command is run. The default value is <b>unknown</b>.</dd> 
<dt><b>-name</b> string</dt> 
<dd>The value of this option is the name of the grammar we are processing. The default value is <b>a_pe_grammar</b>.</dd> 
<dt><b>-user</b> string</dt> 
<dd>The value of this option is the name of the user for which the command is run. The default value is <b>unknown</b>.</dd> 
<dt><b>-class</b> string</dt> 
<dd>The value of this option is the name of the class to generate, without leading colons. Note, it serves double-duty as the name of the package to generate too, if option <b>-package</b> is not specified, see below. The default value is <b>CLASS</b>, applying if neither option <b>-class</b> nor <b>-package</b> were specified.</dd> 
<dt><b>-package</b> string</dt> 
<dd>The value of this option is the name of the package to generate, without leading colons. Note, it serves double-duty as the name of the class to generate too, if option <b>-class</b> is not specified, see above. The default value is <b>PACKAGE</b>, applying if neither option <b>-package</b> nor <b>-class</b> were specified.</dd> 
<dt><b>-version</b> string</dt> 
<dd>The value of this option is the version of the package to generate. The default value is <b>1</b>.</dd>
</dl> <h2>TCLOO PARSER</h2>
<p>The <b>oo</b> format is executable code, a parser for the grammar. It is a Tcl package holding a <b>TclOO</b> class, whose instances are parsers for the input grammar.</p>
<p>This result-format supports the following options:</p>
<dl> 
<dt><b>-file</b> string</dt> 
<dd>The value of this option is the name of the file or other entity from which the grammar came, for which the command is run. The default value is <b>unknown</b>.</dd> 
<dt><b>-name</b> string</dt> 
<dd>The value of this option is the name of the grammar we are processing. The default value is <b>a_pe_grammar</b>.</dd> 
<dt><b>-user</b> string</dt> 
<dd>The value of this option is the name of the user for which the command is run. The default value is <b>unknown</b>.</dd> 
<dt><b>-class</b> string</dt> 
<dd>The value of this option is the name of the class to generate, without leading colons. Note, it serves double-duty as the name of the package to generate too, if option <b>-package</b> is not specified, see below. The default value is <b>CLASS</b>, applying if neither option <b>-class</b> nor <b>-package</b> were specified.</dd> 
<dt><b>-package</b> string</dt> 
<dd>The value of this option is the name of the package to generate, without leading colons. Note, it serves double-duty as the name of the class to generate too, if option <b>-class</b> is not specified, see above. The default value is <b>PACKAGE</b>, applying if neither option <b>-package</b> nor <b>-class</b> were specified.</dd> 
<dt><b>-version</b> string</dt> 
<dd>The value of this option is the version of the package to generate. The default value is <b>1</b>.</dd>
</dl> <h2>GRAMMAR CONTAINER</h2>
<p>The <b>container</b> format is another form of describing parsing expression grammars. While data in this format is executable it does not constitute a parser for the grammar. It always has to be used in conjunction with the package <b>pt::peg::interp</b>, a grammar interpreter.</p>
<p>The format represents grammars by a <b>snit::type</b>, i.e. class, whose instances are API-compatible to the instances of the <b>pt::peg::container</b> package, and which are preloaded with the grammar in question.</p>
<p>This result-format supports the following options:</p>
<dl> 
<dt><b>-file</b> string</dt> 
<dd>The value of this option is the name of the file or other entity from which the grammar came, for which the command is run. The default value is <b>unknown</b>.</dd> 
<dt><b>-name</b> string</dt> 
<dd>The value of this option is the name of the grammar we are processing. The default value is <b>a_pe_grammar</b>.</dd> 
<dt><b>-user</b> string</dt> 
<dd>The value of this option is the name of the user for which the command is run. The default value is <b>unknown</b>.</dd> 
<dt><b>-mode</b> <b>bulk</b>|<b>incremental</b></dt> 
<dd>The value of this option controls which methods of <b>pt::peg::container</b> instances are used to specify the grammar, i.e. preload it into the container. There are two legal values, as listed below. The default is <b>bulk</b>.</dd>
</dl> <dl> 
<dt><b>bulk</b></dt> 
<dd>In this mode the methods <b>start</b>, <b>add</b>, <b>modes</b>, and <b>rules</b> are used to specify the grammar in a bulk manner, i.e. as a set of nonterminal symbols, and two dictionaries mapping from the symbols to their semantic modes and parsing expressions. <p>This mode is the default.</p> </dd> 
<dt><b>incremental</b></dt> 
<dd>In this mode the methods <b>start</b>, <b>add</b>, <b>mode</b>, and <b>rule</b> are used to specify the grammar piecemal, with each nonterminal having its own block of defining commands.</dd>
</dl> <dl> 
<dt><b>-template</b> string</dt> 
<dd>The value of this option is a string into which to put the generated code and the other configuration settings. The various locations for user-data are expected to be specified with the placeholders listed below. The default value is &quot;<b>@code@</b>&quot;.</dd>
</dl> <dl> 
<dt><b>@user@</b></dt> 
<dd>To be replaced with the value of the option <b>-user</b>.</dd> 
<dt><b>@format@</b></dt> 
<dd>To be replaced with the the constant <b>CONTAINER</b>.</dd> 
<dt><b>@file@</b></dt> 
<dd>To be replaced with the value of the option <b>-file</b>.</dd> 
<dt><b>@name@</b></dt> 
<dd>To be replaced with the value of the option <b>-name</b>.</dd> 
<dt><b>@mode@</b></dt> 
<dd>To be replaced with the value of the option <b>-mode</b>.</dd> 
<dt><b>@code@</b></dt> 
<dd>To be replaced with the generated code.</dd>
</dl> <h2>EXAMPLE</h2>
<p>In this section we are working a complete example, starting with a PEG grammar and ending with running the parser generated from it over some input, following the outline shown in the figure below:</p>
<p>IMAGE: flow</p>
<p>Our grammar, assumed to the stored in the file &quot;<i>calculator.peg</i>&quot; is</p> <pre>PEG calculator (Expression)
    Digit      &lt;- '0'/'1'/'2'/'3'/'4'/'5'/'6'/'7'/'8'/'9'       ;
    Sign       &lt;- '-' / '+'                                     ;
    Number     &lt;- Sign? Digit+                                  ;
    Expression &lt;- Term (AddOp Term)*                            ;
    MulOp      &lt;- '*' / '/'                                     ;
    Term       &lt;- Factor (MulOp Factor)*                        ;
    AddOp      &lt;- '+'/'-'                                       ;
    Factor     &lt;- '(' Expression ')' / Number                   ;
END;
</pre><p>From this we create a snit-based parser via</p><pre>pt generate snit calculator.tcl -class calculator -name calculator peg calculator.peg
</pre><p>which leaves us with the parser package and class written to the file &quot;<i>calculator.tcl</i>&quot;. Assuming that this package is then properly installed in a place where Tcl can find it we can now use this class via a script like</p><pre>    package require calculator
    lassign $argv input
    set channel [open $input r]
    set parser [calculator]
    set ast [$parser parse $channel]
    $parser destroy
    close $channel
    ... now process the returned abstract syntax tree ...
</pre><p>where the abstract syntax tree stored in the variable will look like</p> <pre>set ast {Expression 0 4
    {Factor 0 4
        {Term 0 2
            {Number 0 2
                {Digit 0 0}
                {Digit 1 1}
                {Digit 2 2}
            }
        }
        {AddOp 3 3}
        {Term 4 4
            {Number 4 4
                {Digit 4 4}
            }
        }
    }
}
</pre> <p>assuming that the input file and channel contained the text</p> <pre> 120+5</pre><p>A more graphical representation of the tree would be</p><p>.nf +- Digit 0 0 | 1 | | +- Term 0 2 --- Number 0 2 -+- Digit 1 1 | 2 | | | | +- Digit 2 2 | 0 | | Expression 0 4 --- Factor 0 4 -+----------------------------- AddOp 3 3 | + | | +- Term 4 4 --- Number 4 4 --- Digit 4 4 | 5 .fi</p>
<p>Regardless, at this point it is the user's responsibility to work with the tree to reach whatever goal she desires. I.e. analyze it, transform it, etc. The package <b>pt::ast</b> should be of help here, providing commands to walk such ASTs structures in various ways.</p>
<p>One important thing to note is that the parsers used here return a data structure representing the structure of the input per the grammar underlying the parser. There are <i>no</i> callbacks during the parsing process, i.e. no <i>parsing actions</i>, as most other parsers will have.</p>
<p>Going back to the last snippet of code, the execution of the parser for some input, note how the parser instance follows the specified <i>Parser API</i>.</p> <h2>INTERNALS</h2>
<p>This section is intended for users of the application which wish to modify or extend it. Users only interested in the generation of parsers can ignore it.</p>
<p>The main functionality of the application is encapsulated in the package <b>pt::pgen</b>. Please read it for more information.</p> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>pt</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>KEYWORDS</h2>
<p>EBNF, LL(k), PEG, TDPL, context-free languages, expression, grammar, matching, parser, parsing expression, parsing expression grammar, push down automaton, recursive descent, state, top-down parsing languages, transducer</p> <h2>CATEGORY</h2>
<p>Parsing and Grammars</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2009 Andreas Kupries &lt;andreas_kupries@users.sourceforge.net&gt;
</pre>
