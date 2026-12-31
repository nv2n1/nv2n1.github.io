---
title: "wl_list(3)"
name: "wl_list"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wl_list/"
description: "wl_list – Doubly-linked list."
---

<p>wl_list – Doubly-linked list.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wayland-util.h&gt;</code></pre><h3>Public Member Functions</h3><pre><code>void wl_list_init (struct wl_list *list)
void wl_list_insert (struct wl_list *list, struct wl_list *elm)
void wl_list_remove (struct wl_list *elm)
int wl_list_length (const struct wl_list *list)
int wl_list_empty (const struct wl_list *list)
void wl_list_insert_list (struct wl_list *list, struct wl_list *other)</code></pre><h3>Data Fields</h3><p>struct wl_list * prev struct wl_list * next</p><h3>Related Symbols</h3><pre><code>(Note that these are not member symbols.)
#define wl_list_for_each(pos, head, member)
#define wl_list_for_each_safe(pos, tmp, head, member)
#define wl_list_for_each_reverse(pos, head, member)
#define wl_list_for_each_reverse_safe(pos, tmp, head, member)</code></pre><h2>Detailed Description</h2>
<p>Doubly-linked list.</p>
<p>On its own, an instance of struct <b>wl_list</b><b> represents the sentinel head of a doubly-linked list, and must be initialized using </b><b>wl_list_init()</b><b>. When empty, the list head's </b><b>next</b><b> and </b><b>prev</b><b> members point to the list head itself, otherwise </b><b>next</b><b> references the first element in the list, and </b><b>prev</b><b> refers to the last element in the list.</b></p>

<p>Use the struct <b>wl_list</b><b> type to represent both the list head and the links between elements within the list. Use </b><b>wl_list_empty()</b><b> to determine if the list is empty in O(1).</b></p>

<p>All elements in the list must be of the same type. The element type must have a struct <b>wl_list</b><b> member, often named </b>link<b> by convention. Prior to insertion, there is no need to initialize an element's </b>link<b> - invoking </b><b>wl_list_init()</b><b> on an individual list element's </b>struct <b>wl_list</b><b> member is unnecessary if the very next operation is </b><b>wl_list_insert()</b><b>. However, a common idiom is to initialize an element's </b>link<b> prior to removal - ensure safety by invoking </b><b>wl_list_init()</b><b> before </b><b>wl_list_remove()</b><b>.</b></p>

<p>Consider a list reference struct <b>wl_list</b> foo_list<b>, an element type as </b>struct element<b>, and an element's link member as </b>struct <b>wl_list</b> link<b>.</b></p>

<p>The following code initializes a list and adds three elements to it.</p>

<pre>struct wl_list foo_list;
struct element {
        int foo;
        struct wl_list link;
};
struct element e1, e2, e3;
wl_list_init(&amp;foo_list);
wl_list_insert(&amp;foo_list, &amp;e1.link);   // e1 is the first element
wl_list_insert(&amp;foo_list, &amp;e2.link);   // e2 is now the first element
wl_list_insert(&amp;e2.link, &amp;e3.link); // insert e3 after e2</pre>
<p>The list now looks like <i>[e2, e3, e1]</i>.</p>

<p>The <b>wl_list</b><b> API provides some iterator macros. For example, to iterate a list in ascending order:</b></p>

<pre>struct element *e;
wl_list_for_each(e, foo_list, link) {
        do_something_with_element(e);
}</pre>
<p>See the documentation of each iterator for details.</p>
<p><b>See also</b></p>
<p>http://git.kernel.org/cgit/linux/kernel/git/torvalds/linux.git/tree/include/linux/list.h</p> <h2>Member Function Documentation</h2> <h3>int wl_list_empty (const struct <b>wl_list</b> * list)</h3>
<p>Determines if the list is empty.</p>

<p><b>Parameters</b></p>
<p><i>list</i> List whose emptiness is to be determined</p>
<p><b>Returns</b></p>
<p>1 if empty, or 0 if not empty</p> <h3>void wl_list_init (struct <b>wl_list</b> * list)</h3>
<p>Initializes the list.</p>

<p><b>Parameters</b></p>
<p><i>list</i> List to initialize</p> <h3>void wl_list_insert (struct <b>wl_list</b> * list, struct <b>wl_list</b> * elm)</h3>
<p>Inserts an element into the list, after the element represented by list. When list is a reference to the list itself (the head), set the containing struct of elm as the first element in the list.</p>

<p><b>Note</b></p>
<p>If elm is already part of a list, inserting it again will lead to list corruption.</p>
<p><b>Parameters</b></p>
<p><i>list</i> List element after which the new element is inserted
<br/>
<i>elm</i> Link of the containing struct to insert into the list</p> <h3>void wl_list_insert_list (struct <b>wl_list</b> * list, struct <b>wl_list</b> * other)</h3>
<p>Inserts all of the elements of one list into another, after the element represented by list.</p>

<p><b>Note</b></p>
<p>This leaves other in an invalid state.</p>
<p><b>Parameters</b></p>
<p><i>list</i> List element after which the other list elements will be inserted
<br/>
<i>other</i> List of elements to insert</p> <h3>int wl_list_length (const struct <b>wl_list</b> * list)</h3>
<p>Determines the length of the list.</p>

<p><b>Note</b></p>
<p>This is an O(n) operation.</p>
<p><b>Parameters</b></p>
<p><i>list</i> List whose length is to be determined</p>
<p><b>Returns</b></p>
<p>Number of elements in the list</p> <h3>void wl_list_remove (struct <b>wl_list</b> * elm)</h3>
<p>Removes an element from the list.</p>

<p><b>Note</b></p>
<p>This operation leaves elm in an invalid state.</p>
<p><b>Parameters</b></p>
<p><i>elm</i> Link of the containing struct to remove from the list</p> <h2>Friends And Related Symbol Documentation</h2> <h3>#define wl_list_for_each( pos, head, member) [related]</h3>
<p><b>Value:</b></p>
<pre>        for (pos = wl_container_of((head)-&gt;next, pos, member);  \
             &amp;pos-&gt;member != (head);                                    \
             pos = wl_container_of(pos-&gt;member.next, pos, member))</pre>

<p>Iterates over a list.</p>

<p>This macro expresses a for-each iterator for <b>wl_list</b>. Given a list and <b>wl_list</b> link member name (often named link by convention), this macro assigns each element in the list to pos, which can then be referenced in a trailing code block. For example, given a <b>wl_list</b> of struct message elements:</p>

<pre>struct message {
        char *contents;
        wl_list link;
};
struct wl_list *message_list;
// Assume message_list now &quot;contains&quot; many messages
struct message *m;
wl_list_for_each(m, message_list, link) {
        do_something_with_message(m);
}</pre>
<p><b>Parameters</b></p>
<p><i>pos</i> Cursor that each list element will be assigned to
<br/>
<i>head</i> Head of the list to iterate over
<br/>
<i>member</i> Name of the link member within the element struct</p> <h3>#define wl_list_for_each_reverse( pos, head, member) [related]</h3>
<p><b>Value:</b></p>
<pre>        for (pos = wl_container_of((head)-&gt;prev, pos, member);  \
             &amp;pos-&gt;member != (head);                                    \
             pos = wl_container_of(pos-&gt;member.prev, pos, member))</pre>

<p>Iterates backwards over a list.</p>

<p><b>See also</b></p>
<p><b>wl_list_for_each()</b></p>
<p><b>Parameters</b></p>
<p><i>pos</i> Cursor that each list element will be assigned to
<br/>
<i>head</i> Head of the list to iterate over
<br/>
<i>member</i> Name of the link member within the element struct</p> <h3>#define wl_list_for_each_reverse_safe( pos, tmp, head, member) [related]</h3>
<p><b>Value:</b></p>
<pre>        for (pos = wl_container_of((head)-&gt;prev, pos, member),  \
             tmp = wl_container_of((pos)-&gt;member.prev, tmp, member);    \
             &amp;pos-&gt;member != (head);                                    \
             pos = tmp,                                                 \
             tmp = wl_container_of(pos-&gt;member.prev, tmp, member))</pre>

<p>Iterates backwards over a list, safe against removal of the list element.</p>

<p><b>Note</b></p>
<p>Only removal of the current element, pos, is safe. Removing any other element during traversal may lead to a loop malfunction.</p>
<p><b>See also</b></p>
<p><b>wl_list_for_each()</b></p>
<p><b>Parameters</b></p>
<p><i>pos</i> Cursor that each list element will be assigned to
<br/>
<i>tmp</i> Temporary pointer of the same type as pos
<br/>
<i>head</i> Head of the list to iterate over
<br/>
<i>member</i> Name of the link member within the element struct</p> <h3>#define wl_list_for_each_safe( pos, tmp, head, member) [related]</h3>
<p><b>Value:</b></p>
<pre>        for (pos = wl_container_of((head)-&gt;next, pos, member),          \
             tmp = wl_container_of((pos)-&gt;member.next, tmp, member);    \
             &amp;pos-&gt;member != (head);                                    \
             pos = tmp,                                                 \
             tmp = wl_container_of(pos-&gt;member.next, tmp, member))</pre>

<p>Iterates over a list, safe against removal of the list element.</p>

<p><b>Note</b></p>
<p>Only removal of the current element, pos, is safe. Removing any other element during traversal may lead to a loop malfunction.</p>
<p><b>See also</b></p>
<p><b>wl_list_for_each()</b></p>
<p><b>Parameters</b></p>
<p><i>pos</i> Cursor that each list element will be assigned to
<br/>
<i>tmp</i> Temporary pointer of the same type as pos
<br/>
<i>head</i> Head of the list to iterate over
<br/>
<i>member</i> Name of the link member within the element struct</p> <h2>Field Documentation</h2> <h3>struct <b>wl_list</b>* wl_list::next</h3>
<p>Next list element</p> <h3>struct <b>wl_list</b>* wl_list::prev</h3>
<p>Previous list element</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for Wayland from the source code.</p>
