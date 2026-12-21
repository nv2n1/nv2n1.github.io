---

title: "getmntent_r(3)"
name: "getmntent_r"
section: "3"
letter: "g"
url: "/docs/linux/man/3-getmntent_r/"
description: "getmntent, setmntent, addmntent, endmntent, hasmntopt, getmntent_r – get filesystem descriptor file entry"
---

<p>getmntent, setmntent, addmntent, endmntent, hasmntopt, getmntent_r – get filesystem descriptor file entry</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdio.h&gt;
#include &lt;mntent.h&gt;
FILE *setmntent(const char *path, const char *type);
struct mntent *getmntent(FILE *stream);
int addmntent(FILE *restrict stream,
              const struct mntent *restrict mnt);
int endmntent(FILE *streamp);
char *hasmntopt(const struct mntent *mnt, const char *opt);
/* GNU extension */
#include &lt;mntent.h&gt;
struct mntent *getmntent_r(int size;
              FILE *restrict streamp,
              struct mntent *restrict mntbuf,
              char buf[restrict size], int size);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>getmntent_r():</p><pre><code>    Since glibc 2.19:
        _DEFAULT_SOURCE
    glibc 2.19 and earlier:
        _BSD_SOURCE || _SVID_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p>These routines are used to access the filesystem description file <i>/etc/fstab</i> and the mounted filesystem description file <i>/etc/mtab</i>.</p>
<p>The <b>setmntent</b>() function opens the filesystem description file <i>path</i> and returns a file pointer which can be used by <b>getmntent</b>(). The argument <i>type</i> is the type of access required and can take the same values as the <i>mode</i> argument of <b><a href="/docs/linux/man/3-fopen/">fopen</a></b>(3). The returned stream should be closed using <b>endmntent</b>() rather than <b><a href="/docs/linux/man/3-fclose/">fclose</a></b>(3).</p>
<p>The <b>getmntent</b>() function reads the next line of the filesystem description file from <i>stream</i> and returns a pointer to a structure containing the broken out fields from a line in the file. The pointer points to a static area of memory which is overwritten by subsequent calls to <b>getmntent</b>().</p>
<p>The <b>addmntent</b>() function adds the <i>mntent</i> structure <i>mnt</i> to the end of the open <i>stream</i>.</p>
<p>The <b>endmntent</b>() function closes the <i>stream</i> associated with the filesystem description file.</p>
<p>The <b>hasmntopt</b>() function scans the <i>mnt_opts</i> field (see below) of the <i>mntent</i> structure <i>mnt</i> for a substring that matches <i>opt</i>. See <i>&lt;mntent.h&gt;</i> and <b><a href="/docs/linux/man/8-mount/">mount</a></b>(8) for valid mount options.</p>
<p>The reentrant <b>getmntent_r</b>() function is similar to <b>getmntent</b>(), but stores the <i>mntent</i> structure in the provided <i>*mntbuf</i>, and stores the strings pointed to by the entries in that structure in the provided array <i>buf</i> of size <i>size</i>.</p>
<p>The <i>mntent</i> structure is defined in <i>&lt;mntent.h&gt;</i> as follows:</p>

<pre>struct mntent {
    char *mnt_fsname;   /* name of mounted filesystem */
    char *mnt_dir;      /* filesystem path prefix */
    char *mnt_type;     /* mount type (see mntent.h) */
    char *mnt_opts;     /* mount options (see mntent.h) */
    int   mnt_freq;     /* dump frequency in days */
    int   mnt_passno;   /* pass number on parallel fsck */
};
</pre><p>Since fields in the mtab and fstab files are separated by whitespace, octal escapes are used to represent the characters space (\040), tab (\011), newline (\012), and backslash (\\) in those files when they occur in one of the four strings in a <i>mntent</i> structure. The routines <b>addmntent</b>() and <b>getmntent</b>() will convert from string representation to escaped representation and back. When converting from escaped representation, the sequence \134 is also converted to a backslash.</p> <h2>RETURN VALUE</h2>
<p>The <b>getmntent</b>() and <b>getmntent_r</b>() functions return a pointer to the <i>mntent</i> structure or NULL on failure.</p>
<p>The <b>addmntent</b>() function returns 0 on success and 1 on failure.</p>
<p>The <b>endmntent</b>() function always returns 1.</p>
<p>The <b>hasmntopt</b>() function returns the address of the substring if a match is found and NULL otherwise.</p> <h2>FILES</h2>
<dl> 
<dt><i>/etc/fstab</i></dt> 
<dd>filesystem description file</dd> 
<dt><i>/etc/mtab</i></dt> 
<dd>mounted filesystem description file</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>setmntent (), endmntent (), hasmntopt ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr> <tr> <td>getmntent ()</td> <td>Thread safety</td> <td>MT-Unsafe race:mntentbuf locale</td> </tr> <tr> <td>addmntent ()</td> <td>Thread safety</td> <td>MT-Safe race:stream locale</td> </tr> <tr> <td>getmntent_r ()</td> <td>Thread safety</td> <td>MT-Safe locale</td> </tr>
</table> <h2>STANDARDS</h2>
<p>None.</p> <h2>HISTORY</h2>
<p>The nonreentrant functions are from SunOS 4.1.3. A routine <b>getmntent_r</b>() was introduced in HP-UX 10, but it returns an <i>int</i>. The prototype shown above is glibc-only.</p>
<p>System V also has a <b>getmntent</b>() function but the calling sequence differs, and the returned structure is different. Under System V <i>/etc/mnttab</i> is used. 4.4BSD and Digital UNIX have a routine <b>getmntinfo</b>(), a wrapper around the system call <b>getfsstat</b>().</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-fopen/">fopen</a></b>(3), <b><a href="/docs/linux/man/5-fstab/">fstab</a></b>(5), <b><a href="/docs/linux/man/8-mount/">mount</a></b>(8)</p>
