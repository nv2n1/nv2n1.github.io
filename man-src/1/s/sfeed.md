---
title: "sfeed(1)"
name: "sfeed"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sfeed/"
description: "sfeed – RSS and Atom parser"
---

<p><code>sfeed</code> – RSS and Atom parser</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>sfeed</code></td> <td>[<var>baseurl</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>sfeed</code> reads RSS or Atom feed data (XML) from stdin. It writes the feed data in a TAB-separated format to stdout. If the <var>baseurl</var> argument is a valid absolute URL then the relative links or enclosures will be made an absolute URL.</p> <h2>TAB-SEPARATED FORMAT FIELDS</h2>
<p>The items are output per line in a TAB-separated format.</p>
<p>For the fields title, id and author each whitespace character is replaced by a SPACE character. Control characters are removed.</p>
<p>The content field can contain newlines and these are escaped. TABs, newlines and '\' are escaped with '\', so it becomes: '\t', '\n' and '\\'. Other whitespace characters except spaces are removed. Control characters are removed.</p>
<p>The order and content of the fields are:</p>
<dl> 
<dt>1. timestamp</dt> 
<dd>UNIX timestamp in UTC+0, empty if missing or on a parse failure.</dd> 
<dt>2. title</dt> 
<dd>Title text, HTML code in titles is ignored and is treated as plain-text.</dd> 
<dt>3. link</dt> 
<dd>Link</dd> 
<dt>4. content</dt> 
<dd>Content, can have plain-text or HTML code depending on the content-type field.</dd> 
<dt>5. content-type</dt> 
<dd>&quot;html&quot; or &quot;plain&quot; if it has content.</dd> 
<dt>6. id</dt> 
<dd>RSS item GUID or Atom id.</dd> 
<dt>7. author</dt> 
<dd>Item, first author.</dd> 
<dt>8. enclosure</dt> 
<dd>Item, first enclosure.</dd> 
<dt>9. category</dt> 
<dd>Item, categories, multiple values are separated by the '|' character.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>The <code>sfeed</code> utility exits 0 on success, and &gt;0 if an error occurs.</p> <h2>EXAMPLES</h2> <pre>curl -s 'https://codemadness.org/atom.xml' | sfeed</pre> <p>To convert the character set from a feed that is not UTF-8 encoded the <a href="/docs/linux/man/1-iconv/">iconv</a>(1) tool can be used:</p> <pre>curl -s 'https://codemadness.org/some_iso-8859-1_feed.xml' | \
iconv -f iso-8859-1 -t utf-8 | \
sfeed</pre> <h2>EXAMPLE SETUP</h2>
<p>1. Create a directory for the sfeedrc configuration and the feeds:</p> <pre>mkdir -p ~/.sfeed/feeds</pre> <p>2. Copy the example sfeedrc(5) configuration:</p> <pre>cp sfeedrc.example ~/.sfeed/sfeedrc
$EDITOR ~/.sfeed/sfeedrc</pre> <p>Or import existing OPML subscriptions using sfeed_opml_import(1):</p> <pre>sfeed_opml_import &lt; file.opml &gt; ~/.sfeed/sfeedrc</pre> <p>3. To update feeds and merge the new items with existing items:</p> <pre>sfeed_update</pre> <p>4. Format feeds to a plain-text list:</p> <pre>sfeed_plain ~/.sfeed/feeds/*</pre> <p>Or format feeds to a curses interface:</p> <pre>sfeed_curses ~/.sfeed/feeds/*</pre> <p>There are also other formatting programs included. The README file has more examples.</p> <h2>SEE ALSO</h2>
<p>sfeed_curses(1), sfeed_opml_import(1), sfeed_plain(1), sfeed_update(1), sfeed(5), sfeedrc(5)</p> <h2>AUTHORS</h2>
<p>Hiltjo Posthuma &lt;<a href="mailto:hiltjo@codemadness.org">hiltjo@codemadness.org</a>&gt;</p> <h2>CAVEATS</h2>
<p>If a timezone for the timestamp field is not in the RFC 822 or RFC 3339 format it is not supported and the timezone is interpreted as UTC+0.</p>
