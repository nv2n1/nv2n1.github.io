---

title: "globfree(3)"
name: "globfree"
section: "3"
letter: "g"
url: "/docs/linux/man/3-globfree/"
description: "glob, globfree – find pathnames matching a pattern, free memory from glob()"
---

<p>glob, globfree – find pathnames matching a pattern, free memory from glob()</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;glob.h&gt;
int glob(const char *restrict pattern, int flags,
         typeof(int (const char *epath, int eerrno)) *errfunc,
         glob_t *restrict pglob);
void globfree(glob_t *pglob);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>glob</b>() function searches for all the pathnames matching <i>pattern</i> according to the rules used by the shell (see <b><a href="/docs/linux/man/7-glob/">glob</a></b>(7)). No tilde expansion or parameter substitution is done; if you want these, use <b><a href="/docs/linux/man/3-wordexp/">wordexp</a></b>(3).</p>
<p>The <b>globfree</b>() function frees the dynamically allocated storage from an earlier call to <b>glob</b>().</p>
<p>The results of a <b>glob</b>() call are stored in the structure pointed to by <i>pglob</i>. This structure is of type <i>glob_t</i> (declared in <i>&lt;glob.h&gt;</i>) and includes the following elements defined by POSIX.2 (more may be present as an extension):</p>

<pre>typedef struct {
    size_t   gl_pathc;    /* Count of paths matched so far  */
    char   **gl_pathv;    /* List of matched pathnames.  */
    size_t   gl_offs;     /* Slots to reserve in <i>gl_pathv</i>.  */
} glob_t;
</pre><p>Results are stored in dynamically allocated storage.</p>
<p>The argument <i>flags</i> is made up of the bitwise OR of zero or more the following symbolic constants, which modify the behavior of <b>glob</b>():</p>
<dl> 
<dt><b>GLOB_ERR</b></dt> 
<dd>Return upon a read error (because a directory does not have read permission, for example). By default, <b>glob</b>() attempts carry on despite errors, reading all of the directories that it can.</dd> 
<dt><b>GLOB_MARK</b></dt> 
<dd>Append a slash to each path which corresponds to a directory.</dd> 
<dt><b>GLOB_NOSORT</b></dt> 
<dd>Don't sort the returned pathnames. The only reason to do this is to save processing time. By default, the returned pathnames are sorted.</dd> 
<dt><b>GLOB_DOOFFS</b></dt> 
<dd>Reserve <i>pglob-&gt;gl_offs</i> slots at the beginning of the list of strings in <i>pglob-&gt;pathv</i>. The reserved slots contain null pointers.</dd> 
<dt><b>GLOB_NOCHECK</b></dt> 
<dd>If no pattern matches, return the original pattern. By default, <b>glob</b>() returns <b>GLOB_NOMATCH</b> if there are no matches.</dd> 
<dt><b>GLOB_APPEND</b></dt> 
<dd>Append the results of this call to the vector of results returned by a previous call to <b>glob</b>(). Do not set this flag on the first invocation of <b>glob</b>().</dd> 
<dt><b>GLOB_NOESCAPE</b></dt> 
<dd>Don't allow backslash ('\') to be used as an escape character. Normally, a backslash can be used to quote the following character, providing a mechanism to turn off the special meaning metacharacters.</dd>
</dl>
<p><i>flags</i> may also include any of the following, which are GNU extensions and not defined by POSIX.2:</p>
<dl> 
<dt><b>GLOB_PERIOD</b></dt> 
<dd>Allow a leading period to be matched by metacharacters. By default, metacharacters can't match a leading period.</dd> 
<dt><b>GLOB_ALTDIRFUNC</b></dt> 
<dd>Use alternative functions <i>pglob-&gt;gl_closedir</i>, <i>pglob-&gt;gl_readdir</i>, <i>pglob-&gt;gl_opendir</i>, <i>pglob-&gt;gl_lstat</i>, and <i>pglob-&gt;gl_stat</i> for filesystem access instead of the normal library functions.</dd> 
<dt><b>GLOB_BRACE</b></dt> 
<dd>Expand <b><a href="/docs/linux/man/1-csh/">csh</a></b>(1) style brace expressions of the form <b>{a,b}</b>. Brace expressions can be nested. Thus, for example, specifying the pattern &quot;{foo/{,cat,dog},bar}&quot; would return the same results as four separate <b>glob</b>() calls using the strings: &quot;foo/&quot;, &quot;foo/cat&quot;, &quot;foo/dog&quot;, and &quot;bar&quot;.</dd> 
<dt><b>GLOB_NOMAGIC</b></dt> 
<dd>If the pattern contains no metacharacters, then it should be returned as the sole matching word, even if there is no file with that name.</dd> 
<dt><b>GLOB_TILDE</b></dt> 
<dd>Carry out tilde expansion. If a tilde ('~') is the only character in the pattern, or an initial tilde is followed immediately by a slash ('/'), then the home directory of the caller is substituted for the tilde. If an initial tilde is followed by a username (e.g., &quot;~andrea/bin&quot;), then the tilde and username are substituted by the home directory of that user. If the username is invalid, or the home directory cannot be determined, then no substitution is performed.</dd> 
<dt><b>GLOB_TILDE_CHECK</b></dt> 
<dd>This provides behavior similar to that of <b>GLOB_TILDE</b>. The difference is that if the username is invalid, or the home directory cannot be determined, then instead of using the pattern itself as the name, <b>glob</b>() returns <b>GLOB_NOMATCH</b> to indicate an error.</dd> 
<dt><b>GLOB_ONLYDIR</b></dt> 
<dd>This is a <i>hint</i> to <b>glob</b>() that the caller is interested only in directories that match the pattern. If the implementation can easily determine file-type information, then nondirectory files are not returned to the caller. However, the caller must still check that returned files are directories. (The purpose of this flag is merely to optimize performance when the caller is interested only in directories.)</dd>
</dl>
<p>If <i>errfunc</i> is not NULL, it will be called in case of an error with the arguments <i>epath</i>, a pointer to the path which failed, and <i>eerrno</i>, the value of <i>errno</i> as returned from one of the calls to <b>opendir</b>(3), <b><a href="/docs/linux/man/3-readdir/">readdir</a></b>(3), or <b><a href="/docs/linux/man/2-stat/">stat</a></b>(2). If <i>errfunc</i> returns nonzero, or if <b>GLOB_ERR</b> is set, <b>glob</b>() will terminate after the call to <i>errfunc</i>.</p>
<p>Upon successful return, <i>pglob-&gt;gl_pathc</i> contains the number of matched pathnames and <i>pglob-&gt;gl_pathv</i> contains a pointer to the list of pointers to matched pathnames. The list of pointers is terminated by a null pointer.</p>
<p>It is possible to call <b>glob</b>() several times. In that case, the <b>GLOB_APPEND</b> flag has to be set in <i>flags</i> on the second and later invocations.</p>
<p>As a GNU extension, <i>pglob-&gt;gl_flags</i> is set to the flags specified, <b>or</b>ed with <b>GLOB_MAGCHAR</b> if any metacharacters were found.</p> <h2>RETURN VALUE</h2>
<p>On successful completion, <b>glob</b>() returns zero. Other possible returns are:</p>
<dl> 
<dt><b>GLOB_NOSPACE</b></dt> 
<dd>for running out of memory,</dd> 
<dt><b>GLOB_ABORTED</b></dt> 
<dd>for a read error, and</dd> 
<dt><b>GLOB_NOMATCH</b></dt> 
<dd>for no found matches.</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>glob ()</td> <td>Thread safety</td> <td>MT-Unsafe race:utent env sig:ALRM timer locale</td> </tr> <tr> <td>globfree ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table>
<p>In the above table, <i>utent</i> in <i>race:utent</i> signifies that if any of the functions <b><a href="/docs/linux/man/3-setutent/">setutent</a></b>(3), <b><a href="/docs/linux/man/3-getutent/">getutent</a></b>(3), or <b><a href="/docs/linux/man/3-endutent/">endutent</a></b>(3) are used in parallel in different threads of a program, then data races could occur. <b>glob</b>() calls those functions, so we use race:utent to remind users.</p> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001, POSIX.2.</p> <h2>NOTES</h2>
<p>The structure elements <i>gl_pathc</i> and <i>gl_offs</i> are declared as <i>size_t</i> in glibc 2.1, as they should be according to POSIX.2, but are declared as <i>int</i> in glibc 2.0.</p> <h2>BUGS</h2>
<p>The <b>glob</b>() function may fail due to failure of underlying function calls, such as <b><a href="/docs/linux/man/3-malloc/">malloc</a></b>(3) or <b>opendir</b>(3). These will store their error code in <i>errno</i>.</p> <h2>EXAMPLES</h2>
<p>One example of use is the following code, which simulates typing</p>

<pre>ls -l *.c ../*.c
</pre><p>in the shell:</p>

<pre>glob_t globbuf;
globbuf.gl_offs = 2;
glob(&quot;*.c&quot;, GLOB_DOOFFS, NULL, &amp;globbuf);
glob(&quot;../*.c&quot;, GLOB_DOOFFS | GLOB_APPEND, NULL, &amp;globbuf);
globbuf.gl_pathv[0] = &quot;ls&quot;;
globbuf.gl_pathv[1] = &quot;-l&quot;;
execvp(&quot;ls&quot;, &amp;globbuf.gl_pathv[0]);
</pre><h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-ls/">ls</a></b>(1), <b><a href="/docs/linux/man/1-sh/">sh</a></b>(1), <b><a href="/docs/linux/man/2-stat/">stat</a></b>(2), <b><a href="/docs/linux/man/3-exec/">exec</a></b>(3), <b><a href="/docs/linux/man/3-fnmatch/">fnmatch</a></b>(3), <b><a href="/docs/linux/man/3-malloc/">malloc</a></b>(3), <b>opendir</b>(3), <b><a href="/docs/linux/man/3-readdir/">readdir</a></b>(3), <b><a href="/docs/linux/man/3-wordexp/">wordexp</a></b>(3), <b><a href="/docs/linux/man/7-glob/">glob</a></b>(7)</p>
