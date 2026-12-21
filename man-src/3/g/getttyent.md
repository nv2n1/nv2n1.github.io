---

title: "getttyent(3)"
name: "getttyent"
section: "3"
letter: "g"
url: "/docs/linux/man/3-getttyent/"
description: "getttyent, getttynam, setttyent, endttyent – get ttys file entry"
---

<p>getttyent, getttynam, setttyent, endttyent – get ttys file entry</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ttyent.h&gt;
struct ttyent *getttyent(void);
struct ttyent *getttynam(const char *name);
int setttyent(void);
int endttyent(void);</code></pre><h2>DESCRIPTION</h2>
<p>These functions provide an interface to the file <b>_PATH_TTYS</b> (e.g., <i>/etc/ttys</i>).</p>
<p>The function <b>setttyent</b>() opens the file or rewinds it if already open.</p>
<p>The function <b>endttyent</b>() closes the file.</p>
<p>The function <b>getttynam</b>() searches for a given terminal name in the file. It returns a pointer to a <i>ttyent</i> structure (description below).</p>
<p>The function <b>getttyent</b>() opens the file <b>_PATH_TTYS</b> (if necessary) and returns the first entry. If the file is already open, the next entry. The <i>ttyent</i> structure has the form:</p>

<pre>struct ttyent {
    char *ty_name;     /* terminal device name */
    char *ty_getty;    /* command to execute, usually getty */
    char *ty_type;     /* terminal type for termcap */
    int   ty_status;   /* status flags */
    char *ty_window;   /* command to start up window manager */
    char *ty_comment;  /* comment field */
};
</pre><p><i>ty_status</i> can be:</p>

<pre>#define TTY_ON     0x01  /* enable logins (start ty_getty program) */
#define TTY_SECURE 0x02  /* allow UID 0 to login */
</pre><h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>getttyent (), setttyent (), endttyent (), getttynam ()</td> <td>Thread safety</td> <td>MT-Unsafe race:ttyent</td> </tr>
</table> <h2>STANDARDS</h2>
<p>BSD.</p> <h2>NOTES</h2>
<p>Under Linux, the file <i>/etc/ttys</i>, and the functions described above, are not used.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ttyname/">ttyname</a></b>(3), <b><a href="/docs/linux/man/3-ttyslot/">ttyslot</a></b>(3)</p>
