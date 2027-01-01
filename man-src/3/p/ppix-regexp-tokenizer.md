---
title: "PPIx::Regexp::Tokenizer(3)"
name: "ppix-regexp-tokenizer"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ppix-regexp-tokenizer/"
description: "PPIx::Regexp::Tokenizer – Tokenize a regular expression"
---

<p>PPIx::Regexp::Tokenizer – Tokenize a regular expression</p> <h2>SYNOPSIS</h2>
<pre><code> use PPIx::Regexp::Dumper;
 PPIx::Regexp::Dumper-&gt;new( 'qr{foo}smx' )
     -&gt;print();</code></pre><h2>INHERITANCE</h2>
<p>&quot;PPIx::Regexp::Tokenizer&quot; is a PPIx::Regexp::Support.</p>
<p>&quot;PPIx::Regexp::Tokenizer&quot; has no descendants.</p> <h2>DESCRIPTION</h2>
<p>This class provides tokenization of the regular expression.</p> <h2>METHODS</h2>
<p>This class provides the following public methods. Methods not documented here (or documented below under &quot;EXTERNAL TOKENIZERS&quot;) are private, and unsupported in the sense that the author reserves the right to change or remove them without notice.</p> <h3>new</h3>
<pre> my $tokenizer = PPIx::Regexp::Tokenizer-&gt;new( 'xyzzy' );
</pre>
<p>This static method instantiates the tokenizer. You must pass it the regular expression to be parsed, either as a string or as a PPI::Element of some sort. You can also pass optional name/value pairs of arguments. The option names are specified <b>without</b> a leading dash. Supported options are:</p>
<dl> 
<dt>default_modifiers array_reference</dt> 
<dd>This argument specifies default statement modifiers. It is optional, but if specified must be an array reference. See the PPIx::Regexp <b>new()</b> documentation for the details.</dd> 
<dt>encoding name</dt> 
<dd>This option specifies the encoding of the string to be tokenized. If specified, an &quot;Encode::decode&quot; is done on the string (or the &quot;content&quot; of the PPI class) before it is tokenized.</dd> 
<dt>index_locations</dt> 
<dd>This Boolean option specifies that the locations of the generated tokens are to be computed.</dd> 
<dt>strict boolean</dt> 
<dd>This option specifies whether tokenization should assume &quot;use re 'strict';&quot; is in effect. <p>The 'strict' pragma was introduced in Perl 5.22, and its documentation says that it is experimental, and that there is no commitment to backward compatibility. The same applies to the tokenization produced when this option is asserted.</p> </dd> 
<dt>trace number</dt> 
<dd>Specifying a positive value for this option causes a trace of the tokenization. This option is unsupported in the sense that the author reserves the right to alter it without notice. <p>If this option is unspecified, the value comes from environment variable &quot;PPIX_REGEXP_TOKENIZER_TRACE&quot; (see &quot;ENVIRONMENT VARIABLES&quot;). If this environment variable does not exist, the default is 0.</p> </dd>
</dl>
<p>Undocumented options are unsupported.</p>
<p>The returned value is the instantiated tokenizer, or &quot;undef&quot; if instantiation failed. In the latter case a call to &quot;errstr&quot; will return the reason.</p> <h3>content</h3>
<pre> print $tokenizer-&gt;content();
</pre>
<p>This method returns the string being tokenized. This will be the result of the PPI::Element-&gt;<b>content()</b> method if the object was instantiated with a PPI::Element.</p> <h3>default_modifiers</h3>
<pre> print join ', ', @{ $tokenizer-&gt;default_modifiers() };
</pre>
<p>This method returns a reference to a copy of the array passed to the &quot;default_modifiers&quot; argument to <b>new()</b>. If this argument was not used to instantiate the object, the return is a reference to an empty array.</p> <h3>encoding</h3>
<p>This method returns the encoding of the data being parsed, if one was set when the class was instantiated; otherwise it simply returns undef.</p> <h3>errstr</h3>
<pre> my $tokenizer = PPIx::Regexp::Tokenizer-&gt;new( 'xyzzy' )
     or die PPIx::Regexp::Tokenizer-&gt;errstr();
</pre>
<p>This static method returns an error description if tokenizer instantiation failed.</p> <h3>failures</h3>
<pre> print $tokenizer-&gt;failures(), &quot; tokenization failures\n&quot;;
</pre>
<p>This method returns the number of tokenization failures encountered. A tokenization failure is represented in the output token stream by a PPIx::Regexp::Token::Unknown.</p> <h3>modifier</h3>
<pre> $tokenizer-&gt;modifier( 'x' )
     and print &quot;Tokenizing an extended regular expression\n&quot;;
</pre>
<p>This method returns true if the given modifier character was found on the end of the regular expression, and false otherwise.</p>
<p>Starting with version 0.036_01, if the argument is a single-character modifier followed by an asterisk (intended as a wild card character), the return is the number of times that modifier appears. In this case an exception will be thrown if you specify a multi-character modifier (e.g. 'ee*'), or if you specify one of the match semantics modifiers (e.g. 'a*').</p>
<p>If called by an external tokenizer, this method returns true if if the given modifier was true at the current point in the tokenization.</p> <h3>next_token</h3>
<pre> my $token = $tokenizer-&gt;next_token();
</pre>
<p>This method returns the next token in the token stream, or nothing if there are no more tokens.</p> <h3>significant</h3>
<p>This method exists simply for the convenience of PPIx::Regexp::Dumper. It always returns true.</p> <h3>tokens</h3>
<pre> my @tokens = $tokenizer-&gt;tokens();
</pre>
<p>This method returns all remaining tokens in the token stream.</p> <h2>EXTERNAL TOKENIZERS</h2>
<p>This class does very little of its own tokenization. Instead the token classes contain external tokenization routines, whose name is '__PPIX_TOKENIZER__' concatenated with the current mode of the tokenizer ('regexp' for regular expressions, 'repl' for the replacement string).</p>
<p>These external tokenizers are called as static methods, and passed the &quot;PPIx::Regexp::Tokenizer&quot; object and the current character in the character stream.</p>
<p>If the external tokenizer wants to make one or more tokens, it returns an array containing either length in characters for tokens of the tokenizer's own class, or the results of one or more &quot;make_token&quot; calls for tokens of an arbitrary class.</p>
<p>If the external tokenizer is not interested in the characters starting at the current position it simply returns.</p>
<p>The following methods are for the use of external tokenizers, and <b>are</b> <b>not part of the public interface to this class.</b></p> <h3>capture</h3>
<pre> if ( $tokenizer-&gt;find_regexp( qr{ \A ( foo ) }smx ) ) {
     foreach ( $tokenizer-&gt;capture() ) {
         print &quot;$_\n&quot;;
     }
 }
</pre>
<p>This method returns all the contents of any capture buffers from the previous call to &quot;find_regexp&quot;. The first element of the array (i.e. element 0) corresponds to $1, and so on.</p>
<p>The captures are cleared by &quot;make_token&quot;, as well as by another call to &quot;find_regexp&quot;.</p> <h3>cookie</h3>
<pre> $tokenizer-&gt;cookie( foo =&gt; sub { 1 } );
 my $cookie = $tokenizer-&gt;cookie( 'foo' );
 my $old_hint = $tokenizer-&gt;cookie( foo =&gt; undef );
</pre>
<p>This method either creates, deletes, or accesses a cookie.</p>
<p>A cookie is a code reference which is called whenever the tokenizer makes a token. If it returns a false value, it is deleted. Explicitly setting the cookie to &quot;undef&quot; also deletes it.</p>
<p>When you call &quot;$tokenizer-&gt;cookie( 'foo' )&quot;, the current cookie is returned. If you pass a new value of &quot;undef&quot; to delete the token, the deleted cookie (if any) is returned.</p>
<p>When the &quot;make_token&quot; method calls a cookie, it passes it the tokenizer and the token just made. If a token calls a cookie, it is recommended that it merely pass the tokenizer, though of course the token can do whatever it wants.</p>
<p>The cookie mechanism seems to be a bit of a crock, but it appeared to be more work to fix things up in the lexer after the tokenizer got something wrong.</p>
<p>The recommended way to write a cookie is to use a closure to store any necessary data, and have a call to the cookie return the data; otherwise the ultimate consumer of the cookie has no way to access the data. Of course, it may be that the presence of the cookie at a certain point in the parse is all that is required.</p> <h3>expect</h3>
<pre> $tokenizer-&gt;expect( 'PPIx::Regexp::Token::Code' );
</pre>
<p>This method inserts a given class at the head of the token scan, for the next iteration only. More than one class can be specified. Class names can be abbreviated by removing the leading 'PPIx::Regexp::'.</p>
<p>If no class is specified, this method does nothing.</p>
<p>The expectation lasts from the next time &quot;get_token&quot; is called until the next time &quot;make_token&quot; makes a significant token, or until the next &quot;expect&quot; call if that is done sooner.</p> <h3>find_regexp</h3>
<pre> my $end = $tokenizer-&gt;find_regexp( qr{ \A \w+ }smx );
 my ( $begin, $end ) = $tokenizer-&gt;find_regexp(
     qr{ \A \w+ }smx );
</pre>
<p>This method finds the given regular expression in the content, starting at the current position. If called in scalar context, the offset from the current position to the end of the matched string is returned. If called in list context, the offsets to both the beginning and the end of the matched string are returned.</p> <h3>find_matching_delimiter</h3>
<pre> my $offset = $tokenizer-&gt;find_matching_delimiter();
</pre>
<p>This method is used by tokenizers to find the delimiter matching the character at the current position in the content string. If the delimiter is an opening bracket of some sort, bracket nesting will be taken into account.</p>
<p>When searching for the matching delimiter, the back slash character is considered to escape the following character, so back-slashed delimiters will be ignored. No other quoting mechanisms are recognized, though, so delimiters inside quotes still count. This is actually the way Perl works, as</p>

<pre> $ perl -e 'qr&lt;(?{ print &quot;}&quot; })&gt;'
</pre>
<p>demonstrates.</p>
<p>This method returns the offset from the current position in the content string to the matching delimiter (which will always be positive), or undef if no match can be found.</p> <h3>get_mode</h3>
<p>This method returns the name of the current mode of the tokenizer.</p> <h3>get_start_delimiter</h3>
<pre> my $start_delimiter = $tokenizer-&gt;get_start_delimiter();
</pre>
<p>This method is used by tokenizers to access the start delimiter for the regular expression.</p> <h3>get_token</h3>
<pre> my $token = $tokenizer-&gt;make_token( 3 );
 my @tokens = $tokenizer-&gt;get_token();
</pre>
<p>This method returns the next token that can be made from the input stream. It is <b>not</b> part of the external interface, but is intended for the use of an external tokenizer which calls it after making and retaining its own token to look at the next token ( if any ) in the input stream.</p>
<p>If any external tokenizer calls get_token without first calling make_token, a fatal error occurs; this is better than the infinite recursion which would occur if the condition were not trapped.</p>
<p>An external tokenizer <b>must</b> return anything returned by get_token; otherwise tokens get lost.</p> <h3>interpolates</h3>
<p>This method returns true if the top-level structure being tokenized interpolates; that is, if the delimiter is not a single quote.</p> <h3>make_token</h3>
<pre> return $tokenizer-&gt;make_token( 3, 'PPIx::Regexp::Token::Unknown' );
</pre>
<p>This method is used by this class (and possibly by individual tokenizers) to manufacture a token. Its arguments are the number of characters to include in the token, and optionally the class of the token. If no class name is given, the caller's class is used. Class names may be shortened by removing the initial 'PPIx::Regexp::', which will be restored by this method.</p>
<p>The token will be manufactured from the given number of characters starting at the current cursor position, which will be adjusted.</p>
<p>If the given length would include characters past the end of the string being tokenized, the length is reduced appropriately. If this means a token with no characters, nothing is returned.</p> <h3>match</h3>
<pre> if ( $tokenizer-&gt;find_regexp( qr{ \A \w+ }smx ) ) {
     print $tokenizer-&gt;match(), &quot;\n&quot;;
 }
</pre>
<p>This method returns the string matched by the previous call to &quot;find_regexp&quot;.</p>
<p>The match is set to &quot;undef&quot; by &quot;make_token&quot;, as well as by another call to &quot;find_regexp&quot;.</p> <h3>modifier_duplicate</h3>
<pre> $tokenizer-&gt;modifier_duplicate();
</pre>
<p>This method duplicates the modifiers on the top of the modifier stack, with the intent of creating a locally-scoped copy of the modifiers. This should only be called by an external tokenizer that is actually creating a modifier scope. In other words, only when creating a PPIx::Regexp::Token::Structure token whose content is '('.</p> <h3>modifier_modify</h3>
<pre> $tokenizer-&gt;modifier_modify( name =&gt; $value ... );
</pre>
<p>This method sets new values for the modifiers in the local scope. Only the modifiers whose names are actually passed have their values changed.</p>
<p>This method is intended to be called after manufacturing a PPIx::Regexp::Token::Modifier token, and passed the results of its &quot;modifiers&quot; method.</p> <h3>modifier_pop</h3>
<pre> $tokenizer-&gt;modifier_pop();
</pre>
<p>This method removes the modifiers on the top of the modifier stack. This should only be called by an external tokenizer that is ending a modifier scope. In other words, only when creating a PPIx::Regexp::Token::Structure token whose content is ')'.</p>
<p>Note that this method will never pop the last modifier item off the stack, to guard against unmatched right parentheses.</p> <h3>modifier_seen</h3>
<pre> $tokenizer-&gt;modifier_seen( 'i' )
     and print &quot;/i was seen at some point.\n&quot;;
</pre>
<p>Unlike <b>modifier()</b>, this method returns a true value if the given modifier has been seen in any scope visible from the current location in the parse. There is no magic for group match semantics ( /a, /aa, /d, /l, /u) or modifiers that can be repeated, like /x and /xx, or /e and /ee.</p> <h3>peek</h3>
<pre> my $character = $tokenizer-&gt;peek();
 my $next_char = $tokenizer-&gt;peek( 1 );
</pre>
<p>This method returns the character at the given non-negative offset from the current position. If no offset is given, an offset of 0 is used.</p>
<p>If you ask for a negative offset or an offset off the end of the sting, &quot;undef&quot; is returned.</p> <h3>ppi_document</h3>
<p>This method makes a PPI document out of the remainder of the string, and returns it.</p> <h3>prior_significant_token</h3>
<pre> $tokenizer-&gt;prior_significant_token( 'can_be_quantified' )
    and print &quot;The prior token can be quantified.\n&quot;;
</pre>
<p>This method calls the named method on the most-recently-instantiated significant token, and returns the result. Any arguments subsequent to the method name will be passed to the method.</p>
<p>Because this method is designed to be used within the tokenizing system, it will die horribly if the named method does not exist.</p>
<p>If called with no arguments at all the most-recently-instantiated significant token is returned.</p> <h3>strict</h3>
<pre> say 'Parse is ', $tokenizer-&gt;strict() ? 'strict' : 'lenient';
</pre>
<p>This method simply returns true or false, depending on whether the 'strict' option to new() was true or false.</p> <h2>ENVIRONMENT VARIABLES</h2>
<p>A tokenizer trace can be requested by setting environment variable PPIX_REGEXP_TOKENIZER_TRACE to a numeric value other than 0. Use of this environment variable is unsupported in the same sense that the &quot;trace&quot; option of &quot;new&quot; is unsupported. Explicitly specifying the &quot;trace&quot; option to &quot;new&quot; overrides the environment variable.</p>
<p>The real reason this is documented is to give the user a way to troubleshoot funny output from the tokenizer.</p> <h2>SUPPORT</h2>
<p>Support is by the author. Please file bug reports at &lt;https://github.com/trwyant/perl-PPIx-Regexp/issues&gt; or in electronic mail to the author.</p> <h2>AUTHOR</h2>
<p>Thomas R. Wyant, III <i>harryfmudd at comcast dot net</i></p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2009-2023, 2025-2026 by Thomas R. Wyant, III</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl 5.10.0. For more details, see the full text of the licenses in the directory LICENSES.</p>
<p>This program is distributed in the hope that it will be useful, but without any warranty; without even the implied warranty of merchantability or fitness for a particular purpose.</p>
