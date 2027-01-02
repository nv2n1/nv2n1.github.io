---
title: "HTML::StripScripts(3)"
name: "html-stripscripts"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-stripscripts/"
description: "HTML::StripScripts – Strip scripting constructs out of HTML"
---

<p>HTML::StripScripts – Strip scripting constructs out of HTML</p> <h2>SYNOPSIS</h2>
<pre><code>  use HTML::StripScripts;
  my $hss = HTML::StripScripts-&gt;new({ Context =&gt; 'Inline' });
  $hss-&gt;input_start_document;
  $hss-&gt;input_start('&lt;i&gt;');
  $hss-&gt;input_text('hello, world!');
  $hss-&gt;input_end('&lt;/i&gt;');
  $hss-&gt;input_end_document;
  print $hss-&gt;filtered_document;</code></pre><h2>DESCRIPTION</h2>
<p>This module strips scripting constructs out of HTML, leaving as much non-scripting markup in place as possible. This allows web applications to display HTML originating from an untrusted source without introducing XSS (cross site scripting) vulnerabilities.</p>
<p>You will probably use HTML::StripScripts::Parser rather than using this module directly.</p>
<p>The process is based on whitelists of tags, attributes and attribute values. This approach is the most secure against disguised scripting constructs hidden in malicious HTML documents.</p>
<p>As well as removing scripting constructs, this module ensures that there is a matching end for each start tag, and that the tags are properly nested.</p>
<p>Previously, in order to customise the output, you needed to subclass &quot;HTML::StripScripts&quot; and override methods. Now, most customisation can be done through the &quot;Rules&quot; option provided to new(). (See examples/declaration/ and examples/tags/ for cases where subclassing is necessary.)</p>
<p>The HTML document must be parsed into start tags, end tags and text before it can be filtered by this module. Use either HTML::StripScripts::Parser or HTML::StripScripts::Regex instead if you want to input an unparsed HTML document.</p>
<p>See examples/direct/ for an example of how to feed tokens directly to <br/> HTML::StripScripts.</p> <h2>CONSTRUCTORS</h2>
<dl> 
<dt>new ( CONFIG )</dt> 
<dd>Creates a new &quot;HTML::StripScripts&quot; filter object, bound to a particular filtering policy. If present, the CONFIG parameter must be a hashref. The following keys are recognized (unrecognized keys will be silently ignored).  <pre>    $s = HTML::Stripscripts-&gt;new({
        Context         =&gt; 'Document|Flow|Inline|NoTags',
        BanList         =&gt; [qw( br img )] | {br =&gt; '1', img =&gt; '1'},
        BanAllBut       =&gt; [qw(p div span)],
        AllowSrc        =&gt; 0|1,
        AllowHref       =&gt; 0|1,
        AllowRelURL     =&gt; 0|1,
        AllowMailto     =&gt; 0|1,
        EscapeFiltered  =&gt; 0|1,
        Rules           =&gt; { See below for details },
    });
    </pre> </dd>
</dl> <dl> 
<dt>&quot;Context&quot;</dt> 
<dd>A string specifying the context in which the filtered document will be used. This influences the set of tags that will be allowed. <p>If present, the &quot;Context&quot; value must be one of:</p> </dd>
</dl> <dl> 
<dt>&quot;Document&quot;</dt> 
<dd>If &quot;Context&quot; is &quot;Document&quot; then the filter will allow a full HTML document, including the &quot;HTML&quot; tag and &quot;HEAD&quot; and &quot;BODY&quot; sections.</dd> 
<dt>&quot;Flow&quot;</dt> 
<dd>If &quot;Context&quot; is &quot;Flow&quot; then most of the cosmetic tags that one would expect to find in a document body are allowed, including lists and tables but not including forms.</dd> 
<dt>&quot;Inline&quot;</dt> 
<dd>If &quot;Context&quot; is &quot;Inline&quot; then only inline tags such as &quot;B&quot; and &quot;FONT&quot; are allowed.</dd> 
<dt>&quot;NoTags&quot;</dt> 
<dd>If &quot;Context&quot; is &quot;NoTags&quot; then no tags are allowed.</dd>
</dl> <p>The default &quot;Context&quot; value is &quot;Flow&quot;.</p> <dl> 
<dt>&quot;BanList&quot;</dt> 
<dd>If present, this option must be an arrayref or a hashref. Any tag that would normally be allowed (because it presents no XSS hazard) will be blocked if the lowercase name of the tag is in this list. <p>For example, in a guestbook application where &quot;HR&quot; tags are used to separate posts, you may wish to prevent posts from including &quot;HR&quot; tags, even though &quot;HR&quot; is not an XSS risk.</p> </dd> 
<dt>&quot;BanAllBut&quot;</dt> 
<dd>If present, this option must be reference to an array holding a list of lowercase tag names. This has the effect of adding all but the listed tags to the ban list, so that only those tags listed will be allowed.</dd> 
<dt>&quot;AllowSrc&quot;</dt> 
<dd>By default, the filter won't allow constructs that cause the browser to fetch things automatically, such as &quot;SRC&quot; attributes in &quot;IMG&quot; tags. If this option is present and true then those constructs will be allowed.</dd> 
<dt>&quot;AllowHref&quot;</dt> 
<dd>By default, the filter won't allow constructs that cause the browser to fetch things if the user clicks on something, such as the &quot;HREF&quot; attribute in &quot;A&quot; tags. Set this option to a true value to allow this type of construct.</dd> 
<dt>&quot;AllowRelURL&quot;</dt> 
<dd>By default, the filter won't allow relative URLs such as &quot;../foo.html&quot; in &quot;SRC&quot; and &quot;HREF&quot; attribute values. Set this option to a true value to allow them. &quot;AllowHref&quot; and / or &quot;AllowSrc&quot; also need to be set to true for this to have any effect.</dd> 
<dt>&quot;AllowMailto&quot;</dt> 
<dd>By default, &quot;mailto:&quot; links are not allowed. If &quot;AllowMailto&quot; is set to a true value, then this construct will be allowed. This can be enabled separately from AllowHref.</dd> 
<dt>&quot;EscapeFiltered&quot;</dt> 
<dd>By default, any filtered tags are outputted as &quot;&lt;!--filtered--&gt;&quot;. If &quot;EscapeFiltered&quot; is set to a true value, then the filtered tags are converted to HTML entities. <p>For instance:</p>  <pre>  &lt;br&gt;  --&gt;  &amp;lt;br&amp;gt;
    </pre> </dd> 
<dt>&quot;Rules&quot;</dt> 
<dd>The &quot;Rules&quot; option provides a very flexible way of customising the filter. <p>The focus is safety-first, so it is applied after all of the previous validation. This means that you cannot all malicious data should already have been cleared.</p> <p>Rules can be specified for tags and for attributes. Any tag or attribute not explicitly listed will be handled by the default &quot;*&quot; rules.</p> <p>The following is a synopsis of all of the options that you can use to configure rules. Below, an example is broken into sections and explained.</p>  <pre> Rules =&gt; {
     tag =&gt; 0 | 1 | sub { tag_callback }
            | {
                attr      =&gt; 0 | 1 | 'regex' | qr/regex/ | sub { attr_callback},
                '*'       =&gt; 0 | 1 | 'regex' | qr/regex/ | sub { attr_callback},
                required  =&gt; [qw(attrname attrname)],
                tag       =&gt; sub { tag_callback }
              },
    '*' =&gt; 0 | 1 | sub { tag_callback }
           | {
               attr =&gt; 0 | 1 | 'regex' | qr/regex/ | sub { attr_callback},
               '*'  =&gt; 0 | 1 | 'regex' | qr/regex/ | sub { attr_callback},
               tag  =&gt; sub { tag_callback }
             }
    }
    </pre> <p>EXAMPLE:</p>  <pre>    Rules =&gt; {
        ##########################
        ##### EXPLICIT RULES #####
        ##########################
        ## Allow &lt;br&gt; tags, reject &lt;img&gt; tags
        br          =&gt; 1,
        img         =&gt; 0,
        ## Send all &lt;div&gt; tags to a sub
        div         =&gt; sub { tag_callback },
        ## Allow &lt;blockquote&gt; tags,and allow the 'cite' attribute
        ## All other attributes are handled by the default C&lt;*&gt;
        blockquote  =&gt; {
            cite    =&gt; 1,
        },
        ## Allow &lt;a&gt; tags, and
        a  =&gt; {
            ## Allow the 'title' attribute
            title     =&gt; 1,
            ## Allow the 'href' attribute if it matches the regex
            href    =&gt;   '^http://yourdomain.com'
       OR   href    =&gt; qr{^http://yourdomain.com},
            ## 'style' attributes are handled by a sub
            style     =&gt; sub { attr_callback },
            ## All other attributes are rejected
            '*'       =&gt; 0,
            ## Additionally, the &lt;a&gt; tag should be handled by this sub
            tag       =&gt; sub { tag_callback},
            ## If the &lt;a&gt; tag doesn't have these attributes, filter the tag
            required  =&gt; [qw(href title)],
        },
        ##########################
        ##### DEFAULT RULES #####
        ##########################
        ## The default '*' rule - accepts all the same options as above.
        ## If a tag or attribute is not mentioned above, then the default
        ## rule is applied:
        ## Reject all tags
        '*'         =&gt; 0,
        ## Allow all tags and all attributes
        '*'         =&gt; 1,
        ## Send all tags to the sub
        '*'         =&gt; sub { tag_callback },
        ## Allow all tags, reject all attributes
        '*'         =&gt; { '*'  =&gt; 0 },
        ## Allow all tags, and
        '*' =&gt; {
            ## Allow the 'title' attribute
            title   =&gt; 1,
            ## Allow the 'href' attribute if it matches the regex
            href    =&gt;   '^http://yourdomain.com'
       OR   href    =&gt; qr{^http://yourdomain.com},
            ## 'style' attributes are handled by a sub
            style   =&gt; sub { attr_callback },
            ## All other attributes are rejected
            '*'     =&gt; 0,
            ## Additionally, all tags should be handled by this sub
            tag     =&gt; sub { tag_callback},
        },
    </pre> </dd>
</dl> <dl> 
<dt>Tag Callbacks</dt> 
<dd> <pre>    sub tag_callback {
        my ($filter,$element) = (@_);
        $element = {
            tag      =&gt; 'tag',
            content  =&gt; 'inner_html',
            attr     =&gt; {
                attr_name =&gt; 'attr_value',
            }
        };
        return 0 | 1;
    }
    </pre> <p>A tag callback accepts two parameters, the $filter object and the C$element&gt;. It should return 0 to completely ignore the tag and its content (which includes any nested HTML tags), or 1 to accept and output the tag.</p> <p>The $element is a hash ref containing the keys:</p> </dd> 
<dt>&quot;tag&quot;</dt> 
<dd>This is the tagname in lowercase, eg &quot;a&quot;, &quot;br&quot;, &quot;img&quot;. If you set the tag value to an empty string, then the tag will not be outputted, but the tag contents will.</dd> 
<dt>&quot;content&quot;</dt> 
<dd>This is the equivalent of DOM's innerHTML. It contains the text content and any HTML tags contained within this element. You can change the content or set it to an empty string so that it is not outputted.</dd> 
<dt>&quot;attr&quot;</dt> 
<dd>&quot;attr&quot; contains a hashref containing the attribute names and values</dd>
</dl> <p>If for instance, you wanted to replace &quot;&lt;b&gt;&quot; tags with &quot;&lt;span&gt;&quot; tags, you could do this:</p>

<pre>    sub b_callback {
        my ($filter,$element)   = @_;
        $element-&gt;{tag}         = 'span';
        $element-&gt;{attr}{style} = 'font-weight:bold';
        return 1;
    }
</pre> <dl> 
<dt>Attribute Callbacks</dt> 
<dd> <pre>    sub attr_callback {
        my ( $filter, $tag, $attr_name, $attr_val ) = @_;
        return undef | '' | 'value';
    }
    </pre> <p>Attribute callbacks accept four parameters, the $filter object, the $tag name, the $attr_name and the $attr_value.</p> <p>It should return either &quot;undef&quot; to reject the attribute, or the value to be used. An empty string keeps the attribute, but without a value.</p> </dd> 
<dt>&quot;BanList&quot; vs &quot;BanAllBut&quot; vs &quot;Rules&quot;</dt> 
<dd>It is not necessary to use &quot;BanList&quot; or &quot;BanAllBut&quot; - everything can be done via &quot;Rules&quot;, however it may be simpler to write:  <pre>    BanAllBut =&gt; [qw(p div span)]
    </pre> <p>The logic works as follows:</p>  <pre>   * If BanAllBut exists, then ban everything but the tags in the list
   * Add to the ban list any elements in BanList
   * Any tags mentioned explicitly in Rules (eg a =&gt; 0, br =&gt; 1)
     are added or removed from the BanList
   * A default rule of { '*' =&gt; 0 } would ban all tags except
     those mentioned in Rules
   * A default rule of { '*' =&gt; 1 } would allow all tags except
     those disallowed in the ban list, or by explicit rules
    </pre> </dd>
</dl>  <h2>METHODS</h2>
<p>This class provides the following methods:</p>
<dl> 
<dt>hss_init ()</dt> 
<dd>This method is called by <b>new()</b> and does the actual initialisation work for the new HTML::StripScripts object.</dd> 
<dt>input_start_document ()</dt> 
<dd>This method initializes the filter, and must be called once before starting on each HTML document to be filtered.</dd> 
<dt>input_start ( TEXT )</dt> 
<dd>Handles a start tag from the input document. TEXT must be the full text of the tag, including angle-brackets.</dd> 
<dt>input_end ( TEXT )</dt> 
<dd>Handles an end tag from the input document. TEXT must be the full text of the end tag, including angle-brackets.</dd> 
<dt>input_text ( TEXT )</dt> 
<dd>Handles some non-tag text from the input document.</dd> 
<dt>input_process ( TEXT )</dt> 
<dd>Handles a processing instruction from the input document.</dd> 
<dt>input_comment ( TEXT )</dt> 
<dd>Handles an HTML comment from the input document.</dd> 
<dt>input_declaration ( TEXT )</dt> 
<dd>Handles an declaration from the input document.</dd> 
<dt>input_end_document ()</dt> 
<dd>Call this method to signal the end of the input document.</dd> 
<dt>filtered_document ()</dt> 
<dd>Returns the filtered document as a string.</dd>
</dl> <h2>SUBCLASSING</h2>
<p>The only reason for subclassing this module now is to add to the list of accepted tags, attributes and styles (See &quot;WHITELIST INITIALIZATION METHODS&quot;). Everything else can be achieved with &quot;Rules&quot;.</p>
<p>The &quot;HTML::StripScripts&quot; class is subclassable. Filter objects are plain hashes and &quot;HTML::StripScripts&quot; reserves only hash keys that start with &quot;_hss&quot;. The filter configuration can be set up by invoking the <b>hss_init()</b> method, which takes the same arguments as <b>new()</b>.</p> <h2>OUTPUT METHODS</h2>
<p>The filter outputs a stream of start tags, end tags, text, comments, declarations and processing instructions, via the following &quot;output_*&quot; methods. Subclasses may override these to intercept the filter output.</p>
<p>The default implementations of the &quot;output_*&quot; methods pass the text on to the <b>output()</b> method. The default implementation of the <b>output()</b> method appends the text to a string, which can be fetched with the <b>filtered_document()</b> method once processing is complete.</p>
<p>If the <b>output()</b> method or the individual &quot;output_*&quot; methods are overridden in a subclass, then <b>filtered_document()</b> will not work in that subclass.</p>
<dl> 
<dt>output_start_document ()</dt> 
<dd>This method gets called once at the start of each HTML document passed through the filter. The default implementation does nothing.</dd> 
<dt>output_end_document ()</dt> 
<dd>This method gets called once at the end of each HTML document passed through the filter. The default implementation does nothing.</dd> 
<dt>output_start ( TEXT )</dt> 
<dd>This method is used to output a filtered start tag.</dd> 
<dt>output_end ( TEXT )</dt> 
<dd>This method is used to output a filtered end tag.</dd> 
<dt>output_text ( TEXT )</dt> 
<dd>This method is used to output some filtered non-tag text.</dd> 
<dt>output_declaration ( TEXT )</dt> 
<dd>This method is used to output a filtered declaration.</dd> 
<dt>output_comment ( TEXT )</dt> 
<dd>This method is used to output a filtered HTML comment.</dd> 
<dt>output_process ( TEXT )</dt> 
<dd>This method is used to output a filtered processing instruction.</dd> 
<dt>output ( TEXT )</dt> 
<dd>This method is invoked by all of the default &quot;output_*&quot; methods. The default implementation appends the text to the string that the <b>filtered_document()</b> method will return.</dd> 
<dt>output_stack_entry ( TEXT )</dt> 
<dd>This method is invoked when a tag plus all text and nested HTML content within the tag has been processed. It adds the tag plus its content to the content for its parent tag.</dd>
</dl> <h2>REJECT METHODS</h2>
<p>When the filter encounters something in the input document which it cannot transform into an acceptable construct, it invokes one of the following &quot;reject_*&quot; methods to put something in the output document to take the place of the unacceptable construct.</p>
<p>The TEXT parameter is the full text of the unacceptable construct.</p>
<p>The default implementations of these methods output an HTML comment containing the text &quot;filtered&quot;. If &quot;EscapeFiltered&quot; is set to true, then the rejected text is HTML escaped instead.</p>
<p>Subclasses may override these methods, but should exercise caution. The TEXT parameter is unfiltered input and may contain malicious constructs.</p>
<dl> 
<dt>reject_start ( TEXT )</dt> 
 
<dt>reject_end ( TEXT )</dt> 
 
<dt>reject_text ( TEXT )</dt> 
 
<dt>reject_declaration ( TEXT )</dt> 
 
<dt>reject_comment ( TEXT )</dt> 
 
<dt>reject_process ( TEXT )</dt> 

</dl> <h2>WHITELIST INITIALIZATION METHODS</h2>
<p>The filter refers to various whitelists to determine which constructs are acceptable. To modify these whitelists, subclasses can override the following methods.</p>
<p>Each method is called once at object initialization time, and must return a reference to a nested data structure. These references are installed into the object, and used whenever the filter needs to refer to a whitelist.</p>
<p>The default implementations of these methods can be invoked as class methods.</p>
<p>See examples/tags/ and examples/declaration/ for examples of how to override these methods.</p>
<dl> 
<dt>init_context_whitelist ()</dt> 
<dd>Returns a reference to the &quot;Context&quot; whitelist, which determines which tags may appear at each point in the document, and which other tags may be nested within them. <p>It is a hash, and the keys are context names, such as &quot;Flow&quot; and &quot;Inline&quot;.</p> <p>The values in the hash are hashrefs. The keys in these subhashes are lowercase tag names, and the values are context names, specifying the context that the tag provides to any other tags nested within it.</p> <p>The special context &quot;EMPTY&quot; as a value in a subhash indicates that nothing can be nested within that tag.</p> </dd> 
<dt>init_attrib_whitelist ()</dt> 
<dd>Returns a reference to the &quot;Attrib&quot; whitelist, which determines which attributes each tag can have and the values that those attributes can take. <p>It is a hash, and the keys are lowercase tag names.</p> <p>The values in the hash are hashrefs. The keys in these subhashes are lowercase attribute names, and the values are attribute value class names, which are short strings describing the type of values that the attribute can take, such as &quot;color&quot; or &quot;number&quot;.</p> </dd> 
<dt>init_attval_whitelist ()</dt> 
<dd>Returns a reference to the &quot;AttVal&quot; whitelist, which is a hash that maps attribute value class names from the &quot;Attrib&quot; whitelist to coderefs to subs to validate (and optionally transform) a particular attribute value. <p>The filter calls the attribute value validation subs with the following parameters:</p> </dd>
</dl> <dl> 
<dt>&quot;filter&quot;</dt> 
<dd>A reference to the filter object.</dd> 
<dt>&quot;tagname&quot;</dt> 
<dd>The lowercase name of the tag in which the attribute appears.</dd> 
<dt>&quot;attrname&quot;</dt> 
<dd>The name of the attribute.</dd> 
<dt>&quot;attrval&quot;</dt> 
<dd>The attribute value found in the input document, in canonical form (see &quot;CANONICAL FORM&quot;).</dd>
</dl> <p>The validation sub can return undef to indicate that the attribute should be removed from the tag, or it can return the new value for the attribute, in canonical form.</p> <dl> 
<dt>init_style_whitelist ()</dt> 
<dd>Returns a reference to the &quot;Style&quot; whitelist, which determines which CSS style directives are permitted in &quot;style&quot; tag attributes. The keys are value names such as &quot;color&quot; and &quot;background-color&quot;, and the values are class names to be used as keys into the &quot;AttVal&quot; whitelist.</dd> 
<dt>init_deinter_whitelist</dt> 
<dd>Returns a reference to the &quot;DeInter&quot; whitelist, which determines which inline tags the filter should attempt to automatically de-interleave if they are encountered interleaved. For example, the filter will transform:  <pre>  &lt;b&gt;hello &lt;i&gt;world&lt;/b&gt; !&lt;/i&gt;
    </pre> <p>Into:</p>  <pre>  &lt;b&gt;hello &lt;i&gt;world&lt;/i&gt;&lt;/b&gt;&lt;i&gt; !&lt;/i&gt;
    </pre> <p>because both &quot;b&quot; and &quot;i&quot; appear as keys in the &quot;DeInter&quot; whitelist.</p> </dd>
</dl> <h2>CHARACTER DATA PROCESSING</h2>
<p>These methods transform attribute values and non-tag text from the input document into canonical form (see &quot;CANONICAL FORM&quot;), and transform text in canonical form into a suitable form for the output document.</p>
<dl> 
<dt>text_to_canonical_form ( TEXT )</dt> 
<dd>This method is used to reduce non-tag text from the input document to canonical form before passing it to the <b>filter_text()</b> method. <p>The default implementation unescapes all entities that map to &quot;US-ASCII&quot; characters other than ampersand, and replaces any ampersands that don't form part of valid entities with &quot;&amp;amp;&quot;.</p> </dd> 
<dt>quoted_to_canonical_form ( VALUE )</dt> 
<dd>This method is used to reduce attribute values quoted with doublequotes or singlequotes to canonical form before passing it to the handler subs in the &quot;AttVal&quot; whitelist. <p>The default behavior is the same as that of text_to_canonical_form(), plus it converts any CR, LF or TAB characters to spaces.</p> </dd> 
<dt>unquoted_to_canonical_form ( VALUE )</dt> 
<dd>This method is used to reduce attribute values without quotes to canonical form before passing it to the handler subs in the &quot;AttVal&quot; whitelist. <p>The default implementation simply replaces all ampersands with &quot;&amp;amp;&quot;, since that corresponds with the way most browsers treat entities in unquoted values.</p> </dd> 
<dt>canonical_form_to_text ( TEXT )</dt> 
<dd>This method is used to convert the text in canonical form returned by the <b>filter_text()</b> method to a form suitable for inclusion in the output document. <p>The default implementation runs anything that doesn't look like a valid entity through the <b>escape_html_metachars()</b> method.</p> </dd> 
<dt>canonical_form_to_attval ( ATTVAL )</dt> 
<dd>This method is used to convert the text in canonical form returned by the &quot;AttVal&quot; handler subs to a form suitable for inclusion in doublequotes in the output tag. <p>The default implementation converts CR, LF and TAB characters to a single space, and runs anything that doesn't look like a valid entity through the <b>escape_html_metachars()</b> method.</p> </dd> 
<dt>validate_href_attribute ( TEXT )</dt> 
<dd>If the &quot;AllowHref&quot; filter configuration option is set, then this method is used to validate &quot;href&quot; type attribute values. TEXT is the attribute value in canonical form. Returns a possibly modified attribute value (in canonical form) or &quot;undef&quot; to reject the attribute. <p>The default implementation allows only absolute &quot;http&quot; and &quot;https&quot; URLs, permits port numbers and query strings, and imposes reasonable length limits.</p> <p>It does not URI escape the query string, and it does not guarantee properly formatted URIs, it just tries to give safe URIs. You can always use an attribute callback (see &quot;Attribute Callbacks&quot;) to provide stricter handling.</p> </dd> 
<dt>validate_mailto ( TEXT )</dt> 
<dd>If the &quot;AllowMailto&quot; filter configuration option is set, then this method is used to validate &quot;href&quot; type attribute values which begin with &quot;mailto:&quot;. TEXT is the attribute value in canonical form. Returns a possibly modified attribute value (in canonical form) or &quot;undef&quot; to reject the attribute. <p>This uses a lightweight regex and does not guarantee that email addresses are properly formatted. You can always use an attribute callback (see &quot;Attribute Callbacks&quot;) to provide stricter handling.</p> </dd> 
<dt>validate_src_attribute ( TEXT )</dt> 
<dd>If the &quot;AllowSrc&quot; filter configuration option is set, then this method is used to validate &quot;src&quot; type attribute values. TEXT is the attribute value in canonical form. Returns a possibly modified attribute value (in canonical form) or &quot;undef&quot; to reject the attribute. <p>The default implementation behaves as <b>validate_href_attribute()</b>.</p> </dd>
</dl> <h2>OTHER METHODS TO OVERRIDE</h2>
<p>As well as the output, reject, init and cdata methods listed above, it might make sense for subclasses to override the following methods:</p>
<dl> 
<dt>filter_text ( TEXT )</dt> 
<dd>This method will be invoked to filter blocks of non-tag text in the input document. Both input and output are in canonical form, see &quot;CANONICAL FORM&quot;. <p>The default implementation does no filtering.</p> </dd> 
<dt>escape_html_metachars ( TEXT )</dt> 
<dd>This method is used to escape all HTML metacharacters in TEXT. The return value must be a copy of TEXT with metacharacters escaped. <p>The default implementation escapes a minimal set of metacharacters for security against XSS vulnerabilities. The set of characters to escape is a compromise between the need for security and the need to ensure that the filter will work for documents in as many different character sets as possible.</p> <p>Subclasses which make strong assumptions about the document character set will be able to escape much more aggressively.</p> </dd> 
<dt>strip_nonprintable ( TEXT )</dt> 
<dd>Returns a copy of TEXT with runs of nonprintable characters replaced with spaces or some other harmless string. Avoids replacing anything with the empty string, as that can lead to other security issues. <p>The default implementation strips out only NULL characters, in order to avoid scrambling text for as many different character sets as possible.</p> <p>Subclasses which make some sort of assumption about the character set in use will be able to have a much wider definition of a nonprintable character, and hence a more secure <b>strip_nonprintable()</b> implementation.</p> </dd>
</dl> <h2>ATTRIBUTE VALUE HANDLER SUBS</h2>
<p>References to the following subs appear in the &quot;AttVal&quot; whitelist returned by the <b>init_attval_whitelist()</b> method.</p>
<dl> 
<dt>_hss_attval_style( FILTER, TAGNAME, ATTRNAME, ATTRVAL )</dt> 
<dd>Attribute value hander for the &quot;style&quot; attribute.</dd> 
<dt>_hss_attval_size ( FILTER, TAGNAME, ATTRNAME, ATTRVAL )</dt> 
<dd>Attribute value handler for attributes who's values are some sort of size or length.</dd> 
<dt>_hss_attval_number ( FILTER, TAGNAME, ATTRNAME, ATTRVAL )</dt> 
<dd>Attribute value handler for attributes who's values are a simple integer.</dd> 
<dt>_hss_attval_color ( FILTER, TAGNAME, ATTRNAME, ATTRVAL )</dt> 
<dd>Attribute value handler for color attributes.</dd> 
<dt>_hss_attval_text ( FILTER, TAGNAME, ATTRNAME, ATTRVAL )</dt> 
<dd>Attribute value handler for text attributes.</dd> 
<dt>_hss_attval_word ( FILTER, TAGNAME, ATTRNAME, ATTRVAL )</dt> 
<dd>Attribute value handler for attributes who's values must consist of a single short word, with minus characters permitted.</dd> 
<dt>_hss_attval_wordlist ( FILTER, TAGNAME, ATTRNAME, ATTRVAL )</dt> 
<dd>Attribute value handler for attributes who's values must consist of one or more words, separated by spaces and/or commas.</dd> 
<dt>_hss_attval_wordlistq ( FILTER, TAGNAME, ATTRNAME, ATTRVAL )</dt> 
<dd>Attribute value handler for attributes who's values must consist of one or more words, separated by commas, with optional doublequotes around words and spaces allowed within the doublequotes.</dd> 
<dt>_hss_attval_href ( FILTER, TAGNAME, ATTRNAME, ATTRVAL )</dt> 
<dd>Attribute value handler for &quot;href&quot; type attributes. If the &quot;AllowHref&quot; or &quot;AllowMailto&quot; configuration options are set, uses the <b>validate_href_attribute()</b> method to check the attribute value.</dd> 
<dt>_hss_attval_src ( FILTER, TAGNAME, ATTRNAME, ATTRVAL )</dt> 
<dd>Attribute value handler for &quot;src&quot; type attributes. If the &quot;AllowSrc&quot; configuration option is set, uses the <b>validate_src_attribute()</b> method to check the attribute value.</dd> 
<dt>_hss_attval_stylesrc ( FILTER, TAGNAME, ATTRNAME, ATTRVAL )</dt> 
<dd>Attribute value handler for &quot;src&quot; type style pseudo attributes.</dd> 
<dt>_hss_attval_novalue ( FILTER, TAGNAME, ATTRNAME, ATTRVAL )</dt> 
<dd>Attribute value handler for attributes that have no value or a value that is ignored. Just returns the attribute name as the value.</dd>
</dl> <h2>CANONICAL FORM</h2>
<p>Many of the methods described above deal with text from the input document, encoded in what I call &quot;canonical form&quot;, defined as follows:</p>
<p>All characters other than ampersands represent themselves. Literal ampersands are encoded as &quot;&amp;amp;&quot;. Non &quot;US-ASCII&quot; characters may appear as literals in whatever character set is in use, or they may appear as named or numeric HTML entities such as &quot;&amp;aelig;&quot;, &quot;&amp;#31337;&quot; and &quot;&amp;#xFF;&quot;. Unknown named entities such as &quot;&amp;foo;&quot; may appear.</p>
<p>The idea is to be able to be able to reduce input text to a minimal form, without making too many assumptions about the character set in use.</p> <h2>PRIVATE METHODS</h2>
<p>The following methods are internal to this class, and should not be invoked from elsewhere. Subclasses should not use or override these methods.</p>
<dl> 
<dt>_hss_prepare_ban_list (CFG)</dt> 
<dd>Returns a hash ref representing all the banned tags, based on the values of BanList and BanAllBut</dd> 
<dt>_hss_prepare_rules (CFG)</dt> 
<dd>Returns a hash ref representing the tag and attribute rules (See &quot;Rules&quot;). <p>Returns undef if no filters are specified, in which case the attribute filter code has very little performance impact. If any rules are specified, then every tag and attribute is checked.</p> </dd> 
<dt>_hss_get_attr_filter ( DEFAULT_FILTERS TAG_FILTERS ATTR_NAME)</dt> 
<dd>Returns the attribute filter rule to apply to this particular attribute. <p>Checks for:</p>  <pre>  - a named attribute rule in a named tag
  - a default * attribute rule in a named tag
  - a named attribute rule in the default * rules
  - a default * attribute rule in the default * rules
    </pre> </dd> 
<dt>_hss_join_attribs (FILTERED_ATTRIBS)</dt> 
<dd>Accepts a hash ref containing the attribute names as the keys, and the attribute values as the values. Escapes them and returns a string ready for output to HTML</dd> 
<dt>_hss_decode_numeric ( NUMERIC )</dt> 
<dd>Returns the string that should replace the numeric entity NUMERIC in the <b>text_to_canonical_form()</b> method.</dd> 
<dt>_hss_tag_is_banned ( TAGNAME )</dt> 
<dd>Returns true if the lower case tag name TAGNAME is on the list of harmless tags that the filter is configured to block, false otherwise.</dd> 
<dt>_hss_get_to_valid_context ( TAG )</dt> 
<dd>Tries to get the filter to a context in which the tag TAG is allowed, by introducing extra end tags or start tags if necessary. TAG can be either the lower case name of a tag or the string 'CDATA'. <p>Returns 1 if an allowed context is reached, or 0 if there's no reasonable way to get to an allowed context and the tag should just be rejected.</p> </dd> 
<dt>_hss_close_innermost_tag ()</dt> 
<dd>Closes the innermost open tag.</dd> 
<dt>_hss_context ()</dt> 
<dd>Returns the current named context of the filter.</dd> 
<dt>_hss_valid_in_context ( TAG, CONTEXT )</dt> 
<dd>Returns true if the lowercase tag name TAG is valid in context CONTEXT, false otherwise.</dd> 
<dt>_hss_valid_in_current_context ( TAG )</dt> 
<dd>Returns true if the lowercase tag name TAG is valid in the filter's current context, false otherwise.</dd>
</dl> <h2>BUGS AND LIMITATIONS</h2>
<dl> 
<dt>Performance</dt> 
<dd>This module does a lot of work to ensure that tags are correctly nested and are not left open, causing unnecessary overhead for applications where that doesn't matter. <p>Such applications may benefit from using the more lightweight HTML::Scrubber::StripScripts module instead.</p> </dd> 
<dt>Strictness</dt> 
<dd>URIs and email addresses are cleaned up to be safe, but not necessarily accurate. That would have required adding dependencies. Attribute callbacks can be used to add this functionality if required, or the validation methods can be overridden. <p>By default, filtered HTML may not be valid strict XHTML, for instance empty required attributes may be outputted. However, with &quot;Rules&quot;, it should be possible to force the HTML to validate.</p> </dd> 
<dt>REPORTING BUGS</dt> 
<dd>Please report any bugs or feature requests to bug-html-stripscripts@rt.cpan.org, or through the web interface at &lt;http://rt.cpan.org&gt;.</dd>
</dl> <h2>SEE ALSO</h2>
<p>HTML::Parser, HTML::StripScripts::Parser, HTML::StripScripts::Regex</p> <h2>AUTHOR</h2>
<p>Original author Nick Cleaton &lt;nick@cleaton.net&gt;</p>
<p>New code added and module maintained by Clinton Gormley &lt;clint@traveljury.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2003 Nick Cleaton. All Rights Reserved.</p>
<p>Copyright (C) 2007 Clinton Gormley. All Rights Reserved.</p> <h2>LICENSE</h2>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
