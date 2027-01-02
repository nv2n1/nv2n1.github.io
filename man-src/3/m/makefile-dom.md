---
title: "Makefile::DOM(3)"
name: "makefile-dom"
section: "3"
letter: "m"
url: "/docs/linux/man/3-makefile-dom/"
description: "Makefile::DOM – Simple DOM parser for Makefiles"
---

<p>Makefile::DOM – Simple DOM parser for Makefiles</p> <h2>VERSION</h2>
<p>This document describes Makefile::DOM 0.008 released on 18 November 2014.</p> <h2>DESCRIPTION</h2>
<p>This library can serve as an advanced lexer for (GNU) makefiles. It parses makefiles as &quot;documents&quot; and the parsing is lossless. The results are data structures similar to DOM trees. The DOM trees hold every single bit of the information in the original input files, including white spaces, blank lines and makefile comments. That means it's possible to reproduce the original makefiles from the DOM trees. In addition, each node of the DOM trees is modifiable and so is the whole tree, just like the PPI module used for Perl source parsing and the HTML::TreeBuilder module used for parsing HTML source.</p>
<p>If you're looking for a true GNU make parser that generates an AST, please see Makefile::Parser::GmakeDB instead.</p>
<p>The interface of &quot;Makefile::DOM&quot; mimics the API design of PPI. In fact, I've directly stolen the source code and POD documentation of PPI::Node, PPI::Element, and PPI::Dumper, with the full permission from the author of PPI, Adam Kennedy.</p>
<p>&quot;Makefile::DOM&quot; tries to be independent of specific makefile's syntax. The same set of DOM node types is supposed to get shared by different makefile DOM generators. For example, MDOM::Document::Gmake parses GNU makefiles and returns an instance of MDOM::Document, i.e., the root of the DOM tree while the NMAKE makefile lexer in the future, &quot;MDOM::Document::Nmake&quot;, also returns instances of the MDOM::Document class. Later, I'll also consider adding support for dmake and bsdmake.</p> <h2>Structure of the DOM</h2>
<p>Makefile DOM (MDOM) is a structured set of a series of data types. They provide a flexible document model conformed to the makefile syntax. Below is a complete list of the 19 MDOM classes in the current implementation where the indentation indicates the class inheritance relationships.</p>

<pre>    MDOM::Element
        MDOM::Node
            MDOM::Unknown
            MDOM::Assignment
            MDOM::Command
            MDOM::Directive
            MDOM::Document
                MDOM::Document::Gmake
            MDOM::Rule
                MDOM::Rule::Simple
                MDOM::Rule::StaticPattern
        MDOM::Token
            MDOM::Token::Bare
            MDOM::Token::Comment
            MDOM::Token::Continuation
            MDOM::Token::Interpolation
            MDOM::Token::Modifier
            MDOM::Token::Separator
            MDOM::Token::Whitespace
</pre>
<p>It's not hard to see that all of the MDOM classes inherit from the MDOM::Element class. MDOM::Token and MDOM::Node are its direct children. The former represents a string token which is atomic from the perspective of the lexer while the latter represents a structured node, which usually has one or more children, and serves as the container for other DOM::Element objects.</p>
<p>Next we'll show a few examples to demonstrate how to map DOM trees to particular makefiles.</p>
<dl> 
<dt>Case 1</dt> 
<dd>Consider the following simple &quot;hello, world&quot; makefile:  <pre>    all : ; echo &quot;hello, world&quot;
    </pre> <p>We can use the MDOM::Dumper class provided by Makefile::DOM to dump out the internal structure of its corresponding MDOM tree:</p>  <pre>    MDOM::Document::Gmake
      MDOM::Rule::Simple
        MDOM::Token::Bare         'all'
        MDOM::Token::Whitespace   ' '
        MDOM::Token::Separator    ':'
        MDOM::Token::Whitespace   ' '
        MDOM::Command
          MDOM::Token::Separator    ';'
          MDOM::Token::Whitespace   ' '
          MDOM::Token::Bare         'echo &quot;hello, world&quot;'
          MDOM::Token::Whitespace   '\n'
    </pre> <p>In this example, speparators &quot;:&quot; and &quot;;&quot; are all instances of the MDOM::Token::Separator class while spaces and new line characters are all represented as MDOM::Token::Whitespace. The other two leaf nodes, &quot;all&quot; and &quot;echo &quot;hello, world&quot;&quot; both belong to MDOM::Token::Bare.</p> <p>It's worth mentioning that, the space characters in the rule command &quot;echo &quot;hello, world&quot;&quot; were not represented as MDOM::Token::Whitespace. That's because in makefiles, the spaces in commands do not make any sense to &quot;make&quot; in syntax; those spaces are usually sent to shell programs verbatim. Therefore, the DOM parser does not try to recognize those spaces specifially so as to reduce memory use and the number of nodes. However, leading spaces and trailing new lines will still be recognized as MDOM::Token::Whitespace.</p> <p>On a higher level, it's a MDOM::Rule::Simple instance holding several &quot;Token&quot; and one MDOM::Command. On the highest level, it's the root node of the whole DOM tree, i.e., an instance of MDOM::Document::Gmake.</p> </dd> 
<dt>Case 2</dt> 
<dd>Below is a relatively complex example:  <pre>    a: foo.c  bar.h $(baz) # hello!
        @echo ...
    </pre> <p>It's corresponding DOM structure is</p>  <pre>  MDOM::Document::Gmake
    MDOM::Rule::Simple
      MDOM::Token::Bare         'a'
      MDOM::Token::Separator    ':'
      MDOM::Token::Whitespace   ' '
      MDOM::Token::Bare         'foo.c'
      MDOM::Token::Whitespace   '  '
      MDOM::Token::Bare         'bar.h'
      MDOM::Token::Whitespace   '\t'
      MDOM::Token::Interpolation   '$(baz)'
      MDOM::Token::Whitespace      ' '
      MDOM::Token::Comment         '# hello!'
      MDOM::Token::Whitespace      '\n'
    MDOM::Command
      MDOM::Token::Separator    '\t'
      MDOM::Token::Modifier     '@'
      MDOM::Token::Bare         'echo ...'
      MDOM::Token::Whitespace   '\n'
    </pre> <p>Compared to the previous example, here appears several new node types.</p> <p>The variable interpolation &quot;$(baz)&quot; on the first line of the original makefile corresponds to a MDOM::Token::Interpolation node in its MDOM tree. Similarly, the comment &quot;# hello&quot; corresponds to a MDOM::Token::Comment node.</p> <p>On the second line, the rule command indented by a tab character is still represented by a MDOM::Command object. Its first child node (or its first element) is also an MDOM::Token::Seperator instance corresponding to that tab. The command modifier &quot;@&quot; follows the &quot;Separator&quot; immediately, which is of type MDOM::Token::Modifier.</p> </dd> 
<dt>Case 3</dt> 
<dd>Now let's study a sample makefile with various global structures:  <pre>  a: b
  foo = bar
      # hello!
    </pre> <p>Here on the top level, there are three language structures: one rule &quot;&quot;a: b&quot;&quot;, one assignment statement &quot;foo = bar&quot;, and one comment &quot;# hello!&quot;.</p> <p>Its MDOM tree is shown below:</p>  <pre>  MDOM::Document::Gmake
    MDOM::Rule::Simple
      MDOM::Token::Bare                  'a'
      MDOM::Token::Separator            ':'
      MDOM::Token::Whitespace           ' '
      MDOM::Token::Bare                   'b'
      MDOM::Token::Whitespace           '\n'
    MDOM::Assignment
      MDOM::Token::Bare                  'foo'
      MDOM::Token::Whitespace           ' '
      MDOM::Token::Separator            '='
      MDOM::Token::Whitespace           ' '
      MDOM::Token::Bare                  'bar'
      MDOM::Token::Whitespace           '\n'
    MDOM::Token::Whitespace            '\t'
    MDOM::Token::Comment               '# hello!'
    MDOM::Token::Whitespace            '\n'
    </pre> <p>We can see that below the root node MDOM::Document::Gmake, there are MDOM::Rule::Simple, MDOM::Assignment, and MDOM::Comment three elements, as well as two MDOM::Token::Whitespace objects.</p> </dd>
</dl>
<p>It can be observed from the examples above that the MDOM representation for the makefile's lexical elements is rather loose. It only provides very limited structural representation instead of making a bad guess.</p> <h2>OPERATIONS FOR MDOM TREES</h2>
<p>Generating an MDOM tree from a GNU makefile only requires two lines of Perl code:</p>

<pre>    use MDOM::Document::Gmake;
    my $dom = MDOM::Document::Gmake-&gt;new('Makefile');
</pre>
<p>If the makefile source code being parsed is already stored in a Perl variable, say, $var, then we can construct an MDOM via the following code:</p>

<pre>    my $dom = MDOM::Document::Gmake-&gt;new(\$var);
</pre>
<p>Now $dom becomes the reference to the root of the MDOM tree and its type is now MDOM::Document::Gmake, which is also an instance of the MDOM::Node class.</p>
<p>Just as mentioned above, &quot;MDOM::Node&quot; is the container for other MDOM::Element instances. So we can retrieve some element node's value via its &quot;child&quot; method:</p>

<pre>    $node = $dom-&gt;child(3);
    # or $node = $dom-&gt;elements(0);
</pre>
<p>And we may also use the &quot;elements&quot; method to obtain the values of all the nodes:</p>

<pre>    @elems = $dom-&gt;elements;
</pre>
<p>For every MDOM node, its corresponding makefile source can be generated by invoking its &quot;content&quot; method.</p> <h2>BUGS AND TODO</h2>
<p>The current implementation of the MDOM::Document::Gmake lexer is based on a hand-written state machie. Although the efficiency of the engine is not bad, the code is rather complicated and messy, which hurts both extensibility and maintanabilty. So it's expected to rewrite the parser using some grammatical tools like the Perl 6 regex engine Pugs::Compiler::Rule or a yacc-style one like Parse::Yapp.</p> <h2>SOURCE REPOSITORY</h2>
<p>You can always get the latest source code of this module from its GitHub repository:</p>
<p>&lt;http://github.com/agentzh/makefile-dom-pm&gt;</p>
<p>If you want a commit bit, please let me know.</p> <h2>AUTHOR</h2>
<p>Yichun &quot;agentzh&quot; Zhang (章亦春) &lt;agentzh@gmail.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2006-2014 by Yichun &quot;agentzh&quot; Zhang (章亦春).</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>MDOM::Document, MDOM::Document::Gmake, PPI, Makefile::Parser::GmakeDB, makesimple.</p>
