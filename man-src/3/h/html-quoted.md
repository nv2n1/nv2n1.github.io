---
title: "HTML::Quoted(3)"
name: "html-quoted"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-quoted/"
description: "HTML::Quoted – extract structure of quoted HTML mail message"
---

<p>HTML::Quoted – extract structure of quoted HTML mail message</p> <h2>SYNOPSIS</h2>
<pre><code>    use HTML::Quoted;
    my $html = '...';
    my $struct = HTML::Quoted-&gt;extract( $html );</code></pre><h2>DESCRIPTION</h2>
<p>Parses and extracts quotation structure out of a HTML message. Purpose and returned structures are very similar to Text::Quoted.</p> <h2>SUPPORTED FORMATS</h2>
<p>Variouse MUAs use quite different approaches for quoting in mails.</p>
<p>Some use <i>blockquote</i> tag and it's quite easy to parse.</p>
<p>Some wrap text into <i>p</i> tags and add '&gt;' in the beginning of the paragraphs.</p>
<p>Things gettign messier when it's an HTML reply on plain text mail thread.</p>
<p>If <b>you found format</b> that is not supported then file a bug report via rt.cpan.org with as short as possible example. <b>Test file</b> is even better. Test file with patch is the best. Not obviouse patches without tests suck.</p> <h2>METHODS</h2> <h3>extract</h3>
<pre>    my $struct = HTML::Quoted-&gt;extract( $html );
</pre>
<p>Takes a string with HTML and returns array reference. Each element in the array either array or hash. For example:</p>

<pre>    [
        { 'raw' =&gt; 'Hi,' },
        { 'raw' =&gt; '&lt;div&gt;&lt;br&gt;&lt;div&gt;On date X wrote:&lt;br&gt;' },
        [
             { 'raw' =&gt; '&lt;blockquote&gt;' },
             { 'raw' =&gt; 'Hello,' },
             { 'raw' =&gt; '&lt;div&gt;How are you?&lt;/div&gt;' },
             { 'raw' =&gt; '&lt;/blockquote&gt;' }
        ],
        ...
    ]
</pre>
<p>Hashes represent a part of the html. The following keys are meaningful at the moment:</p>
<ul> <li>raw - raw HTML</li> <li>quoter_raw, quoter - raw and decoded (entities are converted) quoter if block is prefixed with quoting characters</li>
</ul> <h3>combine_hunks</h3>
<pre>  my $html = HTML::Quoted-&gt;combine_hunks( $arrayref_of_hunks );
</pre>
<p>Takes the output of &quot;extract&quot; and turns it back into HTML.</p> <h2>AUTHOR</h2>
<p>Ruslan.Zakirov &lt;ruz@bestpractical.com&gt;</p> <h2>LICENSE</h2>
<p>Under the same terms as perl itself.</p>
