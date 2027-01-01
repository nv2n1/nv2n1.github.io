---
title: "Spreadsheet::WriteExcel::Formula(3)"
name: "spreadsheet-writeexcel-formula"
section: "3"
letter: "s"
url: "/docs/linux/man/3-spreadsheet-writeexcel-formula/"
description: "Formula – A class for generating Excel formulas"
---

<p>Formula – A class for generating Excel formulas</p> <h2>SYNOPSIS</h2>
<pre><code>See the documentation for Spreadsheet::WriteExcel</code></pre><h2>DESCRIPTION</h2>
<p>This module is used by Spreadsheet::WriteExcel. You do not need to use it directly.</p> <h2>NOTES</h2>
<p>The following notes are to help developers and maintainers understand the sequence of operation. They are also intended as a pro-memoria for the author. ;-)</p>
<p>Spreadsheet::WriteExcel::Formula converts a textual representation of a formula into the pre-parsed binary format that Excel uses to store formulas. For example &quot;1+2*3&quot; is stored as follows: &quot;1E 01 00 1E 02 00 1E 03 00 05 03&quot;.</p>
<p>This string is comprised of operators and operands arranged in a reverse-Polish format. The meaning of the tokens in the above example is shown in the following table:</p>

<pre>    Token   Name        Value
    1E      ptgInt      0001   (stored as 01 00)
    1E      ptgInt      0002   (stored as 02 00)
    1E      ptgInt      0003   (stored as 03 00)
    05      ptgMul
    03      ptgAdd
</pre>
<p>The tokens and token names are defined in the &quot;Excel Developer's Kit&quot; from Microsoft Press. &quot;ptg&quot; stands for Parse ThinG (as in &quot;That lexer can't grok it, it's a parse thang.&quot;)</p>
<p>In general the tokens fall into two categories: operators such as &quot;ptgMul&quot; and operands such as &quot;ptgInt&quot;. When the formula is evaluated by Excel the operand tokens push values onto a stack. The operator tokens then pop the required number of operands off of the stack, perform an operation and push the resulting value back onto the stack. This methodology is similar to the basic operation of a reverse-Polish (RPN) calculator.</p>
<p>Spreadsheet::WriteExcel::Formula parses a formula using a &quot;Parse::RecDescent&quot; parser (at a later stage it may use a &quot;Parse::Yapp&quot; parser or &quot;Parse::FastDescent&quot;).</p>
<p>The parser converts the textual representation of a formula into a parse tree. Thus, &quot;1+2*3&quot; is converted into something like the following, &quot;e&quot; stands for expression:</p>

<pre>             e
           / | \
         1   +   e
               / | \
             2   *   3
</pre>
<p>The function &quot;_reverse_tree()&quot; recurses down through this structure swapping the order of operators followed by operands to produce a reverse-Polish tree. In other words the formula is converted from in-fix notation to post-fix. Following the above example the resulting tree would look like this:</p>

<pre>             e
           / | \
         1   e   +
           / | \
         2   3   *
</pre>
<p>The result of the recursion is a single array of tokens. In our example the simplified form would look like the following:</p>

<pre>    (1, 2, 3, *, +)
</pre>
<p>The actual return value contains some additional information to help in the secondary parsing stage:</p>

<pre>    (_num, 1, _num, 2, _num, 3, ptgMul, ptgAdd, _arg, 1)
</pre>
<p>The additional tokens are:</p>

<pre>    Token       Meaning
    _num        The next token is a number
    _str        The next token is a string
    _ref2d      The next token is a 2d cell reference
    _ref3d      The next token is a 3d cell reference
    _range2d    The next token is a 2d range
    _range3d    The next token is a 3d range
    _funcV       The next token is a function
    _arg        The next token is the number of args for a function
    _class      The next token is a function name
    _vol        The formula contains a voltile function
</pre>
<p>The &quot;_arg&quot; token is generated for all lists but is only used for functions that take a variable number of arguments.</p>
<p>The &quot;_class&quot; token indicates the start of the arguments to a function. This allows the post-processor to decide the &quot;class&quot; of the ref and range arguments that the function takes. The class can be reference, value or array. Since function calls can be nested, the class variable is stored on a stack in the @class array. The class of the ref or range is then read as the top element of the stack $class[-1]. When a &quot;_funcV&quot; is read it pops the class value.</p>
<p>Certain Excel functions such as <b>RAND()</b> and <b>NOW()</b> are designated as volatile and must be recalculated by Excel every time that a cell is updated. Any formulas that contain one of these functions has a specially formatted &quot;ptgAttr&quot; tag prepended to it to indicate that it is volatile.</p>
<p>A secondary parsing stage is carried out by &quot;parse_tokens()&quot; which converts these tokens into a binary string. For the &quot;1+2*3&quot; example this would give:</p>

<pre>    1E 01 00 1E 02 00 1E 03 00 05 03
</pre>
<p>This two-pass method could probably have been reduced to a single pass through the &quot;Parse::RecDescent&quot; parser. However, it was easier to develop and debug this way.</p>
<p>The token values and formula values are stored in the %ptg and %functions hashes. These hashes and the parser object $parser are exposed as global data. This breaks the OO encapsulation, but means that they can be shared by several instances of Spreadsheet::WriteExcel called from the same program.</p>
<p>Non-English function names can be added to the %functions hash using the &quot;function_locale.pl&quot; program in the &quot;examples&quot; directory of the distro. The supported languages are: German, French, Spanish, Portuguese, Dutch, Finnish, Italian and Swedish. These languages are not added by default because there are conflicts between functions names in different languages.</p>
<p>The parser is initialised by &quot;_init_parser()&quot;. The initialisation is delayed until the first formula is parsed. This eliminates the overhead of generating the parser in programs that are not processing formulas. (The parser should really be pre-compiled, this is to-do when the grammar stabilises).</p> <h2>AUTHOR</h2>
<p>John McNamara jmcnamara@cpan.org</p> <h2>COPYRIGHT</h2>
<p>Copyright MM-MMX, John McNamara.</p>
<p>All Rights Reserved. This module is free software. It may be used, redistributed and/or modified under the same terms as Perl itself.</p>
