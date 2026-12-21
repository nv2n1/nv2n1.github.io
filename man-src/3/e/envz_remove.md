---

title: "envz_remove(3)"
name: "envz_remove"
section: "3"
letter: "e"
url: "/docs/linux/man/3-envz_remove/"
description: "envz_add, envz_entry, envz_get, envz_merge, envz_remove, envz_strip – environment string support"
---

<p>envz_add, envz_entry, envz_get, envz_merge, envz_remove, envz_strip – environment string support</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;envz.h&gt;
error_t envz_add(char **restrict envz, size_t *restrict envz_len,
               const char *restrict name, const char *restrict value);
char *envz_entry(const char *restrict envz, size_t envz_len,
               const char *restrict name);
char *envz_get(const char *restrict envz, size_t envz_len,
               const char *restrict name);
error_t envz_merge(char **restrict envz, size_t *restrict envz_len,
               const char *restrict envz2, size_t envz2_len,
               int override);
void envz_remove(char **restrict envz, size_t *restrict envz_len,
               const char *restrict name);
void envz_strip(char **restrict envz, size_t *restrict envz_len);</code></pre><h2>DESCRIPTION</h2>
<p>These functions are glibc-specific.</p>
<p>An argz vector is a pointer to a character buffer together with a length, see <b><a href="/docs/linux/man/3-argz_add/">argz_add</a></b>(3). An envz vector is a special argz vector, namely one where the strings have the form &quot;name=value&quot;. Everything after the first '=' is considered to be the value. If there is no '=', the value is taken to be NULL. (While the value in case of a trailing '=' is the empty string &quot;&quot;.)</p>
<p>These functions are for handling envz vectors.</p>
<p><b>envz_add</b>() adds the string &quot;<i>name</i>=<i>value</i>&quot; (in case <i>value</i> is non-NULL) or &quot;<i>name</i>&quot; (in case <i>value</i> is NULL) to the envz vector (<i>*envz</i>, <i>*envz_len</i>) and updates <i>*envz</i> and <i>*envz_len</i>. If an entry with the same <i>name</i> existed, it is removed.</p>
<p><b>envz_entry</b>() looks for <i>name</i> in the envz vector (<i>envz</i>, <i>envz_len</i>) and returns the entry if found, or NULL if not.</p>
<p><b>envz_get</b>() looks for <i>name</i> in the envz vector (<i>envz</i>, <i>envz_len</i>) and returns the value if found, or NULL if not. (Note that the value can also be NULL, namely when there is an entry for <i>name</i> without '=' sign.)</p>
<p><b>envz_merge</b>() adds each entry in <i>envz2</i> to <i>*envz</i>, as if with <b>envz_add</b>(). If <i>override</i> is true, then values in <i>envz2</i> will supersede those with the same name in <i>*envz</i>, otherwise not.</p>
<p><b>envz_remove</b>() removes the entry for <i>name</i> from (<i>*envz</i>, <i>*envz_len</i>) if there was one.</p>
<p><b>envz_strip</b>() removes all entries with value NULL.</p> <h2>RETURN VALUE</h2>
<p>All envz functions that do memory allocation have a return type of <i>error_t</i> (an integer type), and return 0 for success, and <b>ENOMEM</b> if an allocation error occurs.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>envz_add (), envz_entry (), envz_get (), envz_merge (), envz_remove (), envz_strip ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>GNU.</p> <h2>EXAMPLES</h2>
<pre>#include &lt;envz.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
int
main(int argc, char *argv[], char *envp[])
{
    char    *str;
    size_t  e_len = 0;
    for (size_t i = 0; envp[i] != NULL; i++)
        e_len += strlen(envp[i]) + 1;
    str = envz_entry(*envp, e_len, &quot;HOME&quot;);
    printf(&quot;%s\n&quot;, str);
    str = envz_get(*envp, e_len, &quot;HOME&quot;);
    printf(&quot;%s\n&quot;, str);
    exit(EXIT_SUCCESS);
}
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-argz_add/">argz_add</a></b>(3)</p>
