---

title: "getgrouplist(3)"
name: "getgrouplist"
section: "3"
letter: "g"
url: "/docs/linux/man/3-getgrouplist/"
description: "getgrouplist – get list of groups to which a user belongs"
---

<p>getgrouplist – get list of groups to which a user belongs</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;grp.h&gt;
int getgrouplist(const char *user, gid_t group,
                 gid_t *groups, int *ngroups);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>getgrouplist():</p><pre><code>    Since glibc 2.19:
        _DEFAULT_SOURCE
    glibc 2.19 and earlier:
        _BSD_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p>The <b>getgrouplist</b>() function scans the group database (see <b><a href="/docs/linux/man/5-group/">group</a></b>(5)) to obtain the list of groups that <i>user</i> belongs to. Up to <i>*ngroups</i> of these groups are returned in the array <i>groups</i>.</p>
<p>If it was not among the groups defined for <i>user</i> in the group database, then <i>group</i> is included in the list of groups returned by <b>getgrouplist</b>(); typically this argument is specified as the group ID from the password record for <i>user</i>.</p>
<p>The <i>ngroups</i> argument is a value-result argument: on return it always contains the number of groups found for <i>user</i>, including <i>group</i>; this value may be greater than the number of groups stored in <i>groups</i>.</p> <h2>RETURN VALUE</h2>
<p>If the number of groups of which <i>user</i> is a member is less than or equal to <i>*ngroups</i>, then the value <i>*ngroups</i> is returned.</p>
<p>If the user is a member of more than <i>*ngroups</i> groups, then <b>getgrouplist</b>() returns -1. In this case, the value returned in <i>*ngroups</i> can be used to resize the buffer passed to a further call to <b>getgrouplist</b>().</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>getgrouplist ()</td> <td>Thread safety</td> <td>MT-Safe locale</td> </tr>
</table> <h2>STANDARDS</h2>
<p>None.</p> <h2>HISTORY</h2>
<p>glibc 2.2.4.</p> <h2>BUGS</h2>
<p>Before glibc 2.3.3, the implementation of this function contains a buffer-overrun bug: it returns the complete list of groups for <i>user</i> in the array <i>groups</i>, even when the number of groups exceeds <i>*ngroups</i>.</p> <h2>EXAMPLES</h2>
<p>The program below displays the group list for the user named in its first command-line argument. The second command-line argument specifies the <i>ngroups</i> value to be supplied to <b>getgrouplist</b>(). The following shell session shows examples of the use of this program:</p>

<pre>$<b> ./a.out cecilia 0</b>
getgrouplist() returned -1
ngroups = 3
$<b> ./a.out cecilia 3</b>
ngroups = 3
16 (dialout)
33 (video)
100 (users)
</pre><h3>Program source</h3>

<pre>#include &lt;errno.h&gt;
#include &lt;grp.h&gt;
#include &lt;pwd.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
int
main(int argc, char *argv[])
{
    int            ngroups;
    gid_t          *groups;
    struct group   *gr;
    struct passwd  *pw;
    if (argc != 3) {
        fprintf(stderr, &quot;Usage: %s &lt;user&gt; &lt;ngroups&gt;\n&quot;, argv[0]);
        exit(EXIT_FAILURE);
    }
    ngroups = atoi(argv[2]);
    groups = malloc(sizeof(*groups) * ngroups);
    if (groups == NULL) {
        perror(&quot;malloc&quot;);
        exit(EXIT_FAILURE);
    }
    /* Fetch passwd structure (contains first group ID for user).  */
    errno = 0;
    pw = getpwnam(argv[1]);
    if (pw == NULL) {
        if (errno)
            perror(&quot;getpwnam&quot;);
        else
            fprintf(stderr, &quot;no such user\n&quot;);
        exit(EXIT_FAILURE);
    }
    /* Retrieve group list.  */
    if (getgrouplist(argv[1], pw-&gt;pw_gid, groups, &amp;ngroups) == -1) {
        fprintf(stderr, &quot;getgrouplist() returned -1\n&quot;);
        fprintf(stderr, &quot;ngroups = %d\n&quot;, ngroups);
        exit(EXIT_FAILURE);
    }
    /* Display list of retrieved groups, along with group names.  */
    fprintf(stderr, &quot;ngroups = %d\n&quot;, ngroups);
    for (int j = 0; j &lt; ngroups; j++) {
        printf(&quot;%d&quot;, groups[j]);
        gr = getgrgid(groups[j]);
        if (gr != NULL)
            printf(&quot; (%s)&quot;, gr-&gt;gr_name);
        printf(&quot;\n&quot;);
    }
    exit(EXIT_SUCCESS);
}
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-getgroups/">getgroups</a></b>(2), <b><a href="/docs/linux/man/2-setgroups/">setgroups</a></b>(2), <b><a href="/docs/linux/man/3-getgrent/">getgrent</a></b>(3), <b><a href="/docs/linux/man/3-group_member/">group_member</a></b>(3), <b><a href="/docs/linux/man/5-group/">group</a></b>(5), <b><a href="/docs/linux/man/5-passwd/">passwd</a></b>(5)</p>
