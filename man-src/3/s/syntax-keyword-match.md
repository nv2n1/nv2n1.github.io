---
title: "Syntax::Keyword::Match(3)"
name: "syntax-keyword-match"
section: "3"
letter: "s"
url: "/docs/linux/man/3-syntax-keyword-match/"
description: "\"Syntax::Keyword::Match\" – a \"match/case\" syntax for perl"
---

<p>&quot;Syntax::Keyword::Match&quot; – a &quot;match/case&quot; syntax for perl</p> <h2>SYNOPSIS</h2>
<pre><code>   use v5.16;
   use Syntax::Keyword::Match;
   my $n = ...;
   match($n : ==) {
      case(1) { say "It's one" }
      case(2) { say "It's two" }
      case(3) { say "It's three" }
      case(4), case(5)
              { say "It's four or five" }
      case if($n &lt; 10)
              { say "It's less than ten" }
      default { say "It's something else" }
   }</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a syntax plugin that implements a control-flow block called &quot;match/case&quot;, which executes at most one of a choice of different blocks depending on the value of its controlling expression.</p>
<p>This is similar to C's &quot;switch/case&quot; syntax (copied into many other languages), or syntax provided by Switch::Plain.</p>
<p>This is an initial, experimental implementation. Furthermore, it is built as a non-trivial example use-case on top of XS::Parse::Keyword, which is also experimental. No API or compatibility guarantees are made at this time.</p> <h2>Experimental Features</h2>
<p>Some of the features of this module are currently marked as experimental (even within the context that the module itself is experimental). They will provoke warnings in the &quot;experimental&quot; category, unless silenced.</p>

<pre>   use Syntax::Keyword::Match qw( match :experimental(dispatch) );
   use Syntax::Keyword::Match qw( match :experimental );  # all of the above
</pre> <h2>KEYWORDS</h2> <h3>match</h3>
<pre>   match( EXPR : OP ) {
      ...
   }
</pre>
<p>A &quot;match&quot; statement provides the controlling expression, comparison operator, and sequence of &quot;case&quot; statements for a match operation. The expression is evaluated to yield a scalar value, which is then compared, using the comparison operator, against each of the &quot;case&quot; labels in the order they are written, topmost first. If a match is found then the body of the labelled block is executed. If no label matches but a &quot;default&quot; block is present, that will be executed instead. After a single inner block has been executed, no further tests are performed and execution continues from the statement following the &quot;match&quot; statement.</p>
<p>The braces following the &quot;match&quot; block must only contain &quot;case&quot; or &quot;default&quot; statements. Arbitrary code is not supported here.</p>
<p>Even though a &quot;match&quot; statement is a full statement and not an expression, it can still yield a value if it appears as the final statment in its containing &quot;sub&quot; or &quot;do&quot; block. For example:</p>

<pre>   my $result = do {
      match( $topic : == ) {
         case(1) { ... }
      }
   };
</pre>
<p>If the controlling expression introduces a new variable, that variable will be visible within any of the &quot;case&quot; blocks, and will go out of scope after the &quot;match&quot; statement finishes. This may be useful for temporarily storing the result of a more complex expression.</p>

<pre>   match( my $x = some_function_call() : == ) {
      case ...
   }
</pre>
<p><i>Comparison Operators</i></p>
<p>The comparison operator must be either &quot;eq&quot; (to compare cases as strings) or &quot;==&quot; (to compare them as numbers), or &quot;=~&quot; (to compare cases using regexps).</p>
<p><i>Since version 0.11 on any Perl release</i>, or previous versions on Perl releases 5.32 onwards, the &quot;isa&quot; operator is also supported, allowing dispatch based on what type of object the controlling expression gives.</p>

<pre>   match( $obj : isa ) {
      case(A::Package)       { ... }
      case(Another::Package) { ... }
   }
</pre>
<p>Remember that comparisons are made in the order they are written, from the top downwards. Therefore, if you list a derived class as well as a base class, make sure to put the derived class <b>before</b> the base class, or instances of that type will also match the base class &quot;case&quot; block and the derived one will never match.</p>

<pre>   class TheBase {}
   class Derived :isa(TheBase) {}
   match( $obj : isa ) {
      case(TheBase) { ... }
      case(Derived) {
         # This case will never match as the one above will always happen first
      }
   }
</pre>
<p><i>Since version 0.08</i> the operator syntax is parsed using XS::Parse::Infix, meaning that custom infix operators can be recognised, even on versions of perl that do not support the full &quot;PL_infix_plugin&quot; mechanism.</p> <h3>case</h3>
<pre>   case(VAL) { STATEMENTS... }
   case(VAL), case(VAL), ... { STATEMENTS... }
</pre>
<p>A &quot;case&quot; statement must only appear inside the braces of a &quot;match&quot;. It provides a block of code to run if the controlling expression's value matches the value given in the &quot;case&quot; statement, according to the comparison operator.</p>
<p>Multiple &quot;case&quot; statements are permitted for a single block. A value matching any of them will run the code inside the block.</p>
<p>If the value is a non-constant expression, such as a variable or function call, it will be evaluated as part of performing the comparison every time the &quot;match&quot; statement is executed. For best performance it is advised to extract values that won't need computing again into a variable or &quot;use constant&quot; that can be calculated just once at program startup; for example:</p>

<pre>   use constant CONDITION =&gt; a_function(&quot;with&quot;, &quot;arguments&quot;);
   match( $var : eq ) {
      case(CONDITION) { ... }
      ...
   }
</pre>
<p>The :experimental(dispatch) feature selects a more efficient handling of sequences of multiple &quot;case&quot; blocks with constant expressions. This handling is implemented with a custom operator that will entirely confuse modules like &quot;B::Deparse&quot; or optree inspectors like coverage tools so is not selected by default, but can be enabled for extra performance in critical sections.</p> <h3>case if</h3>
<pre>   case if(EXPR) { STATEMENTS... }
   case(VAL), case if(EXPR) { STATEMENTS... }
</pre>
<p><i>Since version 0.13.</i></p>
<p>A &quot;case&quot; statement may also be written &quot;case if&quot; with a boolean predicate expression in parentheses. This inserts a direct boolean test into the comparison logic, allowing for other logical tests that aren't easily expressed as uses of the comparison operator. As &quot;case if&quot; is an alternative to a regular &quot;case&quot;, they can be combined on a single code block if required.</p>
<p>For example, when testing an inequality in a selection of numerical &quot;==&quot; tests, or a single regexp test among some string &quot;eq&quot; tests.</p>

<pre>   match( $num : == ) {
      case(0)           { ... }
      case(1), case(2)  { ... }
      case if($num &lt; 5) { ... }
   }
</pre>

<pre>   match( $str : eq ) {
      case(&quot;abc&quot;)           { ... }
      case(&quot;def&quot;)           { ... }
      case if($str =~ m/g/) { ... }
   }
</pre>
<p>By default the match value is not assigned into a variable that is visible to &quot;case if&quot; expressions, but if needed a new lexical can be constructed by using a regular &quot;my&quot; assignment.</p>

<pre>   match( my $v = some_expression() : eq ) {
      case if($v =~ m/pattern/) { ... }
   }
</pre> <h3>default</h3>
<p>A &quot;default&quot; statement must only appear inside the braces of a &quot;match&quot;. If present, it must be the final choice, and there must only be one of them. It provides a block of code to run if the controlling expression's value did not match any of the given &quot;case&quot; labels.</p> <h2>COMPARISONS</h2>
<p>As this syntax is fairly similar to a few other ideas, the following comparisons may be useful.</p> <h3>Core perl's given/when syntax</h3>
<p>Compared to core perl's &quot;given/when&quot; syntax (available with &quot;use feature 'switch'&quot;), this syntax is initially visually very similar but actually behaves very differently. Core's &quot;given/when&quot; uses the smartmatch (&quot;~~&quot;) operator for its comparisons, which is complex, subtle, and hard to use correctly - doubly-so when comparisons against values stored in variables rather than literal constants are involved. It can be unpredictable whether string or numerical comparison are being used, for example. By comparison, this module requires the programmer to specify the comparison operator. The choice of string or numerical comparison is given in the source code - there can be no ambiguity.</p>
<p>Additionally, the &quot;isa&quot; operator is also permitted, which has no equivalent ability in smartmatch.</p>
<p>Also, the &quot;given/when&quot; syntax permits mixed code within a &quot;given&quot; block which is run unconditionally, or at least, until the first successful &quot;when&quot; statement is encountered. The syntax provided by this module requires that the only code inside a &quot;match&quot; block be a sequence of &quot;case&quot; statements. No other code is permitted.</p> <h3>Switch::Plain</h3>
<p>Like this module, Switch::Plain also provides a syntax where the programmer specifies whether the comparison is made using stringy or numerical semantics. &quot;Switch::Plain&quot; also permits additional conditions to be placed on &quot;case&quot; blocks, whereas this module does not.</p>
<p>Additionally, the &quot;isa&quot; operator is also permitted, which has no equivalent ability in &quot;Switch::Plain&quot;.</p> <h3>C's switch/case</h3>
<p>The C programming language provides a similar sort of syntax, using keywords named &quot;switch&quot; and &quot;case&quot;. One key difference between that and the syntax provided for Perl by this module is that in C the &quot;case&quot; labels really are just labels. The &quot;switch&quot; part of the statement effectively acts as a sort of computed &quot;goto&quot;. This often leads to bugs caused by forgetting to put a &quot;break&quot; at the end of a sequence of statements before the next &quot;case&quot; label; a situation called &quot;fallthrough&quot;. Such a mistake is impossible with this module, because every &quot;case&quot; is provided by a block. Once execution has finished with the block, the entire &quot;match&quot; statement is finished. There is no possibility of accidental fallthrough.</p>
<p>C's syntax only permits compiletime constants for &quot;case&quot; labels, whereas this module will also allow the result of any runtime expression.</p>
<p>Code written in C will perform identically even if any of the &quot;case&quot; labels and associated code are moved around into a different order. The syntax provided by this module notionally performs all of its tests in the order they are written in, and any changes of that order might cause a different result.</p> <h2>TODO</h2>
<p>This is clearly an early experimental work. There are many features to add, and design decisions to make. Rather than attempt to list them all here it would be best to check the RT bug queue at</p>
<p>&lt;https://rt.cpan.org/Dist/Display.html?Name=Syntax-Keyword-Match&gt;</p> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
