---
title: "Pandoc::Elements(3)"
name: "pandoc-elements"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pandoc-elements/"
description: "Pandoc::Elements – create and process Pandoc documents"
---

<p>Pandoc::Elements – create and process Pandoc documents</p> <h2>SYNOPSIS</h2>
<p>The output of this script "hello.pl"</p><pre><code>    use Pandoc::Elements;
    use JSON;
    print Document(
        {
            title =&gt; MetaInlines [ Str "Greeting" ]
        },
        [
            Header( 1, attributes { id =&gt; 'top' }, [ Str 'Hello' ] ),
            Para [ Str 'Hello, world!' ],
        ],
        api_version =&gt; '1.17.0.4'
    )-&gt;to_json;</code></pre><p>can be converted for instance to HTML via</p><pre><code>    ./hello.pl | pandoc -f json -t html5 --standalone</code></pre><p>an equivalent Pandoc Markdown document would be</p><pre><code>    % Greeting
    # Gruß {.de}
    Hello, world!</code></pre><h2>DESCRIPTION</h2>
<p>Pandoc::Elements provides utility functions to parse, serialize, and modify abstract syntax trees (AST) of Pandoc &lt;http://pandoc.org/&gt; documents. Pandoc can convert this data structure to many other document formats, such as HTML, LaTeX, ODT, and ePUB.</p>
<p>See also module Pandoc::Filter, command line script pod2pandoc, and the internal modules Pandoc::Walker and Pod::Simple::Pandoc.</p> <h2>PANDOC VERSIONS</h2>
<p>The Pandoc document model is defined in file Text.Pandoc.Definition &lt;https://hackage.haskell.org/package/pandoc-types/docs/Text-Pandoc-Definition.html&gt; as part of Haskell package pandoc-types &lt;https://hackage.haskell.org/package/pandoc-types&gt;.</p>
<p>Pandoc::Elements is compatible with pandoc-types 1.12.3 (released with pandoc 1.12.1) up to pandoc-types-1.21 (first released with pandoc 2.10). JSON output of all pandoc releases since 1.12.1 can be parsed with function &quot;pandoc_json&quot;, the &quot;Document&quot; constructor or method &quot;parse&quot; of module Pandoc. The AST is always upgraded to pandoc-types 1.22 and downgraded to another api version on serialization with &quot;to_json&quot;.</p>
<p>To determine the api version required by a version of pandoc executable since version 1.18 execute pandoc with the &quot;--version&quot; option and check which version of the &quot;pandoc-types&quot; library pandoc was compiled with.</p>
<p>Beginning with version 1.18 pandoc will not decode a JSON AST representation unless the major and minor version numbers (Document method &quot;api_version&quot;) match those built into that version of pandoc. The following changes in pandoc document model have been implemented:</p>
<ul> <li>pandoc-types 1.22, released for pandoc 2.11, further modified representation the Table element.</li> <li>pandoc-types 1.21, released for pandoc 2.10, introduced the Underline element and modified representation of the Table element.</li> <li>pandoc-types 1.17, released for pandoc 1.18, introduced the LineBlock element and modified representation of the root Document element.</li> <li>pandoc-types 1.16, released with pandoc 1.16, introduced attributes to Link and Image elements</li> <li>pandoc-types 1.12.3, released with pandoc 1.12.1, modified the representation of elements to objects with field &quot;t&quot; and &quot;c&quot;. This is also the internal representation of documents used in this module.</li>
</ul> <h2>FUNCTIONS</h2>
<p>The following functions and keywords are exported by default:</p>
<ul> <li>Constructors for all Pandoc document element (block elements such as &quot;Para&quot; and inline elements such as &quot;Emph&quot;, metadata elements and the Document).</li> <li>Type keywords such as &quot;Decimal&quot; and &quot;LowerAlpha&quot; to be used as types in other document elements.</li> <li>The following helper functions &quot;pandoc_json&quot;, &quot;pandoc_version&quot;, &quot;attributes&quot;, &quot;metadata&quot;, &quot;citation&quot;, and &quot;element&quot;.</li>
</ul> <h3>pandoc_json $json</h3>
<p>Parse a JSON string, as emitted by pandoc in JSON format. This is the reverse to method &quot;to_json&quot; but it can read both old (before Pandoc 1.16) and new format.</p> <h3>attributes { key =&gt; $value, ... }</h3>
<p>Maps a hash reference or instance of Hash::MultiValue into the internal structure of Pandoc attributes. The special keys &quot;id&quot; (string), and &quot;class&quot; (string or array reference with space-separated class names) are recognized. See attribute methods for details.</p> <h3>citation { ... }</h3>
<p>A citation as part of document element Cite must be a hash reference with fields &quot;citationId&quot; (string), &quot;citationPrefix&quot; (list of inline elements) &quot;citationSuffix&quot; (list of inline elements), &quot;citationMode&quot; (one of &quot;NormalCitation&quot;, &quot;AuthorInText&quot;, &quot;SuppressAuthor&quot;), &quot;citationNoteNum&quot; (integer), and &quot;citationHash&quot; (integer). The helper method &quot;citation&quot; can be used to construct such a hash by filling in default values and optionally using shorter field names (&quot;id&quot;, &quot;prefix&quot;, &quot;suffix&quot;, &quot;mode&quot;, &quot;note&quot;, and &quot;hash&quot;):</p>

<pre>    citation {
        id =&gt; 'foo',
        prefix =&gt; [ Str &quot;see&quot; ],
        suffix =&gt; [ Str &quot;p.&quot;, Space, Str &quot;42&quot; ]
    }
    # in Pandoc Markdown
    [see @foo p. 42]
</pre>
<p>The values returned by this function, as well as any citations contained in document objects returned by &quot;pandoc_json&quot;, are blessed hashrefs with getter/setter accessors corresponding to both the full and short field names, so that e.g. &quot;$citation-&gt;citationId(...)&quot; and &quot;$citation-&gt;id(...)&quot; get or set the same value.</p> <h3>pandoc_version( [ $document ] )</h3>
<p>Return a Pandoc::Version object with expected version number of pandoc executable to be used for serializing documents with to_json.</p>
<p>If a Document element is given as argument, the minimal pandoc release version compatible with its api version is returned.</p>
<p>Without argument, package variable $PANDOC_VERSION is checked for a preferred pandoc release. By default this variable is set from an environment variable of same name. If no preferred pandoc release has been specified, the function returns version 1.18 because this is the first pandoc release compatible with most recent api version supported by this module.</p>
<p>See also method &quot;version&quot; of module Pandoc to get the current version of pandoc executable on your system.</p> <h3>element( $name =&gt; $content )</h3>
<p>Create a Pandoc document element of arbitrary name. This function is only exported on request.</p> <h2>ELEMENTS AND METHODS</h2>
<p>Document elements are encoded as Perl data structures equivalent to the JSON structure, emitted with pandoc output format &quot;json&quot;. This JSON structure is subject to minor changes between versions of pandoc. All elements are blessed objects that provide common element methods (all elements), attribute methods (elements with attributes), and additional element-specific methods.</p> <h3>COMMON METHODS</h3>
<p><i>to_json</i></p>
<p>Return the element as JSON encoded string. The following are equivalent:</p>

<pre>    $element-&gt;to_json;
    JSON-&gt;new-&gt;utf8-&gt;canonical-&gt;convert_blessed-&gt;encode($element);
</pre>
<p>The serialization format can be adjusted to different pandoc versions with module and environment variable &quot;PANDOC_VERSION&quot; or with Document element properties &quot;api_version&quot; and &quot;pandoc_version&quot;.</p>
<p>When writing filters you can normally just rely on the api version value obtained from pandoc, since pandoc expects to receive the same JSON format as it emits.</p>
<p><i>name</i></p>
<p>Return the name of the element, e.g. &quot;Para&quot; for a paragraph element.</p>
<p><i>content</i></p>
<p>Return the element content. For most elements (Para, Emph, Str...) the content is an array reference with child elements. Other elements consist of multiple parts; for instance the Link element has attributes (&quot;attr&quot;, &quot;id&quot;, &quot;class&quot;, &quot;classes&quot;, &quot;keyvals&quot;) a link text (&quot;content&quot;) and a link target (&quot;target&quot;) with &quot;url&quot; and &quot;title&quot;.</p>
<p><i>is_block</i></p>
<p>True if the element is a Block element</p>
<p><i>is_inline</i></p>
<p>True if the element is an inline Inline element</p>
<p><i>is_meta</i></p>
<p>True if the element is a Metadata element</p>
<p><i>is_document</i></p>
<p>True if the element is a Document element</p>
<p><i>as_block</i></p>
<p>Return the element unmodified if it is a block element or wrapped in a Plain or Div otherwise.</p>
<p><i>match( </i><i>$selector</i><i> )</i></p>
<p>Check whether the element matches a given Pandoc::Selector (given as instance or string).</p>
<p><i>walk(...)</i></p>
<p>Walk the element tree with Pandoc::Walker</p>
<p><i>query(...)</i></p>
<p>Query the element to extract results with Pandoc::Walker</p>
<p><i>transform(...)</i></p>
<p>Transform the element tree with Pandoc::Walker</p>
<p><i>string</i></p>
<p>Returns a concatenated string of element content, leaving out all formatting.</p> <h3>ATTRIBUTE METHODS</h3>
<p>Some elements have attributes which can be an identifier, ordered class names and ordered key-value pairs. Elements with attributes provide the following methods:</p>
<p><i>attr</i></p>
<p>Get or set the attributes in Pandoc internal structure:</p>

<pre>  [ $id, [ @classes ], [ [ key =&gt; $value ], ... ] ]
</pre>
<p>See helper function attributes to create this structure.</p>
<p><i>keyvals</i></p>
<p>Get all attributes (id, class, and key-value pairs) as new Hash::MultiValue instance, or replace <i>all</i> key-value pairs plus id and/or class if these are included as field names. All class fields are split by whitespaces.</p>

<pre>  $e-&gt;keyvals                           # return new Hash::MultiValue
  $e-&gt;keyvals( $HashMultiValue )        # update by instance of Hash::MultiValue
  $e-&gt;keyvals( key =&gt; $value, ... )     # update by list of key-value pairs
  $e-&gt;keyvals( \%hash )                 # update by hash reference
  $e-&gt;keyvals( { } )                    # remove all key-value pairs
  $e-&gt;keyvals( id =&gt; '', class =&gt; '' )  # remove all key-value pairs, id, class
</pre>
<p><i>id</i></p>
<p>Get or set the identifier. See also Pandoc::Filter::HeaderIdentifiers for utility functions to handle Header identifiers.</p>
<p><i>class</i></p>
<p>Get or set the list of classes, separated by whitespace.</p>
<p><i>add_attribute( </i><i>$name</i><i> =&gt; </i><i>$value</i><i> )</i></p>
<p>Append an attribute. The special attribute names &quot;id&quot; and &quot;class&quot; set or append identifier or class, respectively.</p> <h3>DOCUMENT ELEMENT</h3>
<p><i>Document</i></p>
<p>Root element, consisting of metadata hash (&quot;meta&quot;), document element array (&quot;content&quot;=&quot;blocks&quot;) and optional &quot;api_version&quot;. The constructor accepts either two arguments and an optional named parameter &quot;api_version&quot;:</p>

<pre>    Document { %meta }, [ @blocks ], api_version =&gt; $version_string
</pre>
<p>or a hash with three fields for metadata, document content, and an optional pandoc API version:</p>

<pre>    {
        meta               =&gt; { %metadata },
        blocks             =&gt; [ @content ],
        pandoc-api-version =&gt; [ $major, $minor, $revision ]
    }
</pre>
<p>The latter form is used as pandoc JSON format since pandoc release 1.18. If no api version is given, it will be set to 1.21 which was also introduced with pandoc release 2.10.</p>
<p>A third (&quot;old&quot;) form is accepted for compatibility with pandoc JSON format before release 1.18 and since release 1.12.1: an array with two elements for metadata and document content respectively.</p>

<pre>    [ { unMeta =&gt; { %meta } }, [ @blocks ] ]
</pre>
<p>The api version is set to 1.16 in this case, but older versions down to 1.12.3 used the same format.</p>
<p>Document elements provide the following special methods in addition to common element methods:</p>
<dl> 
<dt><b>api_version( [ </b><b>$api_version</b><b> ] )</b></dt> 
<dd>Return the pandoc-types version (aka &quot;pandoc-api-version&quot;) of this document as Pandoc::Version object or sets it to a new value. This version determines how method to_json serializes the document. <p>See &quot;PANDOC VERSIONS&quot; for details.</p> </dd> 
<dt><b>pandoc_version( [ </b><b>$pandoc_version</b><b> ] )</b></dt> 
<dd>Return the minimum required version of pandoc executable compatible with the api_version of this document. The following are equivalent:  <pre>  $doc-&gt;pandoc_version;
  pandoc_version( $doc );
    </pre> <p>If used as setter, sets the api version of this document to be compatible with the given pandoc version.</p> </dd> 
<dt><b>content</b> or <b>blocks</b></dt> 
<dd>Get or set the array of block elements of the document.</dd> 
<dt><b>meta( [ </b><b>$metadata</b><b> ] )</b></dt> 
<dd>Get and/or set combined document metadata. Use method &quot;value&quot; to get selected metadata fields and values.</dd> 
<dt><b>value( [ </b><b>$pointer</b><b> ] [ </b><b>%options</b><b> ] )</b></dt> 
<dd>Get selected document metadata field value(s). See Pandoc::Metadata for documentation. Can also be called as &quot;metavalue&quot;, so the following are equivalent:  <pre>  $doc-&gt;value( ... );
  $doc-&gt;meta-&gt;value( ... );
  $doc-&gt;metavalue( ... );
    </pre> </dd> 
<dt><b>to_pandoc( [ [ </b><b>$pandoc</b><b>, ] </b><b>@arguments</b><b> ])</b></dt> 
<dd>Process the document with Pandoc executable and return its output:  <pre>    $doc-&gt;to_pandoc( -o =&gt; 'doc.html' );
    my $markdown = $doc-&gt;to_pandoc( -t =&gt; 'markdown' );
    </pre> <p>The first argument can optionally be an instance of Pandoc to use a specific executable.</p> </dd> 
<dt><b>to_...( [ </b><b>@arguments</b><b> ] )</b></dt> 
<dd>Process the document into &quot;markdown&quot; (pandoc's extended Markdown), &quot;latex&quot; (LaTeX), &quot;html&quot; (HTML), &quot;rst&quot; (reStructuredText), or &quot;plain&quot; (plain text). The following are equivalent:  <pre>    $doc-&gt;to_markdown( @args );
    $doc-&gt;to_pandoc( @args, '-t' =&gt; 'markdown' );
    </pre> </dd> 
<dt><b>outline( [ </b><b>$depth</b><b> ] )</b></dt> 
<dd>Returns an outline of the document structure based on Header elements. The outline is a hierarchical hash reference with the following fields:</dd>
</dl> <dl> 
<dt>header</dt> 
<dd>Header element (not included at the document root)</dd> 
<dt>blocks</dt> 
<dd>List of block elements before the next Header element (of given depth or less if a maximum depth was given)</dd> 
<dt>sections</dt> 
<dd>List of subsections, each having the same outline structure.</dd>
</dl>  <h3>BLOCK ELEMENTS</h3>
<p><i>BlockQuote</i></p>
<p>Block quote, consisting of a list of blocks (&quot;content&quot;)</p>

<pre>    BlockQuote [ @blocks ]
</pre>
<p><i>BulletList</i></p>
<p>Unnumbered list of items (&quot;content&quot;=&quot;items&quot;), each a list of blocks</p>

<pre>    BulletList [ [ @blocks ] ]
</pre>
<p><i>CodeBlock</i></p>
<p>Code block (literal string &quot;content&quot;) with attributes (&quot;attr&quot;, &quot;id&quot;, &quot;class&quot;, &quot;classes&quot;, &quot;keyvals&quot;)</p>

<pre>    CodeBlock $attributes, $content
</pre>
<p><i>DefinitionList</i></p>
<p>Definition list, consisting of a list of pairs (&quot;content&quot;=&quot;items&quot;), each a term (&quot;term&quot;, a list of inlines) and one or more definitions (&quot;definitions&quot;, a list of blocks).</p>

<pre>    DefinitionList [ @definitions ]
    # each item in @definitions being a pair of the form
        [ [ @inlines ], [ @blocks ] ]
</pre>
<p><i>Div</i></p>
<p>Generic container of blocks (&quot;content&quot;) with attributes (&quot;attr&quot;, &quot;id&quot;, &quot;class&quot;, &quot;classes&quot;, &quot;keyvals&quot;).</p>

<pre>    Div $attributes, [ @blocks ]
</pre>
<p><i>Header</i></p>
<p>Header with &quot;level&quot; (integer), attributes (&quot;attr&quot;, &quot;id&quot;, &quot;class&quot;, &quot;classes&quot;, &quot;keyvals&quot;), and text (&quot;content&quot;, a list of inlines).</p>

<pre>    Header $level, $attributes, [ @inlines ]
</pre>
<p><i>HorizontalRule</i></p>
<p>Horizontal rule</p>

<pre>    HorizontalRule
</pre>
<p><i>LineBlock</i></p>
<p>List of lines (&quot;content&quot;), each a list of inlines.</p>

<pre>    LineBlock [ @lines ]
</pre>
<p>This element was added in pandoc 1.18. Before it was represented Para elements with embedded LineBreak elements. This old serialization form can be enabled by setting $PANDOC_VERSION package variable to a lower version number.</p>
<p><i>Null</i></p>
<p>Nothing</p>

<pre>    Null
</pre>
<p><i>OrderedList</i></p>
<p>Numbered list of items (&quot;content&quot;=&quot;items&quot;), each a list of blocks), preceded by list attributes (start number, numbering style, and delimiter).</p>

<pre>    OrderedList [ $start, $style, $delim ], [ [ @blocks ] ]
</pre>
<p>Supported styles are &quot;DefaultStyle&quot;, &quot;Example&quot;, &quot;Decimal&quot;, &quot;LowerRoman&quot;, &quot;UpperRoman&quot;, &quot;LowerAlpha&quot;, and &quot;UpperAlpha&quot;.</p>
<p>Supported delimiters are &quot;DefaultDelim&quot;, &quot;Period&quot;, &quot;OneParen&quot;, and &quot;TwoParens&quot;.</p>
<p><i>Para</i></p>
<p>Paragraph, consisting of a list of Inline elements (&quot;content&quot;).</p>

<pre>    Para [ $elements ]
</pre>
<p><i>Plain</i></p>
<p>Plain text, not a paragraph, consisting of a list of Inline elements (&quot;content&quot;).</p>

<pre>    Plain [ @inlines ]
</pre>
<p><i>RawBlock</i></p>
<p>Raw block with &quot;format&quot; and &quot;content&quot; string.</p>

<pre>    RawBlock $format, $content
</pre>
<p><i>Table</i></p>
<p>Table, with &quot;caption&quot;, column &quot;alignments&quot;, relative column &quot;widths&quot; (0 = default), column &quot;headers&quot; (each a list of blocks), and &quot;rows&quot; (each a list of lists of blocks).</p>

<pre>    Table [ @inlines ], [ @alignments ], [ @width ], [ @headers ], [ @rows ]
</pre>
<p>Possible alignments are &quot;AlignLeft&quot;, &quot;AlignRight&quot;, &quot;AlignCenter&quot;, and &quot;AlignDefault&quot;.</p>
<p>An example:</p>

<pre>    Table [Str &quot;Example&quot;], [AlignLeft,AlignRight], [0.0,0.0],
     [[Plain [Str &quot;name&quot;]]
     ,[Plain [Str &quot;number&quot;]]],
     [[[Plain [Str &quot;Alice&quot;]]
      ,[Plain [Str &quot;42&quot;]]]
     ,[[Plain [Str &quot;Bob&quot;]]
      ,[Plain [Str &quot;23&quot;]]]];
</pre> <h3>INLINE ELEMENTS</h3>
<p><i>Cite</i></p>
<p>Citation, a list of &quot;citations&quot; and a list of inlines (&quot;content&quot;). See helper function citation to construct citations.</p>

<pre>    Cite [ @citations ], [ @inlines ]
</pre>
<p><i>Code</i></p>
<p>Inline code, a literal string (&quot;content&quot;) with attributes (&quot;attr&quot;, &quot;id&quot;, &quot;class&quot;, &quot;classes&quot;, &quot;keyvals&quot;)</p>

<pre>    Code attributes { %attr }, $content
</pre>
<p><i>Emph</i></p>
<p>Emphasized text, a list of inlines (&quot;content&quot;).</p>

<pre>    Emph [ @inlines ]
</pre>
<p><i>Image</i></p>
<p>Image with alt text (&quot;content&quot;, a list of inlines) and &quot;target&quot; (list of &quot;url&quot; and &quot;title&quot;) with attributes (&quot;attr&quot;, &quot;id&quot;, &quot;class&quot;, &quot;classes&quot;, &quot;keyvals&quot;).</p>

<pre>    Image attributes { %attr }, [ @inlines ], [ $url, $title ]
</pre>
<p>Serializing the attributes is disabled in api version less then 1.16.</p>
<p><i>LineBreak</i></p>
<p>Hard line break</p>

<pre>    LineBreak
</pre>
<p><i>Link</i></p>
<p>Hyperlink with link text (&quot;content&quot;, a list of inlines) and &quot;target&quot; (list of &quot;url&quot; and &quot;title&quot;) with attributes (&quot;attr&quot;, &quot;id&quot;, &quot;class&quot;, &quot;classes&quot;, &quot;keyvals&quot;).</p>

<pre>    Link attributes { %attr }, [ @inlines ], [ $url, $title ]
</pre>
<p>Serializing the attributes is disabled in api version less then 1.16.</p>
<p><i>Math</i></p>
<p>TeX math, given as literal string (&quot;content&quot;) with &quot;type&quot; (one of &quot;DisplayMath&quot; and &quot;InlineMath&quot;).</p>

<pre>    Math $type, $content
</pre>
<p><i>Note</i></p>
<p>Footnote or Endnote, a list of blocks (&quot;content&quot;).</p>

<pre>    Note [ @blocks ]
</pre>
<p><i>Quoted</i></p>
<p>Quoted text with quote &quot;type&quot; (one of &quot;SingleQuote&quot; and &quot;DoubleQuote&quot;) and a list of inlines (&quot;content&quot;).</p>

<pre>    Quoted $type, [ @inlines ]
</pre>
<p><i>RawInline</i></p>
<p>Raw inline with &quot;format&quot; (a string) and &quot;content&quot; (a string).</p>

<pre>    RawInline $format, $content
</pre>
<p><i>SmallCaps</i></p>
<p>Small caps text, a list of inlines (&quot;content&quot;).</p>

<pre>    SmallCaps [ @inlines ]
</pre>
<p><i>SoftBreak</i></p>
<p>Soft line break</p>

<pre>    SoftBreak
</pre>
<p>This element was added in pandoc 1.16 as a matter of editing convenience to preserve line breaks (as opposed to paragraph breaks) from input source to output. If you are going to feed a document containing &quot;SoftBreak&quot; elements to Pandoc &lt; 1.16 you will have to set the package variable or environment variable &quot;PANDOC_VERSION&quot; to 1.15 or below.</p>
<p><i>Space</i></p>
<p>Inter-word space</p>

<pre>    Space
</pre>
<p><i>Span</i></p>
<p>Generic container of inlines (&quot;content&quot;) with attributes (&quot;attr&quot;, &quot;id&quot;, &quot;class&quot;, &quot;classes&quot;, &quot;keyvals&quot;).</p>

<pre>    Span attributes { %attr }, [ @inlines ]
</pre>
<p><i>Str</i></p>
<p>Plain text, a string (&quot;content&quot;).</p>

<pre>    Str $content
</pre>
<p><i>Strikeout</i></p>
<p>Strikeout text, a list of inlines (&quot;content&quot;).</p>

<pre>    Strikeout [ @inlines ]
</pre>
<p><i>Strong</i></p>
<p>Strongly emphasized text, a list of inlines (&quot;content&quot;).</p>

<pre>    Strong [ @inlines ]
</pre>
<p><i>Subscript</i></p>
<p>Subscripted text, a list of inlines (&quot;content&quot;).</p>

<pre>    Supscript [ @inlines ]
</pre>
<p><i>Superscript</i></p>
<p>Superscripted text, a list of inlines (&quot;content&quot;).</p>

<pre>    Superscript [ @inlines ]
</pre>
<p><i>Underline</i></p>
<p>Underlined text, a list of inlines (&quot;content&quot;).</p>

<pre>    Underline [ @inlines ]
</pre>
<p>This element was added in pandoc 2.10. If you are going to feed a document containing &quot;Underline&quot; elements to Pandoc &lt; 2.10 you will have to set the package variable or environment variable &quot;PANDOC_VERSION&quot; to 2.9 or below.</p>
<p><i>Table</i></p>
<p>Underlined text, a list of inlines (&quot;content&quot;).</p>

<pre>    Underline [ @inlines ]
</pre>
<p>This element was added in pandoc 2.10. If you are going to feed a document containing &quot;Underline&quot; elements to Pandoc &lt; 2.10 you will have to set the package variable or environment variable &quot;PANDOC_VERSION&quot; to 2.9 or below.</p> <h3>METADATA ELEMENTS</h3>
<p>See Pandoc::Metadata for documentation of metadata elements &quot;MetaBool&quot;, &quot;MetaString&quot;, &quot;MetaMap&quot;, &quot;MetaInlines&quot;, &quot;MetaList&quot;, and &quot;MetaBlocks&quot;.</p>
<p>Helper function &quot;metadata&quot; can be used to convert scalars, hash references, array references, and Pandoc Inline/Block elements into metadata elements.</p> <h3>TYPE KEYWORDS</h3>
<p>The following document elements are only as used as type keywords in other document elements:</p>
<ul> <li>&quot;SingleQuote&quot;, &quot;DoubleQuote&quot;</li> <li>&quot;DisplayMath&quot;, &quot;InlineMath&quot;</li> <li>&quot;AuthorInText&quot;, &quot;SuppressAuthor&quot;, &quot;NormalCitation&quot;</li> <li>&quot;AlignLeft&quot;, &quot;AlignRight&quot;, &quot;AlignCenter&quot;, &quot;AlignDefault&quot;</li> <li>&quot;DefaultStyle&quot;, &quot;Example&quot;, &quot;Decimal&quot;, &quot;LowerRoman&quot;, &quot;UpperRoman&quot;, &quot;LowerAlpha&quot;, &quot;UpperAlpha&quot;</li> <li>&quot;DefaultDelim&quot;, &quot;Period&quot;, &quot;OneParen&quot;, &quot;TwoParens&quot;</li>
</ul> <h2>SEE ALSO</h2>
<p>Perl module Pandoc implements a wrapper around the pandoc executable.</p>
<p>Similar libraries in other programming languages are listed at &lt;https://github.com/jgm/pandoc/wiki/Pandoc-wrappers-and-interfaces&gt;.</p> <h2>AUTHOR</h2>
<p>Jakob Voß &lt;jakob.voss@gbv.de&gt;</p> <h2>CONTRIBUTORS</h2>
<p>Benct Philip Jonsson &lt;bpjonsson@gmail.com&gt;</p>
<p>TakeAsk &lt;https://github.com/TakeAsh&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2014- Jakob Voß</p>
<p>GNU General Public License, Version 2</p>
<p>This module is heavily based on Pandoc by John MacFarlane.</p>
