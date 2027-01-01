---
title: "pt_pgen(3)"
name: "pt_pgen"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pt_pgen/"
description: "pt::pgen – Parser Generator"
---

<p>pt::pgen – Parser Generator</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require pt::pgen ?1.2?</p><p>::pt::pgen inputformat text resultformat ?options...?</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>Are you lost ? Do you have trouble understanding this document ? In that case please read the overview provided by the <i>Introduction to Parser Tools</i>. This document is the entrypoint to the whole system the current package is a part of.</p>
<p>This package provides a command implementing a <i>parser generator</i> taking parsing expression grammars as input.</p>
<p>It is the implementation of method <b>generate</b> of <b>pt</b>, the <i>Parser Tools Application</i>.</p>
<p>As such the intended audience of this document are people wishing to modify and/or extend this part of <b>pt</b>'s functionality. Users of <b>pt</b> on the other hand are hereby refered to the applications' manpage, i.e. <i>Parser Tools Application</i>.</p>
<p>It resides in the User Package Layer of Parser Tools.</p>
<p>IMAGE: arch_user_pkg</p> <h2>API</h2>
<dl> 
<dt><b>::pt::pgen</b> <i>inputformat</i> <i>text</i> <i>resultformat</i> ?<i>options...</i>?</dt> 
<dd>This command takes the parsing expression grammar in <i>text</i> (in the format specified by <i>inputformat</i>), and returns the same grammar in the format <i>resultformat</i> as the result of the command. <p>The two known input formats are <b>peg</b> and <b>json</b>. Introductions to them, including their formal specifications, can be found in the <i>PEG Language Tutorial</i> and <i>The JSON Grammar Exchange Format</i>. The packages used to parse these formats are</p> </dd>
</dl> <dl> 
<dt><b>peg</b></dt> 
<dd><b>pt::peg::from::peg</b></dd> 
<dt><b>json</b></dt> 
<dd><b>pt::peg::from::json</b></dd>
</dl> <p>On the output side the known formats, and the packages used to generate them are</p> <dl> 
<dt><b>c</b></dt> 
<dd><b>pt::peg::to::cparam</b></dd> 
<dt><b>container</b></dt> 
<dd><b>pt::peg::to::container</b></dd> 
<dt><b>critcl</b></dt> 
<dd><b>pt::peg::to::cparam</b> + <b>pt::cparam::configuration::critcl</b></dd> 
<dt><b>json</b></dt> 
<dd><b>pt::peg::to::json</b></dd> 
<dt><b>oo</b></dt> 
<dd><b>pt::peg::to::tclparam</b> + <b>pt::tclparam::configuration::tcloo</b></dd> 
<dt><b>peg</b></dt> 
<dd><b>pt::peg::to::peg</b></dd> 
<dt><b>snit</b></dt> 
<dd><b>pt::peg::to::tclparam</b> + <b>pt::tclparam::configuration::snit</b></dd>
<dd>The options supported by each of these formats are documented with their respective packages.</dd></dl> <h2>EXAMPLE</h2>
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
</pre><p>From this we create a snit-based parser using the script &quot;<i>gen</i>&quot;</p><pre>package require Tcl 8.5
package require fileutil
package require pt::pgen
lassign $argv name
set grammar [fileutil::cat $name.peg]
set pclass  [pt::pgen peg $gr snit -class $name -file  $name.peg -name  $name]
fileutil::writeFile $name.tcl $pclass
exit 0
</pre><p>calling it like</p><pre> tclsh8.5 gen calculator</pre><p>which leaves us with the parser package and class written to the file &quot;<i>calculator.tcl</i>&quot;. Assuming that this package is then properly installed in a place where Tcl can find it we can now use this class via a script like</p><pre>    package require calculator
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
<p>Going back to the last snippet of code, the execution of the parser for some input, note how the parser instance follows the specified <i>Parser API</i>.</p> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>pt</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>KEYWORDS</h2>
<p>EBNF, LL(k), PEG, TDPL, context-free languages, expression, grammar, matching, parser, parsing expression, parsing expression grammar, push down automaton, recursive descent, state, top-down parsing languages, transducer</p> <h2>CATEGORY</h2>
<p>Parsing and Grammars</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2009 Andreas Kupries &lt;andreas_kupries@users.sourceforge.net&gt;
</pre>
