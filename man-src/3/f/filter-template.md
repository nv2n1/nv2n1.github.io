---
title: "Filter::Template(3)"
name: "filter-template"
section: "3"
letter: "f"
url: "/docs/linux/man/3-filter-template/"
description: "Filter::Template – a source filter for inline code templates (macros)"
---

<p>Filter::Template – a source filter for inline code templates (macros)</p> <h2>VERSION</h2>
<p>version 1.043</p> <h2>SYNOPSIS</h2>
<pre><code>        use Filter::Template;
        # use Filter::Template ( isa =&gt; 'SomeModule' );
        template max (one,two) {
                ((one) &gt; (two) ? (one) : (two))
        }
        print {% max $one, $two %}, "\n";
        const PI 3.14159265359
        print "PI\n";         # Constants are expanded inside strings.
        print "HAPPINESS\n";  # Also expanded due to naive parser.
        enum ZERO ONE TWO
        enum 12 TWELVE THIRTEEN FOURTEEN
        enum + FIFTEEN SIXTEEN SEVENTEEN
        # Prints numbers, due to naive parser.
        print "ZERO ONE TWO TWELVE THIRTEEN FOURTEEN FIFTEEN SIXTEEN SEVENTEEN\n";
        if ($expression) {      # include
                 ... lines of code ...
        }                       # include
        unless ($expression) {  # include
                ... lines of code ...
        } elsif ($expression) { # include
                ... lines of code ...
        } else {                # include
                ... lines of code ...
        }                       # include</code></pre><h2>DESCRIPTION</h2>
<p>Filter::Template is a Perl source filter that provides simple inline source code templates. Inlined source code can be significantly faster than subroutines, especially for small-scale functions like accessors and mutators. On the other hand, they are more difficult to maintain and use. Choose your trade-offs wisely.</p> <h3>Templates</h3>
<p>Code templates are defined with the &quot;template&quot; statement, which looks a lot like &quot;sub&quot;. Because this is a naive source filter, however, the open brace must be on the same line as the &quot;template&quot; keyword. Furthermore, the first closing brace in column zero ends a macro body.</p>

<pre>        template oops {
                die &quot;Oops&quot;;
        }
</pre>
<p>Templates are inserted into a program using a simple syntax that was adapted from other template libraries. It was chosen to be compatible with the Perl syntax highlighting of common text editors.</p>
<p>This inserts the body of &quot;template oops&quot;.</p>

<pre>        {% oops %}
</pre>
<p>Templates can have parameters. The syntax for template parameters was based on prototypes for Perl subroutines. The two main differences are that parameters are named, and sigils are not used.</p>

<pre>        template sum_2 (parameter_0, parameter_1) {
                print( parameter_0 + parameter_1, &quot;\n&quot; );
        }
</pre>
<p>To insert a template with parameters, simply list the parameters after the template name.</p>

<pre>        {% sum_2 $base, $increment %}
</pre>
<p>At expansion time, occurrences of the parameter names within the template are replaced with the source code provided in the template invocation. In the previous example, &quot;sum_2&quot; literally expands to</p>

<pre>  print( $base + $increment, &quot;\n&quot; );
</pre>
<p>and is then compiled by Perl.</p> <h3>Constants and Enumerations</h3>
<p>Filter::Template also defines &quot;const&quot; and &quot;enum&quot; keywords. They are essentially simplified templates without parameters.</p>
<p>&quot;const&quot; defines a constant that is replaced before compile time. Unlike Perl's native constants, these are not demoted to function calls when Perl is run in debugging or profiling mode.</p>

<pre>        const CONSTANT_NAME     'constant value'
        const ANOTHER_CONSTANT  23
</pre>
<p>Enumerations are like constants but several sequential integers can be defined in one statement. Enumerations start from zero by default:</p>

<pre>        enum ZEROTH FIRST SECOND
</pre>
<p>If the first parameter of an enumeration is a number, then the enumerated constants will start with that value:</p>

<pre>        enum 10 TENTH ELEVENTH TWELFTH
</pre>
<p>Enumerations may not span lines, but they can be continued. If the first enumeration parameter is the plus sign, then constants will start where the previous enumeration left off.</p>

<pre>        enum 13 THIRTEENTH FOURTEENTH  FIFTEENTH
        enum +  SIXTEENTH  SEVENTEENTH EIGHTEENTH
</pre> <h3>Conditional Code Inclusion (#ifdef)</h3>
<p>The preprocessor supports something like cpp's #if/#else/#endif by usurping a bit of Perl's conditional syntax. The following conditional statements will be evaluated at compile time if they are followed by the comment &quot;# include&quot;:</p>

<pre>        if (EXPRESSION) {      # include
                BLOCK;
        } elsif (EXPRESSION) { # include
                BLOCK;
        } else {               # include
                BLOCK;
        }                      # include
        unless (EXPRESSION) {  # include
                BLOCK;
        }                      # include
</pre>
<p>The code in each conditional statement's BLOCK will be included or excluded in the compiled code depending on the outcome of its EXPRESSION.</p>
<p>Conditional includes are nestable, but else and elsif must be on the same line as the previous block's closing brace, as they are in the previous example.</p>
<p>Filter::Template::UseBytes uses conditional code to define different versions of a {% use_bytes %} macro depending whether the &quot;bytes&quot; pragma exists.</p> <h2>IMPORTING TEMPLATES</h2>
<p>Filter::Template can import templates defined by another class. For example, this invocation imports the &quot;use_bytes&quot; template:</p>

<pre>        use Filter::Template ( isa =&gt; 'Filter::Template::UseBytes' );
</pre>
<p>Imported templates can be redefined in the current namespace.</p>
<p>Note: If the imported templates require additional Perl modules, any code which imports them must also &quot;use&quot; those modules.</p> <h2>DEBUGGING</h2>
<p>Filter::Template has three debugging constants which will only take effect if they are defined before the module is first used.</p>
<p>To trace source filtering in general, and to see the resulting code and operations performed on each line, define:</p>

<pre>        sub Filter::Template::DEBUG () { 1 }
</pre>
<p>To trace template invocations as they happen, define:</p>

<pre>        sub Filter::Template::DEBUG_INVOKE () { 1 }
</pre>
<p>To see template, constant, and enum definitions, define:</p>

<pre>        sub Filter::Template::DEBUG_DEFINE () { 1 }
</pre>
<p>To see warnings when a template or constant is redefined, define:</p>

<pre>        sub Filter::Template::DEFINE () { 1 }
</pre> <h2>CAVEATS</h2>
<p>Source filters are line-based, and so is the template language. The only constructs that may span lines are template definitions, and those <b>must</b> span lines.</p>
<p>Filter::Template does not parse perl. The regular expressions that detect and replace code are simplistic and may not do the right things when parsing challenging Perl syntax. Constants are replaced within strings, for example.</p>
<p>The regexp optimizer makes silly subexpressions like /(?:|m)/. That could be done better as /m?/ or /(?:jklm)?/ if the literal is longer than a single character.</p>
<p>The regexp optimizer does not optimize (?:x|y|z) as character classes.</p>
<p>The regexp optimizer is based on code in Ilya Zakharevich's Text::Trie. Better regexp optimizers were released afterwards, and Filter::Template should use one of them.</p> <h2>LINKS</h2> <h3>BUG TRACKER</h3>
<p>https://rt.cpan.org/Dist/Display.html?Status=Active&amp;Queue=Filter-Template</p> <h3>REPOSITORY</h3>
<p>http://github.com/rcaputo/filter-template http://gitorious.org/filter-template</p> <h3>OTHER RESOURCES</h3>
<p>http://search.cpan.org/dist/Filter-Template/</p> <h2>SEE ALSO</h2>
<p>Text::Trie, PAR, Filter::Template::UseBytes.</p> <h2>AUTHOR &amp; COPYRIGHT</h2>
<p>Filter::Template is Copyright 2000-2013 Rocco Caputo. Some parts are Copyright 2001 Matt Cashner. All rights reserved. Filter::Template is free software; you may redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>Filter::Template was previously known as POE::Preprocessor.</p>
