---
title: "HTML::Gumbo(3)"
name: "html-gumbo"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-gumbo/"
description: "HTML::Gumbo – HTML5 parser based on gumbo C library"
---

<p>HTML::Gumbo – HTML5 parser based on gumbo C library</p> <h2>SYNOPSIS</h2>
<pre><code>    use HTML::Gumbo;
    say HTML::Gumbo-&gt;new-&gt;parse('&lt;div&gt;&lt;/div&gt;');
    say HTML::Gumbo-&gt;new-&gt;parse('&lt;h1&gt;Hello&lt;/h1&gt;', format =&gt; 'tree')-&gt;as_HTML;</code></pre><h2>DESCRIPTION</h2>
<p>Gumbo &lt;https://github.com/google/gumbo-parser&gt; is an implementation of the HTML5 parsing algorithm &lt;http://www.w3.org/TR/html5/syntax.html&gt; implemented as a pure C99 library with no outside dependencies.</p>
<p>Goals and features of the C library:</p>
<ul> <li>Fully conformant with the HTML5 spec.</li> <li>Robust and resilient to bad input.</li> <li>Simple API that can be easily wrapped by other languages. (This is one of such wrappers.)</li> <li>Support for source locations and pointers back to the original text. (Not exposed by this implementation at the moment.)</li> <li>Relatively lightweight, with no outside dependencies.</li> <li>Passes all html5lib-0.95 tests.</li> <li>Tested on over 2.5 billion pages from Google's index.</li>
</ul> <h2>METHODS</h2> <h3>new</h3>
<pre>    my $parser = HTML::Gumbo-&gt;new;
</pre>
<p>No options at the moment.</p> <h3>parse</h3>
<pre>    my $res = $parser-&gt;parse(
        &quot;&lt;h1&gt;hello world!&lt;/h1&gt;&quot;,
        format =&gt; 'tree',
        input_is =&gt; 'string',
    );
</pre>
<p>Takes html string and pairs of named arguments:</p>
<dl> 
<dt>format</dt> 
<dd>Output format, default is string. See &quot;SUPPORTED OUTPUT FORMATS&quot;.</dd> 
<dt>fragment_namespace</dt> 
<dd>Enables fragments parsing algorithm. Pass either 'HTML', 'SVG' or 'MATHML' to enable and set namespace. Without this input is parsed as html document, so html, head, title and body tags are added if absent. <p><b>Note</b> that fragment_enclosing_tag is set to '&lt;body&gt;' and can not be changed at the moment. Feel free to send patches implementing this part.</p> <p>See &quot;SUPPORTED OUTPUT FORMATS&quot; for additional details.</p> <p><b>Note</b> that SVG and MATHML parsing is not tested, feel free to file bug reports with tests in case it doesn't work.</p> </dd> 
<dt>input_is</dt> 
<dd>Whether html is perl 'string', 'octets' or 'utf8' (octets known to be utf8). See &quot;CHARACTER ENCODING OF THE INPUT&quot;.</dd> 
<dt>encoding, encoding_content_type, encoding_tentative</dt> 
<dd>See &quot;CHARACTER ENCODING OF THE INPUT&quot;.</dd> 
<dt>...</dt> 
<dd>Some formatters may have additional arguments, see &quot;SUPPORTED OUTPUT FORMATS&quot;</dd>
</dl>
<p>Return value depends on the picked format.</p> <h2>SUPPORTED OUTPUT FORMATS</h2> <h3>string</h3>
<p>HTML is parsed and re-built from the tree, so tags are balanced (except void elements).</p>
<p>No additional arguments specific for this format.</p>

<pre>    $html = HTML::Gumbo-&gt;new-&gt;parse( $html );
</pre> <h3>callback</h3>
<p>HTML::Parser like interface. Pass a sub as &quot;callback&quot; argument to &quot;parse&quot; method and it will be called for every node in the document:</p>

<pre>    HTML::Gumbo-&gt;new-&gt;parse( $html, format =&gt; 'callback', callback =&gt; sub {
        my ($event) = shift;
        if ( $event eq 'document start' ) {
            my ($doctype) = @_;
        }
        elsif ( $event eq 'document end' ) {
        }
        elsif ( $event eq 'start' ) {
            my ($tag, $attrs) = @_;
        }
        elsif ( $event eq 'end' ) {
            my ($tag) = @_;
        }
        elsif ( $event =~ /^(text|space|cdata|comment)$/ ) {
            my ($text) = @_;
        }
        else {
            die &quot;Unknown event&quot;;
        }
    } );
</pre>
<p>Note that 'end' events are not generated for void elements &lt;http://www.w3.org/TR/html5/syntax.html#void-elements&gt;, for example &quot;hr&quot;, &quot;br&quot; and &quot;img&quot;.</p>
<p>No additional arguments except mentioned &quot;callback&quot;.</p>
<p>Fragment parsing still generates 'document start' and 'document end' events what can be handy to initialize your parsing callback.</p> <h3>tree</h3>
<p>Alpha stage.</p>
<p>Produces tree based on HTML::Elements, like HTML::TreeBuilder.</p>
<p>There is major difference from HTML::TreeBuilder, this method produces top level element with tag name 'document' which may have doctype, comments and html tags as children.</p>
<p>Fragments parsing still produces top level 'document' element as fragment can be a list of tags, for example: '&lt;p&gt;hello&lt;/p&gt;&lt;p&gt;world&lt;/p'.</p>
<p>Yes, it's not ready to use as drop in replacement of tree builder. Patches are wellcome as I don't use this formatter at the moment. Note that it's hard to get rid of top level element because of situations described above. So not bad idea is to write HTML::Gumbo::Document class that is either subclass of HTML::Element or implements a small subset of methods of HTML::Element.</p> <h2>CHARACTER ENCODING OF THE INPUT</h2>
<p>The C parser works only with UTF-8, so you have several options to make sure input is UTF-8. First of all define &quot;input_is&quot; argument:</p>
<dl> 
<dt>string</dt> 
<dd>Input is Perl string, for example obtained from &quot;decoded_content&quot; in HTTP::Response. Default value.  <pre>    $gumbo-&gt;parse( decode_utf8($octets) );
    </pre> </dd> 
<dt>octets</dt> 
<dd>Input are octets. Partial implementation of encoding sniffing algorithm &lt;http://www.w3.org/TR/html5/syntax.html#encoding-sniffing-algorithm&gt; is used. First thing wins:</dd>
</dl> <dl> 
<dt>&quot;encoding&quot; argument</dt> 
<dd>Use it to hardcode a specific encoding.  <pre>    $gumbo-&gt;parse( $octets, input_is =&gt; 'octets', encoding =&gt; 'latin-1' );
    </pre> </dd> 
<dt>BOM</dt> 
<dd>UTF-8/UTF-16 BOMs are checked.</dd> 
<dt>&quot;encoding_content_type&quot; argument</dt> 
<dd>Encdoning from rransport layer, charset in content-type header.  <pre>    $gumbo-&gt;parse( $octets, input_is =&gt; 'octets', encoding_content_type =&gt; 'latin-1' );
    </pre> </dd> 
<dt>Prescan</dt> 
<dd>Not implemented, follow issue 58 &lt;https://github.com/google/gumbo-parser/issues/58&gt;. <p>HTML5 defines prescan algorithm &lt;http://www.w3.org/TR/html5/syntax.html#prescan-a-byte-stream-to-determine-its-encoding&gt; that extracts encoding from meta tags in the head.</p> <p>It would be cool to get it in the C library, but I will accept a patch that impements it in pure perl.</p> </dd> 
<dt>&quot;encoding_tentative&quot; argument</dt> 
<dd>The likely encoding for this page, e.g. based on the encoding of the page when it was last visited.  <pre>    $gumbo-&gt;parse( $octets, input_is =&gt; 'octets', encoding_tentative =&gt; 'latin-1' );
    </pre> </dd> 
<dt>nested browsing context</dt> 
<dd>Not implemented. Fragment parsing with or without context is not implemented. Parser also has no origin information, so it wouldn't be implemented.</dd> 
<dt>autodetection</dt> 
<dd>Not implemented. <p>Can be implemented using Encode::Detect::Detector. Patches are welcome.</p> </dd> 
<dt>otherwise</dt> 
<dd>It <b>dies</b>.</dd>
</dl> 
<dl> 
<dt>&quot;utf8&quot;</dt> 
<dd>Use utf8 as input_is when you're sure input is UTF-8, but octets. No pre-processing at all. Should only be used on trusted input or when it's preprocessed already.</dd>
</dl> <h2>AUTHOR</h2>
<p>Ruslan Zakirov &lt;ruz@bestpractical.com&gt;</p>
<p>Best Practical Solutions, LLC &lt;modules@bestpractical.com&gt;</p> <h2>BUGS</h2>
<p>All bugs should be reported via email to: bug-HTML-Gumbo@rt.cpan.org &lt;mailto:bug-HTML-Gumbo@rt.cpan.org&gt;</p>
<p>Or via the web at: rt.cpan.org &lt;http://rt.cpan.org/Public/Dist/Display.html?Name=HTML-Gumbo&gt;.</p> <h2>LICENSE</h2>
<p>Under the same terms as perl itself.</p>
