---
title: "libwget-list(3)"
name: "libwget-list"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libwget-list/"
description: "libwget-list – Circular doubly linked list"
---

<p>libwget-list – Circular doubly linked list</p> <h2>SYNOPSIS</h2>
<h3>Data Structures</h3><p>struct wget_list_st</p><h3>Typedefs</h3><pre><code>typedef struct wget_list_st wget_list</code></pre><h3>Functions</h3><pre><code>void * wget_list_append (wget_list **list, const void *data, size_t size)
void * wget_list_prepend (wget_list **list, const void *data, size_t size)
void wget_list_remove (wget_list **list, void *elem)
void * wget_list_getfirst (const wget_list *list)
void * wget_list_getlast (const wget_list *list)
void * wget_list_getnext (const void *elem)
int wget_list_browse (const wget_list *list, wget_list_browse_fn *browse, void *context)
void wget_list_free (wget_list **list)</code></pre><h2>Detailed Description</h2>
<p>Circular doubly linked lists provide fast insertion, removal and iteration in either direction.</p>

<p>Each element has pointers to the next and the previous element. <br/> Iteration can be done by calling the <b>wget_list_browse()</b> function, so the list structure doesn't need to be exposed.</p>

<p>This datatype is used by the Wget2 tool to implement the job queue (append and remove).</p>

<p>See <b>wget_list_append()</b> for an example on how to use lists.</p> <h2>Typedef Documentation</h2> <h3>typedef struct <b>wget_list_st</b> <b>wget_list</b></h3>
<p>Type for double linked lists and list entries.</p> <h2>Function Documentation</h2> <h3>void * wget_list_append (<b>wget_list</b> ** list, const void * data, size_t size)</h3>
<p><b>Parameters</b></p>
<p><i>list</i> Pointer to Pointer to a circular doubly linked list
<br/>
<i>data</i> Pointer to data to be inserted
<br/>
<i>size</i> Size of data in bytes</p>
<p><b>Returns</b></p>
<p>Pointer to the new element or NULL if memory allocation failed</p>
<p>Append an element to the end of the list. <br/> size bytes at data will be copied and appended to the list.</p>

<p>A pointer to the new element will be returned.</p>

<p><b>Note</b></p>
<p>The returned pointer must be freed by <b>wget_list_remove()</b> or implicitly by <b>wget_list_free()</b>.</p>
<p>Example:</p>

<pre>wget_list *list = NULL;
struct mystruct mydata1 = { .x = 1, .y = 25 };
struct mystruct mydata2 = { .x = 5, .y = 99 };
struct mystruct *data;
wget_list_append(&amp;list, &amp;mydata1, sizeof(mydata1)); // append mydata1 to list
wget_list_append(&amp;list, &amp;mydata2, sizeof(mydata2)); // append mydata2 to list
data = wget_list_getfirst(list);
printf(&quot;data=(%d,%d)\n&quot;, data-&gt;x, data-&gt;y); // prints 'data=(1,25)'
wget_list_remove(&amp;list, data);
data = wget_list_getfirst(list);
printf(&quot;data=(%d,%d)\n&quot;, data-&gt;x, data-&gt;y); // prints 'data=(5,99)'
wget_list_free(&amp;list);</pre> <h3>void * wget_list_prepend (<b>wget_list</b> ** list, const void * data, size_t size)</h3>
<p><b>Parameters</b></p>
<p><i>list</i> Pointer to Pointer to a circular doubly linked list
<br/>
<i>data</i> Pointer to data to be inserted
<br/>
<i>size</i> Size of data in bytes</p>
<p><b>Returns</b></p>
<p>Pointer to the new element or NULL if memory allocation failed</p>
<p>Insert an entry at the beginning of the list. size bytes at data will be copied and prepended to the list.</p>

<p>A pointer to the new element will be returned. It must be freed by <b>wget_list_remove()</b> or implicitly by <b>wget_list_free()</b>.</p> <h3>void wget_list_remove (<b>wget_list</b> ** list, void * elem)</h3>
<p><b>Parameters</b></p>
<p><i>list</i> Pointer to Pointer to a circular doubly linked list
<br/>
<i>elem</i> Pointer to a list element returned by <b>wget_list_append()</b> or <b>wget_list_prepend()</b></p>
<p>Remove an element from the list.</p> <h3>void * wget_list_getfirst (const <b>wget_list</b> * list)</h3>
<p><b>Parameters</b></p>
<p><i>list</i> Pointer to a circular doubly linked list</p>
<p><b>Returns</b></p>
<p>Pointer to the first element of the list or NULL if the list is empty</p>
<p>Get the first element of a list.</p> <h3>void * wget_list_getlast (const <b>wget_list</b> * list)</h3>
<p><b>Parameters</b></p>
<p><i>list</i> Pointer to a circular doubly linked list</p>
<p><b>Returns</b></p>
<p>Pointer to the last element of the list or NULL if the list is empty</p>
<p>Get the last element of a list.</p> <h3>void * wget_list_getnext (const void * elem)</h3>
<p><b>Parameters</b></p>
<p><i>elem</i> Pointer to an element of a linked list</p>
<p><b>Returns</b></p>
<p>Pointer to the next element of the list or NULL if the list is empty</p>
<p>Get the next element of a list.</p> <h3>int wget_list_browse (const <b>wget_list</b> * list, wget_list_browse_fn * browse, void * context)</h3>
<p><b>Parameters</b></p>
<p><i>list</i> Pointer to a circular doubly linked list
<br/>
<i>browse</i> Pointer to callback function which is called for every element in the list. If the callback functions returns a value not equal to zero, browsing is stopped and this value will be returned by wget_list_browse.
<br/>
<i>context</i> The context handle that will be passed to the callback function</p>
<p><b>Returns</b></p>
<p>The return value of the last call to the browse function or -1 if list is NULL (empty)</p>
<p>Iterate through all entries of the list and call the function browse for each.</p>

<pre>// assume that list contains C strings.
wget_list *list = NULL;
static int print_elem(void *context, const char *elem)
{
   printf(&quot;%s\n&quot;,elem);
   return 0;
}
void dump(WGET_LIST *list)
{
   wget_list_browse(list, (wget_list_browse_t)print_elem, NULL);
}</pre> <h3>void wget_list_free (<b>wget_list</b> ** list)</h3>
<p><b>Parameters</b></p>
<p><i>list</i> Pointer to Pointer to a circular doubly linked list</p>
<p>Freeing the list and it's entry.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for wget2 from the source code.</p>
