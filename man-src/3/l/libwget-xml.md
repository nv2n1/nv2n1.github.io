---
title: "libwget-xml(3)"
name: "libwget-xml"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libwget-xml/"
description: "libwget-xml – XML parsing functions"
---

<p>libwget-xml – XML parsing functions</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><pre><code>int wget_xml_parse_buffer (const char *buf, wget_xml_callback *callback, void *user_ctx, int hints)
void wget_html_parse_buffer (const char *buf, wget_xml_callback *callback, void *user_ctx, int hints)
void wget_xml_parse_file (const char *fname, wget_xml_callback *callback, void *user_ctx, int hints)
void wget_html_parse_file (const char *fname, wget_xml_callback *callback, void *user_ctx, int hints)
char * wget_xml_decode_entities_inline (char *src)</code></pre> <h2>Function Documentation</h2> <h3>int wget_xml_parse_buffer (const char * buf, wget_xml_callback * callback, void * user_ctx, int hints)</h3>
<p><b>Parameters</b></p>
<p><i>buf</i> Zero-terminated XML or HTML input data
<br/>
<i>callback</i> Function called for each token scan result
<br/>
<i>user_ctx</i> User-defined context variable, handed to callback
<br/>
<i>hints</i> Flags to influence parsing</p>
<p>This function scans the XML input from buf and calls callback for each token found. user_ctx is a user-defined context variable and given to each call of callback.</p>

<p>hints may be 0 or any combination of XML_HINT_REMOVE_EMPTY_CONTENT and XML_HINT_HTML.</p>

<p>XML_HINT_REMOVE_EMPTY_CONTENT reduces the number of calls to callback by ignoring empty content and superfluous spaces.</p>

<p>XML_HINT_HTML turns on HTML scanning.</p> <h3>void wget_html_parse_buffer (const char * buf, wget_xml_callback * callback, void * user_ctx, int hints)</h3>
<p><b>Parameters</b></p>
<p><i>buf</i> Zero-terminated HTML input data
<br/>
<i>callback</i> Function called for each token scan result
<br/>
<i>user_ctx</i> User-defined context variable, handed to callback
<br/>
<i>hints</i> Flags to influence parsing</p>
<p>Convenience function that calls <b>wget_xml_parse_buffer()</b> with HTML parsing turned on.</p> <h3>void wget_xml_parse_file (const char * fname, wget_xml_callback * callback, void * user_ctx, int hints)</h3>
<p><b>Parameters</b></p>
<p><i>fname</i> Name of XML or HTML input file
<br/>
<i>callback</i> Function called for each token scan result
<br/>
<i>user_ctx</i> User-defined context variable, handed to callback
<br/>
<i>hints</i> Flags to influence parsing</p>
<p>Convenience function that calls <b>wget_xml_parse_buffer()</b> with the file content.</p>

<p>If fname is -, the data is read from stdin.</p> <h3>void wget_html_parse_file (const char * fname, wget_xml_callback * callback, void * user_ctx, int hints)</h3>
<p><b>Parameters</b></p>
<p><i>fname</i> Name of XML or HTML input file
<br/>
<i>callback</i> Function called for each token scan result
<br/>
<i>user_ctx</i> User-defined context variable, handed to callback
<br/>
<i>hints</i> Flags to influence parsing</p>
<p>Convenience function that calls <b>wget_xml_parse_file()</b> with HTML parsing turned on.</p>

<p>If fname is -, the data is read from stdin.</p> <h3>char * wget_xml_decode_entities_inline (char * src)</h3>
<p><b>Parameters</b></p>
<p><i>src</i> A string</p>
<p><b>Returns</b></p>
<p>A pointer to src, after the XML entities have been converted</p>
<p>Decode XML entities from src.</p>

<p><b>The transformation is done inline</b>, so src will be modified after this function returns. If no XML entities have been found, src is left untouched.</p>

<p>Only a small subset of available XML entities is currently recognized.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for wget2 from the source code.</p>
