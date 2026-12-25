---

title: "cap_from_name(3)"
name: "cap_from_name"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cap_from_name/"
description: "cap_from_text, cap_to_text, cap_to_name, cap_from_name – capability state textual representation translation"
---

<p>cap_from_text, cap_to_text, cap_to_name, cap_from_name – capability state textual representation translation</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/capability.h&gt;
cap_t cap_from_text(const char *buf_p);
char *cap_to_text(cap_t caps, ssize_t *len_p);
int cap_from_name(const char *name, cap_value_t *cap_p);
char *cap_to_name(cap_value_t cap);</code></pre><p>Link with -lcap.</p><h2>DESCRIPTION</h2>
<p>These functions translate a capability state between an internal representation and a textual one. The internal representation is managed by the capability functions in working storage. The textual representation is a structured, human-readable string suitable for display.</p>
<p><b>cap_from_text</b>() allocates and initializes a capability state in working storage. It then sets the contents of this newly created capability state to the state represented by a human-readable, nul-terminated character string pointed to by <i>buf_p</i>. It returns a pointer to the newly created capability state. When the capability state in working storage is no longer required, the caller should free any releasable memory by calling <b>cap_free</b>() with <i>cap_t</i> as an argument. The function returns an error if it cannot parse the contents of the string pointed to by <i>buf_p</i> or does not recognize any <i>capability_name</i> or flag character as valid. The function also returns an error if any flag is both set and cleared within a single clause.</p>
<p><b>cap_to_text</b>() converts the capability state in working storage identified by <i>caps</i> into a nul-terminated human-readable string. This function allocates any memory necessary to contain the string, and returns a pointer to the string. If the pointer <i>len_p</i> is not NULL, the function shall also return the full length of the string (not including the nul terminator) in the location pointed to by <i>len_p</i>. The capability state in working storage, identified by <i>caps</i>, is completely represented in the character string. When the capability state in working storage is no longer required, the caller should free any releasable memory by calling <b>cap_free</b>() with the returned string pointer as an argument.</p>
<p><b>cap_from_name</b>() converts a text representation of a capability, such as &quot;cap_chown&quot;, to its numerical representation (<b>CAP_CHOWN=0</b>), writing the decoded value into <i>*cap_p</i>. If <i>cap_p</i> is NULL no result is written, but the return code of the function indicates whether or not the specified capability can be represented by the library.</p>
<p><b>cap_to_name</b>() converts a capability index value, <i>cap</i>, to a libcap-allocated textual string. This string should be deallocated with <b>cap_free</b>().</p> <h2>TEXTUAL REPRESENTATION</h2>
<p>The text format is described in the <b>cap_text_formats</b>(7) man page.</p> <h2>RETURN VALUE</h2>
<p><b>cap_from_text</b>(), <b>cap_to_text</b>() and <b>cap_to_name</b>() return a non-NULL value on success, and NULL on failure. <b>cap_from_name</b>() returns 0 for success, and -1 on failure (unknown capability).</p>
<p>On failure, <i>errno</i> is set to <b>EINVAL</b>, or <b>ENOMEM</b>.</p> <h2>CONFORMING TO</h2>
<p><b>cap_from_text</b>() and <b>cap_to_text</b>() are specified by the withdrawn POSIX.1e draft specification. <b>cap_from_name</b>() and <b>cap_to_name</b>() are Linux extensions.</p> <h2>EXAMPLE</h2>
<p>The example program below demonstrates the use of <b>cap_from_text</b>() and <b>cap_to_text</b>(). The following shell session shows some example runs:</p>
<pre>$ ./a.out &quot;cap_chown=p cap_chown+e&quot;
caps_to_text() returned &quot;cap_chown=ep&quot;
$ ./a.out &quot;all=pe cap_chown-e cap_kill-pe&quot;
caps_to_text() returned &quot;=ep cap_chown-e cap_kill-ep&quot;
</pre>
<p>The source code of the program is as follows:</p>
<pre>#include &lt;stdlib.h&gt;
#include &lt;stdio.h&gt;
#include &lt;sys/capability.h&gt;
#define handle_error(msg) \
    do { perror(msg); exit(EXIT_FAILURE); } while (0)
int
main(int argc, char *argv[])
{
    cap_t caps;
    char *txt_caps;
    if (argc != 2) {
        fprintf(stderr, &quot;%s &lt;textual-cap-set&gt;\n&quot;, argv[0]);
        exit(EXIT_FAILURE);
    }
    caps = cap_from_text(argv[1]);
    if (caps == NULL)
        handle_error(&quot;cap_from_text&quot;);
    txt_caps = cap_to_text(caps, NULL);
    if (txt_caps == NULL)
        handle_error(&quot;cap_to_text&quot;);
    printf(&quot;caps_to_text() returned \&quot;%s\&quot;\n&quot;, txt_caps);
    if (cap_free(txt_caps) != 0 || cap_free(caps) != 0)
        handle_error(&quot;cap_free&quot;);
    exit(EXIT_SUCCESS);
}</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-libcap/">libcap</a></b>(3), <b><a href="/docs/linux/man/3-cap_clear/">cap_clear</a></b>(3), <b><a href="/docs/linux/man/3-cap_copy_ext/">cap_copy_ext</a></b>(3), <b><a href="/docs/linux/man/3-cap_get_file/">cap_get_file</a></b>(3), <b><a href="/docs/linux/man/3-cap_get_proc/">cap_get_proc</a></b>(3), <b><a href="/docs/linux/man/3-cap_init/">cap_init</a></b>(3), <b>cap_text_formats</b>(7), <b><a href="/docs/linux/man/7-capabilities/">capabilities</a></b>(7)</p>
