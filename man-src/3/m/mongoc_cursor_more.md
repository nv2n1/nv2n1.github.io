---
title: "mongoc_cursor_more(3)"
name: "mongoc_cursor_more"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_cursor_more/"
description: "mongoc_cursor_more – This function shall indicate if there is potentially more data to be read from the cursor."
---

<pre><code>bool
mongoc_cursor_more (mongoc_cursor_t *cursor);</code></pre><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>cursor</b>: A mongoc_cursor_t.</dd>
</dl><h2>DESCRIPTION</h2>
<p>This function shall indicate if there is <i>potentially</i> more data to be read from the cursor. This is only useful with tailable cursors. Use mongoc_cursor_next() for regular cursors.</p>
<p>Details: <b>mongoc_cursor_more</b> is unreliable because it does not contact the server to see if there are actually more documents in the result set. It simply returns true if the cursor has not begun, or if it has begun and there are buffered documents in the client-side cursor, or if it has begun and the server has not yet told the cursor it is completely iterated.</p>
<p>This is unreliable with regular queries because it returns true for a new cursor before iteration, even if the cursor will match no documents. It is also true if the collection has been dropped on the server since the previous fetch, or if the cursor has finished its final batch and the next batch will be empty.</p> <h2>RETURNS</h2>
<p>true if the cursor has locally-buffered documents, or if a round-trip to the server might fetch additional documents.</p>
<p><b>See also:</b></p> <pre>Tailable Cursor Example &lt;https://www.mongodb.com/docs/languages/c/c-driver/current/libmongoc/guides/cursors/#tailable-cursors&gt;</pre>

<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
