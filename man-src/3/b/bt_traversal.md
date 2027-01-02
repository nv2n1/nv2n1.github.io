---
title: "bt_traversal(3)"
name: "bt_traversal"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bt_traversal/"
description: "bt_traversal – AST traversal/query functions in btparse library"
---

<p>bt_traversal – AST traversal/query functions in btparse library</p> <h2>SYNOPSIS</h2>
<pre><code>   AST * bt_next_entry (AST * entry_list, 
                        AST * prev_entry)
   AST * bt_next_field  (AST * entry, AST * prev, char ** name)
   AST * bt_next_value  (AST * head, 
                         AST * prev,
                         bt_nodetype_t * nodetype,
                         char ** text)
   bt_metatype_t bt_entry_metatype (AST * entry)
   char * bt_entry_type (AST * entry)
   char * bt_entry_key   (AST * entry)
   char * bt_get_text   (AST * node)</code></pre><h2>DESCRIPTION</h2>
<p>The functions described here are all used to traverse and query the abstract-syntax trees (ASTs) returned by the input functions described in bt_input. The three &quot;bt_next&quot; functions (bt_next_entry(), bt_next_field(), and bt_next_value()) are used respectively to traverse a list of entries, the list of fields within a particular entry, and the list of simple values associated with a particular field. The other functions are just used to query various nodes in the tree for the useful information contained in them.</p> <h3>Traversal functions</h3>
<dl> 
<dt><b>bt_next_entry()</b></dt> 
<dd> <pre>   AST * bt_next_entry (AST * entry_list, 
                        AST * prev_entry)
    </pre> <p>Used to traverse the linked list of entries returned by bt_parse_file() (see bt_input). On the first call, you should supply &quot;NULL&quot; for &quot;prev_entry&quot;, and a pointer to the head of the list will be returned. On subsequent calls, pass the previous return value as &quot;prev_entry&quot;; the function returns the next entry in the list, or &quot;NULL&quot; if there are no more entries. Also returns &quot;NULL&quot; if either &quot;entry_list&quot; or &quot;prev_entry&quot; are improper.</p> <p>For example (ignoring error handling and variable declarations):</p>  <pre>   entries = bt_parse_file (filename, options, &amp;status);
   entry = NULL;
   while (entry = bt_next_entry (entries, entry))
   {
      /* process entry */
   }
    </pre> </dd> 
<dt><b>bt_next_field()</b></dt> 
<dd> <pre>   AST * bt_next_field  (AST * entry, AST * prev, char ** name)
    </pre> <p>Used to traverse the list of fields in a regular or macro definition entry. (You should call bt_entry_metatype() to determine if you have the right kind of entry before calling bt_next_field().) &quot;entry&quot; should be a pointer to the AST for a single entry, as returned by bt_parse_entry(), bt_parse_entry_s(), or bt_next_entry(). On the first call, supply &quot;NULL&quot; for &quot;prev&quot;; bt_next_field() will return a pointer to the first field in &quot;entry&quot;, or &quot;NULL&quot; if &quot;entry&quot; has no fields (for instance, if it's a comment or preamble entry). On subsequent calls, pass the previous return value as &quot;prev&quot;; bt_next_field() will keep returning pointers to field sub-ASTs as long as it makes sense. These pointers can then be passed to bt_next_value() or bt_get_text() to get the field's value.</p> <p>For example, the loop body in the previous example could be:</p>  <pre>   field = NULL;
   while (field = bt_next_field (entry, field, &amp;field_name))
   {
      /* process field */
   }
    </pre> </dd> 
<dt><b>bt_next_value()</b></dt> 
<dd> <pre>   AST * bt_next_value (AST * head, 
                        AST * prev,
                        bt_nodetype_t * nodetype,
                        char ** text)
    </pre> <p>Traverses the list of simple values that make up the value of a single field. (Recall that a simple value is either a quoted string, a macro invocation, or a number. A compound value is a list of these separated by '#' in the original input. Depending on the string post-processing options used when the data was parsed, the &quot;list of simple values&quot; nature of the original data may be preserved in the AST that you're traversing, in which case you'll need a bt_next_value() loop.</p> <p>bt_next_value() works much like bt_next_entry() and bt_next_field(): on the first call, you supply &quot;NULL&quot; for &quot;prev&quot;, and on subsequent calls you supply the previous return value. Returns &quot;NULL&quot; when there are no more simple values to return. Also sets *nodetype and *text to the corresponding information from the simple value node. *nodetype will be one of &quot;BTAST_STRING&quot;, &quot;BTAST_MACRO&quot;, or &quot;BTAST_NUMBER&quot;; *text will point to the same string as the AST node does (it is not copied for you), so don't mess with it.</p> <p>For example, the loop body in the bt_next_field() example could be replaced with:</p>  <pre>   value = NULL;
   while (value = bt_next_field (field, value, &amp;nodetype, &amp;text))
   {
      switch (nodetype)
      {
         case BTAST_STRING:    /* process the string */
         case BTAST_MACRO:     /* process the macro */
         case BTAST_NUMBER:    /* process the number */
      }
   }
    </pre> <p>See also &quot;bt_get_text&quot;.</p> </dd>
</dl> <h3>Query functions</h3>
<dl> 
<dt><b>bt_entry_metatype()</b></dt> 
<dd> <pre>   bt_metatype_t bt_entry_metatype (AST * entry)
    </pre> <p>Returns the metatype of an entry. (Recall that the <i>metatype</i> is an enumerated type whose values are derived from the specific type of an entry; for instance, an @comment entry has type &quot;comment&quot; and metatype &quot;BTE_COMMENT&quot;. The type-metatype relationship is similarly obvious for &quot;BTE_PREAMBLE&quot;; &quot;BTE_MACRODEF&quot; corresponds to @string entries; and &quot;BTE_REGULAR&quot; corresponds to any other type.)</p> <p>Returns &quot;BTE_UNKNOWN&quot; if &quot;entry&quot; is invalid (i.e., &quot;NULL&quot; or not a pointer to an entry AST).</p> </dd> 
<dt><b>bt_entry_type()</b></dt> 
<dd> <pre>   char * bt_entry_type (AST * entry)
    </pre> <p>Returns the type of an entry. Recall that the type is the name that appears after the '@' character in the original input. Returns &quot;NULL&quot; if &quot;entry&quot; is invalid (i.e., &quot;NULL&quot; or not a pointer to an entry AST).</p> </dd> 
<dt><b>bt_entry_key()</b></dt> 
<dd> <pre>   char * bt_entry_key (AST * entry)
    </pre> <p>Returns the citation key of a regular entry. (The citation key is the name that appears after the entry-open delimiter in a regular entry.) Returns &quot;NULL&quot; if &quot;entry&quot; is invalid (i.e., &quot;NULL&quot; or not a pointer to the AST for a regular entry).</p> </dd> 
<dt><b>bt_get_text()</b></dt> 
<dd> <pre>   char * bt_get_text (AST * node)
    </pre> <p>Performs all string post-processing (macro expansion, concatenation of simple values, and whitespace collapsing) of a compound value and returns the string that results. Can be called either on a field for a regular or macro definition entry (as returned by bt_next_field()), or on a comment or preamble entry. Returns &quot;NULL&quot; if called on an invalid AST node.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>btparse, bt_input, bt_postprocess</p> <h2>AUTHOR</h2>
<p>Greg Ward &lt;gward@python.net&gt;</p>
