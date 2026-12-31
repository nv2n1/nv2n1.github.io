---

title: "cmark(3)"
name: "cmark"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cmark/"
description: "cmark – CommonMark parsing, manipulating, and rendering"
---

<p><b>cmark</b> - CommonMark parsing, manipulating, and rendering</p>
 <h2>DESCRIPTION</h2> <h3>Simple Interface</h3>
<p><i>char *</i> <b>cmark_markdown_to_html</b>(<i>const char *text</i>, <i>size_t len</i>, <i>int options</i>)</p>

<p>Convert <i>text</i> (assumed to be a UTF-8 encoded string with length <i>len</i>) from CommonMark Markdown to HTML, returning a null-terminated, UTF-8-encoded string. It is the caller's responsibility to free the returned buffer.</p>
 <h3>Node Structure</h3>
 <pre>typedef enum {
  /* Error status */
  CMARK_NODE_NONE,
  /* Block */
  CMARK_NODE_DOCUMENT,
  CMARK_NODE_BLOCK_QUOTE,
  CMARK_NODE_LIST,
  CMARK_NODE_ITEM,
  CMARK_NODE_CODE_BLOCK,
  CMARK_NODE_HTML_BLOCK,
  CMARK_NODE_CUSTOM_BLOCK,
  CMARK_NODE_PARAGRAPH,
  CMARK_NODE_HEADING,
  CMARK_NODE_THEMATIC_BREAK,
  CMARK_NODE_FIRST_BLOCK = CMARK_NODE_DOCUMENT,
  CMARK_NODE_LAST_BLOCK = CMARK_NODE_THEMATIC_BREAK,
  /* Inline */
  CMARK_NODE_TEXT,
  CMARK_NODE_SOFTBREAK,
  CMARK_NODE_LINEBREAK,
  CMARK_NODE_CODE,
  CMARK_NODE_HTML_INLINE,
  CMARK_NODE_CUSTOM_INLINE,
  CMARK_NODE_EMPH,
  CMARK_NODE_STRONG,
  CMARK_NODE_LINK,
  CMARK_NODE_IMAGE,
  CMARK_NODE_FIRST_INLINE = CMARK_NODE_TEXT,
  CMARK_NODE_LAST_INLINE = CMARK_NODE_IMAGE
} cmark_node_type;</pre> <pre><i></i></pre>

 <pre>typedef enum {
  CMARK_NO_LIST,
  CMARK_BULLET_LIST,
  CMARK_ORDERED_LIST
} cmark_list_type;</pre> <pre><i></i></pre>

 <pre>typedef enum {
  CMARK_NO_DELIM,
  CMARK_PERIOD_DELIM,
  CMARK_PAREN_DELIM
} cmark_delim_type;</pre> <pre><i></i></pre>

 <h3>Custom memory allocator support</h3>
 <pre>typedef struct cmark_mem {
  void *(*calloc)(size_t, size_t);
  void *(*realloc)(void *, size_t);
  void (*free)(void *);
} cmark_mem;</pre> <pre><i></i></pre>

<p>Defines the memory allocation functions to be used by CMark when parsing and allocating a document tree</p>

<p><i>cmark_mem *</i> <b>cmark_get_default_mem_allocator</b>(<i></i>)</p>

<p>Returns a pointer to the default memory allocator.</p>
 <h3>Creating and Destroying Nodes</h3>
<p><i>cmark_node *</i> <b>cmark_node_new</b>(<i>cmark_node_type type</i>)</p>

<p>Creates a new node of type <i>type</i>. Note that the node may have other required properties, which it is the caller's responsibility to assign.</p>

<p><i>cmark_node *</i> <b>cmark_node_new_with_mem</b>(<i>cmark_node_type type</i>, <i>cmark_mem *mem</i>)</p>

<p>Same as cmark_node_new<i>, but explicitly listing the memory</i> <i>allocator used to allocate the node. Note: be sure to use the same</i> <i>allocator for every node in a tree, or bad things can happen.</i></p>

<p><i>void</i> <b>cmark_node_free</b>(<i>cmark_node *node</i>)</p>

<p>Frees the memory allocated for a node and any children.</p>
 <h3>Tree Traversal</h3>
<p><i>cmark_node *</i> <b>cmark_node_next</b>(<i>cmark_node *node</i>)</p>

<p>Returns the next node in the sequence after <i>node</i>, or NULL if there is none.</p>

<p><i>cmark_node *</i> <b>cmark_node_previous</b>(<i>cmark_node *node</i>)</p>

<p>Returns the previous node in the sequence after <i>node</i>, or NULL if there is none.</p>

<p><i>cmark_node *</i> <b>cmark_node_parent</b>(<i>cmark_node *node</i>)</p>

<p>Returns the parent of <i>node</i>, or NULL if there is none.</p>

<p><i>cmark_node *</i> <b>cmark_node_first_child</b>(<i>cmark_node *node</i>)</p>

<p>Returns the first child of <i>node</i>, or NULL if <i>node</i> has no children.</p>

<p><i>cmark_node *</i> <b>cmark_node_last_child</b>(<i>cmark_node *node</i>)</p>

<p>Returns the last child of <i>node</i>, or NULL if <i>node</i> has no children.</p>
 <h3>Iterator</h3>
<p>An iterator will walk through a tree of nodes, starting from a root node, returning one node at a time, together with information about whether the node is being entered or exited. The iterator will first descend to a child node, if there is one. When there is no child, the iterator will go to the next sibling. When there is no next sibling, the iterator will return to the parent (but with a <i>cmark_event_type</i> of CMARK_EVENT_EXIT<i>). The iterator will return</i> <i>CMARK_EVENT_DONE</i> when it reaches the root node again. One natural application is an HTML renderer, where an ENTER<i> event</i> <i>outputs an open tag and an EXIT</i> event outputs a close tag. An iterator might also be used to transform an AST in some systematic way, for example, turning all level-3 headings into regular paragraphs.</p>
<dl> 
 
<dd> <pre>void
usage_example(cmark_node *root) {
    cmark_event_type ev_type;
    cmark_iter *iter = cmark_iter_new(root);
    while ((ev_type = cmark_iter_next(iter)) != CMARK_EVENT_DONE) {
        cmark_node *cur = cmark_iter_get_node(iter);
        // Do something with `cur` and `ev_type`
    }
    cmark_iter_free(iter);
}
<i></i></pre> </dd>
</dl>
<p>Iterators will never return EXIT<i> events for leaf nodes, which</i> <i>are nodes of type:</i></p>
<dl> 
<dt>•</dt> 
<dd>CMARK_NODE_HTML_BLOCK</dd> 
<dt>•</dt> 
<dd>CMARK_NODE_THEMATIC_BREAK</dd> 
<dt>•</dt> 
<dd>CMARK_NODE_CODE_BLOCK</dd> 
<dt>•</dt> 
<dd>CMARK_NODE_TEXT</dd> 
<dt>•</dt> 
<dd>CMARK_NODE_SOFTBREAK</dd> 
<dt>•</dt> 
<dd>CMARK_NODE_LINEBREAK</dd> 
<dt>•</dt> 
<dd>CMARK_NODE_CODE</dd> 
<dt>•</dt> 
<dd>CMARK_NODE_HTML_INLINE</dd>
</dl>
<p>Nodes must only be modified after an EXIT<i> event, or an</i> <i>ENTER</i> event for leaf nodes.</p>

 <pre>typedef enum {
  CMARK_EVENT_NONE,
  CMARK_EVENT_DONE,
  CMARK_EVENT_ENTER,
  CMARK_EVENT_EXIT
} cmark_event_type;</pre> <pre><i></i></pre>

<p><i>cmark_iter *</i> <b>cmark_iter_new</b>(<i>cmark_node *root</i>)</p>

<p>Creates a new iterator starting at <i>root</i>. The current node and event type are undefined until <i>cmark_iter_next</i> is called for the first time. The memory allocated for the iterator should be released using <i>cmark_iter_free</i> when it is no longer needed.</p>

<p><i>void</i> <b>cmark_iter_free</b>(<i>cmark_iter *iter</i>)</p>

<p>Frees the memory allocated for an iterator.</p>

<p><i>cmark_event_type</i> <b>cmark_iter_next</b>(<i>cmark_iter *iter</i>)</p>

<p>Advances to the next node and returns the event type (CMARK_EVENT_ENTER<i>, CMARK_EVENT_EXIT</i> or CMARK_EVENT_DONE<i>).</i></p>

<p><i>cmark_node *</i> <b>cmark_iter_get_node</b>(<i>cmark_iter *iter</i>)</p>

<p>Returns the current node.</p>

<p><i>cmark_event_type</i> <b>cmark_iter_get_event_type</b>(<i>cmark_iter *iter</i>)</p>

<p>Returns the current event type.</p>

<p><i>cmark_node *</i> <b>cmark_iter_get_root</b>(<i>cmark_iter *iter</i>)</p>

<p>Returns the root node.</p>

<p><i>void</i> <b>cmark_iter_reset</b>(<i>cmark_iter *iter</i>, <i>cmark_node *current</i>, <i>cmark_event_type event_type</i>)</p>

<p>Resets the iterator so that the current node is <i>current</i> and the event type is <i>event_type</i>. The new current node must be a descendant of the root node or the root node itself.</p>
 <h3>Accessors</h3>
<p><i>void *</i> <b>cmark_node_get_user_data</b>(<i>cmark_node *node</i>)</p>

<p>Returns the user data of <i>node</i>.</p>

<p><i>int</i> <b>cmark_node_set_user_data</b>(<i>cmark_node *node</i>, <i>void *user_data</i>)</p>

<p>Sets arbitrary user data for <i>node</i>. Returns 1 on success, 0 on failure.</p>

<p><i>cmark_node_type</i> <b>cmark_node_get_type</b>(<i>cmark_node *node</i>)</p>

<p>Returns the type of <i>node</i>, or CMARK_NODE_NONE<i> on error.</i></p>

<p><i>const char *</i> <b>cmark_node_get_type_string</b>(<i>cmark_node *node</i>)</p>

<p>Like <i>cmark_node_get_type</i>, but returns a string representation of the type, or &quot;&lt;unknown&gt;&quot;<i>.</i></p>

<p><i>const char *</i> <b>cmark_node_get_literal</b>(<i>cmark_node *node</i>)</p>

<p>Returns the string contents of <i>node</i>, or an empty string if none is set. Returns NULL if called on a node that does not have string content.</p>

<p><i>int</i> <b>cmark_node_set_literal</b>(<i>cmark_node *node</i>, <i>const char *content</i>)</p>

<p>Sets the string contents of <i>node</i>. Returns 1 on success, 0 on failure.</p>

<p><i>int</i> <b>cmark_node_get_heading_level</b>(<i>cmark_node *node</i>)</p>

<p>Returns the heading level of <i>node</i>, or 0 if <i>node</i> is not a heading.</p>

<p><i>int</i> <b>cmark_node_set_heading_level</b>(<i>cmark_node *node</i>, <i>int level</i>)</p>

<p>Sets the heading level of <i>node</i>, returning 1 on success and 0 on error.</p>

<p><i>cmark_list_type</i> <b>cmark_node_get_list_type</b>(<i>cmark_node *node</i>)</p>

<p>Returns the list type of <i>node</i>, or CMARK_NO_LIST<i> if</i> <i></i><i>node</i><i> is not a list.</i></p>

<p><i>int</i> <b>cmark_node_set_list_type</b>(<i>cmark_node *node</i>, <i>cmark_list_type type</i>)</p>

<p>Sets the list type of <i>node</i>, returning 1 on success and 0 on error.</p>

<p><i>cmark_delim_type</i> <b>cmark_node_get_list_delim</b>(<i>cmark_node *node</i>)</p>

<p>Returns the list delimiter type of <i>node</i>, or CMARK_NO_DELIM<i> if </i><i>node</i><i> is not a list.</i></p>

<p><i>int</i> <b>cmark_node_set_list_delim</b>(<i>cmark_node *node</i>, <i>cmark_delim_type delim</i>)</p>

<p>Sets the list delimiter type of <i>node</i>, returning 1 on success and 0 on error.</p>

<p><i>int</i> <b>cmark_node_get_list_start</b>(<i>cmark_node *node</i>)</p>

<p>Returns starting number of <i>node</i>, if it is an ordered list, otherwise 0.</p>

<p><i>int</i> <b>cmark_node_set_list_start</b>(<i>cmark_node *node</i>, <i>int start</i>)</p>

<p>Sets starting number of <i>node</i>, if it is an ordered list. Returns 1 on success, 0 on failure.</p>

<p><i>int</i> <b>cmark_node_get_list_tight</b>(<i>cmark_node *node</i>)</p>

<p>Returns 1 if <i>node</i> is a tight list, 0 otherwise.</p>

<p><i>int</i> <b>cmark_node_set_list_tight</b>(<i>cmark_node *node</i>, <i>int tight</i>)</p>

<p>Sets the &quot;tightness&quot; of a list. Returns 1 on success, 0 on failure.</p>

<p><i>const char *</i> <b>cmark_node_get_fence_info</b>(<i>cmark_node *node</i>)</p>

<p>Returns the info string from a fenced code block.</p>

<p><i>int</i> <b>cmark_node_set_fence_info</b>(<i>cmark_node *node</i>, <i>const char *info</i>)</p>

<p>Sets the info string in a fenced code block, returning 1 on success and 0 on failure.</p>

<p><i>const char *</i> <b>cmark_node_get_url</b>(<i>cmark_node *node</i>)</p>

<p>Returns the URL of a link or image <i>node</i>, or an empty string if no URL is set. Returns NULL if called on a node that is not a link or image.</p>

<p><i>int</i> <b>cmark_node_set_url</b>(<i>cmark_node *node</i>, <i>const char *url</i>)</p>

<p>Sets the URL of a link or image <i>node</i>. Returns 1 on success, 0 on failure.</p>

<p><i>const char *</i> <b>cmark_node_get_title</b>(<i>cmark_node *node</i>)</p>

<p>Returns the title of a link or image <i>node</i>, or an empty string if no title is set. Returns NULL if called on a node that is not a link or image.</p>

<p><i>int</i> <b>cmark_node_set_title</b>(<i>cmark_node *node</i>, <i>const char *title</i>)</p>

<p>Sets the title of a link or image <i>node</i>. Returns 1 on success, 0 on failure.</p>

<p><i>const char *</i> <b>cmark_node_get_on_enter</b>(<i>cmark_node *node</i>)</p>

<p>Returns the literal &quot;on enter&quot; text for a custom <i>node</i>, or an empty string if no on_enter is set. Returns NULL if called on a non-custom node.</p>

<p><i>int</i> <b>cmark_node_set_on_enter</b>(<i>cmark_node *node</i>, <i>const char *on_enter</i>)</p>

<p>Sets the literal text to render &quot;on enter&quot; for a custom <i>node</i>. Any children of the node will be rendered after this text. Returns 1 on success 0 on failure.</p>

<p><i>const char *</i> <b>cmark_node_get_on_exit</b>(<i>cmark_node *node</i>)</p>

<p>Returns the literal &quot;on exit&quot; text for a custom <i>node</i>, or an empty string if no on_exit is set. Returns NULL if called on a non-custom node.</p>

<p><i>int</i> <b>cmark_node_set_on_exit</b>(<i>cmark_node *node</i>, <i>const char *on_exit</i>)</p>

<p>Sets the literal text to render &quot;on exit&quot; for a custom <i>node</i>. Any children of the node will be rendered before this text. Returns 1 on success 0 on failure.</p>

<p><i>int</i> <b>cmark_node_get_start_line</b>(<i>cmark_node *node</i>)</p>

<p>Returns the line on which <i>node</i> begins.</p>

<p><i>int</i> <b>cmark_node_get_start_column</b>(<i>cmark_node *node</i>)</p>

<p>Returns the column at which <i>node</i> begins.</p>

<p><i>int</i> <b>cmark_node_get_end_line</b>(<i>cmark_node *node</i>)</p>

<p>Returns the line on which <i>node</i> ends.</p>

<p><i>int</i> <b>cmark_node_get_end_column</b>(<i>cmark_node *node</i>)</p>

<p>Returns the column at which <i>node</i> ends.</p>
 <h3>Tree Manipulation</h3>
<p><i>void</i> <b>cmark_node_unlink</b>(<i>cmark_node *node</i>)</p>

<p>Unlinks a <i>node</i>, removing it from the tree, but not freeing its memory. (Use <i>cmark_node_free</i> for that.)</p>

<p><i>int</i> <b>cmark_node_insert_before</b>(<i>cmark_node *node</i>, <i>cmark_node *sibling</i>)</p>

<p>Inserts <i>sibling</i> before <i>node</i>. Returns 1 on success, 0 on failure.</p>

<p><i>int</i> <b>cmark_node_insert_after</b>(<i>cmark_node *node</i>, <i>cmark_node *sibling</i>)</p>

<p>Inserts <i>sibling</i> after <i>node</i>. Returns 1 on success, 0 on failure.</p>

<p><i>int</i> <b>cmark_node_replace</b>(<i>cmark_node *oldnode</i>, <i>cmark_node *newnode</i>)</p>

<p>Replaces <i>oldnode</i> with <i>newnode</i> and unlinks <i>oldnode</i> (but does not free its memory). Returns 1 on success, 0 on failure.</p>

<p><i>int</i> <b>cmark_node_prepend_child</b>(<i>cmark_node *node</i>, <i>cmark_node *child</i>)</p>

<p>Adds <i>child</i> to the beginning of the children of <i>node</i>. Returns 1 on success, 0 on failure.</p>

<p><i>int</i> <b>cmark_node_append_child</b>(<i>cmark_node *node</i>, <i>cmark_node *child</i>)</p>

<p>Adds <i>child</i> to the end of the children of <i>node</i>. Returns 1 on success, 0 on failure.</p>

<p><i>void</i> <b>cmark_consolidate_text_nodes</b>(<i>cmark_node *root</i>)</p>

<p>Consolidates adjacent text nodes.</p>
 <h3>Parsing</h3>
<p>Simple interface:</p>
<dl> 
 
<dd> <pre>cmark_node *document = cmark_parse_document(&quot;Hello *world*&quot;, 13,
                                            CMARK_OPT_DEFAULT);
<i></i></pre> </dd>
</dl>
<p>Streaming interface:</p>
<dl> 
 
<dd> <pre>cmark_parser *parser = cmark_parser_new(CMARK_OPT_DEFAULT);
FILE *fp = fopen(&quot;myfile.md&quot;, &quot;rb&quot;);
while ((bytes = fread(buffer, 1, sizeof(buffer), fp)) &gt; 0) {
    cmark_parser_feed(parser, buffer, bytes);
    if (bytes &lt; sizeof(buffer)) {
        break;
    }
}
document = cmark_parser_finish(parser);
cmark_parser_free(parser);
<i></i></pre>  </dd>
</dl>
<p><i>cmark_parser *</i> <b>cmark_parser_new</b>(<i>int options</i>)</p>

<p>Creates a new parser object.</p>

<p><i>cmark_parser *</i> <b>cmark_parser_new_with_mem</b>(<i>int options</i>, <i>cmark_mem *mem</i>)</p>

<p>Creates a new parser object with the given memory allocator</p>

<p><i>void</i> <b>cmark_parser_free</b>(<i>cmark_parser *parser</i>)</p>

<p>Frees memory allocated for a parser object.</p>

<p><i>void</i> <b>cmark_parser_feed</b>(<i>cmark_parser *parser</i>, <i>const char *buffer</i>, <i>size_t len</i>)</p>

<p>Feeds a string of length <i>len</i> to <i>parser</i>.</p>

<p><i>cmark_node *</i> <b>cmark_parser_finish</b>(<i>cmark_parser *parser</i>)</p>

<p>Finish parsing and return a pointer to a tree of nodes.</p>

<p><i>cmark_node *</i> <b>cmark_parse_document</b>(<i>const char *buffer</i>, <i>size_t len</i>, <i>int options</i>)</p>

<p>Parse a CommonMark document in <i>buffer</i> of length <i>len</i>. Returns a pointer to a tree of nodes. The memory allocated for the node tree should be released using <i>cmark_node_free</i> when it is no longer needed.</p>

<p><i>cmark_node *</i> <b>cmark_parse_file</b>(<i>FILE *f</i>, <i>int options</i>)</p>

<p>Parse a CommonMark document in file <i>f</i>, returning a pointer to a tree of nodes. The memory allocated for the node tree should be released using <i>cmark_node_free</i> when it is no longer needed.</p>
 <h3>Rendering</h3>
<p><i>char *</i> <b>cmark_render_xml</b>(<i>cmark_node *root</i>, <i>int options</i>)</p>

<p>Render a <i>node</i> tree as XML. It is the caller's responsibility to free the returned buffer.</p>

<p><i>char *</i> <b>cmark_render_html</b>(<i>cmark_node *root</i>, <i>int options</i>)</p>

<p>Render a <i>node</i> tree as an HTML fragment. It is up to the user to add an appropriate header and footer. It is the caller's responsibility to free the returned buffer.</p>

<p><i>char *</i> <b>cmark_render_man</b>(<i>cmark_node *root</i>, <i>int options</i>, <i>int width</i>)</p>

<p>Render a <i>node</i> tree as a groff man page, without the header. It is the caller's responsibility to free the returned buffer.</p>

<p><i>char *</i> <b>cmark_render_commonmark</b>(<i>cmark_node *root</i>, <i>int options</i>, <i>int width</i>)</p>

<p>Render a <i>node</i> tree as a commonmark document. It is the caller's responsibility to free the returned buffer.</p>

<p><i>char *</i> <b>cmark_render_latex</b>(<i>cmark_node *root</i>, <i>int options</i>, <i>int width</i>)</p>

<p>Render a <i>node</i> tree as a LaTeX document. It is the caller's responsibility to free the returned buffer.</p>
 <h3>Options</h3>
 <pre>#define CMARK_OPT_DEFAULT 0</pre> <pre><i></i></pre>

<p>Default options.</p>
 <h3>Options affecting rendering</h3>
 <pre>#define CMARK_OPT_SOURCEPOS (1 &lt;&lt; 1)</pre> <pre><i></i></pre>

<p>Include a data-sourcepos<i> attribute on all block elements.</i></p>

 <pre>#define CMARK_OPT_HARDBREAKS (1 &lt;&lt; 2)</pre> <pre><i></i></pre>

<p>Render softbreak<i> elements as hard line breaks.</i></p>

 <pre>#define CMARK_OPT_SAFE (1 &lt;&lt; 3)</pre> <pre><i></i></pre>

<p>CMARK_OPT_SAFE<i> is defined here for API compatibility, but it no</i> <i>longer has any effect. &quot;Safe&quot; mode is now the default: set</i> <i>CMARK_OPT_UNSAFE</i> to disable it.</p>

 <pre>#define CMARK_OPT_UNSAFE (1 &lt;&lt; 17)</pre> <pre><i></i></pre>

<p>Render raw HTML and unsafe links (javascript:<i>,</i> <i>vbscript:</i>, file:<i>, and data:</i>, except for image/png<i>, image/gif</i>, image/jpeg<i>, or</i> <i>image/webp</i> mime types). By default, raw HTML is replaced by a placeholder HTML comment. Unsafe links are replaced by empty strings.</p>

 <pre>#define CMARK_OPT_NOBREAKS (1 &lt;&lt; 4)</pre> <pre><i></i></pre>

<p>Render softbreak<i> elements as spaces.</i></p>
 <h3>Options affecting parsing</h3>
 <pre>#define CMARK_OPT_NORMALIZE (1 &lt;&lt; 8)</pre> <pre><i></i></pre>

<p>Legacy option (no effect).</p>

 <pre>#define CMARK_OPT_VALIDATE_UTF8 (1 &lt;&lt; 9)</pre> <pre><i></i></pre>

<p>Validate UTF-8 in the input before parsing, replacing illegal sequences with the replacement character U+FFFD.</p>

 <pre>#define CMARK_OPT_SMART (1 &lt;&lt; 10)</pre> <pre><i></i></pre>

<p>Convert straight quotes to curly, --- to em dashes, -- to en dashes.</p>
 <h3>Version information</h3>
<p><i>int</i> <b>cmark_version</b>(<i>void</i>)</p>

<p>The library version as integer for runtime checks. Also available as macro CMARK_VERSION for compile time checks.</p>
<dl> 
<dt>•</dt> 
<dd>Bits 16-23 contain the major version.</dd> 
<dt>•</dt> 
<dd>Bits 8-15 contain the minor version.</dd> 
<dt>•</dt> 
<dd>Bits 0-7 contain the patchlevel.</dd>
</dl>
<p>In hexadecimal format, the number 0x010203 represents version 1.2.3.</p>

<p><i>const char *</i> <b>cmark_version_string</b>(<i>void</i>)</p>

<p>The library version string for runtime checks. Also available as macro CMARK_VERSION_STRING for compile time checks.</p>
 <h2>AUTHORS</h2>
<p>John MacFarlane, Vicent Marti, Kārlis Gaņģis, Nick Wellnhofer.</p>
