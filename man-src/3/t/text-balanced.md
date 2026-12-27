---
title: "Text::Balanced(3)"
name: "text-balanced"
section: "3"
letter: "t"
url: "/docs/linux/man/3-text-balanced/"
description: "Text::Balanced – Extract delimited text sequences from strings."
---

<p>Text::Balanced – Extract delimited text sequences from strings.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Text::Balanced qw (
        extract_delimited
        extract_bracketed
        extract_quotelike
        extract_codeblock
        extract_variable
        extract_tagged
        extract_multiple
        gen_delimited_pat
        gen_extract_tagged
    );
    # Extract the initial substring of $text that is delimited by
    # two (unescaped) instances of the first character in $delim.
    ($extracted, $remainder) = extract_delimited($text,$delim);
    # Extract the initial substring of $text that is bracketed
    # with a delimiter(s) specified by $delim (where the string
    # in $delim contains one or more of '(){}[]&lt;&gt;').
    ($extracted, $remainder) = extract_bracketed($text,$delim);
    # Extract the initial substring of $text that is bounded by
    # an XML tag.
    ($extracted, $remainder) = extract_tagged($text);
    # Extract the initial substring of $text that is bounded by
    # a C&lt;BEGIN&gt;...C&lt;END&gt; pair. Don't allow nested C&lt;BEGIN&gt; tags
    ($extracted, $remainder) =
        extract_tagged($text,"BEGIN","END",undef,{bad=&gt;["BEGIN"]});
    # Extract the initial substring of $text that represents a
    # Perl "quote or quote-like operation"
    ($extracted, $remainder) = extract_quotelike($text);
    # Extract the initial substring of $text that represents a block
    # of Perl code, bracketed by any of character(s) specified by $delim
    # (where the string $delim contains one or more of '(){}[]&lt;&gt;').
    ($extracted, $remainder) = extract_codeblock($text,$delim);
    # Extract the initial substrings of $text that would be extracted by
    # one or more sequential applications of the specified functions
    # or regular expressions
    @extracted = extract_multiple($text,
                                  [ \&amp;extract_bracketed,
                                    \&amp;extract_quotelike,
                                    \&amp;some_other_extractor_sub,
                                    qr/[xyz]*/,
                                    'literal',
                                  ]);
    # Create a string representing an optimized pattern (a la Friedl)
    # that matches a substring delimited by any of the specified characters
    # (in this case: any type of quote or a slash)
    $patstring = gen_delimited_pat(q{'"`/});
    # Generate a reference to an anonymous sub that is just like extract_tagged
    # but pre-compiled and optimized for a specific pair of tags, and
    # consequently much faster (i.e. 3 times faster). It uses qr// for better
    # performance on repeated calls.
    $extract_head = gen_extract_tagged('&lt;HEAD&gt;','&lt;/HEAD&gt;');
    ($extracted, $remainder) = $extract_head-&gt;($text);</code></pre><h2>DESCRIPTION</h2>
<p>The various &quot;extract_...&quot; subroutines may be used to extract a delimited substring, possibly after skipping a specified prefix string. By default, that prefix is optional whitespace (&quot;/\s*/&quot;), but you can change it to whatever you wish (see below).</p>
<p>The substring to be extracted must appear at the current &quot;pos&quot; location of the string's variable (or at index zero, if no &quot;pos&quot; position is defined). In other words, the &quot;extract_...&quot; subroutines <i>don't</i> extract the first occurrence of a substring anywhere in a string (like an unanchored regex would). Rather, they extract an occurrence of the substring appearing immediately at the current matching position in the string (like a &quot;\G&quot;-anchored regex would).</p> <h3>General Behaviour in List Contexts</h3>
<p>In a list context, all the subroutines return a list, the first three elements of which are always:</p>
<dl> 
<dt>[0]</dt> 
<dd>The extracted string, including the specified delimiters. If the extraction fails &quot;undef&quot; is returned.</dd> 
<dt>[1]</dt> 
<dd>The remainder of the input string (i.e. the characters after the extracted string). On failure, the entire string is returned.</dd> 
<dt>[2]</dt> 
<dd>The skipped prefix (i.e. the characters before the extracted string). On failure, &quot;undef&quot; is returned.</dd>
</dl>
<p>Note that in a list context, the contents of the original input text (the first argument) are not modified in any way.</p>
<p>However, if the input text was passed in a variable, that variable's &quot;pos&quot; value is updated to point at the first character after the extracted text. That means that in a list context the various subroutines can be used much like regular expressions. For example:</p>

<pre>    while ( $next = (extract_quotelike($text))[0] )
    {
        # process next quote-like (in $next)
    }
</pre> <h3>General Behaviour in Scalar and Void Contexts</h3>
<p>In a scalar context, the extracted string is returned, having first been removed from the input text. Thus, the following code also processes each quote-like operation, but actually removes them from $text:</p>

<pre>    while ( $next = extract_quotelike($text) )
    {
        # process next quote-like (in $next)
    }
</pre>
<p>Note that if the input text is a read-only string (i.e. a literal), no attempt is made to remove the extracted text.</p>
<p>In a void context the behaviour of the extraction subroutines is exactly the same as in a scalar context, except (of course) that the extracted substring is not returned.</p> <h3>A Note About Prefixes</h3>
<p>Prefix patterns are matched without any trailing modifiers (&quot;/gimsox&quot; etc.) This can bite you if you're expecting a prefix specification like '.*?(?=&lt;H1&gt;)' to skip everything up to the first &lt;H1&gt; tag. Such a prefix pattern will only succeed if the &lt;H1&gt; tag is on the current line, since . normally doesn't match newlines.</p>
<p>To overcome this limitation, you need to turn on /s matching within the prefix pattern, using the &quot;(?s)&quot; directive: '(?s).*?(?=&lt;H1&gt;)'</p> <h3>Functions</h3>
<dl> 
<dt>&quot;extract_delimited&quot;</dt> 
<dd>The &quot;extract_delimited&quot; function formalizes the common idiom of extracting a single-character-delimited substring from the start of a string. For example, to extract a single-quote delimited string, the following code is typically used:  <pre>    ($remainder = $text) =~ s/\A('(\\.|[^'])*')//s;
    $extracted = $1;
    </pre> <p>but with &quot;extract_delimited&quot; it can be simplified to:</p>  <pre>    ($extracted,$remainder) = extract_delimited($text, &quot;'&quot;);
    </pre> <p>&quot;extract_delimited&quot; takes up to four scalars (the input text, the delimiters, a prefix pattern to be skipped, and any escape characters) and extracts the initial substring of the text that is appropriately delimited. If the delimiter string has multiple characters, the first one encountered in the text is taken to delimit the substring. The third argument specifies a prefix pattern that is to be skipped (but must be present!) before the substring is extracted. The final argument specifies the escape character to be used for each delimiter.</p> <p>All arguments are optional. If the escape characters are not specified, every delimiter is escaped with a backslash (&quot;\&quot;). If the prefix is not specified, the pattern '\s*' - optional whitespace - is used. If the delimiter set is also not specified, the set &quot;/[&quot;'`]/&quot; is used. If the text to be processed is not specified either, $_ is used.</p> <p>In list context, &quot;extract_delimited&quot; returns a array of three elements, the extracted substring (<i>including the surrounding</i> <i>delimiters</i>), the remainder of the text, and the skipped prefix (if any). If a suitable delimited substring is not found, the first element of the array is the empty string, the second is the complete original text, and the prefix returned in the third element is an empty string.</p> <p>In a scalar context, just the extracted substring is returned. In a void context, the extracted substring (and any prefix) are simply removed from the beginning of the first argument.</p> <p>Examples:</p>  <pre>    # Remove a single-quoted substring from the very beginning of $text:
        $substring = extract_delimited($text, &quot;'&quot;, '');
    # Remove a single-quoted Pascalish substring (i.e. one in which
    # doubling the quote character escapes it) from the very
    # beginning of $text:
        $substring = extract_delimited($text, &quot;'&quot;, '', &quot;'&quot;);
    # Extract a single- or double- quoted substring from the
    # beginning of $text, optionally after some whitespace
    # (note the list context to protect $text from modification):
        ($substring) = extract_delimited $text, q{&quot;'};
    # Delete the substring delimited by the first '/' in $text:
        $text = join '', (extract_delimited($text,'/','[^/]*')[2,1];
    </pre> <p>Note that this last example is <i>not</i> the same as deleting the first quote-like pattern. For instance, if $text contained the string:</p>  <pre>    &quot;if ('./cmd' =~ m/$UNIXCMD/s) { $cmd = $1; }&quot;
    </pre> <p>then after the deletion it would contain:</p>  <pre>    &quot;if ('.$UNIXCMD/s) { $cmd = $1; }&quot;
    </pre> <p>not:</p>  <pre>    &quot;if ('./cmd' =~ ms) { $cmd = $1; }&quot;
    </pre> <p>See &quot;extract_quotelike&quot; for a (partial) solution to this problem.</p> </dd> 
<dt>&quot;extract_bracketed&quot;</dt> 
<dd>Like &quot;extract_delimited&quot;, the &quot;extract_bracketed&quot; function takes up to three optional scalar arguments: a string to extract from, a delimiter specifier, and a prefix pattern. As before, a missing prefix defaults to optional whitespace and a missing text defaults to $_. However, a missing delimiter specifier defaults to '{}()[]&lt;&gt;' (see below). <p>&quot;extract_bracketed&quot; extracts a balanced-bracket-delimited substring (using any one (or more) of the user-specified delimiter brackets: '(..)', '{..}', '[..]', or '&lt;..&gt;'). Optionally it will also respect quoted unbalanced brackets (see below).</p> <p>A &quot;delimiter bracket&quot; is a bracket in list of delimiters passed as &quot;extract_bracketed&quot;'s second argument. Delimiter brackets are specified by giving either the left or right (or both!) versions of the required bracket(s). Note that the order in which two or more delimiter brackets are specified is not significant.</p> <p>A &quot;balanced-bracket-delimited substring&quot; is a substring bounded by matched brackets, such that any other (left or right) delimiter bracket <i>within</i> the substring is also matched by an opposite (right or left) delimiter bracket <i>at the same level of nesting</i>. Any type of bracket not in the delimiter list is treated as an ordinary character.</p> <p>In other words, each type of bracket specified as a delimiter must be balanced and correctly nested within the substring, and any other kind of (&quot;non-delimiter&quot;) bracket in the substring is ignored.</p> <p>For example, given the string:</p>  <pre>    $text = &quot;{ an '[irregularly :-(] {} parenthesized &gt;:-)' string }&quot;;
    </pre> <p>then a call to &quot;extract_bracketed&quot; in a list context:</p>  <pre>    @result = extract_bracketed( $text, '{}' );
    </pre> <p>would return:</p>  <pre>    ( &quot;{ an '[irregularly :-(] {} parenthesized &gt;:-)' string }&quot; , &quot;&quot; , &quot;&quot; )
    </pre> <p>since both sets of '{..}' brackets are properly nested and evenly balanced. (In a scalar context just the first element of the array would be returned. In a void context, $text would be replaced by an empty string.)</p> <p>Likewise the call in:</p>  <pre>    @result = extract_bracketed( $text, '{[' );
    </pre> <p>would return the same result, since all sets of both types of specified delimiter brackets are correctly nested and balanced.</p> <p>However, the call in:</p>  <pre>    @result = extract_bracketed( $text, '{([&lt;' );
    </pre> <p>would fail, returning:</p>  <pre>    ( undef , &quot;{ an '[irregularly :-(] {} parenthesized &gt;:-)' string }&quot;  );
    </pre> <p>because the embedded pairs of '(..)'s and '[..]'s are &quot;cross-nested&quot; and the embedded '&gt;' is unbalanced. (In a scalar context, this call would return an empty string. In a void context, $text would be unchanged.)</p> <p>Note that the embedded single-quotes in the string don't help in this case, since they have not been specified as acceptable delimiters and are therefore treated as non-delimiter characters (and ignored).</p> <p>However, if a particular species of quote character is included in the delimiter specification, then that type of quote will be correctly handled. for example, if $text is:</p>  <pre>    $text = '&lt;A HREF=&quot;&gt;&gt;&gt;&gt;&quot;&gt;link&lt;/A&gt;';
    </pre> <p>then</p>  <pre>    @result = extract_bracketed( $text, '&lt;&quot;&gt;' );
    </pre> <p>returns:</p>  <pre>    ( '&lt;A HREF=&quot;&gt;&gt;&gt;&gt;&quot;&gt;', 'link&lt;/A&gt;', &quot;&quot; )
    </pre> <p>as expected. Without the specification of &quot;&quot;&quot; as an embedded quoter:</p>  <pre>    @result = extract_bracketed( $text, '&lt;&gt;' );
    </pre> <p>the result would be:</p>  <pre>    ( '&lt;A HREF=&quot;&gt;', '&gt;&gt;&gt;&quot;&gt;link&lt;/A&gt;', &quot;&quot; )
    </pre> <p>In addition to the quote delimiters &quot;'&quot;, &quot;&quot;&quot;, and &quot;`&quot;, full Perl quote-like quoting (i.e. q{string}, qq{string}, etc) can be specified by including the letter 'q' as a delimiter. Hence:</p>  <pre>    @result = extract_bracketed( $text, '&lt;q&gt;' );
    </pre> <p>would correctly match something like this:</p>  <pre>    $text = '&lt;leftop: conj /and/ conj&gt;';
    </pre> <p>See also: &quot;extract_quotelike&quot; and &quot;extract_codeblock&quot;.</p> </dd> 
<dt>&quot;extract_variable&quot;</dt> 
<dd>&quot;extract_variable&quot; extracts any valid Perl variable or variable-involved expression, including scalars, arrays, hashes, array accesses, hash look-ups, method calls through objects, subroutine calls through subroutine references, etc. <p>The subroutine takes up to two optional arguments:</p> </dd>
</dl> <dl> 
<dt>1.</dt> 
<dd>A string to be processed ($_ if the string is omitted or &quot;undef&quot;)</dd> 
<dt>2.</dt> 
<dd>A string specifying a pattern to be matched as a prefix (which is to be skipped). If omitted, optional whitespace is skipped.</dd>
</dl> <p>On success in a list context, an array of 3 elements is returned. The elements are:</p>
<dl> 
<dt>[0]</dt> 
<dd>the extracted variable, or variablish expression</dd> 
<dt>[1]</dt> 
<dd>the remainder of the input text,</dd> 
<dt>[2]</dt> 
<dd>the prefix substring (if any),</dd>
</dl> <p>On failure, all of these values (except the remaining text) are &quot;undef&quot;.</p>
<p>In a scalar context, &quot;extract_variable&quot; returns just the complete substring that matched a variablish expression. &quot;undef&quot; is returned on failure. In addition, the original input text has the returned substring (and any prefix) removed from it.</p>
<p>In a void context, the input text just has the matched substring (and any specified prefix) removed.</p> <dl> 
<dt>&quot;extract_tagged&quot;</dt> 
<dd>&quot;extract_tagged&quot; extracts and segments text between (balanced) specified tags. <p>The subroutine takes up to five optional arguments:</p> </dd>
</dl> <dl> 
<dt>1.</dt> 
<dd>A string to be processed ($_ if the string is omitted or &quot;undef&quot;)</dd> 
<dt>2.</dt> 
<dd>A string specifying a pattern (i.e. regex) to be matched as the opening tag. If the pattern string is omitted (or &quot;undef&quot;) then a pattern that matches any standard XML tag is used.</dd> 
<dt>3.</dt> 
<dd>A string specifying a pattern to be matched at the closing tag. If the pattern string is omitted (or &quot;undef&quot;) then the closing tag is constructed by inserting a &quot;/&quot; after any leading bracket characters in the actual opening tag that was matched (<i>not</i> the pattern that matched the tag). For example, if the opening tag pattern is specified as '{{\w+}}' and actually matched the opening tag &quot;{{DATA}}&quot;, then the constructed closing tag would be &quot;{{/DATA}}&quot;.</dd> 
<dt>4.</dt> 
<dd>A string specifying a pattern to be matched as a prefix (which is to be skipped). If omitted, optional whitespace is skipped.</dd> 
<dt>5.</dt> 
<dd>A hash reference containing various parsing options (see below)</dd>
</dl> <p>The various options that can be specified are:</p>
<dl> 
<dt>&quot;reject =&gt; $listref&quot;</dt> 
<dd>The list reference contains one or more strings specifying patterns that must <i>not</i> appear within the tagged text. <p>For example, to extract an HTML link (which should not contain nested links) use:</p>  <pre>        extract_tagged($text, '&lt;A&gt;', '&lt;/A&gt;', undef, {reject =&gt; ['&lt;A&gt;']} );
    </pre> </dd> 
<dt>&quot;ignore =&gt; $listref&quot;</dt> 
<dd>The list reference contains one or more strings specifying patterns that are <i>not</i> to be treated as nested tags within the tagged text (even if they would match the start tag pattern). <p>For example, to extract an arbitrary XML tag, but ignore &quot;empty&quot; elements:</p>  <pre>        extract_tagged($text, undef, undef, undef, {ignore =&gt; ['&lt;[^&gt;]*/&gt;']} );
    </pre> <p>(also see &quot;gen_delimited_pat&quot; below).</p> </dd> 
<dt>&quot;fail =&gt; $str&quot;</dt> 
<dd>The &quot;fail&quot; option indicates the action to be taken if a matching end tag is not encountered (i.e. before the end of the string or some &quot;reject&quot; pattern matches). By default, a failure to match a closing tag causes &quot;extract_tagged&quot; to immediately fail. <p>However, if the string value associated with &lt;reject&gt; is &quot;MAX&quot;, then &quot;extract_tagged&quot; returns the complete text up to the point of failure. If the string is &quot;PARA&quot;, &quot;extract_tagged&quot; returns only the first paragraph after the tag (up to the first line that is either empty or contains only whitespace characters). If the string is &quot;&quot;, the default behaviour (i.e. failure) is reinstated.</p> <p>For example, suppose the start tag &quot;/para&quot; introduces a paragraph, which then continues until the next &quot;/endpara&quot; tag or until another &quot;/para&quot; tag is encountered:</p>  <pre>        $text = &quot;/para line 1\n\nline 3\n/para line 4&quot;;
        extract_tagged($text, '/para', '/endpara', undef,
                                {reject =&gt; '/para', fail =&gt; MAX );
        # EXTRACTED: &quot;/para line 1\n\nline 3\n&quot;
    </pre> <p>Suppose instead, that if no matching &quot;/endpara&quot; tag is found, the &quot;/para&quot; tag refers only to the immediately following paragraph:</p>  <pre>        $text = &quot;/para line 1\n\nline 3\n/para line 4&quot;;
        extract_tagged($text, '/para', '/endpara', undef,
                        {reject =&gt; '/para', fail =&gt; MAX );
        # EXTRACTED: &quot;/para line 1\n&quot;
    </pre> <p>Note that the specified &quot;fail&quot; behaviour applies to nested tags as well.</p> </dd>
</dl> <p>On success in a list context, an array of 6 elements is returned. The elements are:</p>
<dl> 
<dt>[0]</dt> 
<dd>the extracted tagged substring (including the outermost tags),</dd> 
<dt>[1]</dt> 
<dd>the remainder of the input text,</dd> 
<dt>[2]</dt> 
<dd>the prefix substring (if any),</dd> 
<dt>[3]</dt> 
<dd>the opening tag</dd> 
<dt>[4]</dt> 
<dd>the text between the opening and closing tags</dd> 
<dt>[5]</dt> 
<dd>the closing tag (or &quot;&quot; if no closing tag was found)</dd>
</dl> <p>On failure, all of these values (except the remaining text) are &quot;undef&quot;.</p>
<p>In a scalar context, &quot;extract_tagged&quot; returns just the complete substring that matched a tagged text (including the start and end tags). &quot;undef&quot; is returned on failure. In addition, the original input text has the returned substring (and any prefix) removed from it.</p>
<p>In a void context, the input text just has the matched substring (and any specified prefix) removed.</p> <dl> 
<dt>&quot;gen_extract_tagged&quot;</dt> 
<dd>&quot;gen_extract_tagged&quot; generates a new anonymous subroutine which extracts text between (balanced) specified tags. In other words, it generates a function identical in function to &quot;extract_tagged&quot;. <p>The difference between &quot;extract_tagged&quot; and the anonymous subroutines generated by &quot;gen_extract_tagged&quot;, is that those generated subroutines:</p> </dd>
</dl> <ul> <li>do not have to reparse tag specification or parsing options every time they are called (whereas &quot;extract_tagged&quot; has to effectively rebuild its tag parser on every call);</li> <li>make use of the new qr// construct to pre-compile the regexes they use (whereas &quot;extract_tagged&quot; uses standard string variable interpolation to create tag-matching patterns).</li>
</ul> <p>The subroutine takes up to four optional arguments (the same set as &quot;extract_tagged&quot; except for the string to be processed). It returns a reference to a subroutine which in turn takes a single argument (the text to be extracted from).</p>
<p>In other words, the implementation of &quot;extract_tagged&quot; is exactly equivalent to:</p>

<pre>        sub extract_tagged
        {
                my $text = shift;
                $extractor = gen_extract_tagged(@_);
                return $extractor-&gt;($text);
        }
</pre>
<p>(although &quot;extract_tagged&quot; is not currently implemented that way).</p>
<p>Using &quot;gen_extract_tagged&quot; to create extraction functions for specific tags is a good idea if those functions are going to be called more than once, since their performance is typically twice as good as the more general-purpose &quot;extract_tagged&quot;.</p> <dl> 
<dt>&quot;extract_quotelike&quot;</dt> 
<dd>&quot;extract_quotelike&quot; attempts to recognize, extract, and segment any one of the various Perl quotes and quotelike operators (see <b>perlop</b>(3)) Nested backslashed delimiters, embedded balanced bracket delimiters (for the quotelike operators), and trailing modifiers are all caught. For example, in:  <pre>        extract_quotelike 'q # an octothorpe: \# (not the end of the q!) #'
        extract_quotelike '  &quot;You said, \&quot;Use sed\&quot;.&quot;  '
        extract_quotelike ' s{([A-Z]{1,8}\.[A-Z]{3})} /\L$1\E/; '
        extract_quotelike ' tr/\\\/\\\\/\\\//ds; '
    </pre> <p>the full Perl quotelike operations are all extracted correctly.</p> <p>Note too that, when using the /x modifier on a regex, any comment containing the current pattern delimiter will cause the regex to be immediately terminated. In other words:</p>  <pre>        'm /
                (?i)            # CASE INSENSITIVE
                [a-z_]          # LEADING ALPHABETIC/UNDERSCORE
                [a-z0-9]*       # FOLLOWED BY ANY NUMBER OF ALPHANUMERICS
           /x'
    </pre> <p>will be extracted as if it were:</p>  <pre>        'm /
                (?i)            # CASE INSENSITIVE
                [a-z_]          # LEADING ALPHABETIC/'
    </pre> <p>This behaviour is identical to that of the actual compiler.</p> <p>&quot;extract_quotelike&quot; takes two arguments: the text to be processed and a prefix to be matched at the very beginning of the text. If no prefix is specified, optional whitespace is the default. If no text is given, $_ is used.</p> <p>In a list context, an array of 11 elements is returned. The elements are:</p> </dd>
</dl> <dl> 
<dt>[0]</dt> 
<dd>the extracted quotelike substring (including trailing modifiers),</dd> 
<dt>[1]</dt> 
<dd>the remainder of the input text,</dd> 
<dt>[2]</dt> 
<dd>the prefix substring (if any),</dd> 
<dt>[3]</dt> 
<dd>the name of the quotelike operator (if any),</dd> 
<dt>[4]</dt> 
<dd>the left delimiter of the first block of the operation,</dd> 
<dt>[5]</dt> 
<dd>the text of the first block of the operation (that is, the contents of a quote, the regex of a match or substitution or the target list of a translation),</dd> 
<dt>[6]</dt> 
<dd>the right delimiter of the first block of the operation,</dd> 
<dt>[7]</dt> 
<dd>the left delimiter of the second block of the operation (that is, if it is a &quot;s&quot;, &quot;tr&quot;, or &quot;y&quot;),</dd> 
<dt>[8]</dt> 
<dd>the text of the second block of the operation (that is, the replacement of a substitution or the translation list of a translation),</dd> 
<dt>[9]</dt> 
<dd>the right delimiter of the second block of the operation (if any),</dd> 
<dt>[10]</dt> 
<dd>the trailing modifiers on the operation (if any).</dd>
</dl> <p>For each of the fields marked &quot;(if any)&quot; the default value on success is an empty string. On failure, all of these values (except the remaining text) are &quot;undef&quot;.</p>
<p>In a scalar context, &quot;extract_quotelike&quot; returns just the complete substring that matched a quotelike operation (or &quot;undef&quot; on failure). In a scalar or void context, the input text has the same substring (and any specified prefix) removed.</p>
<p>Examples:</p>

<pre>        # Remove the first quotelike literal that appears in text
                $quotelike = extract_quotelike($text,'.*?');
        # Replace one or more leading whitespace-separated quotelike
        # literals in $_ with &quot;&lt;QLL&gt;&quot;
                do { $_ = join '&lt;QLL&gt;', (extract_quotelike)[2,1] } until $@;
        # Isolate the search pattern in a quotelike operation from $text
                ($op,$pat) = (extract_quotelike $text)[3,5];
                if ($op =~ /[ms]/)
                {
                        print &quot;search pattern: $pat\n&quot;;
                }
                else
                {
                        print &quot;$op is not a pattern matching operation\n&quot;;
                }
</pre> <dl> 
<dt>&quot;extract_quotelike&quot;</dt> 
<dd>&quot;extract_quotelike&quot; can successfully extract &quot;here documents&quot; from an input string, but with an important caveat in list contexts. <p>Unlike other types of quote-like literals, a here document is rarely a contiguous substring. For example, a typical piece of code using here document might look like this:</p>  <pre>        &lt;&lt;'EOMSG' || die;
        This is the message.
        EOMSG
        exit;
    </pre> <p>Given this as an input string in a scalar context, &quot;extract_quotelike&quot; would correctly return the string &quot;&lt;&lt;'EOMSG'\nThis is the message.\nEOMSG&quot;, leaving the string &quot; || die;\nexit;&quot; in the original variable. In other words, the two separate pieces of the here document are successfully extracted and concatenated.</p> <p>In a list context, &quot;extract_quotelike&quot; would return the list</p> </dd>
</dl> <dl> 
<dt>[0]</dt> 
<dd>&quot;&lt;&lt;'EOMSG'\nThis is the message.\nEOMSG\n&quot; (i.e. the full extracted here document, including fore and aft delimiters),</dd> 
<dt>[1]</dt> 
<dd>&quot; || die;\nexit;&quot; (i.e. the remainder of the input text, concatenated),</dd> 
<dt>[2]</dt> 
<dd>&quot;&quot; (i.e. the prefix substring -- trivial in this case),</dd> 
<dt>[3]</dt> 
<dd>&quot;&lt;&lt;&quot; (i.e. the &quot;name&quot; of the quotelike operator)</dd> 
<dt>[4]</dt> 
<dd>&quot;'EOMSG'&quot; (i.e. the left delimiter of the here document, including any quotes),</dd> 
<dt>[5]</dt> 
<dd>&quot;This is the message.\n&quot; (i.e. the text of the here document),</dd> 
<dt>[6]</dt> 
<dd>&quot;EOMSG&quot; (i.e. the right delimiter of the here document),</dd> 
<dt>[7..10]</dt> 
<dd>&quot;&quot; (a here document has no second left delimiter, second text, second right delimiter, or trailing modifiers).</dd>
</dl> <p>However, the matching position of the input variable would be set to &quot;exit;&quot; (i.e. <i>after</i> the closing delimiter of the here document), which would cause the earlier &quot; || die;\nexit;&quot; to be skipped in any sequence of code fragment extractions.</p>
<p>To avoid this problem, when it encounters a here document whilst extracting from a modifiable string, &quot;extract_quotelike&quot; silently rearranges the string to an equivalent piece of Perl:</p>

<pre>        &lt;&lt;'EOMSG'
        This is the message.
        EOMSG
        || die;
        exit;
</pre>
<p>in which the here document <i>is</i> contiguous. It still leaves the matching position after the here document, but now the rest of the line on which the here document starts is not skipped.</p>
<p>To prevent &lt;extract_quotelike&gt; from mucking about with the input in this way (this is the only case where a list-context &quot;extract_quotelike&quot; does so), you can pass the input variable as an interpolated literal:</p>

<pre>        $quotelike = extract_quotelike(&quot;$var&quot;);
</pre> <dl> 
<dt>&quot;extract_codeblock&quot;</dt> 
<dd>&quot;extract_codeblock&quot; attempts to recognize and extract a balanced bracket delimited substring that may contain unbalanced brackets inside Perl quotes or quotelike operations. That is, &quot;extract_codeblock&quot; is like a combination of &quot;extract_bracketed&quot; and &quot;extract_quotelike&quot;. <p>&quot;extract_codeblock&quot; takes the same initial three parameters as &quot;extract_bracketed&quot;: a text to process, a set of delimiter brackets to look for, and a prefix to match first. It also takes an optional fourth parameter, which allows the outermost delimiter brackets to be specified separately (see below), and a fifth parameter used only by Parse::RecDescent.</p> <p>Omitting the first argument (input text) means process $_ instead. Omitting the second argument (delimiter brackets) indicates that only '{' is to be used. Omitting the third argument (prefix argument) implies optional whitespace at the start. Omitting the fourth argument (outermost delimiter brackets) indicates that the value of the second argument is to be used for the outermost delimiters.</p> <p>Once the prefix and the outermost opening delimiter bracket have been recognized, code blocks are extracted by stepping through the input text and trying the following alternatives in sequence:</p> </dd>
</dl> <dl> 
<dt>1.</dt> 
<dd>Try and match a closing delimiter bracket. If the bracket was the same species as the last opening bracket, return the substring to that point. If the bracket was mismatched, return an error.</dd> 
<dt>2.</dt> 
<dd>Try to match a quote or quotelike operator. If found, call &quot;extract_quotelike&quot; to eat it. If &quot;extract_quotelike&quot; fails, return the error it returned. Otherwise go back to step 1.</dd> 
<dt>3.</dt> 
<dd>Try to match an opening delimiter bracket. If found, call &quot;extract_codeblock&quot; recursively to eat the embedded block. If the recursive call fails, return an error. Otherwise, go back to step 1.</dd> 
<dt>4.</dt> 
<dd>Unconditionally match a bareword or any other single character, and then go back to step 1.</dd>
</dl> <p>Examples:</p>

<pre>        # Find a while loop in the text
                if ($text =~ s/.*?while\s*\{/{/)
                {
                        $loop = &quot;while &quot; . extract_codeblock($text);
                }
        # Remove the first round-bracketed list (which may include
        # round- or curly-bracketed code blocks or quotelike operators)
                extract_codeblock $text, &quot;(){}&quot;, '[^(]*';
</pre>
<p>The ability to specify a different outermost delimiter bracket is useful in some circumstances. For example, in the Parse::RecDescent module, parser actions which are to be performed only on a successful parse are specified using a &quot;&lt;defer:...&gt;&quot; directive. For example:</p>

<pre>        sentence: subject verb object
                        &lt;defer: {$::theVerb = $item{verb}} &gt;
</pre>
<p>Parse::RecDescent uses &quot;extract_codeblock($text, '{}&lt;&gt;')&quot; to extract the code within the &quot;&lt;defer:...&gt;&quot; directive, but there's a problem.</p>
<p>A deferred action like this:</p>

<pre>                        &lt;defer: {if ($count&gt;10) {$count--}} &gt;
</pre>
<p>will be incorrectly parsed as:</p>

<pre>                        &lt;defer: {if ($count&gt;
</pre>
<p>because the &quot;less than&quot; operator is interpreted as a closing delimiter.</p>
<p>But, by extracting the directive using &quot;extract_codeblock($text, '{}', undef, '&lt;&gt;')&quot; the '&gt;' character is only treated as a delimited at the outermost level of the code block, so the directive is parsed correctly.</p> <dl> 
<dt>&quot;extract_multiple&quot;</dt> 
<dd>The &quot;extract_multiple&quot; subroutine takes a string to be processed and a list of extractors (subroutines or regular expressions) to apply to that string. <p>In an array context &quot;extract_multiple&quot; returns an array of substrings of the original string, as extracted by the specified extractors. In a scalar context, &quot;extract_multiple&quot; returns the first substring successfully extracted from the original string. In both scalar and void contexts the original string has the first successfully extracted substring removed from it. In all contexts &quot;extract_multiple&quot; starts at the current &quot;pos&quot; of the string, and sets that &quot;pos&quot; appropriately after it matches.</p> <p>Hence, the aim of a call to &quot;extract_multiple&quot; in a list context is to split the processed string into as many non-overlapping fields as possible, by repeatedly applying each of the specified extractors to the remainder of the string. Thus &quot;extract_multiple&quot; is a generalized form of Perl's &quot;split&quot; subroutine.</p> <p>The subroutine takes up to four optional arguments:</p> </dd>
</dl> <dl> 
<dt>1.</dt> 
<dd>A string to be processed ($_ if the string is omitted or &quot;undef&quot;)</dd> 
<dt>2.</dt> 
<dd>A reference to a list of subroutine references and/or qr// objects and/or literal strings and/or hash references, specifying the extractors to be used to split the string. If this argument is omitted (or &quot;undef&quot;) the list:  <pre>        [
                sub { extract_variable($_[0], '') },
                sub { extract_quotelike($_[0],'') },
                sub { extract_codeblock($_[0],'{}','') },
        ]
    </pre> <p>is used.</p> </dd> 
<dt>3.</dt> 
<dd>An number specifying the maximum number of fields to return. If this argument is omitted (or &quot;undef&quot;), split continues as long as possible. <p>If the third argument is <i>N</i>, then extraction continues until <i>N</i> fields have been successfully extracted, or until the string has been completely processed.</p> <p>Note that in scalar and void contexts the value of this argument is automatically reset to 1 (under &quot;-w&quot;, a warning is issued if the argument has to be reset).</p> </dd> 
<dt>4.</dt> 
<dd>A value indicating whether unmatched substrings (see below) within the text should be skipped or returned as fields. If the value is true, such substrings are skipped. Otherwise, they are returned.</dd>
</dl> <p>The extraction process works by applying each extractor in sequence to the text string.</p>
<p>If the extractor is a subroutine it is called in a list context and is expected to return a list of a single element, namely the extracted text. It may optionally also return two further arguments: a string representing the text left after extraction (like $' for a pattern match), and a string representing any prefix skipped before the extraction (like $` in a pattern match). Note that this is designed to facilitate the use of other Text::Balanced subroutines with &quot;extract_multiple&quot;. Note too that the value returned by an extractor subroutine need not bear any relationship to the corresponding substring of the original text (see examples below).</p>
<p>If the extractor is a precompiled regular expression or a string, it is matched against the text in a scalar context with a leading '\G' and the gc modifiers enabled. The extracted value is either $1 if that variable is defined after the match, or else the complete match (i.e. $&amp;).</p>
<p>If the extractor is a hash reference, it must contain exactly one element. The value of that element is one of the above extractor types (subroutine reference, regular expression, or string). The key of that element is the name of a class into which the successful return value of the extractor will be blessed.</p>
<p>If an extractor returns a defined value, that value is immediately treated as the next extracted field and pushed onto the list of fields. If the extractor was specified in a hash reference, the field is also blessed into the appropriate class,</p>
<p>If the extractor fails to match (in the case of a regex extractor), or returns an empty list or an undefined value (in the case of a subroutine extractor), it is assumed to have failed to extract. If none of the extractor subroutines succeeds, then one character is extracted from the start of the text and the extraction subroutines reapplied. Characters which are thus removed are accumulated and eventually become the next field (unless the fourth argument is true, in which case they are discarded).</p>
<p>For example, the following extracts substrings that are valid Perl variables:</p>

<pre>        @fields = extract_multiple($text,
                                   [ sub { extract_variable($_[0]) } ],
                                   undef, 1);
</pre>
<p>This example separates a text into fields which are quote delimited, curly bracketed, and anything else. The delimited and bracketed parts are also blessed to identify them (the &quot;anything else&quot; is unblessed):</p>

<pre>        @fields = extract_multiple($text,
                   [
                        { Delim =&gt; sub { extract_delimited($_[0],q{'&quot;}) } },
                        { Brack =&gt; sub { extract_bracketed($_[0],'{}') } },
                   ]);
</pre>
<p>This call extracts the next single substring that is a valid Perl quotelike operator (and removes it from $text):</p>

<pre>        $quotelike = extract_multiple($text,
                                      [
                                        sub { extract_quotelike($_[0]) },
                                      ], undef, 1);
</pre>
<p>Finally, here is yet another way to do comma-separated value parsing:</p>

<pre>        $csv_text = &quot;a,'x b',c&quot;;
        @fields = extract_multiple($csv_text,
                                  [
                                        sub { extract_delimited($_[0],q{'&quot;}) },
                                        qr/([^,]+)/,
                                  ],
                                  undef,1);
        # @fields is now ('a', &quot;'x b'&quot;, 'c')
</pre>
<p>The list in the second argument means: <i>&quot;Try and extract a ' or &quot; delimited string, otherwise extract anything up to a comma...&quot;</i>. The undef third argument means: <i>&quot;...as many times as possible...&quot;</i>, and the true value in the fourth argument means <i>&quot;...discarding anything else that appears (i.e. the commas)&quot;</i>.</p>
<p>If you wanted the commas preserved as separate fields (i.e. like split does if your split pattern has capturing parentheses), you would just make the last parameter undefined (or remove it).</p> <dl> 
<dt>&quot;gen_delimited_pat&quot;</dt> 
<dd>The &quot;gen_delimited_pat&quot; subroutine takes a single (string) argument and builds a Friedl-style optimized regex that matches a string delimited by any one of the characters in the single argument. For example:  <pre>        gen_delimited_pat(q{'&quot;})
    </pre> <p>returns the regex:</p>  <pre>        (?:\&quot;(?:\\\&quot;|(?!\&quot;).)*\&quot;|\'(?:\\\'|(?!\').)*\')
    </pre> <p>Note that the specified delimiters are automatically quotemeta'd.</p> <p>A typical use of &quot;gen_delimited_pat&quot; would be to build special purpose tags for &quot;extract_tagged&quot;. For example, to properly ignore &quot;empty&quot; XML elements (which might contain quoted strings):</p>  <pre>        my $empty_tag = '&lt;(' . gen_delimited_pat(q{'&quot;}) . '|.)+/&gt;';
        extract_tagged($text, undef, undef, undef, {ignore =&gt; [$empty_tag]} );
    </pre> <p>&quot;gen_delimited_pat&quot; may also be called with an optional second argument, which specifies the &quot;escape&quot; character(s) to be used for each delimiter. For example to match a Pascal-style string (where ' is the delimiter and '' is a literal ' within the string):</p>  <pre>        gen_delimited_pat(q{'},q{'});
    </pre> <p>Different escape characters can be specified for different delimiters. For example, to specify that '/' is the escape for single quotes and '%' is the escape for double quotes:</p>  <pre>        gen_delimited_pat(q{'&quot;},q{/%});
    </pre> <p>If more delimiters than escape chars are specified, the last escape char is used for the remaining delimiters. If no escape char is specified for a given specified delimiter, '\' is used.</p> </dd> 
<dt>&quot;delimited_pat&quot;</dt> 
<dd>Note that &quot;gen_delimited_pat&quot; was previously called &quot;delimited_pat&quot;. That name may still be used, but is now deprecated.</dd>
</dl> <h2>DIAGNOSTICS</h2>
<p>In a list context, all the functions return &quot;(undef,$original_text)&quot; on failure. In a scalar context, failure is indicated by returning &quot;undef&quot; (in this case the input text is not modified in any way).</p>
<p>In addition, on failure in <i>any</i> context, the $@ variable is set. Accessing &quot;$@-&gt;{error}&quot; returns one of the error diagnostics listed below. Accessing &quot;$@-&gt;{pos}&quot; returns the offset into the original string at which the error was detected (although not necessarily where it occurred!) Printing $@ directly produces the error message, with the offset appended. On success, the $@ variable is guaranteed to be &quot;undef&quot;.</p>
<p>The available diagnostics are:</p>
<dl> 
<dt>&quot;Did not find a suitable bracket: &quot;%s&quot;&quot;</dt> 
<dd>The delimiter provided to &quot;extract_bracketed&quot; was not one of '()[]&lt;&gt;{}'.</dd> 
<dt>&quot;Did not find prefix: /%s/&quot;</dt> 
<dd>A non-optional prefix was specified but wasn't found at the start of the text.</dd> 
<dt>&quot;Did not find opening bracket after prefix: &quot;%s&quot;&quot;</dt> 
<dd>&quot;extract_bracketed&quot; or &quot;extract_codeblock&quot; was expecting a particular kind of bracket at the start of the text, and didn't find it.</dd> 
<dt>&quot;No quotelike operator found after prefix: &quot;%s&quot;&quot;</dt> 
<dd>&quot;extract_quotelike&quot; didn't find one of the quotelike operators &quot;q&quot;, &quot;qq&quot;, &quot;qw&quot;, &quot;qx&quot;, &quot;s&quot;, &quot;tr&quot; or &quot;y&quot; at the start of the substring it was extracting.</dd> 
<dt>&quot;Unmatched closing bracket: &quot;%c&quot;&quot;</dt> 
<dd>&quot;extract_bracketed&quot;, &quot;extract_quotelike&quot; or &quot;extract_codeblock&quot; encountered a closing bracket where none was expected.</dd> 
<dt>&quot;Unmatched opening bracket(s): &quot;%s&quot;&quot;</dt> 
<dd>&quot;extract_bracketed&quot;, &quot;extract_quotelike&quot; or &quot;extract_codeblock&quot; ran out of characters in the text before closing one or more levels of nested brackets.</dd> 
<dt>&quot;Unmatched embedded quote (%s)&quot;</dt> 
<dd>&quot;extract_bracketed&quot; attempted to match an embedded quoted substring, but failed to find a closing quote to match it.</dd> 
<dt>&quot;Did not find closing delimiter to match '%s'&quot;</dt> 
<dd>&quot;extract_quotelike&quot; was unable to find a closing delimiter to match the one that opened the quote-like operation.</dd> 
<dt>&quot;Mismatched closing bracket: expected &quot;%c&quot; but found &quot;%s&quot;&quot;</dt> 
<dd>&quot;extract_bracketed&quot;, &quot;extract_quotelike&quot; or &quot;extract_codeblock&quot; found a valid bracket delimiter, but it was the wrong species. This usually indicates a nesting error, but may indicate incorrect quoting or escaping.</dd> 
<dt>&quot;No block delimiter found after quotelike &quot;%s&quot;&quot;</dt> 
<dd>&quot;extract_quotelike&quot; or &quot;extract_codeblock&quot; found one of the quotelike operators &quot;q&quot;, &quot;qq&quot;, &quot;qw&quot;, &quot;qx&quot;, &quot;s&quot;, &quot;tr&quot; or &quot;y&quot; without a suitable block after it.</dd> 
<dt>&quot;Did not find leading dereferencer&quot;</dt> 
<dd>&quot;extract_variable&quot; was expecting one of '$', '@', or '%' at the start of a variable, but didn't find any of them.</dd> 
<dt>&quot;Bad identifier after dereferencer&quot;</dt> 
<dd>&quot;extract_variable&quot; found a '$', '@', or '%' indicating a variable, but that character was not followed by a legal Perl identifier.</dd> 
<dt>&quot;Did not find expected opening bracket at %s&quot;</dt> 
<dd>&quot;extract_codeblock&quot; failed to find any of the outermost opening brackets that were specified.</dd> 
<dt>&quot;Improperly nested codeblock at %s&quot;</dt> 
<dd>A nested code block was found that started with a delimiter that was specified as being only to be used as an outermost bracket.</dd> 
<dt>&quot;Missing second block for quotelike &quot;%s&quot;&quot;</dt> 
<dd>&quot;extract_codeblock&quot; or &quot;extract_quotelike&quot; found one of the quotelike operators &quot;s&quot;, &quot;tr&quot; or &quot;y&quot; followed by only one block.</dd> 
<dt>&quot;No match found for opening bracket&quot;</dt> 
<dd>&quot;extract_codeblock&quot; failed to find a closing bracket to match the outermost opening bracket.</dd> 
<dt>&quot;Did not find opening tag: /%s/&quot;</dt> 
<dd>&quot;extract_tagged&quot; did not find a suitable opening tag (after any specified prefix was removed).</dd> 
<dt>&quot;Unable to construct closing tag to match: /%s/&quot;</dt> 
<dd>&quot;extract_tagged&quot; matched the specified opening tag and tried to modify the matched text to produce a matching closing tag (because none was specified). It failed to generate the closing tag, almost certainly because the opening tag did not start with a bracket of some kind.</dd> 
<dt>&quot;Found invalid nested tag: %s&quot;</dt> 
<dd>&quot;extract_tagged&quot; found a nested tag that appeared in the &quot;reject&quot; list (and the failure mode was not &quot;MAX&quot; or &quot;PARA&quot;).</dd> 
<dt>&quot;Found unbalanced nested tag: %s&quot;</dt> 
<dd>&quot;extract_tagged&quot; found a nested opening tag that was not matched by a corresponding nested closing tag (and the failure mode was not &quot;MAX&quot; or &quot;PARA&quot;).</dd> 
<dt>&quot;Did not find closing tag&quot;</dt> 
<dd>&quot;extract_tagged&quot; reached the end of the text without finding a closing tag to match the original opening tag (and the failure mode was not &quot;MAX&quot; or &quot;PARA&quot;).</dd>
</dl> <h2>EXPORTS</h2>
<p>The following symbols are, or can be, exported by this module:</p>
<dl> 
<dt>Default Exports</dt> 
<dd><i>None</i>.</dd> 
<dt>Optional Exports</dt> 
<dd>&quot;extract_delimited&quot;, &quot;extract_bracketed&quot;, &quot;extract_quotelike&quot;, &quot;extract_codeblock&quot;, &quot;extract_variable&quot;, &quot;extract_tagged&quot;, &quot;extract_multiple&quot;, &quot;gen_delimited_pat&quot;, &quot;gen_extract_tagged&quot;, &quot;delimited_pat&quot;.</dd> 
<dt>Export Tags</dt> 

</dl> <dl> 
<dt>&quot;:ALL&quot;</dt> 
<dd>&quot;extract_delimited&quot;, &quot;extract_bracketed&quot;, &quot;extract_quotelike&quot;, &quot;extract_codeblock&quot;, &quot;extract_variable&quot;, &quot;extract_tagged&quot;, &quot;extract_multiple&quot;, &quot;gen_delimited_pat&quot;, &quot;gen_extract_tagged&quot;, &quot;delimited_pat&quot;.</dd>
</dl>  <h2>KNOWN BUGS</h2>
<p>See &lt;https://rt.cpan.org/Dist/Display.html?Status=Active&amp;Queue=Text-Balanced&gt;.</p> <h2>FEEDBACK</h2>
<p>Patches, bug reports, suggestions or any other feedback is welcome.</p>
<p>Patches can be sent as GitHub pull requests at &lt;https://github.com/steve-m-hay/Text-Balanced/pulls&gt;.</p>
<p>Bug reports and suggestions can be made on the CPAN Request Tracker at &lt;https://rt.cpan.org/Public/Bug/Report.html?Queue=Text-Balanced&gt;.</p>
<p>Currently active requests on the CPAN Request Tracker can be viewed at &lt;https://rt.cpan.org/Public/Dist/Display.html?Status=Active;Queue=Text-Balanced&gt;.</p>
<p>Please test this distribution. See CPAN Testers Reports at &lt;https://www.cpantesters.org/&gt; for details of how to get involved.</p>
<p>Previous test results on CPAN Testers Reports can be viewed at &lt;https://www.cpantesters.org/distro/T/Text-Balanced.html&gt;.</p>
<p>Please rate this distribution on CPAN Ratings at &lt;https://cpanratings.perl.org/rate/?distribution=Text-Balanced&gt;.</p> <h2>AVAILABILITY</h2>
<p>The latest version of this module is available from CPAN (see &quot;CPAN&quot; in perlmodlib for details) at</p>
<p>&lt;https://metacpan.org/release/Text-Balanced&gt; or</p>
<p>&lt;https://www.cpan.org/authors/id/S/SH/SHAY/&gt; or</p>
<p>&lt;https://www.cpan.org/modules/by-module/Text/&gt;.</p>
<p>The latest source code is available from GitHub at &lt;https://github.com/steve-m-hay/Text-Balanced&gt;.</p> <h2>INSTALLATION</h2>
<p>See the <i>INSTALL</i> file.</p> <h2>AUTHOR</h2>
<p>Damian Conway &lt;damian@conway.org &lt;mailto:damian@conway.org&gt;&gt;.</p>
<p>Steve Hay &lt;shay@cpan.org &lt;mailto:shay@cpan.org&gt;&gt; is now maintaining Text::Balanced as of version 2.03.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 1997-2001 Damian Conway. All rights reserved.</p>
<p>Copyright (C) 2009 Adam Kennedy.</p>
<p>Copyright (C) 2015, 2020, 2022 Steve Hay and other contributors. All rights reserved.</p> <h2>LICENCE</h2>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself, i.e. under the terms of either the GNU General Public License or the Artistic License, as specified in the <i>LICENCE</i> file.</p> <h2>VERSION</h2>
<p>Version 2.06</p> <h2>DATE</h2>
<p>05 Jun 2022</p> <h2>HISTORY</h2>
<p>See the <i>Changes</i> file.</p>
