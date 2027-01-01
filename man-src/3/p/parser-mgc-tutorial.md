---
title: "Parser::MGC::Tutorial(3)"
name: "parser-mgc-tutorial"
section: "3"
letter: "p"
url: "/docs/linux/man/3-parser-mgc-tutorial/"
description: "Parser::MGC::Tutorial – tutorial to build simple recursive-descent parsers"
---

<p>Parser::MGC::Tutorial – tutorial to build simple recursive-descent parsers</p> <h2>INTRODUCTION</h2>
<p>Parser::MGC is an abstract base class that provides useful features to assist writing a parser.</p>
<p>A parser written using this module will be a subclass of &quot;Parser::MGC&quot;, which provides a &quot;parse&quot; method. For example, the following trivial parser accepts only input content matching the given regexp.</p>

<pre>   package ExampleParser;
   use base qw( Parser::MGC );
   sub parse
   {
      my $self = shift;
      $self-&gt;expect( qr/hello world/i );
      return 1;
   }
</pre>
<p>A program using this parser constructs an instance of it, and uses this instance to parse content. Content is passed either as string value to the &quot;from_string&quot; method, or from a named file or filehandle to the &quot;from_file&quot; method.</p>

<pre>   use feature qw( say );
   use ExampleParser;
   my $parser = ExampleParser-&gt;new;
   say $parser-&gt;from_string( &quot;Hello World&quot; );
</pre>
<p>When run, this program outputs the return value of the &quot;from_string&quot; method, which itself is the value returned by the &quot;parse&quot; method.</p>

<pre>   $ perl tut01.pl
   1
</pre>
<p>Content can also be provided by &quot;from_file&quot; instead:</p>

<pre>   use feature qw( say );
   use ExampleParser;
   my $parser = ExampleParser-&gt;new;
   say $parser-&gt;from_file( \*STDIN );
</pre> <h3>Returning Values</h3>
<p>Of course, a parser that simply returns 1 to say it matches may not be all that useful. Almost always when a parser is being used to match some input, it is because some values or structure are needed from this input, which should be returned to the caller.</p>
<p>The &quot;expect&quot; method attempts to match the next part of the input string with the given regexp, and returns the matching substring. A subsequent &quot;expect&quot; call will continue parsing where the previous one finished. &quot;Parser::MGC&quot; will automatically skip over whitespace between these calls, so most grammars that are whitespace-insensitive should not need to worry about this explicitly.</p>
<p>By using two &quot;expect&quot; calls, a parser can first examine that some given literal is present, and then return a matched substring from the input.</p>

<pre>   sub parse
   {
      my $self = shift;
      $self-&gt;expect( qr/hello/i );
      my $name = $self-&gt;expect( qr/\w+/ );
      return $name;
   }
</pre>

<pre> say $parser-&gt;from_string( &quot;Hello World&quot; );
</pre>

<pre>   $ perl tut02.pl
   World
</pre>
<p>Token methods make this easier by providing convenient shortcuts to commonly-used matching patterns.</p>

<pre>   sub parse
   {
      my $self = shift;
      $self-&gt;expect( qr/hello/i );
      return $self-&gt;token_ident;
   }
</pre>
<p>If instead we pass in a value that does not match the regexp, an exception is thrown, including details of how the parse failed.</p>

<pre>   say $parser-&gt;from_string( &quot;Hello, world!&quot; );
</pre>

<pre>   $ perl tut03.pl
   Expected (?i-xsm:hello world) on line 1 at:
   Hello, world!
   ^
</pre>
<p>A typical use of a parser is to form an Abstract Syntax Tree (AST) from a given input. In this case it is likely that the return value from the parse method will be some object the application can use to inspect the syntax.</p>

<pre>   sub parse
   {
      my $self = shift;
      my $num = $self-&gt;token_number;
      return MyGrammar::Expression::Number-&gt;new( $num );
   }
</pre> <h3>Indicating Failure</h3>
<p>While the basic methods such as &quot;expect&quot; and the various token methods will indicate a failure automatically, there may be cases in the grammar that more logic is required by the parser. If this logic wishes to indicate a failure in the input and cause back-tracking to occur, it can use the &quot;fail&quot; method.</p>

<pre>   sub parse
   {
      my $self = shift;
      my $num = $self-&gt;token_number;
      $num &gt;= 0 or $self-&gt;fail( &quot;Expected a non-negative number&quot; );
      return $num;
   }
</pre> <h2>STRUCTURE</h2>
<p>So far we've managed to parse simple patterns that could have been specified with a simple regular expression. Any parser for a nontrivial grammar will need other abilities as well; it will need to be able to choose from a list of alternatives, to be able to repeat patterns, and to form nested scopes to match other content within.</p>
<p>&quot;Parser::MGC&quot; provides a set of methods that take one or more &quot;CODE&quot; references that perform some parsing step, and form a higher-level construction out of them. These can be used to build more complex parsers out of simple ones. It is this recursive structure that gives &quot;Parser::MGC&quot; its main power over simple one-shot regexp matching.</p>
<p>Any nontrivial grammar is likely to be formed from multiple named rules. It is natural therefore to split the parser for such a grammar into methods whose names reflect the structure of the grammar to be parsed. Each of the structure-forming methods which takes &quot;CODE&quot; references invokes each by passing in the parser object itself as the first argument. This makes it simple to invoke sub-rules by passing references to method subs themselves, because the parser object will already be passed as the invocant.</p>
<p>The following examples will build together into a parser for a simple C-like expression language.</p> <h3>Optional Rules</h3>
<p>The simplest of the structure-forming methods, &quot;maybe&quot;, attempts to run the parser step it is given and if it succeeds, returns the value returned by that step. If it fails by throwing an exception, then the &quot;maybe&quot; call simply returns &quot;undef&quot; and resets the current parse position back to where it was before it started. This allows writing a grammar that includes an optional element, similar to the &quot;?&quot; quantifier in a regular expression.</p>

<pre>   sub parse_type
   {
      my $self = shift;
      my $storage = $self-&gt;maybe( sub {
         $self-&gt;token_kw(qw( static auto typedef ));
      } );
      return MyGrammar::Type-&gt;new( $self-&gt;parse_ident, $storage );
   }
</pre> <h3>Repeated Rules</h3>
<p>The next structure-forming method, &quot;sequence_of&quot;, attempts to run the parser step it is given multiple times until it fails, and returns an &quot;ARRAY&quot; reference collecting up all the return values from each iteration that succeeded. By itself, &quot;sequence_of&quot; can never fail; if the body never matches then it just yields an empty array and consumes nothing from the input. This allows writing a grammar that includes a repeating element, similar to the &quot;*&quot; quantifier in a regular expression.</p>

<pre>   sub parse_statements
   {
      my $self = shift;
      my $statements = $self-&gt;sequence_of( sub {
         $self-&gt;parse_statement;
      } );
      return MyGrammar::Statements-&gt;new( $statements );
   }
</pre>
<p>Often it is the case that the grammar requires at least one item to be present, and should not accept an empty parse of zero elements. This can be achieved in code by testing the size of the returned array, and using the &quot;fail&quot; method. This could be considered similar to the &quot;+&quot; quantifier in a regular expression.</p>

<pre>   sub parse_statements
   {
      my $self = shift;
      my $statements = $self-&gt;sequence_of( sub {
         $self-&gt;parse_statement;
      } );
      @$statements &gt; 0 or $self-&gt;fail( &quot;Expected at least one statement&quot; );
      return MyGrammar::Statements-&gt;new( $statements );
   }
</pre>
<p>Another case that often happens it that the grammar requires some simple separation pattern between each parsed item, such as a comma. The &quot;list_of&quot; method helps here because it automatically handles those separating patterns between the items, returning a reference to an array containing only the actual parsed items without the separators.</p>

<pre>   sub parse_expression_list
   {
      my $self = shift;
      my $exprs = $self-&gt;list_of( &quot;,&quot;, sub {
         $self-&gt;parse_expression;
      } );
      return MyGrammar::ExpressionList-&gt;new( $exprs );
   }
</pre> <h3>Alternate Rules</h3>
<p>To handle a choice of multiple different alternatives in the grammar, the &quot;any_of&quot; method takes an ordered list of parser steps, and attempts to invoke each in turn. It yields as its result the result of the first one of these that didn't fail. This allows writing a grammar that allows a choice of multiple different rules at some point, similar to the &quot;|&quot; alternation in a regular expression.</p>

<pre>   sub parse_statement
   {
      my $self = shift;
      $self-&gt;any_of(
         sub { $self-&gt;parse_declaration },
         sub { $self-&gt;parse_expression; $self-&gt;expect( ';' ); },
         sub { $self-&gt;parse_block_statement },
      );
   }
</pre> <h3>Scoping Rules</h3>
<p>The final structure-forming method has no direct analogy to a regular expression, though usually similar structures can be found. To handle the case where some nested structure has to be handled between opening and closing markers, the &quot;scope_of&quot; method can be used. It takes three arguments, being the opening marker, a parser step to handle the contents of the body, and the closing marker. It expects to find each of these in sequence, and returns the value that the inner parsing step returned.</p>
<p>However, what makes it more interesting is that during execution of the inner parsing step, the basic token functions all take into account the closing marker. No token function will return a result if the stream now looks like the scope closing marker. Instead, they'll all fail claiming to be at the end of the scope. This makes it much simpler to parse, for example, lists of values surrounded by braces.</p>

<pre>   sub parse_array_initialiser
   {
      my $self = shift;
      $self-&gt;scope_of( &quot;{&quot;, sub { $self-&gt;parse_expression_list }, &quot;}&quot; );
   }
</pre>
<p>During execution of the inner call to &quot;parse_expression_list&quot;, any occurrence in the stream of the &quot;}&quot; marker will appear to be the end of the stream, causing the inner call to stop at hopefully the right place (barring other syntax errors), and terminating correctly.</p> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
