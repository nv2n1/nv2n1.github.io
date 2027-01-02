---
title: "urlcoding(3)"
name: "urlcoding"
section: "3"
letter: "u"
url: "/docs/linux/man/3-urlcoding/"
description: "urlcoding – a Libbash library for encoding and decoding URL's."
---

<p><code>urlcoding</code> – a Libbash library for encoding and decoding URL's.</p> <h2>SYNOPSIS</h2>
<dl> 
<dt><code>urlEncodeString</code> [<var>-l</var>] ⟨<var>STRING</var>⟩</dt> <dd style="width: auto;"> </dd> 
<dt><code>urlEncodeFile</code> [<var>-l</var>] ⟨<var>FILE</var>⟩</dt> <dd style="width: auto;"> </dd> 
<dt><code>urlEncodeStream</code> [<var>-l</var>]</dt> <dd style="width: auto;"> </dd> 
<dt><code>urlDecodeString</code> ⟨<var>STRING</var>⟩</dt> <dd style="width: auto;"> </dd> 
<dt><code>urlDecodeFile</code> ⟨<var>FILENAME</var>⟩</dt> <dd style="width: auto;"> </dd> 
<dt><code>urlDecodeStream</code></dt> <dd style="width: auto;"> </dd>
</dl><h2>DESCRIPTION</h2>
<p><code>urlcoding</code> is a collection of functions that convert ASCII-text to standard URL's and vice-versa. The AWK code used is based on code by Heiner Steven &lt;heiner.steven@odn.de&gt;</p><p>The function list:</p> <dl> 
<dt><b>urlEncodeString</b></dt> 
<dd>Creates a URL from an ASCII string</dd> 
<dt><b>urlEncodeFile</b></dt> 
<dd>Converts a file into URL-valid text</dd> 
<dt><b>urlEncodeStream</b></dt> 
<dd>Converts standard input into URL-valid text</dd> 
<dt><b>urlDecodeString</b></dt> 
<dd>Converts a URL-encoded text back to a plain-text form</dd> 
<dt><b>urlDecodeFile</b></dt> 
<dd>Coverts URL-encoded text in a file back to plain text</dd> 
<dt><b>urlDecodeStream</b></dt> 
<dd>Converts URL-encoded standard input to text</dd>
</dl> <p>Detailed interface description follows.</p>
<p>The [<i>-l</i>] option for the encoding functions should be used when line-feed characters ('\n') are to be encoded as well.</p>
<p>All functions print the results of their conversions to standard output.</p>
<p>The exit status of all functions is that of the command 'awk', with '0' for success</p> <h2>FUNCTIONS DESCRIPTIONS</h2> <h3><code>urlEncodeString</code> [<var>-l</var>] ⟨<var>STRING</var>⟩</h3>
<p>Converts <i>STRING</i> - a string of ASCII characters - to URL.</p> <h3><code>urlEncodeFile</code> [<var>-l</var>] ⟨<var>FILE</var>⟩</h3>
<p>Coverts <i>FILE</i> of URL-encoded text to plain text</p> <h3><code>urlEncodeStream</code> [<var>-l</var>]</h3>
<p>Converts text from standard input to URL-text.</p> <h3><code>urlDecodeString</code> ⟨<var>STRING</var>⟩</h3>
<p>Converts URL-encoded string <i>STRING</i> back to text.</p> <h3><code>urlDecodeFile</code> ⟨<var>FILENAME</var>⟩</h3>
<p>Converts the URL-encoded text in <i>FILE</i> to plain text.</p> <h3><code>urlDecodeStream</code></h3>
<p>Converts the URL-encoded text from standard input to plain-text</p> <h2>AUTHORS</h2>
<p>Alon Keren ⟨alon.keren@gmail.com⟩</p> <h2>SEE ALSO</h2>
<p>ldbash(1), libbash(1)</p>
