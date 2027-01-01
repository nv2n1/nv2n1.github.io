---
title: "Parser::MGC::Examples::EvaluateExpression(3)"
name: "parser-mgc-examples-evaluateexpression"
section: "3"
letter: "p"
url: "/docs/linux/man/3-parser-mgc-examples-evaluateexpression/"
description: "\"Parser::MGC::Examples::EvaluateExpression\" – an example parser to evaluate simple numerical expressions"
---

<p>&quot;Parser::MGC::Examples::EvaluateExpression&quot; – an example parser to evaluate simple numerical expressions</p> <h2>DESCRIPTION</h2>
<p>This evaluator-parser takes simple mathematical expressions involving the four basic arithmetic operators (+, -, *, /) applied to integers, and returns the numerical result. It handles operator precedence, with * and / having a higher level than + and -, and copes with parentheses.</p>
<p>Operator precedence is implemented by using two different parsing functions to handle the two different precedence levels.</p> <h3>Boilerplate</h3>
<p>We start off by declaring a package and subclassing Parser::MGC.</p>

<pre>   package ExprParser;
   use base qw( Parser::MGC );
   use strict;
   use warnings;
</pre> <h3>parse</h3>
<p>The topmost parsing function, &quot;parse&quot;, handles the outermost level of operator precedence, the + and - operators. It first parses a single term from the input by callling &quot;parse_term&quot; to obtain its value.</p>
<p>It then uses the &quot;any_of&quot; structure-forming method to look for either a + or - operator which would indicate another term will follow it. If it finds either of these, it parses the next term from after the operator by another call to &quot;parse_term&quot; and then adds or subtracts the value of it from the running total.</p>
<p>The &quot;any_of&quot; call itself is used as the conditional expression of a &quot;while&quot; loop, to ensure it gets called multiple times. Whenever another term has been parsed, the body function returns a true value, to indicate that the while loop should be invoked again. Only when there are no more + or - operators, indicating no more terms, does the body return false, causing the while loop to stop.</p>
<p>This continues until there are no more + or - operators, when the overall total value is returned to the caller.</p>

<pre>   sub parse
   {
      my $self = shift;
      my $val = $self-&gt;parse_term
      1 while $self-&gt;any_of(
         sub { $self-&gt;expect( &quot;+&quot; ); $val += $self-&gt;parse_term; 1 },
         sub { $self-&gt;expect( &quot;-&quot; ); $val -= $self-&gt;parse_term; 1 },
         sub { 0 },
      );
      return $val;
   }
</pre>
<p>This function recognises input matching the following EBNF grammar:</p>

<pre>   EXPR = TERM { ( '+' | '-' ) TERM };
</pre> <h3>parse_term</h3>
<p>Called by &quot;parse&quot;, the next function is &quot;parse_term&quot; which has a similar structure. This function implements the next level of operator precedence, of the * and / operators. In a similar fashion to the previous function, this one parses a single factor from the input by calling &quot;parse_factor&quot;, and then looks for * or / operators, multiplying or dividing the value by the next factor it expects to find after those. This continues until there are no more * or / operators, when the overall product is returned.</p>

<pre>   sub parse_term
   {
      my $self = shift;
      my $val = $self-&gt;parse_factor;
      1 while $self-&gt;any_of(
         sub { $self-&gt;expect( &quot;*&quot; ); $val *= $self-&gt;parse_factor; 1 },
         sub { $self-&gt;expect( &quot;/&quot; ); $val /= $self-&gt;parse_factor; 1 },
         sub { 0 },
      );
      return $val;
   }
</pre>
<p>This function recognises input matching the following EBNF grammar:</p>

<pre>   TERM = FACTOR { ( '*' | '/' ) FACTOR };
</pre> <h3>parse_factor</h3>
<p>Finally, the innermost &quot;parse_factor&quot; function is called by &quot;parse_term&quot; to parse out the actual numerical values. This is also the point at which the grammar can recurse, recognising a parenthesized expression. It uses an &quot;any_of&quot; with two alternative function bodies, to cover these two cases.</p>
<p>The first case, to handle a parenthesized sub-expression, consists of a call to &quot;scope_of&quot;. This call would expect to find a &quot;(&quot; symbol to indicate the parenthesized expression. If it finds one, it will recurse back to the toplevel &quot;parse&quot; method to obtain its value, then expects the final &quot;)&quot; symbol. The value of this factor is then the value of the sub-expression contained within the parentheses.</p>
<p>If the first case fails, because it does not find that leading &quot;(&quot; symbol, the second case is attempted instead. This handles an actual integer constant. This case is simply a call to the &quot;token_int&quot; method of the underlying class, which recognises various string forms of integer constants, returning their numerical value.</p>

<pre>   sub parse_factor
   {
      my $self = shift;
      $self-&gt;any_of(
         sub { $self-&gt;scope_of( &quot;(&quot;, sub { $self-&gt;parse }, &quot;)&quot; ) },
         sub { $self-&gt;token_int },
      );
   }
</pre>
<p>This function recognises input matching the following EBNF grammar:</p>

<pre>   FACTOR = '(' EXPR ')'
          | integer
</pre> <h2>EXAMPLES OF OPERATION</h2> <h3>A single integer</h3>
<p>The simplest form of operation of this parser is when it is given a single integer value as its input; for example &quot;15&quot;.</p>

<pre> INPUT:    15
 POSITION: ^
</pre>
<p>The outermost call to &quot;parse&quot; will call &quot;parse_term&quot;, which in turn calls &quot;parse_factor&quot;.</p>

<pre> INPUT:    15
 POSITION  ^
 CALLS:    parse
            =&gt; parse_term
             =&gt; parse_factor
</pre>
<p>The &quot;any_of&quot; inside &quot;parse_factor&quot; will first attempt to find a parenthesized sub-expression by using &quot;scope_of&quot;, but this will fail because it does not start with an open parenthesis symbol. The &quot;any_of&quot; will then attempt the second case, calling &quot;token_int&quot; which will succeed at obtaining an integer value from the input stream, consuming it by advancing the stream position. The value of 15 is then returned by &quot;parse_factor&quot; back to &quot;parse_term&quot; where it is stored in the $val lexical.</p>

<pre> INPUT:    15
 POSITION:   ^
 CALLS:    parse
            =&gt; parse_term -- $val = 15
</pre>
<p>At this point, the &quot;any_of&quot; inside &quot;parse_term&quot; will attempt to find a * or / operator, but both will fail because there is none, causing the final alternative function to be invoked, which stops the &quot;while&quot; loop executing. The value of 15 is then returned to the outer caller, &quot;parse&quot;. A similar process happens there, where it fails to find a + or - operator, and thus the final value of 15 is returned as the result of the entire parsing operation.</p>

<pre> INPUT:    15
 OUTPUT:   15
</pre> <h3>A simple sum of two integers</h3>
<p>Next lets consider a case that actually requires some real parsing, such as an expression requesting the sum of two values; &quot;6 + 9&quot;.</p>

<pre> INPUT:    6 + 9
 POSITION: ^
</pre>
<p>This parsing operation starts the same as the previous; with &quot;parse&quot; calling &quot;parse_term&quot; which in turn calls &quot;parse_factor&quot;.</p>

<pre> INPUT:    6 + 9
 POSITION: ^
 CALLS:    parse
            =&gt; parse_term
             =&gt; parse_factor
</pre>
<p>As before, the &quot;any_of&quot; inside &quot;parse_factor&quot; first attempts and fails to find a parenthesized sub-expression and so tries &quot;token_int&quot; instead. As before this obtains an integer value from the stream and advances the position. This value is again returned to &quot;parse_term&quot;. As before, the &quot;any_of&quot; attempts but fails to find a * or / operator so the value gets returned to &quot;parse&quot; to be stored in $val.</p>

<pre> INPUT:    6 + 9
 POSITION:  ^
 CALLS:    parse -- $val = 6
</pre>
<p>This time, the &quot;any_of&quot; in the outer &quot;parse&quot; method attempts to find a + operator and succeeds, because there is one at the next position in the stream. This causes the first case to continue, making another call to &quot;parse_term&quot;.</p>

<pre> INPUT:    6 + 9
 POSITION:    ^
 CALLS:    parse -- $val = 6
            =&gt; parse_term
</pre>
<p>This call to &quot;parse_term&quot; proceeds much like the first, eventually returning the value 9 by consuming it from the input stream. This value is added to $val by the code inside the &quot;any_of&quot; call.</p>

<pre> INPUT:    6 + 9
 POSITION:      ^
 CALLS:    parse -- $val = 15
</pre>
<p>&quot;parse&quot; then calls &quot;any_of&quot; a second time, which attempts to find another operator. This time there is none, so it returns false, which stops the &quot;while&quot; loop and the value is returned as the final result of the operation.</p>

<pre> INPUT:    6 + 9
 OUTPUT:   15
</pre> <h3>Operator precedence</h3>
<p>The two kinds of operators (+ and - vs * and /) are split across two different method calls to allow them to implement precedence; to say that some of the operators bind more tightly than others. Those operators that are implemented in more inwardly-nested functions bind tighter than the ones implemented further out.</p>
<p>To see this in operation consider an expression that mixes the two kinds of operators, such as &quot;15 - 2 * 3&quot;</p>

<pre> INPUT:    15 - 2 * 3
 POSITION: ^
</pre>
<p>The parsing operation starts by calling down from &quot;parse&quot; all the way to &quot;token_int&quot; which extracts the first integer, 15, from the stream and returns it all the way up to &quot;parse&quot; as before:</p>

<pre> INPUT:    15 - 2 * 3
 POSITION:   ^
 CALLS:    parse -- $val = 15
</pre>
<p>As before, the &quot;parse&quot; function looks for a * or - operator by its &quot;any_of&quot; test, and finds this time the - operator, which then causes it to call &quot;parse_term&quot; to parse its value:</p>

<pre> INPUT:    15 - 2 * 3
 POSITION:     ^
 CALLS:    parse -- $val = 15
            =&gt; parse_term
</pre>
<p>Again, &quot;parse_term&quot; starts by calling &quot;parse_factor&quot; which extracts the next integer from the stream and returns it. &quot;parse_factor&quot; temporarily stores that in its own $val lexical (which remember, is a lexical variable local to that call, so is distinct from the one in &quot;parse&quot;).</p>

<pre> INPUT:    15 - 2 * 3
 POSITION:       ^
 CALLS:    parse -- $val = 15
            =&gt; parse_term -- $val = 2
</pre>
<p>This time, when &quot;parse_term&quot; attempts its own &quot;any_of&quot; test to look for a * or / operator, it manages to find one. By a process similar to the way that the outer &quot;parse&quot; method forms a sum of terms, &quot;parse_term&quot; forms a product of factors by calling down to &quot;parse_factor&quot; and accumulating the result. Here it will call &quot;parse_factor&quot; again, which returns the value 3. This gets multiplied into $var.</p>

<pre> INPUT:    15 - 2 * 3
 POSITION:           ^
 CALLS:    parse -- $val = 15
            =&gt; parse_term -- $val = 6
</pre>
<p>&quot;parse_term&quot; will try again to look for a * or / operator, but this time fails to find one, and so returns its final result, 6, back to &quot;parse&quot;, which then subtracts it from its own $val.</p>

<pre> INPUT:    15 - 2 * 3
 POSITION:           ^
 CALLS:    parse -- $val = 9
</pre>
<p>The outer &quot;parse&quot; call similarly fails to find any more + or - operators and so returns the final result of the parsing operation.</p>

<pre> INPUT:    15 - 2 * 3
 OUTPUT:   9
</pre>
<p>By implementing the * and / operators separately in a different piece of logic inside the one that implements the + and - operators, we have ensured that they operate more greedily. That is, that they bind tighter, consuming their values first, before the outer + and - operators. This is the way that operator precedence is implemented.</p> <h3>Parentheses</h3>
<p>This grammar, like many others, provides a way for expressions to override the usual operator precedence by supplying a sub-expression in parentheses. The expression inside those parentheses is parsed in the usual way, and then its result stands in place of the entire parenthesized part, overriding whatever rules might have governed the order between those operators inside it and those outside.</p>
<p>In this parser we implement this as a recursive call, where one possibility of the innermost part (the &quot;parse_factor&quot; function or the &quot;FACTOR&quot; EBNF rule) is to recurse back to the outermost thing, inside parentheses. This example examines what happens to the input string &quot;(15 - 2) * 3&quot;.</p>

<pre> INPUT:    (15 - 2) * 3
 POSITION: ^
</pre>
<p>As with all the other examples the parsing operation starts by &quot;parse&quot; calling &quot;parse_term&quot; which calls &quot;parse_factor&quot;. This time, the first case within the &quot;any_of&quot; in &quot;parse_factor&quot; does successfully manage to find an open parenthesis, so consumes it. It then stores the close parenthesis pattern as the end-of-scope marker, and makes a recursive call back to the parse method again.</p>

<pre> INPUT:    (15 - 2) * 3
 POSITION:  ^
 CALLS:    parse
            =&gt; parse_term
             =&gt; parse_factor
              =&gt; parse                 EOS = &quot;)&quot;
</pre>
<p>The operation of the inner call to &quot;parse&quot; proceeds much like the first few examples, calling down through &quot;parse_term&quot; to &quot;parse_factor&quot; to obtain the 15.</p>

<pre> INPUT:    (15 - 2) * 3
 POSITION:    ^
 CALLS:    parse
            =&gt; parse_term
             =&gt; parse_factor
              =&gt; parse -- $val = 15    EOS = &quot;)&quot;
</pre>
<p>Similar to previous examples, this then finds the - operator, and parses another term to subtract from it.</p>

<pre> INPUT:    (15 - 2) * 3
 POSITION:        ^
 CALLS:    parse
            =&gt; parse_term
             =&gt; parse_factor
              =&gt; parse -- $val = 13    EOS = &quot;)&quot;
</pre>
<p>At this point, the &quot;any_of&quot; test in the inner call to &quot;parse&quot; tries again to look for a + or - operator, and this time fails because it believes it is at the end of the input. It isn't really at the end of the string, of course, but it believes it to be at the end because of the &quot;end-of-scope&quot; pattern that the call to &quot;scope_of&quot; established. This pretends that the input has finished whenever the next part of the input matches the end-of-scope pattern.</p>
<p>Because this inner call to &quot;parse&quot; now believes it has got to the end of its input, it returns its final answer back to the caller, which in this case was the &quot;scope_of&quot; call that &quot;parse_factor&quot; made. As the &quot;scope_of&quot; call returns, it consumes the input matching the end-of-scope pattern. This return value is then stored by &quot;parse_term&quot;.</p>

<pre> INPUT:    (15 - 2) * 3
 POSITION:         ^
 CALLS:    parse
            =&gt; parse_term -- $val = 13
</pre>
<p>At this point, &quot;parse_term&quot; proceeds as before, finding and extracting the * operator and calling &quot;parse_factor&quot; a second time, multiplying them together and returning that to the outer &quot;parse&quot; call.</p>

<pre> INPUT:    (15 - 2) * 3
 POSITION:             ^
 CALLS:    parse -- $val = 39
</pre>
<p>At this point &quot;parse&quot; fails to extract any more operators because it is at the (real) end of input, so returns the final answer.</p>

<pre> INPUT:    (15 - 2) * 3
 OUTPUT:   39
</pre> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
