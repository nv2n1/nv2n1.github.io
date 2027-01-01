---
title: "Parser::MGC(3)"
name: "parser-mgc"
section: "3"
letter: "p"
url: "/docs/linux/man/3-parser-mgc/"
description: "\"Parser::MGC\" – build simple recursive-descent parsers"
---

<p>&quot;Parser::MGC&quot; – build simple recursive-descent parsers</p> <h2>SYNOPSIS</h2>
<pre><code>   package My::Grammar::Parser;
   use base qw( Parser::MGC );
   sub parse
   {
      my $self = shift;
      $self-&gt;sequence_of( sub {
         $self-&gt;any_of(
            sub { $self-&gt;token_int },
            sub { $self-&gt;token_string },
            sub { \$self-&gt;token_ident },
            sub { $self-&gt;scope_of( "(", \&amp;parse, ")" ) }
         );
      } );
   }
   my $parser = My::Grammar::Parser-&gt;new;
   my $tree = $parser-&gt;from_file( $ARGV[0] );
   ...</code></pre><h2>DESCRIPTION</h2>
<p>This base class provides a low-level framework for building recursive-descent parsers that consume a given input string from left to right, returning a parse structure. It takes its name from the &quot;m//gc&quot; regexps used to implement the token parsing behaviour.</p>
<p>It provides a number of token-parsing methods, which each extract a grammatical token from the string. It also provides wrapping methods that can be used to build up a possibly-recursive grammar structure, by applying a structure around other parts of parsing code.</p> <h3>Backtracking</h3>
<p>Each method, both token and structural, atomically either consumes a prefix of the string and returns its result, or fails and consumes nothing. This makes it simple to implement grammars that require backtracking.</p>
<p>Several structure-forming methods have some form of &quot;optional&quot; behaviour; they can optionally consume some amount of input or take some particular choice, but if the code invoked inside that subsequently fails, the structure can backtrack and take some different behaviour. This is usually what is required when testing whether the structure of the input string matches some part of the grammar that is optional, or has multiple choices.</p>
<p>However, once the choice of grammar has been made, it is often useful to be able to fix on that one choice, thus making subsequent failures propagate up rather than taking that alternative behaviour. Control of this backtracking is given by the &quot;commit&quot; method; and careful use of this method is one of the key advantages that &quot;Parser::MGC&quot; has over more simple parsing using single regexps alone.</p> <h3>Stall Detection</h3>
<p>Most of the methods in this class have bounded execution time, but some methods (&quot;list_of&quot; and &quot;sequence_of&quot;) repeatedly recuse into other code to build up a list of results until some ending condition is reached. A possible class of bug is that whatever they recurse into might successfully match an empty string, and thus make no progress.</p>
<p>These methods will automatically detect this situation if they repeatedly encounter the same string position more than a certain number of times (given by the &quot;stallcount&quot; argument). If this count is reached, the entire parse attempt will be aborted by the &quot;die&quot; method.</p> <h2>CONSTRUCTOR</h2> <h3>new</h3>
<pre>   $parser = Parser::MGC-&gt;new( %args );
</pre>
<p>Returns a new instance of a &quot;Parser::MGC&quot; object. This must be called on a subclass that provides method of the name provided as &quot;toplevel&quot;, by default called &quot;parse&quot;.</p>
<p>Takes the following named arguments</p>
<dl> 
<dt>toplevel =&gt; STRING</dt> 
<dd>Name of the toplevel method to use to start the parse from. If not supplied, will try to use a method called &quot;parse&quot;.</dd> 
<dt>patterns =&gt; HASH</dt> 
<dd>Keys in this hash should map to quoted regexp (&quot;qr//&quot;) references, to override the default patterns used to match tokens. See &quot;PATTERNS&quot; below</dd> 
<dt>accept_0o_oct =&gt; BOOL</dt> 
<dd>If true, the &quot;token_int&quot; method will also accept integers with a &quot;0o&quot; prefix as octal.</dd> 
<dt>stallcount =&gt; INT</dt> 
<dd><i>Since version 0.21.</i> <p>The number of times that the stall-detector would have to see the same position before it aborts the parse attempt. If not supplied, a default of 10 will apply.</p> </dd>
</dl> <h2>PATTERNS</h2>
<p>The following pattern names are recognised. They may be passed to the constructor in the &quot;patterns&quot; hash, or provided as a class method under the name &quot;pattern_<i>name</i>&quot;.</p>
<ul> <li>ws <p>Pattern used to skip whitespace between tokens. Defaults to &quot;/[\s\n\t]+/&quot;</p> </li> <li>comment <p>Pattern used to skip comments between tokens. Undefined by default.</p> </li> <li>int <p>Pattern used to parse an integer by &quot;token_int&quot;. Defaults to &quot;/-?(?:0x[[:xdigit:]]+|[[:digit:]]+)/&quot;. If &quot;accept_0o_oct&quot; is given, then this will be expanded to match &quot;/0o[0-7]+/&quot; as well.</p> </li> <li>float <p>Pattern used to parse a floating-point number by &quot;token_float&quot;. Defaults to &quot;/-?(?:\d*\.\d+|\d+\.)(?:e-?\d+)?|-?\d+e-?\d+/i&quot;.</p> </li> <li>ident <p>Pattern used to parse an identifier by &quot;token_ident&quot;. Defaults to &quot;/[[:alpha:]_]\w*/&quot;</p> </li> <li>string_delim <p>Pattern used to delimit a string by &quot;token_string&quot;. Defaults to &quot;/[&quot;']/&quot;.</p> </li>
</ul> <h2>SUBCLASSING METHODS</h2>
<p>The following optional methods may be defined by subclasses, to customise their parsing.</p> <h3>on_parse_start</h3>
<pre>   $parser-&gt;on_parse_start;
</pre>
<p><i>Since version 0.21.</i></p>
<p>If defined, is invoked by the &quot;from_*&quot; method that begins a new parse operation, just before invoking the toplevel structure method.</p> <h3>on_parse_end</h3>
<pre>   $result = $parser-&gt;on_parse_end( $result );
</pre>
<p><i>Since version 0.21.</i></p>
<p>If defined, is invoked by the &quot;from_*&quot; method once it has finished the toplevel structure method. This is passed the tentative result from the structure method, and whatever it returns becomes the result of the &quot;from_*&quot; method itself.</p> <h2>METHODS</h2> <h3>from_string</h3>
<pre>   $result = $parser-&gt;from_string( $str );
</pre>
<p>Parse the given literal string and return the result from the toplevel method.</p> <h3>from_file</h3>
<pre>   $result = $parser-&gt;from_file( $file, %opts );
</pre>
<p>Parse the given file, which may be a pathname in a string, or an opened IO handle, and return the result from the toplevel method.</p>
<p>The following options are recognised:</p>
<dl> 
<dt>binmode =&gt; STRING</dt> 
<dd>If set, applies the given binmode to the filehandle before reading. Typically this can be used to set the encoding of the file.  <pre>   $parser-&gt;from_file( $file, binmode =&gt; &quot;:encoding(UTF-8)&quot; );
    </pre> </dd>
</dl> <h3>filename</h3>
<pre>   $filename = $parser-&gt;filename;
</pre>
<p><i>Since version 0.20.</i></p>
<p>Returns the name of the file currently being parsed, if invoked from within &quot;from_file&quot;.</p> <h3>from_reader</h3>
<pre>   $result = $parser-&gt;from_reader( \&amp;reader );
</pre>
<p><i>Since version 0.05.</i></p>
<p>Parse the input which is read by the &quot;reader&quot; function. This function will be called in scalar context to generate portions of string to parse, being passed the $parser object. The function should return &quot;undef&quot; when it has no more string to return.</p>

<pre>   $reader-&gt;( $parser );
</pre>
<p>Note that because it is not generally possible to detect exactly when more input may be required due to failed regexp parsing, the reader function is only invoked during searching for skippable whitespace. This makes it suitable for reading lines of a file in the common case where lines are considered as skippable whitespace, or for reading lines of input interactively from a user. It cannot be used in all cases (for example, reading fixed-size buffers from a file) because two successive invocations may split a single token across the buffer boundaries, and cause parse failures.</p> <h3>pos</h3>
<pre>   $pos = $parser-&gt;pos;
</pre>
<p><i>Since version 0.09.</i></p>
<p>Returns the current parse position, as a character offset from the beginning of the file or string.</p> <h3>take</h3>
<pre>   $str = $parser-&gt;take( $len );
</pre>
<p><i>Since version 0.16.</i></p>
<p>Returns the next $len characters directly from the input, prior to any whitespace or comment skipping. This does <i>not</i> take account of any end-of-scope marker that may be pending. It is intended for use by parsers of partially-binary protocols, or other situations in which it would be incorrect for the end-of-scope marker to take effect at this time.</p> <h3>where</h3>
<pre>   ( $lineno, $col, $text ) = $parser-&gt;where;
</pre>
<p>Returns the current parse position, as a line and column number, and the entire current line of text. The first line is numbered 1, and the first column is numbered 0.</p> <h3>fail</h3> <h3>fail_from</h3>
<pre>   $parser-&gt;fail( $message );
   $parser-&gt;fail_from( $pos, $message );
</pre>
<p><i>&quot;fail_from&quot;</i><i> since version 0.09.</i></p>
<p>Aborts the current parse attempt with the given message string. The failure message will include the line and column position, and the line of input that failed at the current parse position (&quot;fail&quot;), or a position earlier obtained using the &quot;pos&quot; method (&quot;fail_from&quot;).</p>
<p>This failure will propagate up to the inner-most structure parsing method that has not been committed; or will cause the entire parser to fail if there are no further options to take.</p> <h3>die</h3> <h3>die_from</h3>
<pre>   $parser-&gt;die( $message );
   $parser-&gt;die_from( $pos, $message );
</pre>
<p><i>Since version 0.20.</i></p>
<p>Throws an exception that propagates as normal for &quot;die&quot;, entirely out of the entire parser and to the caller of the toplevel &quot;from_*&quot; method that invoked it, bypassing all of the back-tracking logic.</p>
<p>This is much like using core's &quot;die&quot; directly, except that the message string will include the line and column position, and the line of input that the parser was working on, as it does in the &quot;fail&quot; method.</p>
<p>This method is intended for reporting fatal errors where the parsed input was correctly recognised at a grammar level, but is requesting something that cannot be fulfilled semantically.</p> <h3>warn</h3> <h3>warn_from</h3>
<pre>   $parser-&gt;warn( $message );
   $parser-&gt;warn_from( $pos, $message );
</pre>
<p><i>Since version 0.22.</i></p>
<p>Issues a warning as normal for the &quot;warn&quot; core Perl function, appending information to the message string giving the current line and column position and the line of input the parser was working on, as it does in the &quot;fail&quot; method.</p> <h3>at_eos</h3>
<pre>   $eos = $parser-&gt;at_eos;
</pre>
<p>Returns true if the input string is at the end of the string.</p> <h3>scope_level</h3>
<pre>   $level = $parser-&gt;scope_level;
</pre>
<p><i>Since version 0.05.</i></p>
<p>Returns the number of nested &quot;scope_of&quot; calls that have been made.</p> <h3>include_string</h3>
<pre>   $result = $parser-&gt;include_string( $str, %opts );
</pre>
<p><i>Since version 0.21.</i></p>
<p>Parses a given string into the existing parser object.</p>
<p>The current parser state is moved aside from the duration of this method, and is replaced by the given string. Then the toplevel parser method (or a different as specified) is invoked over it. Its result is returned by this method.</p>
<p>This would typically be used to handle some sort of &quot;include&quot; or &quot;macro expansion&quot; ability, by injecting new content in as if the current parse location had encountered it. Other than the internal parser state, other object fields are not altered, so whatever effects the invoked parsing methods will have on it can continue to inspect and alter it as required.</p>
<p>The following options are recognised:</p>
<dl> 
<dt>filename =&gt; STRING</dt> 
<dd>If set, provides a filename (or other descriptive text) to pretend for the source of this string. It need not be a real file on the filesystem; it could for example explain the source of the string in some other way. It is the value reported by the &quot;filename&quot; method and printed in failure messages.</dd> 
<dt>toplevel =&gt; STRING | CODE</dt> 
<dd>If set, provides the toplevel parser method to use within this inclusion, overriding the object's defined default.</dd>
</dl> <h2>STRUCTURE-FORMING METHODS</h2>
<p>The following methods may be used to build a grammatical structure out of the defined basic token-parsing methods. Each takes at least one code reference, which will be passed the actual $parser object as its first argument.</p>
<p>Anywhere that a code reference is expected also permits a plain string giving the name of a method to invoke. This is sufficient in many simple cases, such as</p>

<pre>   $self-&gt;any_of(
      'token_int',
      'token_string',
      ...
   );
</pre> <h3>maybe</h3>
<pre>   $ret = $parser-&gt;maybe( $code );
</pre>
<p>Attempts to execute the given $code in scalar context, and returns what it returned, accepting that it might fail. $code may either be a CODE reference or a method name given as a string.</p>

<pre>   $ret = $parser-&gt;maybe( $code, @args );
</pre>
<p><i>Since version 0.22</i> this method passes any additional arguments into the invoked code. This is especially useful if the $code is a method name.</p>
<p>If the code fails (either by calling &quot;fail&quot; itself, or by propagating a failure from another method it invoked) before it has invoked &quot;commit&quot;, then none of the input string will be consumed; the current parsing position will be restored. &quot;undef&quot; will be returned in this case.</p>
<p>If it calls &quot;commit&quot; then any subsequent failure will be propagated to the caller, rather than returning &quot;undef&quot;.</p>
<p>This may be considered to be similar to the &quot;?&quot; regexp qualifier.</p>

<pre>   sub parse_declaration
   {
      my $self = shift;
      [ $self-&gt;parse_type,
        $self-&gt;token_ident,
        $self-&gt;maybe( sub {
           $self-&gt;expect( &quot;=&quot; );
           $self-&gt;parse_expression
        } ),
      ];
   }
</pre> <h3>scope_of</h3>
<pre>   $ret = $parser-&gt;scope_of( $start, $code, $stop );
</pre>
<p>Expects to find the $start pattern, then attempts to execute the given $code, then expects to find the $stop pattern. Returns whatever the code returned. $code may either be a CODE reference of a method name given as a string.</p>
<p>While the code is being executed, the $stop pattern will be used by the token parsing methods as an end-of-scope marker; causing them to raise a failure if called at the end of a scope.</p>

<pre>   sub parse_block
   {
      my $self = shift;
      $self-&gt;scope_of( &quot;{&quot;, 'parse_statements', &quot;}&quot; );
   }
</pre>
<p>If the $start pattern is undefined, it is presumed the caller has already checked for this. This is useful when the stop pattern needs to be calculated based on the start pattern.</p>

<pre>   sub parse_bracketed
   {
      my $self = shift;
      my $delim = $self-&gt;expect( qr/[\(\[\&lt;\{]/ );
      $delim =~ tr/([&lt;{/)]&gt;}/;
      $self-&gt;scope_of( undef, 'parse_body', $delim );
   }
</pre>
<p>This method does not have any optional parts to it; any failures are immediately propagated to the caller.</p> <h3>committed_scope_of</h3>
<pre>   $ret = $parser-&gt;committed_scope_of( $start, $code, $stop );
</pre>
<p><i>Since version 0.16.</i></p>
<p>A variant of &quot;scope_of&quot; that calls &quot;commit&quot; after a successful match of the start pattern. This is usually what you want if using &quot;scope_of&quot; from within an &quot;any_of&quot; choice, if no other alternative following this one could possibly match if the start pattern has.</p> <h3>list_of</h3>
<pre>   $ret = $parser-&gt;list_of( $sep, $code );
</pre>
<p>Expects to find a list of instances of something parsed by $code, separated by the $sep pattern. Returns an ARRAY ref containing a list of the return values from the $code. A single trailing delimiter is allowed, and does not affect the return value. $code may either be a CODE reference or a method name given as a string. It is called in list context, and whatever values it returns are appended to the eventual result - similar to perl's &quot;map&quot;.</p>
<p>This method does not consider it an error if the returned list is empty; that is, that the scope ended before any item instances were parsed from it.</p>

<pre>   sub parse_numbers
   {
      my $self = shift;
      $self-&gt;list_of( &quot;,&quot;, 'token_int' );
   }
</pre>
<p>If the code fails (either by invoking &quot;fail&quot; itself, or by propagating a failure from another method it invoked) before it has invoked &quot;commit&quot; on a particular item, then the item is aborted and the parsing position will be restored to the beginning of that failed item. The list of results from previous successful attempts will be returned.</p>
<p>If it calls &quot;commit&quot; within an item then any subsequent failure for that item will cause the entire &quot;list_of&quot; to fail, propagating that to the caller.</p> <h3>sequence_of</h3>
<pre>   $ret = $parser-&gt;sequence_of( $code );
</pre>
<p>A shortcut for calling &quot;list_of&quot; with an empty string as separator; expects to find at least one instance of something parsed by $code, separated only by skipped whitespace.</p>
<p>This may be considered to be similar to the &quot;+&quot; or &quot;*&quot; regexp qualifiers.</p>

<pre>   sub parse_statements
   {
      my $self = shift;
      $self-&gt;sequence_of( 'parse_statement' );
   }
</pre>
<p>The interaction of failures in the code and the &quot;commit&quot; method is identical to that of &quot;list_of&quot;.</p> <h3>any_of</h3>
<pre>   $ret = $parser-&gt;any_of( @codes );
</pre>
<p><i>Since version 0.06.</i></p>
<p>Expects that one of the given code instances can parse something from the input, returning what it returned. Each code instance may indicate a failure to parse by calling the &quot;fail&quot; method or otherwise propagating a failure. Each code instance may either be a CODE reference or a method name given as a string.</p>
<p>This may be considered to be similar to the &quot;|&quot; regexp operator for forming alternations of possible parse trees.</p>

<pre>   sub parse_statement
   {
      my $self = shift;
      $self-&gt;any_of(
         sub { $self-&gt;parse_declaration; $self-&gt;expect(&quot;;&quot;) },
         sub { $self-&gt;parse_expression; $self-&gt;expect(&quot;;&quot;) },
         sub { $self-&gt;parse_block },
      );
   }
</pre>
<p>If the code for a given choice fails (either by invoking &quot;fail&quot; itself, or by propagating a failure from another method it invoked) before it has invoked &quot;commit&quot; itself, then the parsing position restored and the next choice will be attempted.</p>
<p>If it calls &quot;commit&quot; then any subsequent failure for that choice will cause the entire &quot;any_of&quot; to fail, propagating that to the caller and no further choices will be attempted.</p>
<p>If none of the choices match then a simple failure message is printed:</p>

<pre>   Found nothing parseable
</pre>
<p>As this is unlikely to be helpful to users, a better message can be provided by the final choice instead. Don't forget to &quot;commit&quot; before printing the failure message, or it won't count.</p>

<pre>   $self-&gt;any_of(
      'token_int',
      'token_string',
      ...,
      sub { $self-&gt;commit; $self-&gt;fail( &quot;Expected an int or string&quot; ) }
   );
</pre> <h3>commit</h3>
<pre>   $parser-&gt;commit;
</pre>
<p>Calling this method will cancel the backtracking behaviour of the innermost &quot;maybe&quot;, &quot;list_of&quot;, &quot;sequence_of&quot;, or &quot;any_of&quot; structure forming method. That is, if later code then calls &quot;fail&quot;, the exception will be propagated out of &quot;maybe&quot;, no further list items will be attempted by &quot;list_of&quot; or &quot;sequence_of&quot;, and no further code blocks will be attempted by &quot;any_of&quot;.</p>
<p>Typically this will be called once the grammatical structure alter has been determined, ensuring that any further failures are raised as real exceptions, rather than by attempting other alternatives.</p>

<pre>   sub parse_statement
   {
      my $self = shift;
      $self-&gt;any_of(
         ...
         sub {
            $self-&gt;scope_of( &quot;{&quot;,
               sub { $self-&gt;commit; $self-&gt;parse_statements; },
            &quot;}&quot; ),
         },
      );
   }
</pre>
<p>Though in this common pattern, &quot;committed_scope_of&quot; may be used instead.</p> <h2>TOKEN PARSING METHODS</h2>
<p>The following methods attempt to consume some part of the input string, to be used as part of the parsing process.</p> <h3>expect</h3>
<pre>   $str = $parser-&gt;expect( $literal );
   $str = $parser-&gt;expect( qr/pattern/ );
   @groups = $parser-&gt;expect( qr/pattern/ );
</pre>
<p>Expects to find a literal string or regexp pattern match, and consumes it. In scalar context, this method returns the string that was captured. In list context it returns the matching substring and the contents of any subgroups contained in the pattern.</p>
<p>This method will raise a parse error (by calling &quot;fail&quot;) if the regexp fails to match. Note that if the pattern could match an empty string (such as for example &quot;qr/\d*/&quot;), the pattern will always match, even if it has to match an empty string. This method will not consider a failure if the regexp matches with zero-width.</p> <h3>maybe_expect</h3>
<pre>   $str = $parser-&gt;maybe_expect( ... );
   @groups = $parser-&gt;maybe_expect( ... );
</pre>
<p><i>Since version 0.10.</i></p>
<p>A convenient shortcut equivalent to calling &quot;expect&quot; within &quot;maybe&quot;, but implemented more efficiently, avoiding the exception-handling set up by &quot;maybe&quot;. Returns &quot;undef&quot; or an empty list if the match fails.</p> <h3>substring_before</h3>
<pre>   $str = $parser-&gt;substring_before( $literal );
   $str = $parser-&gt;substring_before( qr/pattern/ );
</pre>
<p><i>Since version 0.06.</i></p>
<p>Expects to possibly find a literal string or regexp pattern match. If it finds such, consume all the input text before but excluding this match, and return it. If it fails to find a match before the end of the current scope, consumes all the input text until the end of scope and return it.</p>
<p>This method does not consume the part of input that matches, only the text before it. It is not considered a failure if the substring before this match is empty. If a non-empty match is required, use the &quot;fail&quot; method:</p>

<pre>   sub token_nonempty_part
   {
      my $self = shift;
      my $str = $parser-&gt;substring_before( &quot;,&quot; );
      length $str or $self-&gt;fail( &quot;Expected a string fragment before ,&quot; );
      return $str;
   }
</pre>
<p>Note that unlike most of the other token parsing methods, this method does not consume either leading or trailing whitespace around the substring. It is expected that this method would be used as part a parser to read quoted strings, or similar cases where whitespace should be preserved.</p> <h3>nonempty_substring_before</h3>
<pre>   $str = $parser-&gt;nonempty_substring_before( $literal );
   $str = $parser-&gt;nonempty_substring_before( qr/pattern/ );
</pre>
<p><i>Since version 0.20.</i></p>
<p>A variant of &quot;substring_before&quot; which fails if the matched part is empty.</p>
<p>The example above could have been written:</p>

<pre>   sub token_nonempty_part
   {
      my $self = shift;
      return $parser-&gt;nonempty_substring_before( &quot;,&quot; );
   }
</pre>
<p>This is often useful for breaking out of repeating loops; e.g.</p>

<pre>   sub token_escaped_string
   {
      my $self = shift;
      $self-&gt;expect( '&quot;' );
      my $ret = &quot;&quot;;
      1 while $self-&gt;any_of(
         sub { $ret .= $self-&gt;nonempty_substring_before( qr/%|$/m ); 1 }
         sub { my $escape = ( $self-&gt;expect( qr/%(.)/ ) )[1];
               $ret .= _handle_escape( $escape );
               1 },
         sub { 0 },
      )
      return $ret;
   }
</pre> <h3>generic_token</h3>
<pre>   $val = $parser-&gt;generic_token( $name, $re, $convert );
</pre>
<p><i>Since version 0.08.</i></p>
<p>Expects to find a token matching the precompiled regexp $re. If provided, the $convert CODE reference can be used to convert the string into a more convenient form. $name is used in the failure message if the pattern fails to match.</p>
<p>If provided, the $convert function will be passed the parser and the matching substring; the value it returns is returned from &quot;generic_token&quot;.</p>

<pre>   $convert-&gt;( $parser, $substr )
</pre>
<p>If not provided, the substring will be returned as it stands.</p>
<p>This method is mostly provided for subclasses to define their own token types. For example:</p>

<pre>   sub token_hex
   {
      my $self = shift;
      $self-&gt;generic_token( hex =&gt; qr/[0-9A-F]{2}h/, sub { hex $_[1] } );
   }
</pre> <h3>token_int</h3>
<pre>   $int = $parser-&gt;token_int;
</pre>
<p>Expects to find an integer in decimal, octal or hexadecimal notation, and consumes it. Negative integers, preceded by &quot;-&quot;, are also recognised.</p> <h3>token_float</h3>
<pre>   $float = $parser-&gt;token_float;
</pre>
<p><i>Since version 0.04.</i></p>
<p>Expects to find a number expressed in floating-point notation; a sequence of digits possibly prefixed by &quot;-&quot;, possibly containing a decimal point, possibly followed by an exponent specified by &quot;e&quot; followed by an integer. The numerical value is then returned.</p> <h3>token_number</h3>
<pre>   $number = $parser-&gt;token_number;
</pre>
<p><i>Since version 0.09.</i></p>
<p>Expects to find a number expressed in either of the above forms.</p> <h3>token_string</h3>
<pre>   $str = $parser-&gt;token_string;
</pre>
<p>Expects to find a quoted string, and consumes it. The string should be quoted using &quot;&quot;&quot; or &quot;'&quot; quote marks.</p>
<p>The content of the quoted string can contain character escapes similar to those accepted by C or Perl. Specifically, the following forms are recognised:</p>

<pre>   \a               Bell (&quot;alert&quot;)
   \b               Backspace
   \e               Escape
   \f               Form feed
   \n               Newline
   \r               Return
   \t               Horizontal Tab
   \0, \012         Octal character
   \x34, \x{5678}   Hexadecimal character
</pre>
<p>C's &quot;\v&quot; for vertical tab is not supported as it is rarely used in practice and it collides with Perl's &quot;\v&quot; regexp escape. Perl's &quot;\c&quot; for forming other control characters is also not supported.</p> <h3>token_ident</h3>
<pre>   $ident = $parser-&gt;token_ident;
</pre>
<p>Expects to find an identifier, and consumes it.</p> <h3>token_kw</h3>
<pre>   $keyword = $parser-&gt;token_kw( @keywords );
</pre>
<p>Expects to find a keyword, and consumes it. A keyword is defined as an identifier which is exactly one of the literal values passed in.</p> <h2>EXAMPLES</h2> <h3>Accumulating Results Using Variables</h3>
<p>Although the structure-forming methods all return a value, obtained from their nested parsing code, it can sometimes be more convenient to use a variable to accumulate a result in instead. For example, consider the following parser method, designed to parse a set of &quot;name: &quot;value&quot;&quot; assignments, such as might be found in a configuration file, or YAML/JSON-style mapping value.</p>

<pre>   sub parse_dict
   {
      my $self = shift;
      my %ret;
      $self-&gt;list_of( &quot;,&quot;, sub {
         my $key = $self-&gt;token_ident;
         exists $ret{$key} and $self-&gt;fail( &quot;Already have a mapping for '$key'&quot; );
         $self-&gt;expect( &quot;:&quot; );
         $ret{$key} = $self-&gt;parse_value;
      } );
      return \%ret
   }
</pre>
<p>Instead of using the return value from &quot;list_of&quot;, this method accumulates values in the %ret hash, eventually returning a reference to it as its result. Because of this, it can perform some error checking while it parses; namely, rejecting duplicate keys.</p> <h2>TODO</h2>
<ul> <li>Make unescaping of string constants more customisable. Possibly consider instead a &quot;parse_string_generic&quot; using a loop over &quot;substring_before&quot;.</li> <li>Easy ability for subclasses to define more token types as methods. Perhaps provide a class method such as  <pre>   __PACKAGE__-&gt;has_token( hex =&gt; qr/[0-9A-F]+/i, sub { hex $_[1] } );
    </pre> </li> <li>Investigate how well &quot;from_reader&quot; can cope with buffer splitting across other tokens than simply skippable whitespace</li>
</ul> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
