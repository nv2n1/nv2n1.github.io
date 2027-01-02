---
title: "Statistics::R::IO::Parser(3)"
name: "statistics-r-io-parser"
section: "3"
letter: "s"
url: "/docs/linux/man/3-statistics-r-io-parser/"
description: "Statistics::R::IO::Parser – Functions for parsing R data files"
---

<p>Statistics::R::IO::Parser – Functions for parsing R data files</p> <h2>VERSION</h2>
<p>version 1.0002</p> <h2>SYNOPSIS</h2>
<pre><code>    use Statistics::R::IO::ParserState;
    use Statistics::R::IO::Parser;
    
    my $state = Statistics::R::IO::ParserState-&gt;new(
        data =&gt; 'file.rds'
    );
    say $state-&gt;at
    say $state-&gt;next-&gt;at;</code></pre><h2>DESCRIPTION</h2>
<p>You shouldn't create instances of this class, it exists mainly to handle deserialization of R data files by the &quot;IO&quot; classes.</p> <h2>FUNCTIONS</h2>
<p>This library is inspired by monadic parser frameworks from the Haskell world, like Packrat &lt;http://bford.info/packrat/&gt; or Parsec &lt;http://hackage.haskell.org/package/parsec&gt;. What this means is that <i>parsers</i> are constructed by combining simpler parsers.</p>
<p>The library offers a selection of basic parsers and combinators. Each of these is a function (think of it as a factory) that returns another function (the actual parser) which receives the current parsing state (Statistics::R::IO::ParserState) as the argument and returns a two-element array reference (called for brevity &quot;a pair&quot; in the following text) with the result of the parser in the first element and the new parser state in the second element. If the <i>parser</i> fails, say if the current state is &quot;a&quot; where a number is expected, it returns &quot;undef&quot; to signal failure.</p>
<p>The descriptions of individual functions below use a shorthand because the above mechanism is implied. Thus, when &quot;any_char&quot; is described as &quot;parses any character&quot;, it really means that calling &quot;any_char&quot; will return a function that when called with the current state will return &quot;a pair of the character...&quot;, etc.</p> <h3>CHARACTER PARSERS</h3>
<dl> 
<dt>any_char</dt> 
<dd>Parses any character, returning a pair of the character at the current State's position and the new state, advanced by one from the starting state. If the state is at the end (&quot;$state-&quot;eof&gt; is true), returns undef to signal failure.</dd> 
<dt>char $c</dt> 
<dd>Parses the given character $c, returning a pair of the character at the current State's position if it is equal to $c and the new state, advanced by one from the starting state. If the state is at the end (&quot;$state-&quot;eof&gt; is true) or the character at the current position is not $c, returns undef to signal failure.</dd> 
<dt>string $s</dt> 
<dd>Parses the given string $s, returning a pair of the sequence of characters starting at the current State's position if it is equal to $s and the new state, advanced by &quot;length($s)&quot; from the starting state. If the state is at the end (&quot;$state-&quot;eof&gt; is true) or the string starting at the current position is not $s, returns undef to signal failure.</dd>
</dl> <h3>NUMBER PARSERS</h3>
<dl> 
<dt>endianness [$end]</dt> 
<dd>When the $end argument is given, this functions sets the byte order used by parsers in the module to be little- (when $end is &quot;&lt;&quot;) or big-endian ($end is &quot;&gt;&quot;). This function changes the <b>module's</b> state and remains in effect until the next change. <p>When called with no arguments, &quot;endianness&quot; returns the current byte order in effect. The starting byte order is big-endian.</p> </dd> 
<dt>any_uint8, any_uint16, any_uint24, any_uint32</dt> 
<dd>Parses an 8-, 16-, 24-, and 32-bit <i>unsigned</i> integer, returning a pair of the integer starting at the current State's position and the new state, advanced by 1, 2, 3, or 4 bytes from the starting state, depending on the parser. The integer value is determined by the current value of &quot;endianness&quot;. If there are not enough elements left in the data from the current position, returns undef to signal failure.</dd> 
<dt>uint8 $n, uint16 $n, uint24 $n, uint32 $n</dt> 
<dd>Parses the specified 8-, 16-, 24-, and 32-bit <i>unsigned</i> integer $n, returning a pair of the integer at the current State's position if it is equal $n and the new state. The new state is advanced by 1, 2, 3, or 4 bytes from the starting state, depending on the parser. The integer value is determined by the current value of &quot;endianness&quot;. If there are not enough elements left in the data from the current position or the current position is not $n, returns undef to signal failure.</dd> 
<dt>any_int8, any_int16, any_int24, any_int32</dt> 
<dd>Parses an 8-, 16-, 24-, and 32-bit <i>signed</i> integer, returning a pair of the integer starting at the current State's position and the new state, advanced by 1, 2, 3, or 4 bytes from the starting state, depending on the parser. The integer value is determined by the current value of &quot;endianness&quot;. If there are not enough elements left in the data from the current position, returns undef to signal failure.</dd> 
<dt>int8 $n, int16 $n, int24 $n, int32 $n</dt> 
<dd>Parses the specified 8-, 16-, 24-, and 32-bit <i>signed</i> integer $n, returning a pair of the integer at the current State's position if it is equal $n and the new state. The new state is advanced by 1, 2, 3, or 4 bytes from the starting state, depending on the parser. The integer value is determined by the current value of &quot;endianness&quot;. If there are not enough elements left in the data from the current position or the current position is not $n, returns undef to signal failure.</dd> 
<dt>any_real32, any_real64</dt> 
<dd>Parses an 32- or 64-bit real number, returning a pair of the number starting at the current State's position and the new state, advanced by 4 or 8 bytes from the starting state, depending on the parser. The real value is determined by the current value of &quot;endianness&quot;. If there are not enough elements left in the data from the current position, returns undef to signal failure.</dd> 
<dt>any_int32_na, any_real64_na</dt> 
<dd>Parses a 32-bit <i>signed</i> integer or 64-bit real number, respectively, but recognizing R-style missing values (NAs): INT_MIN for integers and a special NaN bit pattern for reals. Returns a pair of the number value (&quot;undef&quot; if a NA) and the new state, advanced by 4 or 8 bytes from the starting state, depending on the parser. If there are not enough elements left in the data from the current position, returns undef to signal failure.</dd>
</dl> <h3>SEQUENCING</h3>
<dl> 
<dt>seq $p1, ...</dt> 
<dd>This combinator applies parsers $p1, ... in sequence, using the returned parse state of $p1 as the input parse state to $p2, etc. Returns a pair of the concatenation of all the parsers' results and the parsing state returned by the final parser. If any of the parsers returns undef, &quot;seq&quot; will return it immediately without attempting to apply any further parsers.</dd> 
<dt>many_till $p, $end</dt> 
<dd>This combinator applies a parser $p until parser $end succeeds. It does this by alternating applications of $end and $p; once $end succeeds, the function returns the concatenation of results of preceding applications of $p. (Thus, if $end succeeds immediately, the 'result' is an empty list.) Otherwise, $p is applied and must succeed, and the procedure repeats. Returns a pair of the concatenation of all the $p's results and the parsing state returned by the final parser. If any applications of $p returns undef, &quot;many_till&quot; will return it immediately.</dd> 
<dt>count $n, $p</dt> 
<dd>This combinator applies the parser $p exactly $n times in sequence, threading the parse state through each call. Returns a pair of the concatenation of all the parsers' results and the parsing state returned by the final application. If any application of $p returns undef, &quot;count&quot; will return it immediately without attempting any more applications.</dd> 
<dt>with_count [$num_p = any_uint32], $p</dt> 
<dd>This combinator first applies parser $num_p to get the number of times that $p should be applied in sequence. If only one argument is given, &quot;any_uint32&quot; is used as the default value of $num_p. (So &quot;with_count&quot; works by getting a number <i></i><i>$n</i><i></i> by applying $num_p and then calling &quot;count $n, $p&quot;.) Returns a pair of the concatenation of all the parsers' results and the parsing state returned by the final application. If the initial application of $num_p or any application of $p returns undef, &quot;with_count&quot; will return it immediately without attempting any more applications.</dd> 
<dt>choose $p1, ...</dt> 
<dd>This combinator applies parsers $p1, ... in sequence, until one of them succeeds, when it immediately returns the parser's result. If all of the parsers fail, &quot;choose&quot; fails and returns undef</dd>
</dl> <h3>COMBINATORS</h3>
<dl> 
<dt>bind $p1, $f</dt> 
<dd>This combinator applies parser $p1 and, if it succeeds, calls function $f using the first element of $p1's result as the argument. The call to $f needs to return a parser, which &quot;bind&quot; applies to the parsing state after $p1's application. <p>The &quot;bind&quot; combinator is an essential building block for most combinators described so far. For instance, &quot;with_count&quot; can be written as:</p>  <pre>    bind($num_p,
         sub {
             my $n = shift;
             count $n, $p;
         })
    </pre> </dd> 
<dt>mreturn $value</dt> 
<dd>Returns a parser that when applied returns $value without changing the parsing state.</dd> 
<dt>error $message</dt> 
<dd>Returns a parser that when applied croaks with the $message and the current parsing state.</dd>
</dl> <h3>SINGLETONS</h3>
<p>These functions are an interface to ParseState's singleton-related functions, &quot;add_singleton&quot; in ParseState and &quot;get_singleton&quot; in ParseState. They exist because certain types of objects in R data files, for instance environments, have to exist as unique instances, and any subsequent objects that include them refer to them by a &quot;reference id&quot;.</p>
<dl> 
<dt>add_singleton $singleton</dt> 
<dd>Adds the $singleton to the current parsing state. Returns a pair of $singleton and the new parsing state.</dd> 
<dt>get_singleton $ref_id</dt> 
<dd>Retrieves from the current parse state the singleton identified by $ref_id, returning a pair of the singleton and the (unchanged) state.</dd> 
<dt>reserve_singleton $p</dt> 
<dd>Preallocates a space for a singleton before running a given parser, and then assigns the parser's value to the singleton. Returns a pair of the singleton and the new parse state.</dd>
</dl> <h2>BUGS AND LIMITATIONS</h2>
<p>Instances of this class are intended to be immutable. Please do not try to change their value or attributes.</p>
<p>There are no known bugs in this module. Please see Statistics::R::IO for bug reporting.</p> <h2>SUPPORT</h2>
<p>See Statistics::R::IO for support and contact information.</p> <h2>AUTHOR</h2>
<p>Davor Cubranic &lt;cubranic@stat.ubc.ca&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2017 by University of British Columbia.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU General Public License, Version 3, June 2007
</pre>
