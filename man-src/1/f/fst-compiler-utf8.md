---
title: "fst-compiler-utf8(1)"
name: "fst-compiler-utf8"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fst-compiler-utf8/"
description: "fst-compiler, fst-compiler-utf8 – Two compilers for SFST programs"
---

<p>fst-compiler, fst-compiler-utf8 – Two compilers for SFST programs</p> <h2>SYNOPSIS</h2>
<pre><code>fst-compiler grammar-file [ output-file ]
fst-compiler-utf8 grammar-file [ output-file ]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>-c</b></dt> 
<dd>Store the transducer in compact format which is used by fst-infl2.</dd> 
<dt><b>-l</b></dt> 
<dd>Store the transducer in lowmem format.</dd> 
<dt><b>-s</b></dt> 
<dd>Switch surface and analysis layer of the transducer. You have to use this switch in order to use <i>fst-infl (fst-infl2, fst-infl3)</i> for generation rather than analysis.</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>fst-compiler</b> is a compiler for finite-state transducer programs. It generates a minimized finite state transducer which can be used with <i>fst-mor,</i> <i>fst-infl,</i> <i>fst-print,</i> <i>fst-compare,</i> <i>fst-parse,</i> and <i>fst-lattice.</i> The compact transducer representation which is generated with the -c flag, is supported by <i>fst-infl2,</i> <i>fst-train,</i> and <i>fst-match.</i> The memory-efficient transducer representation which is generated with the -l flag, is only supported by <i>fst-infl3.</i></p>
<p>The first program argument is the name of a file which contains the transducer program. The programming language is described below. The second argument is the name of the file to which the resulting transducer will be written in binary form. If a second argument is missing, the output will be written to <i>stdout.</i></p>
<p><i>fst-compiler-utf8</i> differs from <i>fst-compiler</i> only in the character encoding. <i>fst-compiler-utf8</i> supports UTF8 encoding of the source files whereas <i>fst-compiler</i> is to be used for 8-Bit character codes like latin1 which are an extension of the ASCII code. Information about the encoding is stored in the transducer files and used by the other SFST programs.</p> <h2>FILE FORMATS</h2>
<p>A transducer program consists of an (optional) sequence of <i>alphabet</i> and <i>variable</i> definitions followed by a single <i>transducer expression</i> which defines the result transducer.</p>
<p><small>Alphabet</small></p>
<p>An alphabet definition consists of the keyword ALPHABET followed by = and some transducer expression e.g.</p>
<dl> 
<dt> <br/> ALPHABET = [a-z]:[A-Z]</dt> 

</dl>
<p>This command redefines the alphabet as the set of symbol pairs occurring on the transitions of the transducer. Occurrences of two-level operators, negation operators and unquoted periods always have to be preceded by an alphabet definition.</p>
<p><small>Variables</small></p>
<p>There are two different types of variables. <i>Symbol set variables</i> are enclosed by hash signs (#) and take symbol sequences (see below) as values:</p>
<dl> 
<dt> <br/> #UC# = A-Z</dt> 
<dd>#LC# = a-z</dd>
</dl>
<p><i>Transducer variables</i> are enclosed by dollar signs and take transducer expressions as values:</p>
<dl> 
<dt> <br/> $MAP$ = [a-z]:[A-Z]+</dt> 
<dd>$MAP$ = [#LC#]:[#UC#]+</dd>
</dl>
<p>Variables whose name starts with the symbol `=' are special <i>agreement</i> variables. If an agreement variable occurs more than once in a transducer expression, it will always have the same value. Consider the following transducer program:</p>
<dl> 
<dt> <br/> $=1$ = [abc]</dt> 
<dd>$=1$ X $=1$</dd>
</dl>
<p>The result transducer recognizes the strings aXa, bXb, and cXc. Only acyclic transducers (i.e. transducers with a finite set of string mappings) can be assigned to agreement variables.</p>
<p><small>Symbols</small></p>
<p>A symbol is either</p>
<p>- a single character like A s 5,</p>
<p>- a quoted character like \* or \_,</p>
<dl> 
<dt>- a multi-character symbol like &lt;X&gt; or &lt;ab.c5&gt; (which is always</dt> 
<dd>enclosed in angle brackets) or</dd> 
<dt>- a backslash followed by a number which is the numeric code of the</dt> 
<dd>designated character</dd>
</dl>
<p>- the null symbol &lt;&gt;.</p>
<p><small>Symbol sequence</small></p>
<p>A symbol sequence is a sequence of characters, multi-character symbols and character ranges, e.g. a-z \. &lt;x&gt;.</p>
<p><small>symbol range</small></p>
<p>A symbol range is either</p>
<p>- a single symbol</p>
<p>- a symbol sequence enclosed in square brackets like [A-Za-z] or</p>
<p>- a symbol sequence starting with ^ and enclosed in square brackets like [^A-Za-z] (designating the complement of [a-zA-Z]) or</p>
<p>- the period (which represents any symbol from the alphabet)</p>
<p><small>Transducer expressions</small></p>
<p>A transducer expression (TE) is recursively defined as follows:</p>
<dl> 
<dt>- A pair of two symbol ranges separated by a colon is a TE.</dt> 
<dd> <p>[a-z]:[a-Z]</p> </dd> 
<dt>- A single symbol range like [a-z] is a TE.</dt> 
<dd>It is a short form for [a-z]:[a-z].</dd> 
<dt>- Two symbol sequences enclosed in braces and separated by a colon are</dt> 
<dd>a TE. {a[bc]}:{def} is equivalent to a:d b:e &lt;&gt;:f | a:d c:e &lt;&gt;:f.</dd> 
<dt>- X Y is a TE if X and Y are TEs.</dt> 
<dd>(Blanks are ignored unless they are quoted.)</dd> 
<dt>- (X) is a TE if X is a TE.</dt> 
 
<dt>- X op is a TE is X is a TE and op is either * (Kleene's star operator), +</dt> 
<dd>(Kleene's plus operator), or ? (optionality operator)</dd> 
<dt>- op X is a TE is X is a TE and op is either ! (negation operator), ^</dt> 
<dd>(target language extraction operator), _ (source language extraction operator), or ^_ (source and target switch operator).</dd> 
<dt>- X op Y is a TE is X and Y are TEs and op is either &amp; (conjunction</dt> 
<dd>operator), | (disjunction operator), || (composition operator), or - (subtraction operator)</dd> 
<dt>- L x op y R is a TE if L and R are TEs, x and y are symbol ranges and</dt> 
<dd>op is either =&gt; (two-level restriction), &lt;= (two-level coercion), or &lt;=&gt; (two-level restriction and coercion).</dd> 
<dt>- X op L__R is a TE if X, L and R are TEs and op is either ^-&gt; (upward</dt> 
<dd>replacement), _-&gt; (downward replacement), /-&gt; (leftward replacement) or \-&gt; (rightward replacement). Furthermore, L and R must define automata (i.e. which map their strings onto themselves). These operators correspond to Karttunen's replace operators. If the arrow is followed by a question mark (?), the replacement becomes optional.</dd> 
<dt>- X &lt;&lt; l is a TE if X is a TE, and l is either of the form</dt> 
<dd>a or the form a:b where a and b are single characters or symbols. The result is a transducer where l was freely inserted into X. The transducer ab &lt;&lt; c for instance is equivalent to c*ac*bc*.</dd> 
<dt>- X op Y L1__R2, ... , LN__RN is a TE if X,Y, L1 through LN and R1</dt> 
<dd>through RN are TEs, and op is either =&gt; (general restriction), &lt;= (general coercion), ^=&gt; (general surface restriction), ^&lt;= (general surface coercion), ^&lt;=&gt; (general surface restriction and coercion), _=&gt; (general deep restriction), _&lt;= (general deep coercion), _&lt;=&gt; (general deep restriction and coercion). (These operators were implemented following a suggestion by Anssi Yli-Jyra.)</dd> 
<dt>- &quot;fname&quot; is a TE. The compiler reads the file named fname and turns</dt> 
<dd>it into a transducer of the form line1|line2|line3|... where linex is the x-th line of the file. All characters other than : and \ are interpreted literally (i.e. not as operators). This TE is typically used e.g. to read morpheme list from a file.</dd> 
<dt>- &quot;&lt;fname&gt;&quot; is a TE. The compiler reads a pre-compiled transducer from</dt> 
<dd>the file named fname. This</dd>
</dl>
<p>Further Features</p>
<p>Comments start with the symbol % and extend up to the end of the line. Blanks are ignored unless they are quoted. Expressions terminate at the end of a line unless the end of line is preceded by a backslash. The command</p>
<dl> 
<dt>#include &quot;fname&quot;</dt> 

</dl>
<p>can be used to insert source code from a file named fname. The command</p>
<dl> 
<dt>RE &gt;&gt; &quot;fname&quot;</dt> 

</dl>
<p>stores the regular expression RE in the file fname. The command</p>
<dl> 
<dt>#use hopcroft</dt> 

</dl>
<p>tells the compiler to use the Hopcroft minimisation algorithm from now on, and</p>
<dl> 
<dt>#use default</dt> 

</dl>
<p>switches back to the default minimisation algorithm (Brzozowski). The command</p>
 <h2>EXAMPLE</h2>
<p>Here is an example of a simple transducer program. Assuming that the file &quot;adj-stems&quot; contains the two lines</p>
<p>easy late big</p>
<p>this transducer will correctly analyze the adjective forms easy, easier, easiest and late, later, and latest.</p>
<p>ALPHABET = [a-zA-Z] y:i e:&lt;&gt; &lt;ADJ&gt;:&lt;&gt;</p>
<p>$R$ = y&lt;=&gt;i (&lt;ADJ&gt;:&lt;&gt; e)</p>
<p>$R2$ = e&lt;=&gt;&lt;&gt; (&lt;ADJ&gt;:&lt;&gt; e)</p>
<p>$R$ = $R$ &amp; $R2$</p>
<p>$Stems$ = &quot;adj-stems&quot;</p>
<p>$S$ = $Stems$ &lt;ADJ&gt; (&lt;pos&gt;:&lt;&gt;|&lt;cmp&gt;:{er}|&lt;sup&gt;:{est})</p>
<p>$S$ || $R$</p>
 <h2>EXIT STATUS</h2>
<p><b>fst-compiler</b> returns 0 unless some error occurs.</p> <h2>BUGS</h2>
<p>The compiler gets the operator precedence wrong in case of two-level rules and interprets the expression &quot;ab c&lt;=&gt;d ef&quot; as &quot;a(b c&lt;=&gt;d (ef))&quot;. Therefore, you should always surround the left context of two-level rules with parenthesis: (ab) c&lt;=&gt;d (ef)</p> <h2>SEE ALSO</h2>
<p>fst-mor, fst-infl, fst-infl2, fst-infl3, fst-print, fst-compact, fst-parse, fst-compare, fst-compact, fst-lowmem, fst-lattice, fst-train</p> <h2>AUTHOR</h2>
<p>Helmut Schmid, Institute for Computational Linguistics, University of Stuttgart, Email: schmid@ims.uni-stuttgart.de, This software is available under the GNU Public License.</p>
