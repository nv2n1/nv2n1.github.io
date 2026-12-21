---
title: "wordfree(3)"
name: "wordfree"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wordfree/"
description: "wordexp, wordfree – perform word expansion like a posix-shell"
---

<p>wordexp, wordfree – perform word expansion like a posix-shell</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wordexp.h&gt;
int wordexp(const char *restrict s, wordexp_t *restrict p, int flags);
void wordfree(wordexp_t *p);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>wordexp(), wordfree():</p><pre><code>    _XOPEN_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p>The function <b>wordexp</b>() performs a shell-like expansion of the string <i>s</i> and returns the result in the structure pointed to by <i>p</i>. The data type <i>wordexp_t</i> is a structure that at least has the fields <i>we_wordc</i>, <i>we_wordv</i>, and <i>we_offs</i>. The field <i>we_wordc</i> is a <i>size_t</i> that gives the number of words in the expansion of <i>s</i>. The field <i>we_wordv</i> is a <i>char **</i> that points to the array of words found. The field <i>we_offs</i> of type <i>size_t</i> is sometimes (depending on <i>flags</i>, see below) used to indicate the number of initial elements in the <i>we_wordv</i> array that should be filled with NULLs.</p>
<p>The function <b>wordfree</b>() frees the allocated memory again. More precisely, it does not free its argument, but it frees the array <i>we_wordv</i> and the strings that points to.</p> <h3>The string argument</h3>
<p>Since the expansion is the same as the expansion by the shell (see <b><a href="/docs/linux/man/1-sh/">sh</a></b>(1)) of the parameters to a command, the string <i>s</i> must not contain characters that would be illegal in shell command parameters. In particular, there must not be any unescaped newline or |, &amp;, ;, &lt;, &gt;, (, ), {, } characters outside a command substitution or parameter substitution context.</p>
<p>If the argument <i>s</i> contains a word that starts with an unquoted comment character #, then it is unspecified whether that word and all following words are ignored, or the # is treated as a non-comment character.</p> <h3>The expansion</h3>
<p>The expansion done consists of the following stages: tilde expansion (replacing ~user by user's home directory), variable substitution (replacing $FOO by the value of the environment variable FOO), command substitution (replacing $(command) or `command` by the output of command), arithmetic expansion, field splitting, wildcard expansion, quote removal.</p>
<p>The result of expansion of special parameters ($@, $*, $#, $?, $-, $$, $!, $0) is unspecified.</p>
<p>Field splitting is done using the environment variable $IFS. If it is not set, the field separators are space, tab, and newline.</p> <h3>The output array</h3>
<p>The array <i>we_wordv</i> contains the words found, followed by a NULL.</p> <h3>The flags argument</h3>
<p>The <i>flag</i> argument is a bitwise inclusive OR of the following values:</p>
<dl> 
<dt><b>WRDE_APPEND</b></dt> 
<dd>Append the words found to the array resulting from a previous call.</dd> 
<dt><b>WRDE_DOOFFS</b></dt> 
<dd>Insert <i>we_offs</i> initial NULLs in the array <i>we_wordv</i>. (These are not counted in the returned <i>we_wordc</i>.)</dd> 
<dt><b>WRDE_NOCMD</b></dt> 
<dd>Don't do command substitution.</dd> 
<dt><b>WRDE_REUSE</b></dt> 
<dd>The argument <i>p</i> resulted from a previous call to <b>wordexp</b>(), and <b>wordfree</b>() was not called. Reuse the allocated storage.</dd> 
<dt><b>WRDE_SHOWERR</b></dt> 
<dd>Normally during command substitution <i>stderr</i> is redirected to <i>/dev/null</i>. This flag specifies that <i>stderr</i> is not to be redirected.</dd> 
<dt><b>WRDE_UNDEF</b></dt> 
<dd>Consider it an error if an undefined shell variable is expanded.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>On success, <b>wordexp</b>() returns 0. On failure, <b>wordexp</b>() returns one of the following nonzero values:</p>
<dl> 
<dt><b>WRDE_BADCHAR</b></dt> 
<dd>Illegal occurrence of newline or one of |, &amp;, ;, &lt;, &gt;, (, ), {, }.</dd> 
<dt><b>WRDE_BADVAL</b></dt> 
<dd>An undefined shell variable was referenced, and the <b>WRDE_UNDEF</b> flag told us to consider this an error.</dd> 
<dt><b>WRDE_CMDSUB</b></dt> 
<dd>Command substitution requested, but the <b>WRDE_NOCMD</b> flag told us to consider this an error.</dd> 
<dt><b>WRDE_NOSPACE</b></dt> 
<dd>Out of memory.</dd> 
<dt><b>WRDE_SYNTAX</b></dt> 
<dd>Shell syntax error, such as unbalanced parentheses or unmatched quotes.</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>wordexp ()</td> <td>Thread safety</td> <td>MT-Unsafe race:utent const:env env sig:ALRM timer locale</td> </tr> <tr> <td>wordfree ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table>
<p>In the above table, <i>utent</i> in <i>race:utent</i> signifies that if any of the functions <b><a href="/docs/linux/man/3-setutent/">setutent</a></b>(3), <b><a href="/docs/linux/man/3-getutent/">getutent</a></b>(3), or <b><a href="/docs/linux/man/3-endutent/">endutent</a></b>(3) are used in parallel in different threads of a program, then data races could occur. <b>wordexp</b>() calls those functions, so we use race:utent to remind users.</p> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001. glibc 2.1.</p> <h2>EXAMPLES</h2>
<p>The output of the following example program is approximately that of &quot;ls [a-c]*.c&quot;.</p>

<pre>#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;wordexp.h&gt;
int
main(void)
{
    wordexp_t p;
    char **w;
    wordexp(&quot;[a-c]*.c&quot;, &amp;p, 0);
    w = p.we_wordv;
    for (size_t i = 0; i &lt; p.we_wordc; i++)
        printf(&quot;%s\n&quot;, w[i]);
    wordfree(&amp;p);
    exit(EXIT_SUCCESS);
}
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-fnmatch/">fnmatch</a></b>(3), <b><a href="/docs/linux/man/3-glob/">glob</a></b>(3)</p>
