---

title: "getaliasbyname_r(3)"
name: "getaliasbyname_r"
section: "3"
letter: "g"
url: "/docs/linux/man/3-getaliasbyname_r/"
description: "setaliasent, endaliasent, getaliasent, getaliasent_r, getaliasbyname, getaliasbyname_r – read an alias entry"
---

<p>setaliasent, endaliasent, getaliasent, getaliasent_r, getaliasbyname, getaliasbyname_r – read an alias entry</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;aliases.h&gt;
void setaliasent(void);
void endaliasent(void);
struct aliasent *getaliasent(void);
int getaliasent_r(size_t size;
                     struct aliasent *restrict result,
                     char buffer[restrict size], size_t size,
                     struct aliasent **restrict res);
struct aliasent *getaliasbyname(const char *name);
int getaliasbyname_r(size_t size;
                     const char *restrict name,
                     struct aliasent *restrict result,
                     char buffer[restrict size], size_t size,
                     struct aliasent **restrict res);</code></pre><h2>DESCRIPTION</h2>
<p>One of the databases available with the Name Service Switch (NSS) is the aliases database, that contains mail aliases. (To find out which databases are supported, try <i>getent --help</i>.) Six functions are provided to access the aliases database.</p>
<p>The <b>getaliasent</b>() function returns a pointer to a structure containing the group information from the aliases database. The first time it is called it returns the first entry; thereafter, it returns successive entries.</p>
<p>The <b>setaliasent</b>() function rewinds the file pointer to the beginning of the aliases database.</p>
<p>The <b>endaliasent</b>() function closes the aliases database.</p>
<p><b>getaliasent_r</b>() is the reentrant version of the previous function. The requested structure is stored via the first argument but the programmer needs to fill the other arguments also. Not providing enough space causes the function to fail.</p>
<p>The function <b>getaliasbyname</b>() takes the name argument and searches the aliases database. The entry is returned as a pointer to a <i>struct aliasent</i>.</p>
<p><b>getaliasbyname_r</b>() is the reentrant version of the previous function. The requested structure is stored via the second argument but the programmer needs to fill the other arguments also. Not providing enough space causes the function to fail.</p>
<p>The <i>struct aliasent</i> is defined in <i>&lt;aliases.h&gt;</i>:</p>

<pre>struct aliasent {
    char    *alias_name;             /* alias name */
    size_t   alias_members_len;
    char   **alias_members;          /* alias name list */
    int      alias_local;
};
</pre><h2>RETURN VALUE</h2>
<p>The functions <b>getaliasent_r</b>() and <b>getaliasbyname_r</b>() return a nonzero value on error.</p> <h2>FILES</h2>
<p>The default alias database is the file <i>/etc/aliases</i>. This can be changed in the <i>/etc/nsswitch.conf</i> file.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>setaliasent (), endaliasent (), getaliasent_r (), getaliasbyname_r ()</td> <td>Thread safety</td> <td>MT-Safe locale</td> </tr> <tr> <td>getaliasent (), getaliasbyname ()</td> <td>Thread safety</td> <td>MT-Unsafe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>GNU.</p> <h2>HISTORY</h2>
<p>The NeXT system has similar routines:</p>

<pre>#include &lt;aliasdb.h&gt;
void alias_setent(void);
void alias_endent(void);
alias_ent *alias_getent(void);
alias_ent *alias_getbyname(char *name);
</pre><h2>EXAMPLES</h2>
<p>The following example compiles with <i>gcc example.c -o example</i>. It will dump all names in the alias database.</p>

<pre>#include &lt;aliases.h&gt;
#include &lt;errno.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
int
main(void)
{
    struct aliasent *al;
    setaliasent();
    for (;;) {
        al = getaliasent();
        if (al == NULL)
            break;
        printf(&quot;Name: %s\n&quot;, al-&gt;alias_name);
    }
    if (errno) {
        perror(&quot;reading alias&quot;);
        exit(EXIT_FAILURE);
    }
    endaliasent();
    exit(EXIT_SUCCESS);
}
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-getgrent/">getgrent</a></b>(3), <b><a href="/docs/linux/man/3-getpwent/">getpwent</a></b>(3), <b><a href="/docs/linux/man/3-getspent/">getspent</a></b>(3), <b><a href="/docs/linux/man/5-aliases/">aliases</a></b>(5)</p>
