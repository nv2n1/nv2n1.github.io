---
title: "PPR::X(3)"
name: "ppr-x"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ppr-x/"
description: "PPR::X – Pattern-based Perl Recognizer"
---

<p>PPR::X – Pattern-based Perl Recognizer</p> <h2>VERSION</h2>
<p>This document describes PPR::X version 0.001009</p> <h2>SYNOPSIS</h2>
<pre><code>    use PPR::X;
    # Define a regex that will match an entire Perl document...
    my $perl_document = qr{
        # What to match            # Install the (?&amp;PerlDocument) rule
        (?&amp;PerlEntireDocument)     $PPR::X::GRAMMAR
    }x;
    # Define a regex that will match a single Perl block...
    my $perl_block = qr{
        # What to match...         # Install the (?&amp;PerlBlock) rule...
        (?&amp;PerlBlock)              $PPR::X::GRAMMAR
    }x;
    # Define a regex that will match a simple Perl extension...
    my $perl_coroutine = qr{
        # What to match...
        coro                                           (?&amp;PerlOWS)
        (?&lt;coro_name&gt;  (?&amp;PerlQualifiedIdentifier)  )  (?&amp;PerlOWS)
        (?&lt;coro_code&gt;  (?&amp;PerlBlock)                )
        # Install the necessary subrules...
        $PPR::X::GRAMMAR
    }x;
    # Define a regex that will match an integrated Perl extension...
    my $perl_with_classes = qr{
        # What to match...
        \A
            (?&amp;PerlOWS)       # Optional whitespace (including comments)
            (?&amp;PerlDocument)  # A full Perl document
            (?&amp;PerlOWS)       # More optional whitespace
        \Z
        # Add a 'class' keyword into the syntax that PPR::X understands...
        (?(DEFINE)
            (?&lt;PerlKeyword&gt;
                    class                              (?&amp;PerlOWS)
                    (?&amp;PerlQualifiedIdentifier)        (?&amp;PerlOWS)
                (?: is (?&amp;PerlNWS) (?&amp;PerlIdentifier)  (?&amp;PerlOWS) )*+
                    (?&amp;PerlBlock)
            )
            (?&lt;kw_balanced_parens&gt;
                \( (?: [^()]++ | (?&amp;kw_balanced_parens) )*+ \)
            )
        )
        # Install the necessary standard subrules...
        $PPR::X::GRAMMAR
    }x;</code></pre><h2>DESCRIPTION</h2>
<p>The PPR::X module provides a single regular expression that defines a set of independent subpatterns suitable for matching entire Perl documents, as well as a wide range of individual syntactic components of Perl (i.e. statements, expressions, control blocks, variables, etc.)</p>
<p>The regex does not &quot;parse&quot; Perl (that is, it does not build a syntax tree, like the PPI module does). Instead it simply &quot;recognizes&quot; standard Perl constructs, or new syntaxes composed from Perl constructs.</p>
<p>Its features and capabilities therefore complement those of the PPI module, rather than replacing them. See &quot;Comparison with PPI&quot;.</p> <h2>INTERFACE</h2> <h3>Importing and using the Perl grammar regex</h3>
<p>The PPR::X module exports no subroutines or variables, and provides no methods. Instead, it defines a single package variable, $PPR::X::GRAMMAR, which can be interpolated into regexes to add rules that permit Perl constructs to be parsed:</p>

<pre>    $source_code =~ m{ (?&amp;PerlEntireDocument)  $PPR::X::GRAMMAR }x;
</pre>
<p>Note that all the examples shown so far have interpolated this &quot;grammar variable&quot; at the end of the regular expression. This placement is desirable, but not necessary. Both of the following work identically:</p>

<pre>    $source_code =~ m{ (?&amp;PerlEntireDocument)   $PPR::X::GRAMMAR }x;
    $source_code =~ m{ $PPR::X::GRAMMAR   (?&amp;PerlEntireDocument) }x;
</pre>
<p>However, if the grammar is to be extended, then the extensions must be specified <b><i>before</i></b><b></b> the base grammar (i.e. before the interpolation of $PPR::X::GRAMMAR). Placing the grammar variable at the end of a regex ensures that will be the case, and has the added advantage of &quot;front-loading&quot; the regex with the most important information: what is actually going to be matched.</p>
<p>Note too that, because the PPR::X grammar internally uses capture groups, placing $PPR::X::GRAMMAR anywhere other than the very end of your regex may change the numbering of any explicit capture groups in your regex. For complete safety, regexes that use the PPR::X grammar should probably use named captures, instead of numbered captures.</p> <h3>Error reporting</h3>
<p>Regex-based parsing is all-or-nothing: either your regex matches (and returns any captures you requested), or it fails to match (and returns nothing).</p>
<p>This can make it difficult to detect <i>why</i> a PPR::X-based match failed; to work out what the &quot;bad source code&quot; was that prevented your regex from matching.</p>
<p>So the module provides a special variable that attempts to detect the source code that prevented any call to the &quot;(?&amp;PerlStatement)&quot; subpattern from matching. That variable is: $PPR::X::ERROR</p>
<p>$PPR::X::ERROR is only set if it is undefined at the point where an error is detected, and will only be set to the first such error that is encountered during parsing.</p>
<p>Note that errors are only detected when matching context-sensitive components (for example in the middle of a &quot;(?&amp;PerlStatement), as part of a &quot;(?&amp;PerlContextualRegex)&quot;, or at the end of a &quot;(?&amp;PerlEntireDocument&quot;)&quot;. Errors, especially errors at the end of otherwise valid code, will often not be detected in context-free components (for example, at the end of a &quot;(?&amp;PerlStatementSequence), as part of a &quot;(?&amp;PerlRegex)&quot;, or at the end of a &quot;(?&amp;PerlDocument&quot;)&quot;.</p>
<p>A common mistake in this area is to attempt to match an entire Perl document using:</p>

<pre>    m{ \A (?&amp;PerlDocument) \Z   $PPR::X::GRAMMAR }x
</pre>
<p>instead of:</p>

<pre>    m{ (?&amp;PerlEntireDocument)   $PPR::X::GRAMMAR }x
</pre>
<p>Only the second approach will be able to successfully detect an unclosed curly bracket at the end of the document.</p>
<p><i>&quot;PPR_X::ERROR&quot;</i><i> interface</i></p>
<p>If it is set, $PPR::X::ERROR will contain an object of type PPR::X::ERROR, with the following methods:</p>
<dl> 
<dt>&quot;$PPR::X::ERROR-&gt;origin($line, $file)&quot;</dt> 
<dd>Returns a clone of the PPR::X::ERROR object that now believes that the source code parsing failure it is reporting occurred in a code fragment starting at the specified line and file. If the second argument is omitted, the file name is not reported in any diagnostic.</dd> 
<dt>&quot;$PPR::X::ERROR-&gt;source()&quot;</dt> 
<dd>Returns a string containing the specific source code that could not be parsed as a Perl statement.</dd> 
<dt>&quot;$PPR::X::ERROR-&gt;prefix()&quot;</dt> 
<dd>Returns a string containing all the source code preceding the code that could not be parsed. That is: the valid code that is the preceding context of the unparsable code.</dd> 
<dt>&quot;$PPR::X::ERROR-&gt;line( $opt_offset )&quot;</dt> 
<dd>Returns an integer which is the line number at which the unparsable code was encountered. If the optional &quot;offset&quot; argument is provided, it will be added to the line number returned. Note that the offset is ignored if the PPR::X::ERROR object originates from a prior call to &quot;$PPR::X::ERROR-&gt;origin&quot; (because in that case you will have already specified the correct offset).</dd> 
<dt>&quot;$PPR::X::ERROR-&gt;diagnostic()&quot;</dt> 
<dd>Returns a string containing the diagnostic that would be returned by &quot;perl -c&quot; if the source code were compiled. <p><b><i>Warning:</i></b><b></b> The diagnostic is obtained by partially eval'ing the source code. This means that run-time code will not be executed, but &quot;BEGIN&quot; and &quot;CHECK&quot; blocks will run. Do <b></b><b><i>not</i></b><b></b> call this method if the source code that created this error might also have non-trivial compile-time side-effects.</p> </dd>
</dl>
<p>A typical use might therefore be:</p>

<pre>    # Make sure it's undefined, and will only be locally modified...
    local $PPR::X::ERROR;
    # Process the matched block...
    if ($source_code =~ m{ (?&lt;Block&gt; (?&amp;PerlBlock) )  $PPR::X::GRAMMAR }x) {
        process( $+{Block} );
    }
    # Or report the offending code that stopped it being a valid block...
    else {
        die &quot;Invalid Perl block: &quot; . $PPR::X::ERROR-&gt;source . &quot;\n&quot;,
            $PPR::X::ERROR-&gt;origin($linenum, $filename)-&gt;diagnostic . &quot;\n&quot;;
    }
</pre> <h3>Decommenting code with PPR_X::decomment()</h3>
<p>The module provides (but does not export) a decomment() subroutine that can remove any comments and/or POD from source code.</p>
<p>It takes a single argument: a string containing the course code. It returns a single value: a string containing the decommented source code.</p>
<p>For example:</p>

<pre>    $decommented_code = PPR::X::decomment( $commented_code );
</pre>
<p>The subroutine will fail if the argument wasn't valid Perl code, in which case it returns &quot;undef&quot; and sets $PPR::X::ERROR to indicate where the invalid source code was encountered.</p>
<p>Note that, due to separate bugs in the regex engine in Perl 5.14 and 5.20, the decomment() subroutine is not available when running under these releases.</p> <h3>Examples</h3>
<p><i>Note:</i> In each of the following examples, the subroutine slurp() is used to acquire the source code from a file whose name is passed as its argument. The slurp() subroutine is just:</p>

<pre>    sub slurp { local (*ARGV, $/); @ARGV = shift; readline; }
</pre>
<p>or, for the less twisty-minded:</p>

<pre>    sub slurp {
        my ($filename) = @_;
        open my $filehandle, '&lt;', $filename or die $!;
        local $/;
        return readline($filehandle);
    }
</pre>
<p><i>Validating source code</i></p>

<pre>  # &quot;Valid&quot; if source code matches a Perl document under the Perl grammar
  printf(
      &quot;$filename %s a valid Perl file\n&quot;,
      slurp($filename) =~ m{ (?&amp;PerlEntireDocument)  $PPR::X::GRAMMAR }x
          ? &quot;is&quot;
          : &quot;is not&quot;
  );
</pre>
<p><i>Counting statements</i></p>

<pre>  printf(                                        # Output
      &quot;$filename contains %d statements\n&quot;,      # a report of
      scalar                                     # the count of
          grep {defined}                         # defined matches
              slurp($filename)                   # from the source code,
                  =~ m{
                        \G (?&amp;PerlOWS)           # skipping whitespace
                           ((?&amp;PerlStatement))   # and keeping statements,
                        $PPR::X::GRAMMAR            # using the Perl grammar
                      }gcx;                      # incrementally
  );
</pre>
<p><i>Stripping comments and POD from source code</i></p>

<pre>  my $source = slurp($filename);                    # Get the source
  $source =~ s{ (?&amp;PerlNWS)  $PPR::X::GRAMMAR }{ }gx;  # Compact whitespace
  print $source;                                    # Print the result
</pre>
<p><i>Stripping comments and POD from source code (in Perl v5.14 or later)</i></p>

<pre>  # Print  the source code,  having compacted whitespace...
    print  slurp($filename)  =~ s{ (?&amp;PerlNWS)  $PPR::X::GRAMMAR }{ }gxr;
</pre>
<p><i>Stripping everything </i><i>&quot;except&quot;</i><i> comments and POD from source code</i></p>

<pre>  say                                         # Output
      grep {defined}                          # defined matches
          slurp($filename)                    # from the source code,
              =~ m{ \G ((?&amp;PerlOWS))          # keeping whitespace,
                       (?&amp;PerlStatement)?     # skipping statements,
                    $PPR::X::GRAMMAR             # using the Perl grammar
                  }gcx;                       # incrementally
</pre> <h3>Available rules</h3>
<p>Interpolating $PPR::X::GRAMMAR in a regex makes all of the following rules available within that regex.</p>
<p>Note that other rules not listed here may also be added, but these are all considered strictly internal to the PPR::X module and are not guaranteed to continue to exist in future releases. All such &quot;internal-use-only&quot; rules have names that start with &quot;PPR_X_&quot;...</p>
<p><i>&quot;(?&amp;PerlDocument)&quot;</i><i></i></p>
<p>Matches a valid Perl document, including leading or trailing whitespace, comments, and any final &quot;__DATA__&quot; or &quot;__END__&quot; section.</p>
<p>This rule is context-free, so it can be embedded in a larger regex. For example, to match an embedded chunk of Perl code, delimited by &quot;&lt;&lt;&lt;&quot;...&quot;&gt;&gt;&gt;&quot;:</p>

<pre>    $src = m{ &lt;&lt;&lt; (?&amp;PerlDocument) &gt;&gt;&gt;   $PPR::X::GRAMMAR }x;
</pre>
<p><i>&quot;(?&amp;PerlEntireDocument)&quot;</i><i></i></p>
<p>Matches an entire valid Perl document, including leading or trailing whitespace, comments, and any final &quot;__DATA__&quot; or &quot;__END__&quot; section.</p>
<p>This rule is <i>not</i> context-free. It has an internal &quot;\A&quot; at the beginning and &quot;\Z&quot; at the end, so a regex containing &quot;(?&amp;PerlEntireDocument)&quot; will only match if:</p>
<dl> 
<dt>(a)</dt> 
<dd>the &quot;(?&amp;PerlEntireDocument)&quot; is the sole top-level element of the regex (or, at least the sole element of a single top-level &quot;|&quot;-branch of the regex),</dd> 
<dt><b><i>and</i></b><b></b></dt> 
 
<dt>(b)</dt> 
<dd>the entire string being matched contains only a single valid Perl document.</dd>
</dl>
<p>In general, if you want to check that a string consists entirely of a single valid sequence of Perl code, use:</p>

<pre>    $str =~ m{ (?&amp;PerlEntireDocument)  $PPR::X::GRAMMAR }
</pre>
<p>If you want to check that a string <i>contains</i> at least one valid sequence of Perl code at some point, possibly embedded in other text, use:</p>

<pre>    $str =~ m{ (?&amp;PerlDocument)  $PPR::X::GRAMMAR }
</pre>
<p><i>&quot;(?&amp;PerlStatementSequence)&quot;</i><i></i></p>
<p>Matches zero-or-more valid Perl statements, separated by optional POD sequences.</p>
<p><i>&quot;(?&amp;PerlStatement)&quot;</i><i></i></p>
<p>Matches a single valid Perl statement, including: control structures; &quot;BEGIN&quot;, &quot;CHECK&quot;, &quot;UNITCHECK&quot;, &quot;INIT&quot;, &quot;END&quot;, &quot;DESTROY&quot;, or &quot;AUTOLOAD&quot; blocks; variable declarations, &quot;use&quot; statements, etc.</p>
<p><i>&quot;(?&amp;PerlExpression)&quot;</i><i></i></p>
<p>Matches a single valid Perl expression involving operators of any precedence, but not any kind of block (i.e. not control structures, &quot;BEGIN&quot; blocks, etc.) nor any trailing statement modifier (e.g. not a postfix &quot;if&quot;, &quot;while&quot;, or &quot;for&quot;).</p>
<p><i>&quot;(?&amp;PerlLowPrecedenceNotExpression)&quot;</i><i></i></p>
<p>Matches an expression at the precedence of the &quot;not&quot; operator. That is, a single valid Perl expression that involves operators above the precedence of &quot;and&quot;.</p>
<p><i>&quot;(?&amp;PerlAssignment)&quot;</i><i></i></p>
<p>Matches an assignment expression. That is, a single valid Perl expression involving operators above the precedence of comma (&quot;,&quot; or &quot;=&gt;&quot;).</p>
<p><i>&quot;(?&amp;PerlConditionalExpression)&quot;</i><i> or </i><i>&quot;(?&amp;PerlScalarExpression)&quot;</i><i></i></p>
<p>Matches a conditional expression that uses the &quot;?&quot;...&quot;:&quot; ternary operator. That is, a single valid Perl expression involving operators above the precedence of assignment.</p>
<p>The alterative name comes from the fact that anything matching this rule is what most people think of as a single element of a comma-separated list.</p>
<p><i>&quot;(?&amp;PerlBinaryExpression)&quot;</i><i></i></p>
<p>Matches an expression that uses any high-precedence binary operators. That is, a single valid Perl expression involving operators above the precedence of the ternary operator.</p>
<p><i>&quot;(?&amp;PerlPrefixPostfixTerm)&quot;</i><i></i></p>
<p>Matches a term with optional prefix and/or postfix unary operators and/or a trailing sequence of &quot;-&gt;&quot; dereferences. That is, a single valid Perl expression involving operators above the precedence of exponentiation (&quot;**&quot;).</p>
<p><i>&quot;(?&amp;PerlTerm)&quot;</i><i></i></p>
<p>Matches a simple high-precedence term within a Perl expression. That is: a subroutine or builtin function call; a variable declaration; a variable or typeglob lookup; an anonymous array, hash, or subroutine constructor; a quotelike or numeric literal; a regex match; a substitution; a transliteration; a &quot;do&quot; or &quot;eval&quot; block; or any other expression in surrounding parentheses.</p>
<p><i>&quot;(?&amp;PerlTermPostfixDereference)&quot;</i><i></i></p>
<p>Matches a sequence of array- or hash-lookup brackets, or subroutine call parentheses, or a postfix dereferencer (e.g. &quot;-&gt;$*&quot;), with explicit or implicit intervening &quot;-&gt;&quot;, such as might appear after a term.</p>
<p><i>&quot;(?&amp;PerlLvalue)&quot;</i><i></i></p>
<p>Matches any variable or parenthesized list of variables that could be assigned to.</p>
<p><i>&quot;(?&amp;PerlPackageDeclaration)&quot;</i><i></i></p>
<p>Matches the declaration of any package (with or without a defining block).</p>
<p><i>&quot;(?&amp;PerlSubroutineDeclaration)&quot;</i><i></i></p>
<p>Matches the declaration of any named subroutine (with or without a defining block).</p>
<p><i>&quot;(?&amp;PerlUseStatement)&quot;</i><i></i></p>
<p>Matches a &quot;use &lt;module name&gt; ...;&quot; or &quot;use &lt;version number&gt;;&quot; statement.</p>
<p><i>&quot;(?&amp;PerlReturnStatement)&quot;</i><i></i></p>
<p>Matches a &quot;return &lt;expression&gt;;&quot; or &quot;return;&quot; statement.</p>
<p><i>&quot;(?&amp;PerlReturnExpression)&quot;</i><i></i></p>
<p>Matches a &quot;return &lt;expression&gt;&quot; as an expression without trailing end-of-statement markers.</p>
<p><i>&quot;(?&amp;PerlControlBlock)&quot;</i><i></i></p>
<p>Matches an &quot;if&quot;, &quot;unless&quot;, &quot;while&quot;, &quot;until&quot;, &quot;for&quot;, or &quot;foreach&quot; statement, including its block.</p>
<p><i>&quot;(?&amp;PerlDoBlock)&quot;</i><i></i></p>
<p>Matches a &quot;do&quot;-block expression.</p>
<p><i>&quot;(?&amp;PerlEvalBlock)&quot;</i><i></i></p>
<p>Matches a &quot;eval&quot;-block expression.</p>
<p><i>&quot;(?&amp;PerlTryCatchFinallyBlock)&quot;</i><i></i></p>
<p>Matches an &quot;try&quot; block, followed by an option &quot;catch&quot; block, followed by an optional &quot;finally&quot; block, using the built-in syntax introduced in Perl v5.34 and v5.36.</p>
<p>Note that if your code uses one of the many CPAN modules (such as &quot;Try::Tiny&quot; or &quot;TryCatch&quot;) that provided try/catch behaviours prior to Perl v5.34, then you will most likely need to override this subrule to match the alternate &quot;try&quot;/&quot;catch&quot; syntax provided by your preferred module.</p>
<p>For example, if your code uses the &quot;TryCatch&quot; module, you would need to alter the PPR::X parser by explicitly redefining the subrule for &quot;try&quot; blocks, with something like:</p>

<pre>    my $MATCH_A_PERL_DOCUMENT = qr{
        \A (?&amp;PerlEntireDocument) \Z
        (?(DEFINE)
            # Redefine this subrule to match TryCatch syntax...
            (?&lt;PerlTryCatchFinallyBlock&gt;
                    try                                  (?&gt;(?&amp;PerlOWS))
                    (?&gt;(?&amp;PerlBlock))
                (?:                                      (?&gt;(?&amp;PerlOWS))
                    catch                                (?&gt;(?&amp;PerlOWS))
                (?: \( (?&gt;(?&amp;PPR_X_balanced_parens)) \)    (?&gt;(?&amp;PerlOWS))  )?+
                    (?&gt;(?&amp;PerlBlock))
                )*+
            )
        )
        $PPR::X::GRAMMAR
    }xms;
</pre>
<p>Note that the popular &quot;Try::Tiny&quot; module actually implements &quot;try&quot;/&quot;catch&quot; as a normally parsed Perl subroutine call expression, rather than a statement. This means that the unmodified PPR::X grammar can successfully parse all the module's constructs.</p>
<p>However, the unmodified PPR::X grammar may misclassify some &quot;Try::Tiny&quot; usages as being built-in Perl v5.36 &quot;try&quot; blocks followed by an unrelated call to the &quot;catch&quot; subroutine, rather than identifying the &quot;try&quot; and &quot;catch&quot; as a single expression containing two subroutine calls.</p>
<p>If that difference in interpretation matters to you, you can deactivate the built-in Perl v5.36 &quot;try&quot;/&quot;catch&quot; syntax entirely, like so:</p>

<pre>    my $MATCH_A_PERL_DOCUMENT = qr{
        \A (?&amp;PerlEntireDocument) \Z
        (?(DEFINE)
            # Turn off built-in try/catch syntax...
            (?&lt;PerlTryCatchFinallyBlock&gt;   (?!)  )
            # Decanonize 'try' and 'catch' as reserved words ineligible for sub names...
            (?&lt;PPR_X_X_non_reserved_identifier&gt;
                (?! (?&gt; for(?:each)?+ | while   | if    | unless | until | given | when   | default
                    |   sub | format  | use     | no    | my     | our   | state  | defer | finally
                    # Note: Removed 'try' and 'catch' which appear here in the original subrule
                    |   (?&amp;PPR_X_X_named_op)
                    |   [msy] | q[wrxq]?+ | tr
                    |   __ (?&gt; END | DATA ) __
                    )
                    \b
                )
                (?&gt;(?&amp;PerlQualifiedIdentifier))
                (?! :: )
            )
        )
        $PPR::X::GRAMMAR
    }xms;
</pre>
<p>For more details and options for modifying PPR::X grammars in this way, see also the documentation of the &quot;PPR_X&quot; module.</p>
<p><i>&quot;(?&amp;PerlStatementModifier)&quot;</i><i></i></p>
<p>Matches an &quot;if&quot;, &quot;unless&quot;, &quot;while&quot;, &quot;until&quot;, &quot;for&quot;, or &quot;foreach&quot; modifier that could appear after a statement. Only matches the modifier, not the preceding statement.</p>
<p><i>&quot;(?&amp;PerlFormat)&quot;</i><i></i></p>
<p>Matches a &quot;format&quot; declaration, including its terminating &quot;dot&quot;.</p>
<p><i>&quot;(?&amp;PerlBlock)&quot;</i><i></i></p>
<p>Matches a &quot;{&quot;...&quot;}&quot;-delimited block containing zero-or-more statements.</p>
<p><i>&quot;(?&amp;PerlCall)&quot;</i><i></i></p>
<p>Matches a call to a subroutine or built-in function. Accepts all valid call syntaxes, either via a literal names or a reference, with or without a leading &quot;&amp;&quot;, with or without arguments, with or without parentheses on any argument list.</p>
<p><i>&quot;(?&amp;PerlAttributes)&quot;</i><i></i></p>
<p>Matches a list of colon-preceded attributes, such as might be specified on the declaration of a subroutine or a variable.</p>
<p><i>&quot;(?&amp;PerlCommaList)&quot;</i><i></i></p>
<p>Matches a list of zero-or-more comma-separated subexpressions. That is, a single valid Perl expression that involves operators above the precedence of &quot;not&quot;.</p>
<p><i>&quot;(?&amp;PerlParenthesesList)&quot;</i><i></i></p>
<p>Matches a list of zero-or-more comma-separated subexpressions inside a set of parentheses.</p>
<p><i>&quot;(?&amp;PerlList)&quot;</i><i></i></p>
<p>Matches either a parenthesized or unparenthesized list of comma-separated subexpressions. That is, matches anything that either of the two preceding rules would match.</p>
<p><i>&quot;(?&amp;PerlAnonymousArray)&quot;</i><i></i></p>
<p>Matches an anonymous array constructor. That is: a list of zero-or-more subexpressions inside square brackets.</p>
<p><i>&quot;(?&amp;PerlAnonymousHash)&quot;</i><i></i></p>
<p>Matches an anonymous hash constructor. That is: a list of zero-or-more subexpressions inside curly brackets.</p>
<p><i>&quot;(?&amp;PerlArrayIndexer)&quot;</i><i></i></p>
<p>Matches a valid indexer that could be applied to look up elements of a array. That is: a list of or one-or-more subexpressions inside square brackets.</p>
<p><i>&quot;(?&amp;PerlHashIndexer)&quot;</i><i></i></p>
<p>Matches a valid indexer that could be applied to look up entries of a hash. That is: a list of or one-or-more subexpressions inside curly brackets, or a simple bareword indentifier inside curley brackets.</p>
<p><i>&quot;(?&amp;PerlDiamondOperator)&quot;</i><i></i></p>
<p>Matches anything in angle brackets. That is: any &quot;diamond&quot; readline (e.g. &quot;&lt;$filehandle&gt;&quot; or file-grep operation (e.g. &quot;&lt;*.pl&gt;&quot;).</p>
<p><i>&quot;(?&amp;PerlComma)&quot;</i><i></i></p>
<p>Matches a short (&quot;,&quot;) or long (&quot;=&gt;&quot;) comma.</p>
<p><i>&quot;(?&amp;PerlPrefixUnaryOperator)&quot;</i><i></i></p>
<p>Matches any high-precedence prefix unary operator.</p>
<p><i>&quot;(?&amp;PerlPostfixUnaryOperator)&quot;</i><i></i></p>
<p>Matches any high-precedence postfix unary operator.</p>
<p><i>&quot;(?&amp;PerlInfixBinaryOperator)&quot;</i><i></i></p>
<p>Matches any infix binary operator whose precedence is between &quot;..&quot; and &quot;**&quot;.</p>
<p><i>&quot;(?&amp;PerlAssignmentOperator)&quot;</i><i></i></p>
<p>Matches any assignment operator, including all <i>op</i>&quot;=&quot; variants.</p>
<p><i>&quot;(?&amp;PerlLowPrecedenceInfixOperator)&quot;</i><i></i></p>
<p>Matches &quot;and&quot;, &lt;or&gt;, or &quot;xor&quot;.</p>
<p><i>&quot;(?&amp;PerlAnonymousSubroutine)&quot;</i><i></i></p>
<p>Matches an anonymous subroutine.</p>
<p><i>&quot;(?&amp;PerlVariable)&quot;</i><i></i></p>
<p>Matches any type of access on any scalar, array, or hash variable.</p>
<p><i>&quot;(?&amp;PerlVariableScalar)&quot;</i><i></i></p>
<p>Matches any scalar variable, including fully qualified package variables, punctuation variables, scalar dereferences, and the $#array syntax.</p>
<p><i>&quot;(?&amp;PerlVariableArray)&quot;</i><i></i></p>
<p>Matches any array variable, including fully qualified package variables, punctuation variables, and array dereferences.</p>
<p><i>&quot;(?&amp;PerlVariableHash)&quot;</i><i></i></p>
<p>Matches any hash variable, including fully qualified package variables, punctuation variables, and hash dereferences.</p>
<p><i>&quot;(?&amp;PerlTypeglob)&quot;</i><i></i></p>
<p>Matches a typeglob.</p>
<p><i>&quot;(?&amp;PerlScalarAccess)&quot;</i><i></i></p>
<p>Matches any kind of variable access beginning with a &quot;$&quot;, including fully qualified package variables, punctuation variables, scalar dereferences, the $#array syntax, and single-value array or hash look-ups.</p>
<p><i>&quot;(?&amp;PerlScalarAccessNoSpace)&quot;</i><i></i></p>
<p>Matches any kind of variable access beginning with a &quot;$&quot;, including fully qualified package variables, punctuation variables, scalar dereferences, the $#array syntax, and single-value array or hash look-ups. But does not allow spaces between the components of the variable access (i.e. imposes the same constraint as within an interpolating quotelike).</p>
<p><i>&quot;(?&amp;PerlScalarAccessNoSpaceNoArrow)&quot;</i><i></i></p>
<p>Matches any kind of variable access beginning with a &quot;$&quot;, including fully qualified package variables, punctuation variables, scalar dereferences, the $#array syntax, and single-value array or hash look-ups. But does not allow spaces or arrows between the components of the variable access (i.e. imposes the same constraint as within a &quot;&lt;...&gt;&quot;-delimited interpolating quotelike).</p>
<p><i>&quot;(?&amp;PerlArrayAccess)&quot;</i><i></i></p>
<p>Matches any kind of variable access beginning with a &quot;@&quot;, including arrays, array dereferences, and list slices of arrays or hashes.</p>
<p><i>&quot;(?&amp;PerlArrayAccessNoSpace)&quot;</i><i></i></p>
<p>Matches any kind of variable access beginning with a &quot;@&quot;, including arrays, array dereferences, and list slices of arrays or hashes. But does not allow spaces between the components of the variable access (i.e. imposes the same constraint as within an interpolating quotelike).</p>
<p><i>&quot;(?&amp;PerlArrayAccessNoSpaceNoArrow)&quot;</i><i></i></p>
<p>Matches any kind of variable access beginning with a &quot;@&quot;, including arrays, array dereferences, and list slices of arrays or hashes. But does not allow spaces or arrows between the components of the variable access (i.e. imposes the same constraint as within a &quot;&lt;...&gt;&quot;-delimited interpolating quotelike).</p>
<p><i>&quot;(?&amp;PerlHashAccess)&quot;</i><i></i></p>
<p>Matches any kind of variable access beginning with a &quot;%&quot;, including hashes, hash dereferences, and kv-slices of hashes or arrays.</p>
<p><i>&quot;(?&amp;PerlLabel)&quot;</i><i></i></p>
<p>Matches a colon-terminated label.</p>
<p><i>&quot;(?&amp;PerlLiteral)&quot;</i><i></i></p>
<p>Matches a literal value. That is: a number, a &quot;qr&quot; or &quot;qw&quot; quotelike, a string, or a bareword.</p>
<p><i>&quot;(?&amp;PerlString)&quot;</i><i></i></p>
<p>Matches a string literal. That is: a single- or double-quoted string, a &quot;q&quot; or &quot;qq&quot; string, a heredoc, or a version string.</p>
<p><i>&quot;(?&amp;PerlQuotelike)&quot;</i><i></i></p>
<p>Matches any form of quotelike operator. That is: a single- or double-quoted string, a &quot;q&quot; or &quot;qq&quot; string, a heredoc, a version string, a &quot;qr&quot;, a &quot;qw&quot;, a &quot;qx&quot;, a &quot;/.../&quot; or &quot;m/.../&quot; regex, a substitution, or a transliteration.</p>
<p><i>&quot;(?&amp;PerlHeredoc)&quot;</i><i></i></p>
<p>Matches a heredoc specifier. That is: just the initial &quot;&lt;&lt;TERMINATOR&gt;&quot; component, <i>not</i> the actual contents of the heredoc on the subsequent lines.</p>
<p>This rule only matches a heredoc specifier if that specifier is correctly followed on the next line by any heredoc contents and then the correct terminator.</p>
<p>However, if the heredoc specifier <i>is</i> correctly matched, subsequent calls to either of the whitespace-matching rules (&quot;(?&amp;PerlOWS)&quot; or &quot;(?&amp;PerlNWS)&quot;) will also consume the trailing heredoc contents and the terminator.</p>
<p>So, for example, to correctly match a heredoc plus its contents you could use something like:</p>

<pre>    m/ (?&amp;PerlHeredoc) (?&amp;PerlOWS)  $PPR::X::GRAMMAR /x
</pre>
<p>or, if there may be trailing items on the same line as the heredoc specifier:</p>

<pre>    m/ (?&amp;PerlHeredoc)
       (?&lt;trailing_items&gt; [^\n]* )
       (?&amp;PerlOWS)
       $PPR::X::GRAMMAR
    /x
</pre>
<p>Note that the saeme limitations apply to other constructs that match heredocs, such a &quot;(?&amp;PerlQuotelike)&quot; or &quot;(?&amp;PerlString)&quot;.</p>
<p><i>&quot;(?&amp;PerlQuotelikeQ)&quot;</i><i></i></p>
<p>Matches a single-quoted string, either a '...' or a &quot;q/.../&quot; (with any valid delimiters).</p>
<p><i>&quot;(?&amp;PerlQuotelikeQQ)&quot;</i><i></i></p>
<p>Matches a double-quoted string, either a &quot;...&quot; or a &quot;qq/.../&quot; (with any valid delimiters).</p>
<p><i>&quot;(?&amp;PerlQuotelikeQW)&quot;</i><i></i></p>
<p>Matches a &quot;quotewords&quot; list. That is a &quot;qw/ list of words /&quot; (with any valid delimiters).</p>
<p><i>&quot;(?&amp;PerlQuotelikeQX)&quot;</i><i></i></p>
<p>Matches a &quot;qx&quot; system call, either a `...` or a &quot;qx/.../&quot; (with any valid delimiters)</p>
<p><i>&quot;(?&amp;PerlQuotelikeS)&quot;</i><i> or </i><i>&quot;(?&amp;PerlSubstitution)&quot;</i><i></i></p>
<p>Matches a substitution operation. That is: &quot;s/.../.../&quot; (with any valid delimiters and any valid trailing modifiers).</p>
<p><i>&quot;(?&amp;PerlQuotelikeTR)&quot;</i><i> or </i><i>&quot;(?&amp;PerlTransliteration)&quot;</i><i></i></p>
<p>Matches a transliteration operation. That is: &quot;tr/.../.../&quot; or &quot;y/.../.../&quot; (with any valid delimiters and any valid trailing modifiers).</p>
<p><i>&quot;(?&amp;PerlContextualQuotelikeM)&quot;</i><i> or </i><i>&quot;(?&amp;PerContextuallMatch)&quot;</i><i></i></p>
<p>Matches a regex-match operation in any context where it would be allowed in valid Perl. That is: &quot;/.../&quot; or &quot;m/.../&quot; (with any valid delimiters and any valid trailing modifiers).</p>
<p><i>&quot;(?&amp;PerlQuotelikeM)&quot;</i><i> or </i><i>&quot;(?&amp;PerlMatch)&quot;</i><i></i></p>
<p>Matches a regex-match operation. That is: &quot;/.../&quot; or &quot;m/.../&quot; (with any valid delimiters and any valid trailing modifiers) in any context (i.e. even in places where it would not normally be allowed within a valid piece of Perl code).</p>
<p><i>&quot;(?&amp;PerlQuotelikeQR)&quot;</i><i></i></p>
<p>Matches a &quot;qr&quot; regex constructor (with any valid delimiters and any valid trailing modifiers).</p>
<p><i>&quot;(?&amp;PerlContextualRegex)&quot;</i><i></i></p>
<p>Matches a &quot;qr&quot; regex constructor or a &quot;/.../&quot; or &quot;m/.../&quot; regex-match operation (with any valid delimiters and any valid trailing modifiers) anywhere where either would be allowed in valid Perl.</p>
<p>In other words: anything capable of matching within valid Perl code.</p>
<p><i>&quot;(?&amp;PerlRegex)&quot;</i><i></i></p>
<p>Matches a &quot;qr&quot; regex constructor or a &quot;/.../&quot; or &quot;m/.../&quot; regex-match operation in any context (i.e. even in places where it would not normally be allowed within a valid piece of Perl code).</p>
<p>In other words: anything capable of matching.</p>
<p><i>&quot;(?&amp;PerlBuiltinFunction)&quot;</i><i></i></p>
<p>Matches the <i>name</i> of any builtin function.</p>
<p>To match an actual call to a built-in function, use:</p>

<pre>    m/
        (?= (?&amp;PerlBuiltinFunction) )
        (?&amp;PerlCall)
    /x
</pre>
<p><i>&quot;(?&amp;PerlNullaryBuiltinFunction)&quot;</i><i></i></p>
<p>Matches the name of any builtin function that never takes arguments.</p>
<p>To match an actual call to a built-in function that never takes arguments, use:</p>

<pre>    m/
        (?= (?&amp;PerlNullaryBuiltinFunction) )
        (?&amp;PerlCall)
    /x
</pre>
<p><i>&quot;(?&amp;PerlVersionNumber)&quot;</i><i></i></p>
<p>Matches any number or version-string that can be used as a version number within a &quot;use&quot;, &quot;no&quot;, or &quot;package&quot; statement.</p>
<p><i>&quot;(?&amp;PerlVString)&quot;</i><i></i></p>
<p>Matches a version-string (a.k.a v-string).</p>
<p><i>&quot;(?&amp;PerlNumber)&quot;</i><i></i></p>
<p>Matches a valid number, including binary, octal, decimal and hexadecimal integers, and floating-point numbers with or without an exponent.</p>
<p><i>&quot;(?&amp;PerlIdentifier)&quot;</i><i></i></p>
<p>Matches a simple, unqualified identifier.</p>
<p><i>&quot;(?&amp;PerlQualifiedIdentifier)&quot;</i><i></i></p>
<p>Matches a qualified or unqualified identifier, which may use either &quot;::&quot; or &quot;'&quot; as internal separators, but only &quot;::&quot; as initial or terminal separators.</p>
<p><i>&quot;(?&amp;PerlOldQualifiedIdentifier)&quot;</i><i></i></p>
<p>Matches a qualified or unqualified identifier, which may use either &quot;::&quot; or &quot;'&quot; as both internal and external separators.</p>
<p><i>&quot;(?&amp;PerlBareword)&quot;</i><i></i></p>
<p>Matches a valid bareword.</p>
<p>Note that this is not the same as an simple identifier, nor the same as a qualified identifier.</p>
<p><i>&quot;(?&amp;PerlPod)&quot;</i><i></i></p>
<p>Matches a single POD section containing any contiguous set of POD directives, up to the first &quot;=cut&quot; or end-of-file.</p>
<p><i>&quot;(?&amp;PerlPodSequence)&quot;</i><i></i></p>
<p>Matches any sequence of POD sections, separated and /or surrounded by optional whitespace.</p>
<p><i>&quot;(?&amp;PerlNWS)&quot;</i><i></i></p>
<p>Match one-or-more characters of necessary whitespace, including spaces, tabs, newlines, comments, and POD.</p>
<p><i>&quot;(?&amp;PerlOWS)&quot;</i><i></i></p>
<p>Match zero-or-more characters of optional whitespace, including spaces, tabs, newlines, comments, and POD.</p>
<p><i>&quot;(?&amp;PerlOWSOrEND)&quot;</i><i></i></p>
<p>Match zero-or-more characters of optional whitespace, including spaces, tabs, newlines, comments, POD, and any trailing &quot;__END__&quot; or &quot;__DATA__&quot; section.</p>
<p><i>&quot;(?&amp;PerlEndOfLine)&quot;</i><i></i></p>
<p>Matches a single newline (&quot;\n&quot;) character.</p>
<p>This is provided mainly to allow newlines to be &quot;hooked&quot; by redefining &quot;(?&lt;PerlEndOfLine&gt;)&quot; (for example, to count lines during a parse).</p>
<p><i>&quot;(?&amp;PerlKeyword)&quot;</i><i></i></p>
<p>Match a pluggable keyword.</p>
<p>Note that there are no pluggable keywords in the default PPR::X regex; they must be added by the end-user. See the following section for details.</p> <h3>Extending the Perl syntax with keywords</h3>
<p>In Perl 5.12 and later, it's possible to add new types of statements to the language using a mechanism called &quot;pluggable keywords&quot;.</p>
<p>This mechanism (best accessed via CPAN modules such as &quot;Keyword::Simple&quot; or &quot;Keyword::Declare&quot;) acts like a limited macro facility. It detects when a statement begins with a particular, pre-specified keyword, passes the trailing text to an associated keyword handler, and replaces the trailing source code with whatever the keyword handler produces.</p>
<p>For example, the Dios module uses this mechanism to add keywords such as &quot;class&quot;, &quot;method&quot;, and &quot;has&quot; to Perl 5, providing a declarative OO syntax. And the Object::Result module uses pluggable keywords to add a &quot;result&quot; statement that simplifies returning an ad hoc object from a subroutine.</p>
<p>Unfortunately, because such modules effectively extend the standard Perl syntax, by default PPR::X has no way of successfully parsing them.</p>
<p>However, when setting up a regex using $PPR::X::GRAMMAR it is possible to extend that grammar to deal with new keywords...by defining a rule named &quot;(?&lt;PerlKeyword&gt;...)&quot;.</p>
<p>This rule is always tested as the first option within the standard &quot;(?&amp;PerlStatement)&quot; rule, so any syntax declared within effectively becomes a new kind of statement. Note that each alternative within the rule must begin with a valid &quot;keyword&quot; (that is: a simple identifier of some kind).</p>
<p>For example, to support the three keywords from Dios:</p>

<pre>    $Dios::GRAMMAR = qr{
        # Add a keyword rule to support Dios...
        (?(DEFINE)
            (?&lt;PerlKeyword&gt;
                    class                              (?&amp;PerlOWS)
                    (?&amp;PerlQualifiedIdentifier)        (?&amp;PerlOWS)
                (?: is (?&amp;PerlNWS) (?&amp;PerlIdentifier)  (?&amp;PerlOWS) )*+
                    (?&amp;PerlBlock)
            |
                    method                             (?&amp;PerlOWS)
                    (?&amp;PerlIdentifier)                 (?&amp;PerlOWS)
                (?: (?&amp;kw_balanced_parens)             (?&amp;PerlOWS) )?+
                (?: (?&amp;PerlAttributes)                 (?&amp;PerlOWS) )?+
                    (?&amp;PerlBlock)
            |
                    has                                (?&amp;PerlOWS)
                (?: (?&amp;PerlQualifiedIdentifier)        (?&amp;PerlOWS) )?+
                    [\@\$%][.!]?(?&amp;PerlIdentifier)     (?&amp;PerlOWS)
                (?: (?&amp;PerlAttributes)                 (?&amp;PerlOWS) )?+
                (?: (?: // )?+ =                       (?&amp;PerlOWS)
                    (?&amp;PerlExpression)                 (?&amp;PerlOWS) )?+
                (?&gt; ; | (?= \} ) | \z )
            )
            (?&lt;kw_balanced_parens&gt;
                \( (?: [^()]++ | (?&amp;kw_balanced_parens) )*+ \)
            )
        )
        # Add all the standard PPR::X rules...
        $PPR::X::GRAMMAR
    }x;
    # Then parse with it...
    $source_code =~ m{ \A (?&amp;PerlDocument) \Z  $Dios::GRAMMAR }x;
</pre>
<p>Or, to support the &quot;result&quot; statement from &quot;Object::Result&quot;:</p>

<pre>    my $ORK_GRAMMAR = qr{
        # Add a keyword rule to support Object::Result...
        (?(DEFINE)
            (?&lt;PerlKeyword&gt;
                result                        (?&amp;PerlOWS)
                \{                            (?&amp;PerlOWS)
                (?: (?&gt; (?&amp;PerlIdentifier)
                    |   &lt; [[:upper:]]++ &gt;
                    )                         (?&amp;PerlOWS)
                    (?&amp;PerlParenthesesList)?+      (?&amp;PerlOWS)
                    (?&amp;PerlBlock)             (?&amp;PerlOWS)
                )*+
                \}
            )
        )
        # Add all the standard PPR::X rules...
        $PPR::X::GRAMMAR
    }x;
    # Then parse with it...
    $source_code =~ m{ \A (?&amp;PerlDocument) \Z  $ORK_GRAMMAR }x;
</pre>
<p>Note that, although pluggable keywords are only available from Perl 5.12 onwards, PPR::X will still accept &quot;(&amp;?PerlKeyword)&quot; extensions under Perl 5.10.</p> <h3>Extending the Perl syntax in other ways</h3>
<p>Other modules (such as &quot;Devel::Declare&quot; and &quot;Filter::Simple&quot;) make it possible to extend Perl syntax in even more flexible ways. The PPR::X module provides support for syntactic extensions more general than pluggable keywords.</p>
<p>PPR::X allows <i>any</i> of its public rules to be redefined in a particular regex. For example, to create a regex that matches standard Perl syntax, but which allows the keyword &quot;fun&quot; as a synonym for &quot;sub&quot;:</p>

<pre>    my $FUN_GRAMMAR = qr{
        # Extend the subroutine-matching rules...
        (?(DEFINE)
            (?&lt;PerlStatement&gt;
                # Try the standard syntax...
                (?&amp;PerlStdStatement)
            |
                # Try the new syntax...
                fun                               (?&amp;PerlOWS)
                (?&amp;PerlOldQualifiedIdentifier)    (?&amp;PerlOWS)
                (?: \( [^)]*+ \) )?+              (?&amp;PerlOWS)
                (?: (?&amp;PerlAttributes)            (?&amp;PerlOWS) )?+
                (?&gt; ; | (?&amp;PerlBlock) )
            )
            (?&lt;PerlAnonymousSubroutine&gt;
                # Try the standard syntax
                (?&amp;PerlStdAnonymousSubroutine)
            |
                # Try the new syntax
                fun                               (?&amp;PerlOWS)
                (?: \( [^)]*+ \) )?+              (?&amp;PerlOWS)
                (?: (?&amp;PerlAttributes)            (?&amp;PerlOWS) )?+
                (?&gt; ; | (?&amp;PerlBlock) )
            )
        )
        $PPR::X::GRAMMAR
    }x;
</pre>
<p>Note first that any redefinitions of the various rules have to be specified before the interpolation of the standard rules (so that the new rules take syntactic precedence over the originals).</p>
<p>The structure of each redefinition is essentially identical. First try the original rule, which is still accessible as &quot;(?&amp;PerlStd...)&quot; (instead of &quot;(?&amp;Perl...)&quot;). Otherwise, try the new alternative, which may be constructed out of other rules. <br/> original rule.</p>
<p>There is no absolute requirement to try the original rule as part of the new rule, but if you don't then you are <i>replacing</i> the rule, rather than extending it. For example, to replace the low-precedence boolean operators (&quot;and&quot;, &quot;or&quot;, &quot;xor&quot;, and &quot;not&quot;) with their Latin equivalents:</p>

<pre>    my $GRAMMATICA = qr{
        # Verbum sapienti satis est...
        (?(DEFINE)
            # Iunctiones...
            (?&lt;PerlLowPrecedenceInfixOperator&gt;
                atque | vel | aut
            )
            # Contradicetur...
            (?&lt;PerlLowPrecedenceNotExpression&gt;
                (?: non  (?&amp;PerlOWS) )*+  (?&amp;PerlCommaList)
            )
        )
        $PPR::X::GRAMMAR
    }x;
</pre>
<p>Or to maintain a line count within the parse:</p>

<pre>    my $COUNTED_GRAMMAR = qr{
        (?(DEFINE)
            (?&lt;PerlEndOfLine&gt;
                # Try the standard syntax
                (?&amp;PerlStdEndOfLine)
                # Then count the line (must localize, to handle backtracking)...
                (?{ local $linenum = $linenum + 1; })
            )
        )
        $PPR::X::GRAMMAR
    }x;
</pre> <h3>Comparison with PPI</h3>
<p>The PPI and PPR::X modules can both identify valid Perl code, but they do so in very different ways, and are optimal for different purposes.</p>
<p>PPI scans an entire Perl document and builds a hierarchical representation of the various components. It is therefore suitable for recognition, validation, partial extraction, and in-place transformation of Perl code.</p>
<p>PPR::X matches only as much of a Perl document as specified by the regex you create, and does not build any hierarchical representation of the various components it matches. It is therefore suitable for recognition and validation of Perl code. However, unless great care is taken, PPR::X is not as reliable as PPI for extractions or transformations of components smaller than a single statement.</p>
<p>On the other hand, PPI always has to parse its entire input, and build a complete non-trivial nested data structure for it, before it can be used to recognize or validate any component. So it is almost always significantly slower and more complicated than PPR::X for those kinds of tasks.</p>
<p>For example, to determine whether an input string begins with a valid Perl block, PPI requires something like:</p>

<pre>    if (my $document = PPI::Document-&gt;new(\$input_string) ) {
        my $block = $document-&gt;schild(0)-&gt;schild(0);
        if ($block-&gt;isa('PPI::Structure::Block')) {
            $block-&gt;remove;
            process_block($block);
            process_extra($document);
        }
    }
</pre>
<p>whereas PPR::X needs just:</p>

<pre>    if ($input_string =~ m{ \A (?&amp;PerlOWS) ((?&amp;PerlBlock)) (.*) }xs) {
        process_block($1);
        process_extra($2);
    }
</pre>
<p>Moreover, the PPR::X version will be at least twice as fast at recognizing that leading block (and usually four to seven times faster)...mainly because it doesn't have to parse the trailing code at all, nor build any representation of its hierarchical structure.</p>
<p>As a simple rule of thumb, when you only need to quickly detect, identify, or confirm valid Perl (or just a single valid Perl component), use PPR::X. When you need to examine, traverse, or manipulate the internal structure or component relationships within an entire Perl document, use PPI.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>&quot;Warning: This program is running under Perl 5.20...&quot;</dt> 
<dd>Due to an unsolved issue with that particular release of Perl, the single regex in the PPR::X module takes a ridiculously long time to compile under Perl 5.20 (i.e. minutes, not milliseconds). <p>The code will work correctly when it eventually does compile, but the start-up delay is so extreme that the module issues this warning, to reassure users the something is actually happening, and explain why it's happening so slowly.</p> <p>The only remedy at present is to use an older or newer version of Perl.</p> <p>For all the gory details, see: &lt;https://rt.perl.org/Public/Bug/Display.html?id=122283&gt; &lt;https://rt.perl.org/Public/Bug/Display.html?id=122890&gt;</p> </dd> 
<dt>&quot;PPR::X::decomment() does not work under Perl 5.14&quot;</dt> 
<dd>There is a separate bug in the Perl 5.14 regex engine that prevents the decomment() subroutine from correctly detecting the location of comments. <p>The subroutine throws an exception if you attempt to call it when running under Perl 5.14 specifically.</p> </dd>
</dl>
<p>The module has no other diagnostics, apart from those Perl provides for all regular expressions.</p>
<p>The commonest error is to forget to add $PPR::X::GRAMMAR to a regex, in which case you will get a standard Perl error message such as:</p>

<pre>    Reference to nonexistent named group in regex;
    marked by &lt;-- HERE in m/
        (?&amp;PerlDocument &lt;-- HERE )
    / at example.pl line 42.
</pre>
<p>Adding $PPR::X::GRAMMAR at the end of the regex solves the problem.</p> <h2>CONFIGURATION AND ENVIRONMENT</h2>
<p>PPR::X requires no configuration files or environment variables.</p> <h2>DEPENDENCIES</h2>
<p>Requires Perl 5.10 or later.</p> <h2>INCOMPATIBILITIES</h2>
<p>None reported.</p> <h2>LIMITATIONS</h2>
<p>This module works under all versions of Perl from 5.10 onwards.</p>
<p>However, the lastest release of Perl 5.20 seems to have significant difficulties compiling large regular expressions, and typically requires over a minute to build any regex that incorporates the $PPR::X::GRAMMAR rule definitions.</p>
<p>The problem does not occur in Perl 5.10 to 5.18, nor in Perl 5.22 or later, though the parser is still measurably slower in all Perl versions greater than 5.20 (presumably because <i>most</i> regexes are measurably slower in more modern versions of Perl; such is the price of full re-entrancy and safe lexical scoping).</p>
<p>The decomment() subroutine trips a separate regex engine bug in Perl 5.14 only and will not run under that version.</p>
<p>There was a lingering bug in regex re-interpolation between Perl 5.18 and 5.28, which means that interpolating a PPR::X grammar (or any other precompiled regex that uses the &quot;(??{...})&quot; construct) into another regex sometimes does not work. In these cases, the spurious error message generated is usually: <i>Sequence (?_...) not recognized</i>. This problem is unlikely ever to be resolved, as those versions of Perl are no longer being maintained. The only known workaround is to upgrade to Perl 5.30 or later.</p>
<p>There are also constructs in Perl 5 which cannot be parsed without actually executing some code...which the regex does not attempt to do, for obvious reasons.</p> <h2>BUGS</h2>
<p>No bugs have been reported.</p>
<p>Please report any bugs or feature requests to &quot;bug-ppr@rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org&gt;.</p> <h2>AUTHOR</h2>
<p>Damian Conway &quot;&lt;DCONWAY@CPAN.org&gt;&quot;</p> <h2>LICENCE AND COPYRIGHT</h2>
<p>Copyright (c) 2017, Damian Conway &quot;&lt;DCONWAY@CPAN.org&gt;&quot;. All rights reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See perlartistic.</p> <h2>DISCLAIMER OF WARRANTY</h2>
<p>BECAUSE THIS SOFTWARE IS LICENSED FREE OF CHARGE, THERE IS NO WARRANTY FOR THE SOFTWARE, TO THE EXTENT PERMITTED BY APPLICABLE LAW. EXCEPT WHEN OTHERWISE STATED IN WRITING THE COPYRIGHT HOLDERS AND/OR OTHER PARTIES PROVIDE THE SOFTWARE &quot;AS IS&quot; WITHOUT WARRANTY OF ANY KIND, EITHER EXPRESSED OR IMPLIED, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE. THE ENTIRE RISK AS TO THE QUALITY AND PERFORMANCE OF THE SOFTWARE IS WITH YOU. SHOULD THE SOFTWARE PROVE DEFECTIVE, YOU ASSUME THE COST OF ALL NECESSARY SERVICING, REPAIR, OR CORRECTION.</p>
<p>IN NO EVENT UNLESS REQUIRED BY APPLICABLE LAW OR AGREED TO IN WRITING WILL ANY COPYRIGHT HOLDER, OR ANY OTHER PARTY WHO MAY MODIFY AND/OR REDISTRIBUTE THE SOFTWARE AS PERMITTED BY THE ABOVE LICENCE, BE LIABLE TO YOU FOR DAMAGES, INCLUDING ANY GENERAL, SPECIAL, INCIDENTAL, OR CONSEQUENTIAL DAMAGES ARISING OUT OF THE USE OR INABILITY TO USE THE SOFTWARE (INCLUDING BUT NOT LIMITED TO LOSS OF DATA OR DATA BEING RENDERED INACCURATE OR LOSSES SUSTAINED BY YOU OR THIRD PARTIES OR A FAILURE OF THE SOFTWARE TO OPERATE WITH ANY OTHER SOFTWARE), EVEN IF SUCH HOLDER OR OTHER PARTY HAS BEEN ADVISED OF THE POSSIBILITY OF SUCH DAMAGES.</p>
