---
title: "Marpa::R2::HTML(3)"
name: "marpa-r2-html"
section: "3"
letter: "m"
url: "/docs/linux/man/3-marpa-r2-html/"
description: "Marpa::R2::HTML – High-level HTML Parser"
---

<p>Marpa::R2::HTML – High-level HTML Parser</p> <h2>SYNOPSIS</h2>
<p>Delete all tables:</p><pre><code>    use Marpa::R2::HTML qw(html);
    my $with_table = 'Text&lt;table&gt;&lt;tr&gt;&lt;td&gt;I am a cell&lt;/table&gt; More Text';
    my $no_table   = html( \$with_table,
        { table =&gt; sub { return q{} } });</code></pre><p>Delete everything but tables:</p><pre><code>    my %handlers_to_keep_only_tables = (
        table  =&gt; sub { return Marpa::R2::HTML::original() },
        ':TOP' =&gt; sub { return \( join q{}, @{ Marpa::R2::HTML::values() } ) }
    );
    my $only_table = html( \$with_table, \%handlers_to_keep_only_tables );</code></pre><p>The above works by turning the original text of the HTML into values and concatenating the values at the top of the parse. The same logic works even if a table is very defective:</p><pre><code>    my $with_bad_table = 'Text&lt;tr&gt;I am a cell&lt;/table&gt; More Text';
    my $only_bad_table =
        html( \$with_bad_table, \%handlers_to_keep_only_tables );</code></pre><p>Delete all comments:</p><pre><code>    my $with_comment = 'Text &lt;!-- I am a comment --&gt; I am not a comment';
    my $no_comment   = html( \$with_comment,
        { ':COMMENT' =&gt; sub { return q{} } }
    );</code></pre><p>By default, text is passed through unchanged, so that the user need only specify semantic actions for those components she wants changed. To change the title of a document:</p><pre><code>    my $old_title = '&lt;title&gt;Old Title&lt;/title&gt;A little html text';
    my $new_title = html(
        \$old_title,
        {   'title' =&gt; sub { return '&lt;title&gt;New Title&lt;/title&gt;' }
        }
    );</code></pre><p>Delete all elements with a class attribute of ""delete_me"":</p><pre><code>    my $stuff_to_be_edited = '&lt;p&gt;A&lt;p class="delete_me"&gt;B&lt;p&gt;C';
    my $edited_stuff       = html( \$stuff_to_be_edited,
        { '.delete_me' =&gt; sub { return q{} } });</code></pre><p>Marpa::R2::HTML recognizes elements even if they have missing start and/or end tags. Marpa::R2::HTML can supply missing tags:</p><pre><code>    sub supply_missing_tags {
        my $tagname = Marpa::R2::HTML::tagname();
        return if Marpa::R2::HTML::is_empty_element($tagname);
        return ( Marpa::R2::HTML::start_tag() // "&lt;$tagname&gt;\n" )
            . Marpa::R2::HTML::contents() .
            ( Marpa::R2::HTML::end_tag() // "&lt;/$tagname&gt;\n" );
    }
    my $html_with_just_a_title = '&lt;title&gt;I am a title and That is IT!';
    my $valid_html_with_all_tags =
        html( \$html_with_just_a_title, { q{*} =&gt; \&amp;supply_missing_tags } );</code></pre><p>Marpa::R2::HTML understands the hierarchical structure of an HTML document. Finding the maximum nesting depth in elements is straightforward:</p><pre><code>    sub depth_below_me {
        return List::Util::max( 0, @{ Marpa::R2::HTML::values() } );
    }
    my %handlers_to_calculate_maximum_element_depth = (
        q{*}   =&gt; sub { return 1 + depth_below_me() },
        ':TOP' =&gt; sub { return depth_below_me() },
    );
    my $maximum_depth_with_just_a_title = html( \$html_with_just_a_title,
        \%handlers_to_calculate_maximum_element_depth );</code></pre><p>Marpa::R2::HTML tracks actual elements, however tagged. The above code returns the same depth for $valid_html_with_all_tags as for $html_with_just_a_title.</p><h2>DESCRIPTION</h2>
<p>Marpa::R2::HTML does &quot;high-level&quot; parsing of HTML. It allows handlers to be specified for elements, terminals and other components in the hierarchical structure of an HTML document. Marpa::R2::HTML is an extremely liberal HTML parser. Marpa::R2::HTML does not reject any documents, no mater how poorly they fit the HTML standards.</p> <h2>THE Marpa::R2::HTML::html STATIC METHOD</h2>
<p>The interface to Marpa::R2::HTML is through the &quot;Marpa::R2::HTML::html&quot; static method. It is the only Marpa::R2::HTML method not part of the API for the semantic actions.</p>
<p>&quot;html&quot; takes one or more arguments. The first argument is required, and must be a reference to a string to be parsed as HTML. The second and subsequent arguments (all optional) are hash references with handler descriptions. (See the synopsis for several examples of calls using the &quot;html&quot; method.)</p> <h3>CSS-style Handler Options</h3>
<p>Handler descriptions in Marpa::R2::HTML are key-value pairs in a hash. In each pair, the key is a CSS-style handler specifier, and the value is a closure, which is called the <b>action</b> for the handler.</p>
<p>Specifiers are &quot;CSS-style&quot; -- their syntax imitates some of the basic cases of CSS specifiers. No attempt is planned to implement the full CSS specifier syntax.</p>
<p>Supported specifier syntaxes are as follows:</p>
<dl> 
<dt>Tagname Specifiers</dt> 
<dd> <pre>        table  =&gt; sub { return Marpa::R2::HTML::original() },
    </pre> <p>If a specifier contains no special characters it is taken as the name of an element. (A &quot;special&quot; character is anything except an alphanumeric, a hyphen or an underscore.) Consistent with HTML::Parser's default behavior, element names must be specified in lowercase.</p> </dd> 
<dt>Class Specifiers</dt> 
<dd>A specifier which is a dot or period followed by a name will match any element whose class attribute is the same as the specified name. For example, the specifier &quot;&quot;.delete_me&quot;&quot; will match any element whose class attribute is &quot;&quot;delete_me&quot;&quot;.</dd> 
<dt>Tagname-Class Pair Specifiers</dt> 
<dd>A specifier which contains a dot or period somewhere other than the first position (such as &quot;&quot;span.label&quot;&quot;) is treated as a dotted tagname-class pair. Its action will be called for any component whose tagname and class attribute both match the specifiers.</dd> 
<dt>The Tagname Wildcard Specifier</dt> 
<dd>A specifier of just an asterisk (&quot;&quot;*&quot;&quot;) matches all elements. Be careful to note that matching all elements is <b>not</b> the same as matching all components. The element wildcard specifier will not match any pseudoclasses.</dd> 
<dt>Pseudoclass Specifiers</dt> 
<dd> <pre>     ':COMMENT' =&gt; sub { return q{} }
    </pre> <p>A specifier which begins with a colon (&quot;&quot;:&quot;&quot;) matches a pseudoclass. Marpa::R2::HTML defines pseudoclasses to deal with terminals and other non-element components of the HTML hierarchy.</p> </dd>
</dl> <h3>Conflicting Specifiers</h3>
<p>At most one semantic action is called for each component. Where an element component matches several specifiers, the action is picked based on the <b>most specific match</b>.</p>
<dl> 
<dt>1. Matches by tagname-class pair are the most specific.</dt> 
 
<dt>2. Matches by class are the next most specific.</dt> 
 
<dt>3. Matches by tagname are considered less specific than matches by class.</dt> 
 
<dt>4. The wildcard match is the least specific.</dt> 

</dl>
<p>Here's an example:</p>

<pre>    my $html = &lt;&lt;'END_OF_HTML';
    &lt;span class=&quot;high&quot;&gt;High Span&lt;/span&gt;
    &lt;span class=&quot;low&quot;&gt;Low Span&lt;/span&gt;
    &lt;div class=&quot;high&quot;&gt;High Div&lt;/div&gt;
    &lt;div class=&quot;low&quot;&gt;Low Div&lt;/div&gt;
    &lt;div class=&quot;oddball&quot;&gt;Oddball Div&lt;/div&gt;
    END_OF_HTML
    our @RESULTS = ();
    Marpa::R2::HTML::html(
        \$html,
        {   q{*} =&gt; sub {
                push @RESULTS, 'wildcard handler: ' . Marpa::R2::HTML::contents();
            },
            'div' =&gt; sub {
                push @RESULTS, '&quot;div&quot; handler: ' . Marpa::R2::HTML::contents();
            },
            '.high' =&gt; sub {
                push @RESULTS, '&quot;.high&quot; handler: ' . Marpa::R2::HTML::contents();
            },
            'div.high' =&gt; sub {
                push @RESULTS,
                    '&quot;div.high&quot; handler: ' . Marpa::R2::HTML::contents();
            },
            '.oddball' =&gt; sub {
                push @RESULTS,
                    '&quot;.oddball&quot; handler: ' . Marpa::R2::HTML::contents();
            },
            'body' =&gt; sub {undef},
            'head' =&gt; sub {undef},
            'html' =&gt; sub {undef},
            'p'    =&gt; sub {undef},
        }
    );
</pre>
<p>Here is what $result would contain after the above code was run:</p>

<pre>    &quot;.high&quot; handler: High Span
    wildcard handler: Low Span
    &quot;div.high&quot; handler: High Div
    &quot;div&quot; handler: Low Div
    &quot;.oddball&quot; handler: Oddball Div
</pre> <h3>Details of the Specifier Syntax</h3>
<p>For elements and class names only alphanumerics, hyphens and underscores are supported. Elements must be specified in lowercase, but they will match tagnames in the original document on a case-insensitive basis.</p>
<p>Forcing element names to be lowercase follows the default behavior of HTML::Parser, which coerces all tagnames to lowercase. This is consistent with the HTML standards. It is <b>not</b> consistent with the XML standards, and an option to configure this behavior may be added in the future.</p>
<p>Pseudoclass names special to Marpa::R2::HTML are case-sensitive, and must be all uppercase. Lowercase is reserved for CSS pseudoclasses. The CSS standard specifies that its pseudoclass names are case-indifferent. No CSS pseudoclasses are supported at this writing.</p> <h2>PSEUDOCLASSES</h2>
<p>Marpa::R2::HTML uses HTML::Parser to do its low-level parsing. HTML::Parser &quot;events&quot; become the terminals for Marpa::R2::HTML.</p>
<p>Besides terminals and elements, three other HTML components are recognized: the SGML prolog (&quot;:PROLOG&quot;), the SGML trailer (&quot;:TRAILER&quot;), and the HTML document as a whole (&quot;:TOP&quot;).</p> <h3>:CDATA</h3>
<p>The &quot;:CDATA&quot; pseudoclass specifies the action for CDATA terminals. Its action is called once for each non-whitespace raw &quot;text&quot; event that is not reclassed as cruft. (<b>Raw text</b> is text in which any markup and entities should be left as is.)</p>
<p>More precisely, a &quot;:CDATA&quot; terminal is created from any HTML::Parser &quot;text&quot; event that has the &quot;is_cdata&quot; flag on; that contains a non-whitespace character as defined in the HTML 4.01 specification (&lt;http://www.w3.org/TR/html4/struct/text.html#h-9.1&gt;); and that is not reclassed as cruft.</p> <h3>:COMMENT</h3>
<p>The &quot;:COMMENT&quot; pseudoclass specifies the action for HTML comments. Its action is called once for every &quot;HTML::Parser&quot; &quot;comment&quot; event that is not reclassed as cruft.</p> <h3>:CRUFT</h3>
<p>The &quot;:CRUFT&quot; pseudoclass specifies the action for cruft. Its action is called once for every &quot;HTML::Parser&quot; event that Marpa::R2::HTML reclasses as cruft.</p>
<p>Marpa::R2::HTML reclasses terminals as cruft when they do not fit the structure of an HTML document. One example of a terminal that Marpa::R2::HTML would reclass as cruft is a &quot;&lt;/head&gt;&quot; end tag in the HTML body.</p>
<p>Reclassing terminals as cruft is only done as the last resort. When it can, HTML::Parser forgives violations of the HTML standards and accepts terminals as non-cruft.</p>
<p>Cruft is treated in much the same way as comments. It is preserved, untouched, in the original text view.</p> <h3>:DECL</h3>
<p>The &quot;:DECL&quot; pseudoclass specifies the action for SGML declarations. Its action is called once for every &quot;HTML::Parser&quot; &quot;declaration&quot; event that is not reclassed as cruft.</p> <h3>:PCDATA</h3>
<p>The &quot;:PCDATA&quot; pseudoclass specifies the action for PCDATA terminals. Its action is called once for each non-whitespace non-raw &quot;text&quot; event that is not reclassed as cruft.</p>
<p>More precisely, a &quot;:PCDATA&quot; terminal is created from any HTML::Parser &quot;text&quot; event that has the &quot;is_cdata&quot; flag <b>off</b>; that contains a non-whitespace character as defined in the HTML 4.01 specification (&lt;http://www.w3.org/TR/html4/struct/text.html#h-9.1&gt;); and that is not reclassed as cruft.</p>
<p>Markup and entities in &quot;:PCDATA&quot; text are expected to be interpreted eventually, but it can be counter-productive to do this during parsing. An application may, for example, be rewriting a document for display on the web. In that case it will often want to leave markup and entities for the client's browser to interpret.</p>
<p>Marpa::R2::HTML leaves interpretation of markup and entities entirely to the application. An application which chooses to do the interpretation itself may do it in the actions, or deal with it in post-processing. CPAN has excellent tools for this, some of which are part of HTML::Parser.</p> <h3>:PI</h3>
<p>The &quot;:PI&quot; pseudoclass specifies the action for SGML processing instructions. Its action is called once for every HTML::Parser &quot;process&quot; event that is not reclassed as cruft.</p> <h3>:PROLOG</h3>
<p>The &quot;:PROLOG&quot; pseudoclass specifies the action for SGML prolog. This is the part of the HTML document which precedes the HTML root element. Components valid in the prolog include SGML comments, processing instructions and whitespace.</p> <h3>:TOP</h3>
<p>The action specified for the &quot;:TOP&quot; pseudoclass will be called once and only once in every parse, and will be the last action called in every parse. The &quot;:TOP&quot; component is the entire physical document, including the SGML prolog, the root element, and the SGML trailer. All the other HTML components in a document will be descendants of the &quot;:TOP&quot; component.</p>
<p>The &quot;:TOP&quot; action is unique, in that there is always an action for it, even if one is not specified. The &quot;html&quot; method returns the value returned by the &quot;:TOP&quot; action. The default &quot;:TOP&quot; action returns a <b>reference</b> to a string with the literal text value of all of its descendants.</p> <h3>:TRAILER</h3>
<p>The &quot;:TRAILER&quot; pseudoclass specifies the action for SGML trailer. This is the part of the HTML document which follows the HTML root element. Components valid in the trailer include SGML comments, processing instructions, and whitespace. Cruft can also be found here, though for Marpa::R2::HTML that is a last resort.</p> <h3>:WHITESPACE</h3>
<p>A Marpa::R2::HTML &quot;:WHITESPACE&quot; terminal is created for every HTML::Parser &quot;text&quot; event that is entirely whitespace as defined in the HTML 4.01 specification (&lt;http://www.w3.org/TR/html4/struct/text.html#h-9.1&gt;) and that is not reclassed as cruft. Whitespace is acceptable in places where non-whitespace is not, and the difference can be very significant structurally.</p> <h2>VIEWS</h2>
<p>I hope the synopsis convinces the reader that the action semantics of Marpa::R2::HTML are natural. This naturalness is achieved at the price of some novelty. This section explains the ideas behind the semantic action API. Depending on taste, readers may want to skip this section and go straight to the API.</p>
<p>The components of an HTML document form a hierarchy, with the &quot;:TOP&quot; component on top, and the terminals on the bottom. The traditional syntax tree method requires semantic actions to know precisely what children every component will have. This processing model is not a good fit to HTML. Marpa::R2::HTML gives the writer of semantic actions &quot;views&quot; of each component that better fit situations where the number and type of children is unknown or vaguely defined.</p>
<p>Marpa::R2::HTML's semantics focus more widely -- on a component's descendants instead of just its direct children. (The terms ancestor and descendant are used in the standard way: If a component X is above Y in the hierarchy, X is an <b>ancestor</b> of Y; and Y is a <b>descendant</b> of the X.)</p> <h3>The Original View</h3>
<p>The <b>original view</b> sees the text of a component as it was originally passed to the parser. The original view never changes. The original view is seen through the &quot;Marpa::R2::HTML::original&quot; API method.</p> <h3>The Terminals View</h3>
<p>The <b>terminals view</b> sees the terminals corresponding to the original text of a component. The terminals view never changes. The terminals view is usually seen as part of other views.</p>
<p>At this writing the API does not contain a &quot;pure&quot; terminals view method. For a terminals view of the whole HTML document, HTML::Parser does the job with significantly lower overhead. For views and sections of views with no values defined, the descendants view (described below) is equivalent to the terminals view.</p> <h3>The Values View</h3>
<p>When actions are called, they return a value. If that value is defined, it becomes visible to the <b>values view</b> of its ancestors. The values view of a component sees the visible values for its descendants.</p>
<p>The <b>values view</b> is an array, with the values ordered according to the lexical order of the components whose actions returned them. If no descendants have visible values, then the values view is a zero-length array.</p>
<p>The values view is hierarchical. When a component produces a visible value, it makes the values of its descendants disappear. That is, whenever the semantic action for a component X returns anything other than a Perl &quot;undef&quot;, it has two effects:</p>
<ul> <li>That return value becomes the visible value associated with component X.</li> <li>All the values previously visible due to semantic actions for the descendants of component X disappear.</li>
</ul>
<p>Values which disappear are gone forever. There is no mechanism to make them &quot;reappear&quot;.</p>
<p>As a special case, if an action for a component returns a Perl &quot;undef&quot;, not only do the values of all its descendants disappear, the component for the action also will not appear in the values view. When its semantic action returns &quot;undef&quot;, a component permanently &quot;drops out&quot; of the values view taking all descendants with it. The original view is seen through the &quot;Marpa::R2::HTML::values&quot; API method.</p> <h3>The Literal View</h3>
<p>The literal view can be thought of as a mix between the original view and the values view. It sees a text string, like the original view. But unlike the original view, the literal view includes the visible values.</p>
<p>Values appear in the <b>literal view</b> in stringized form. For sections of the original text without visible values, the literal view is the same as the original view. In all Marpa::R2::HTML's views, whether descendants are seen as text or values, they are seen in the original lexical order. The literal view is seen through the &quot;Marpa::R2::HTML::literal&quot; API method.</p> <h3>The Descendants View</h3>
<p>Just as the literal view can be thought of as a mix between the original view and the values view, the descendants view can be thought of a mix between the terminals view and the values view.</p>
<p>The <b>descendants view</b> sees an array of elements with data for each of the component's descendants, in lexical order. Where a value is visible, the descendants view sees data for the component with the visible value. Where no value is visible, the descendants view sees data for the terminals. This means that when no values are visible, the descendants view is the same as the terminals view.</p>
<p>The descendants view is implemented via the &quot;Marpa::R2::HTML::descendants&quot; method. It is the most fine-grained and detailed way to look at the descendants of a component. The descendants view can do anything that the other views can do, but the other views should be preferred when they fit the application. Other views are typically more intuitive and efficient.</p> <h3>Views versus Syntax Trees</h3>
<p>Views are a generalization of the traditional method for processing semantics: syntax trees. The values view is the view that most closely resembles a syntax tree. But there are important differences.</p>
<p>In its purest form, the syntax tree model required the semantic actions to define exactly how many and what kind of immediate children each node had. Each node in a syntax tree worked with its immediate children. Children in a syntax tree appeared as values.</p>
<p>The values view, on the other hand, sees all its descendants, not just its immediate children, but only if they make themselves visible. Because of this, the values view lends itself to being mixed with other views. The values view allows pieces of the tree to decide when they will come into sight and when they will fall out of view.</p> <h3>Views and Efficiency</h3>
<p>In most applications, views are more efficient than syntax trees. In terms of Marpa::R2::HTML views, traditional syntax tree processing corresponds most closely to the values view when every component in the parse has a visible value. For Marpa::R2::HTML this is close to the worst case.</p>
<p>Marpa::R2::HTML optimizes for unvalued components. Unvalued components are represented as terminal spans. Adjacent descendant spans are automatically merged. This means the size and time required do not increase as processing rises up the component hierarchy.</p>
<p>Terminals views are calculated on a just-in-time basis when they are requested through the action API. The terminals view is produced quickly from the merged terminal span.</p>
<p>Original views are also calculated on a just-in-time basis as requested. Each terminal tracks the text it represents as a character span. The original text can be quickly reconstructed as the text in the source document from the first character location of its component's first terminal to the last character location of the component's last terminal.</p>
<p>When a handler does not need to return a value, the most efficient thing to do is to return &quot;undef&quot;. This reverts that component and all its descendants to the efficient unvalued representation.</p> <h2>THE SEMANTIC ACTION API</h2>
<p>Marpa::R2::HTML's semantic action API is implemented mainly through context-aware static methods. No arguments are passed to the user's semantics action callbacks. Instead the semantic actions get whatever data they need by calling these static methods.</p> <h3>API Static Methods</h3>
<dl> 
<dt>Marpa::R2::HTML::attributes</dt> 
<dd>Returns a hash ref to the attributes of the start tag. This hash ref is exactly the hash ref returned for the &quot;attr&quot; arg specification of HTML::Parser. The &quot;attributes&quot; API method returns an empty hash if there were no attributes, if there was no start tag for this element, or if the current component is not an element.</dd> 
<dt>Marpa::R2::HTML::contents</dt> 
<dd>For an element, returns the literal view of the contents. The contents of an element are its entire text except for its start tag and its end tag. For an non-element component, returns undef.</dd> 
<dt>Marpa::R2::HTML::descendants</dt> 
<dd>This static method implements the descendants view. It takes one argument, the &quot;dataspec&quot;. The <b>dataspec</b> is a string specifying the data to be returned for each descendant. The &quot;descendants&quot; method returns a reference to an array with one element per descendant, in lexical order. Each element in the array is a reference to an array whose elements are the per-descendant data requested in the string. <p>The descendant data specification string has a syntax similar to that of the &quot;argspec&quot; strings of HTML::Parser. Details of that syntax are given below</p> </dd> 
<dt>Marpa::R2::HTML::end_tag</dt> 
<dd>For an element with an explicit end tag, returns the original text of the end tag. For non-element components, returns undef. For elements with no end tag, returns undef.</dd> 
<dt>Marpa::R2::HTML::is_empty_element</dt> 
<dd>For an element, returns a Perl true value if the element is empty, a defined Perl false value otherwise. For non-element components, returns undef.</dd> 
<dt>Marpa::R2::HTML::literal</dt> 
<dd>The &quot;Marpa::R2::HTML::literal&quot; method implements the literal view. Returns a string containing the literal view of the component -- its text as modified by any the visible values of its descendants.</dd> 
<dt>Marpa::R2::HTML::literal_ref</dt> 
<dd>Returns a reference to a string containing the literal view of the component. This can be useful for very long strings.</dd> 
<dt>Marpa::R2::HTML::offset</dt> 
<dd>Returns the start offset of the component. This is a zero-based location in the source document. Some components are zero-length, containing none of the tokens in the physical input. The &quot;Marpa::R2::HTML::offset&quot; method return &quot;undef&quot; for these.</dd> 
<dt>Marpa::R2::HTML::original</dt> 
<dd>The &quot;Marpa::R2::HTML::original&quot; method implements the original view. Returns a string containing the original view of the component -- its text unchanged from the source document.</dd> 
<dt>Marpa::R2::HTML::start_tag</dt> 
<dd>For an element with an explicit start tag, returns the original text of the start tag. For non-element components, returns undef. For elements with no explicit start tag, returns undef.</dd> 
<dt>Marpa::R2::HTML::tagname</dt> 
<dd>For an element component, returns its tagname. There is a tagname even if there are no explicit tags. Tagname is determined based on structure. For non-element components, returns undef.</dd> 
<dt>Marpa::R2::HTML::title</dt> 
<dd>Returns the value of the title attribute. For a non-element component, returns undef. If there was no explicit start tag, returns undef. If there was no title attribute, returns undef.</dd> 
<dt>Marpa::R2::HTML::token_type</dt> 
<dd>For a token, returns the token type. The token types are the event types from HTML::Parser: &quot;&quot;T&quot;&quot; for text, &quot;&quot;S&quot;&quot; for a start tag, &quot;&quot;E&quot;&quot; for an end tag, &quot;&quot;PI&quot;&quot; for a processing instruction, &quot;&quot;D&quot;&quot; for an SGML declaration, and &quot;&quot;C&quot;&quot; for a comment. If the component is an element or some other non-token, returns undef.</dd> 
<dt>Marpa::R2::HTML::values</dt> 
<dd>The &quot;Marpa::R2::HTML::values&quot; method implements the values view. It returns a reference to an array of the descendant values visible from this component, in lexical order. No elements of this array will be undefined. The array will be zero length if no descendant has a visible value.</dd>
</dl> <h3>Dataspecs</h3>
<pre>    Marpa::R2::HTML::descendants('token_type,literal,element')
</pre>
<p>The data specification string, or dataspec, is a comma separated list of <b>descendant data specifiers</b>. The &quot;Marpa::R2::HTML::descendants&quot; method takes a dataspec as its argument. The &quot;Marpa::R2::HTML::descendants&quot; method returns a reference to an array of references to arrays of per-descendant data. The contents of the per-descendant data arrays and their order is as specified by the dataspec. These are the valid descendant data specifiers:</p>
<dl> 
<dt>&quot;element&quot;</dt> 
<dd>For an element descendant, returns the tagname. A valid tagname is returned even if there were no explicit tags. For non-element descendants, returns undef.</dd> 
<dt>&quot;literal&quot;</dt> 
<dd>Returns a string containing the literal view of the descendant.</dd> 
<dt>&quot;original&quot;</dt> 
<dd>Returns a string containing the original view of the descendant.</dd> 
<dt>&quot;token_type&quot;</dt> 
<dd>If the descendant is a terminal, returns the token type. Token types are as described for the &quot;Marpa::R2::HTML::token_type&quot; API method. For components with visible values, returns undef.</dd> 
<dt>&quot;value&quot;</dt> 
<dd>For element descendants with a value, returns that value. In all other cases, returns undef.</dd>
</dl> <h3>The Instance Hash</h3>
<p>Each Marpa::R2::HTML instance makes available a per-instance variable as a scratchpad for the application: $Marpa::R2::HTML::INSTANCE. Each call to Marpa::R2::HTML::html creates a $Marpa::R2::HTML::INSTANCE variable which is reserved for that application using the &quot;local&quot; keyword. Marpa::R2::HTML::html initializes it to an empty hash, but after that does not touch it. When programming via side effects is more natural than passing data up the parse tree (and it often is), $Marpa::R2::HTML::INSTANCE can be used to store the data.</p>
<p>Ordinarily, $Marpa::R2::HTML::INSTANCE is destroyed, with the rest of the parse instance, when &quot;Marpa::R2::HTML::html&quot; returns. But it can be useful for the &quot;:TOP&quot; semantic action to return $Marpa::R2::HTML::INSTANCE as the value of the parse.</p> <h3>Undefined Actions versus Actions Which Return &quot;undef&quot;</h3>
<p>It is worth emphasizing that the effect of not defining a semantic action for a component is different from the effect of defining a semantic action which returns a Perl &quot;undef&quot;. The difference lies in what happens to any visible values of the descendants of that component.</p>
<p>Where no action is defined for a component, it leaves all that component's views as they were before. That is, all values which were visible remain visible and no new values become visible. When an action is defined for a component, but that action returns undef, no new values become visible, and all descendant values which were visible <b>disappear</b>.</p> <h3>Root Element versus :TOP Pseudoclass</h3>
<p>It is important to understand the very special function of the &quot;:TOP&quot; component, and to avoid confusing it with the HTML root element. The most important distinctions are that</p>
<ul> <li>The semantic action for &quot;:TOP&quot; pseudoclass is always the last action to be called in a parse.</li> <li>The &quot;:TOP&quot; component is <b>always</b> the entire HTML document. This can be true of the root element, but it is not true in all cases.</li> <li>The value that the action for the &quot;:TOP&quot; component returns becomes the value that the Marpa::R2::HTML::html method returns.</li>
</ul>
<p>The root element is the HTML element whose tagname is &quot;&quot;html&quot;&quot;, though its start and end tags are optional and can be omitted even in strictly valid HTML. Tags or no tags, every HTML document has a root element. (The &quot;:TOP&quot; component is not an element, so it does not have a tagname and never has tags.)</p>
<p>The root element is always a descendant of the &quot;:TOP&quot; component. The SGML prolog and SGML trailer are always descendants of the &quot;:TOP&quot; component. The SGML prolog and SGML trailer are never descendants of the root element.</p>
<p>If an action for the root element is specified, it will also be called once and only once in every parse. An action for the root element can be specified in same way as actions for other elements, using its tagname of &quot;&quot;html&quot;&quot;. An element wildcard action also becomes the action for the root element, if no more specific handler declaration takes precedence.</p>
<p>A &quot;:TOP&quot; action will be called once and only once in every parse. The &quot;:TOP&quot; action is unique in that there is a default action. No other component has a default action.</p> <h3>Tags versus Structure</h3>
<p>Where tags conflict with structure, HTML::Parser follows structure. &quot;Following structure&quot; means that, for example, if semantic actions for the &quot;html&quot;, &quot;head&quot;, and &quot;body&quot; elements exist, they will be called once and only once during every parse.</p>
<p>Consider this short and very defective HTML document:</p>

<pre>    &lt;title&gt;Short&lt;/title&gt;&lt;p&gt;Text&lt;/head&gt;&lt;head&gt;
</pre>
<p>HTML::Parser starts the HTML document's body when it encounters the &quot;&lt;p&gt;&quot; start tag. That means that, even if they were in the right order, the two &quot;head&quot; tags cannot be fit into any reasonable parse structure.</p>
<p>If an action is specified for the &quot;head&quot; element, it will be called for the actual header, and the original view of the &quot;head&quot; element component will be the text &quot;&quot;&lt;title&gt;Short&lt;/title&gt;&quot;&quot;. The action for the &quot;head&quot; element will not be called again. The two stray tags, &quot;&lt;/head&gt;&quot; and &quot;&lt;head&gt;&quot;, will be treated as descendants of the &quot;body&quot; element, and reclassed as &quot;cruft&quot; terminals.</p> <h3>Explicit and Implicit Elements</h3>
<p>If a semantic action is specified for a tagname, it is called whenever an element is found with that tagname, even if there are no explicit tags for that element. The HTML standards allow both start and end tags to be missing for &quot;html&quot;, &quot;head&quot;, &quot;body&quot; and &quot;tbody&quot; elements. Marpa::R2::HTML is more liberal, and will recognize virtual tags for &quot;table&quot;, &quot;tr&quot;, and &quot;td&quot; elements as required to repair a defective table.</p>
<p>Marpa::R2::HTML is more even liberal about recognizing virtual end tags than it is about start tags. Virtual start tags are recognized only for the specific elements listed above. For any non-empty HTML element, there is some circumstance under which Marpa::R2::HTML will recognize a virtual end tag. At end of file, as one example, Marpa::R2::HTML will do its best to produce a balanced HTML structure by creating a virtual end tag for every element in the stack of currently active elements.</p> <h2>EXPORTS</h2>
<p>Marpa::R2::HTML exports nothing by default. Optionally, Marpa::R2::HTML::html may be exported.</p> <h2>Copyright and License</h2>
<pre>  Copyright 2022 Jeffrey Kegler
  This file is part of Marpa::R2.  Marpa::R2 is free software: you can
  redistribute it and/or modify it under the terms of the GNU Lesser
  General Public License as published by the Free Software Foundation,
  either version 3 of the License, or (at your option) any later version.
  Marpa::R2 is distributed in the hope that it will be useful,
  but WITHOUT ANY WARRANTY; without even the implied warranty of
  MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the GNU
  Lesser General Public License for more details.
  You should have received a copy of the GNU Lesser
  General Public License along with Marpa::R2.  If not, see
  http://www.gnu.org/licenses/.
</pre>
