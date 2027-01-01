---
title: "Mail::Mbox::MessageParser::MetaInfo(3)"
name: "mail-mbox-messageparser-metainfo"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-mbox-messageparser-metainfo/"
description: "Mail::Mbox::MessageParser::MetaInfo – A cache for folder metadata"
---

<p>Mail::Mbox::MessageParser::MetaInfo – A cache for folder metadata</p> <h2>DESCRIPTION</h2>
<p>This module implements a cache for meta-information for mbox folders. The information includes such items such as the file position, the line number, and the byte offset of the start of each email.</p> <h3>METHODS AND FUNCTIONS</h3>
<dl> 
<dt>SETUP_CACHE(...)</dt> 
<dd> <pre>  SETUP_CACHE( { 'file_name' =&gt; &lt;cache file name&gt; } );
  &lt;cache file name&gt; - the file name of the cache
    </pre> <p>Call this function once to set up the cache before creating any parsers. You must provide the location to the cache file. There is no default value.</p> <p>Returns an error string or 1 if there is no error.</p> </dd> 
<dt><b>CLEAR_CACHE()</b>;</dt> 
<dd>Use this function to clear the cache and delete the cache file. Normally you should not need to clear the cache--the module will automatically update the cache when the mailbox changes. Call this function after <i>SETUP_CACHE</i>.</dd> 
<dt><b>WRITE_CACHE()</b>;</dt> 
<dd>Use this function to force the module to write the in-memory cache information to the cache file. Normally you do not need to do this--the module will automatically write the information when the program exits.</dd> 
<dt>$ref = new( { 'file_name' =&gt; &lt;mailbox file name&gt;, 'file_handle' =&gt; &lt;mailbox file handle&gt;, });</dt> 
<dd> <pre>    &lt;file_name&gt; - The full filename of the mailbox
    &lt;file_handle&gt; - An opened file handle for the mailbox
    </pre> <p>The constructor for the class takes two parameters. <i>file_name</i> is the filename of the mailbox. This will be used as the cache key, so it's important that it fully defines the path to the mailbox. The <i>file_handle</i> argument is the opened file handle to the mailbox. Both arguments are required.</p> <p>Returns a reference to a Mail::Mbox::MessageParser object, or a string describing the error.</p> </dd>
</dl> <h2>BUGS</h2>
<p>No known bugs.</p>
<p>Contact david@coppit.org for bug reports and suggestions.</p> <h2>AUTHOR</h2>
<p>David Coppit &lt;david@coppit.org&gt;.</p> <h2>LICENSE</h2>
<p>This code is distributed under the GNU General Public License (GPL) Version 2. See the file LICENSE in the distribution for details.</p> <h2>HISTORY</h2>
<p>This code was originally part of the grepmail distribution. See http://grepmail.sf.net/ for previous versions of grepmail which included early versions of this code.</p> <h2>SEE ALSO</h2>
<p>Mail::Mbox::MessageParser</p>
