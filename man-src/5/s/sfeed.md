---
title: "sfeed(5)"
name: "sfeed"
section: "5"
letter: "s"
url: "/docs/linux/man/5-sfeed/"
description: "sfeed – feed format"
---

<p><code>sfeed</code> – feed format</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>sfeed</code></td> <td></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>sfeed(1) writes the feed data in a TAB-separated format to stdout.</p> <h2>TAB-SEPARATED FORMAT FIELDS</h2>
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
</dl> <h2>SEE ALSO</h2>
<p>sfeed(1), sfeed_plain(1)</p> <h2>AUTHORS</h2>
<p>Hiltjo Posthuma &lt;<a href="mailto:hiltjo@codemadness.org">hiltjo@codemadness.org</a>&gt;</p>
