---

title: "argz_create_sep(3)"
name: "argz_create_sep"
section: "3"
letter: "a"
url: "/docs/linux/man/3-argz_create_sep/"
description: "argz_add, argz_add_sep, argz_append, argz_count, argz_create, argz_create_sep, argz_delete, argz_extract, argz_insert, argz_next, argz_replace, argz_stringify – functions to handle an argz list"
---

<p>argz_add, argz_add_sep, argz_append, argz_count, argz_create, argz_create_sep, argz_delete, argz_extract, argz_insert, argz_next, argz_replace, argz_stringify – functions to handle an argz list</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;argz.h&gt;
error_t argz_add(char **restrict argz, size_t *restrict argz_len,
                const char *restrict str);
error_t argz_add_sep(char **restrict argz, size_t *restrict argz_len,
                const char *restrict str, int delim);
error_t argz_append(char **restrict argz, size_t *restrict argz_len,
                const char *restrict buf, size_t buf_len);
size_t argz_count(const char *argz, size_t argz_len);
error_t argz_create(char *const argv[], char **restrict argz,
                size_t *restrict argz_len);
error_t argz_create_sep(const char *restrict str, int sep,
                char **restrict argz, size_t *restrict argz_len);
void argz_delete(char **restrict argz, size_t *restrict argz_len,
                char *restrict entry);
void argz_extract(const char *restrict argz, size_t argz_len,
                char **restrict argv);
error_t argz_insert(char **restrict argz, size_t *restrict argz_len,
                char *restrict before, const char *restrict entry);
char *argz_next(const char *restrict argz, size_t argz_len,
                const char *restrict entry);
error_t argz_replace(char **restrict argz, size_t *restrict argz_len,
                const char *restrict str, const char *restrict with,
                unsigned int *restrict replace_count);
void argz_stringify(char *argz, size_t len, int sep);</code></pre><h2>DESCRIPTION</h2>
<p>These functions are glibc-specific.</p>
<p>An argz vector is a pointer to a character buffer together with a length. The intended interpretation of the character buffer is an array of strings, where the strings are separated by null bytes ('\0'). If the length is nonzero, the last byte of the buffer must be a null byte.</p>
<p>These functions are for handling argz vectors. The pair (NULL,0) is an argz vector, and, conversely, argz vectors of length 0 must have null pointer. Allocation of nonempty argz vectors is done using <b><a href="/docs/linux/man/3-malloc/">malloc</a></b>(3), so that <b><a href="/docs/linux/man/3-free/">free</a></b>(3) can be used to dispose of them again.</p>
<p><b>argz_add</b>() adds the string <i>str</i> at the end of the array <i>*argz</i>, and updates <i>*argz</i> and <i>*argz_len</i>.</p>
<p><b>argz_add_sep</b>() is similar, but splits the string <i>str</i> into substrings separated by the delimiter <i>delim</i>. For example, one might use this on a UNIX search path with delimiter ':'.</p>
<p><b>argz_append</b>() appends the argz vector (<i>buf</i>, <i>buf_len</i>) after (<i>*argz</i>, <i>*argz_len</i>) and updates <i>*argz</i> and <i>*argz_len</i>. (Thus, <i>*argz_len</i> will be increased by <i>buf_len</i>.)</p>
<p><b>argz_count</b>() counts the number of strings, that is, the number of null bytes ('\0'), in (<i>argz</i>, <i>argz_len</i>).</p>
<p><b>argz_create</b>() converts a UNIX-style argument vector <i>argv</i>, terminated by <i>(char *) 0</i>, into an argz vector (<i>*argz</i>, <i>*argz_len</i>).</p>
<p><b>argz_create_sep</b>() converts the null-terminated string <i>str</i> into an argz vector (<i>*argz</i>, <i>*argz_len</i>) by breaking it up at every occurrence of the separator <i>sep</i>.</p>
<p><b>argz_delete</b>() removes the substring pointed to by <i>entry</i> from the argz vector (<i>*argz</i>, <i>*argz_len</i>) and updates <i>*argz</i> and <i>*argz_len</i>.</p>
<p><b>argz_extract</b>() is the opposite of <b>argz_create</b>(). It takes the argz vector (<i>argz</i>, <i>argz_len</i>) and fills the array starting at <i>argv</i> with pointers to the substrings, and a final NULL, making a UNIX-style argv vector. The array <i>argv</i> must have room for <i>argz_count</i>(<i>argz</i>, <i>argz_len</i>) + 1 pointers.</p>
<p><b>argz_insert</b>() is the opposite of <b>argz_delete</b>(). It inserts the argument <i>entry</i> at position <i>before</i> into the argz vector (<i>*argz</i>, <i>*argz_len</i>) and updates <i>*argz</i> and <i>*argz_len</i>. If <i>before</i> is NULL, then <i>entry</i> will inserted at the end.</p>
<p><b>argz_next</b>() is a function to step through the argz vector. If <i>entry</i> is NULL, the first entry is returned. Otherwise, the entry following is returned. It returns NULL if there is no following entry.</p>
<p><b>argz_replace</b>() replaces each occurrence of <i>str</i> with <i>with</i>, reallocating argz as necessary. If <i>replace_count</i> is non-NULL, <i>*replace_count</i> will be incremented by the number of replacements.</p>
<p><b>argz_stringify</b>() is the opposite of <b>argz_create_sep</b>(). It transforms the argz vector into a normal string by replacing all null bytes ('\0') except the last by <i>sep</i>.</p> <h2>RETURN VALUE</h2>
<p>All argz functions that do memory allocation have a return type of <i>error_t</i> (an integer type), and return 0 for success, and <b>ENOMEM</b> if an allocation error occurs.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>argz_add (), argz_add_sep (), argz_append (), argz_count (), argz_create (), argz_create_sep (), argz_delete (), argz_extract (), argz_insert (), argz_next (), argz_replace (), argz_stringify ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>GNU.</p> <h2>BUGS</h2>
<p>Argz vectors without a terminating null byte may lead to Segmentation Faults.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-envz_add/">envz_add</a></b>(3)</p>
