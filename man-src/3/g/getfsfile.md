---

title: "getfsfile(3)"
name: "getfsfile"
section: "3"
letter: "g"
url: "/docs/linux/man/3-getfsfile/"
description: "getfsent, getfsspec, getfsfile, setfsent, endfsent – handle fstab entries"
---

<p>getfsent, getfsspec, getfsfile, setfsent, endfsent – handle fstab entries</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fstab.h&gt;
int setfsent(void);
struct fstab *getfsent(void);
void endfsent(void);
struct fstab *getfsfile(const char *mount_point);
struct fstab *getfsspec(const char *special_file);</code></pre><h2>DESCRIPTION</h2>
<p>These functions read from the file <i>/etc/fstab</i>. The <i>struct fstab</i> is defined by:</p>

<pre>struct fstab {
    char       *fs_spec;       /* block device name */
    char       *fs_file;       /* mount point */
    char       *fs_vfstype;    /* filesystem type */
    char       *fs_mntops;     /* mount options */
    const char *fs_type;       /* rw/rq/ro/sw/xx option */
    int         fs_freq;       /* dump frequency, in days */
    int         fs_passno;     /* pass number on parallel dump */
};
</pre><p>Here the field <i>fs_type</i> contains (on a *BSD system) one of the five strings &quot;rw&quot;, &quot;rq&quot;, &quot;ro&quot;, &quot;sw&quot;, &quot;xx&quot; (read-write, read-write with quota, read-only, swap, ignore).</p>
<p>The function <b>setfsent</b>() opens the file when required and positions it at the first line.</p>
<p>The function <b>getfsent</b>() parses the next line from the file. (After opening it when required.)</p>
<p>The function <b>endfsent</b>() closes the file when required.</p>
<p>The function <b>getfsspec</b>() searches the file from the start and returns the first entry found for which the <i>fs_spec</i> field matches the <i>special_file</i> argument.</p>
<p>The function <b>getfsfile</b>() searches the file from the start and returns the first entry found for which the <i>fs_file</i> field matches the <i>mount_point</i> argument.</p> <h2>RETURN VALUE</h2>
<p>Upon success, the functions <b>getfsent</b>(), <b>getfsfile</b>(), and <b>getfsspec</b>() return a pointer to a <i>struct fstab</i>, while <b>setfsent</b>() returns 1. Upon failure or end-of-file, these functions return NULL and 0, respectively.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>endfsent (), setfsent ()</td> <td>Thread safety</td> <td>MT-Unsafe race:fsent</td> </tr> <tr> <td>getfsent (), getfsspec (), getfsfile ()</td> <td>Thread safety</td> <td>MT-Unsafe race:fsent locale</td> </tr>
</table> <h2>VERSIONS</h2>
<p>Several operating systems have these functions, for example, *BSD, SunOS, Digital UNIX, AIX (which also has a <b>getfstype</b>()). HP-UX has functions of the same names, that however use a <i>struct checklist</i> instead of a <i>struct fstab</i>, and calls these functions obsolete, superseded by <b><a href="/docs/linux/man/3-getmntent/">getmntent</a></b>(3).</p> <h2>STANDARDS</h2>
<p>None.</p> <h2>HISTORY</h2>
<p>The <b>getfsent</b>() function appeared in 4.0BSD; the other four functions appeared in 4.3BSD.</p> <h2>NOTES</h2>
<p>These functions are not thread-safe.</p>
<p>Since Linux allows mounting a block special device in several places, and since several devices can have the same mount point, where the last device with a given mount point is the interesting one, while <b>getfsfile</b>() and <b>getfsspec</b>() only return the first occurrence, these two functions are not suitable for use under Linux.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-getmntent/">getmntent</a></b>(3), <b><a href="/docs/linux/man/5-fstab/">fstab</a></b>(5)</p>
