---

title: "fgetspent_r(3)"
name: "fgetspent_r"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fgetspent_r/"
description: "getspnam, getspnam_r, getspent, getspent_r, setspent, endspent, fgetspent, fgetspent_r, sgetspent, sgetspent_r, putspent, lckpwdf, ulckpwdf – get shadow password file entry"
---

<p>getspnam, getspnam_r, getspent, getspent_r, setspent, endspent, fgetspent, fgetspent_r, sgetspent, sgetspent_r, putspent, lckpwdf, ulckpwdf – get shadow password file entry</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>/* General shadow password file API */
#include &lt;shadow.h&gt;
struct spwd *getspnam(const char *name);
struct spwd *getspent(void);
void setspent(void);
void endspent(void);
struct spwd *fgetspent(FILE *stream);
struct spwd *sgetspent(const char *s);
int putspent(const struct spwd *p, FILE *stream);
int lckpwdf(void);
int ulckpwdf(void);
/* GNU extension */
#include &lt;shadow.h&gt;
int getspent_r(size_t size;
               struct spwd *spbuf,
               char buf[size], size_t size,
               struct spwd **spbufp);
int getspnam_r(size_t size;
               const char *name, struct spwd *spbuf,
               char buf[size], size_t size,
               struct spwd **spbufp);
int fgetspent_r(size_t size;
               FILE *stream, struct spwd *spbuf,
               char buf[size], size_t size,
               struct spwd **spbufp);
int sgetspent_r(size_t size;
               const char *s, struct spwd *spbuf,
               char buf[size], size_t size,
               struct spwd **spbufp);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>getspent_r(), getspnam_r(), fgetspent_r(), sgetspent_r():</p><pre><code>    Since glibc 2.19:
        _DEFAULT_SOURCE
    glibc 2.19 and earlier:
        _BSD_SOURCE || _SVID_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p>Long ago it was considered safe to have encrypted passwords openly visible in the password file. When computers got faster and people got more security-conscious, this was no longer acceptable. Julianne Frances Haugh implemented the shadow password suite that keeps the encrypted passwords in the shadow password database (e.g., the local shadow password file <i>/etc/shadow</i>, NIS, and LDAP), readable only by root.</p>
<p>The functions described below resemble those for the traditional password database (e.g., see <b><a href="/docs/linux/man/3-getpwnam/">getpwnam</a></b>(3) and <b><a href="/docs/linux/man/3-getpwent/">getpwent</a></b>(3)).</p>
<p>The <b>getspnam</b>() function returns a pointer to a structure containing the broken-out fields of the record in the shadow password database that matches the username <i>name</i>.</p>
<p>The <b>getspent</b>() function returns a pointer to the next entry in the shadow password database. The position in the input stream is initialized by <b>setspent</b>(). When done reading, the program may call <b>endspent</b>() so that resources can be deallocated.</p>
<p>The <b>fgetspent</b>() function is similar to <b>getspent</b>() but uses the supplied stream instead of the one implicitly opened by <b>setspent</b>().</p>
<p>The <b>sgetspent</b>() function parses the supplied string <i>s</i> into a struct <i>spwd</i>.</p>
<p>The <b>putspent</b>() function writes the contents of the supplied struct <i>spwd</i> <i>*p</i> as a text line in the shadow password file format to <i>stream</i>. String entries with value NULL and numerical entries with value -1 are written as an empty string.</p>
<p>The <b>lckpwdf</b>() function is intended to protect against multiple simultaneous accesses of the shadow password database. It tries to acquire a lock, and returns 0 on success, or -1 on failure (lock not obtained within 15 seconds). The <b>ulckpwdf</b>() function releases the lock again. Note that there is no protection against direct access of the shadow password file. Only programs that use <b>lckpwdf</b>() will notice the lock.</p>
<p>These were the functions that formed the original shadow API. They are widely available.</p> <h3>Reentrant versions</h3>
<p>Analogous to the reentrant functions for the password database, glibc also has reentrant functions for the shadow password database. The <b>getspnam_r</b>() function is like <b>getspnam</b>() but stores the retrieved shadow password structure in the space pointed to by <i>spbuf</i>. This shadow password structure contains pointers to strings, and these strings are stored in the buffer <i>buf</i> of size <i>size</i>. A pointer to the result (in case of success) or NULL (in case no entry was found or an error occurred) is stored in <i>*spbufp</i>.</p>
<p>The functions <b>getspent_r</b>(), <b>fgetspent_r</b>(), and <b>sgetspent_r</b>() are similarly analogous to their nonreentrant counterparts.</p>
<p>Some non-glibc systems also have functions with these names, often with different prototypes.</p> <h3>Structure</h3>
<p>The shadow password structure is defined in <i>&lt;shadow.h&gt;</i> as follows:</p>

<pre>struct spwd {
    char *sp_namp;     /* Login name */
    char *sp_pwdp;     /* Encrypted password */
    long  sp_lstchg;   /* Date of last change
                          (measured in days since
                          1970-01-01 00:00:00 +0000 (UTC)) */
    long  sp_min;      /* Min # of days between changes */
    long  sp_max;      /* Max # of days between changes */
    long  sp_warn;     /* # of days before password expires
                          to warn user to change it */
    long  sp_inact;    /* # of days after password expires
                          until account is disabled */
    long  sp_expire;   /* Date when account expires
                          (measured in days since
                          1970-01-01 00:00:00 +0000 (UTC)) */
    unsigned long sp_flag;  /* Reserved */
};
</pre><h2>RETURN VALUE</h2>
<p>The functions that return a pointer return NULL if no more entries are available or if an error occurs during processing. The functions which have <i>int</i> as the return value return 0 for success and -1 for failure, with <i>errno</i> set to indicate the error.</p>
<p>For the nonreentrant functions, the return value may point to static area, and may be overwritten by subsequent calls to these functions.</p>
<p>The reentrant functions return zero on success. In case of error, an error number is returned.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EACCES</b></dt> 
<dd>The caller does not have permission to access the shadow password file.</dd> 
<dt><b>ERANGE</b></dt> 
<dd>Supplied buffer is too small.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>/etc/shadow</i></dt> 
<dd>local shadow password database file</dd> 
<dt><i>/etc/.pwd.lock</i></dt> 
<dd>lock file</dd>
</dl>
<p>The include file <i>&lt;paths.h&gt;</i> defines the constant <b>_PATH_SHADOW</b> to the pathname of the shadow password file.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>getspnam ()</td> <td>Thread safety</td> <td>MT-Unsafe race:getspnam locale</td> </tr> <tr> <td>getspent ()</td> <td>Thread safety</td> <td>MT-Unsafe race:getspent race:spentbuf locale</td> </tr> <tr> <td>setspent (), endspent (), getspent_r ()</td> <td>Thread safety</td> <td>MT-Unsafe race:getspent locale</td> </tr> <tr> <td>fgetspent ()</td> <td>Thread safety</td> <td>MT-Unsafe race:fgetspent</td> </tr> <tr> <td>sgetspent ()</td> <td>Thread safety</td> <td>MT-Unsafe race:sgetspent</td> </tr> <tr> <td>putspent (), getspnam_r (), sgetspent_r ()</td> <td>Thread safety</td> <td>MT-Safe locale</td> </tr> <tr> <td>lckpwdf (), ulckpwdf (), fgetspent_r ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table>
<p>In the above table, <i>getspent</i> in <i>race:getspent</i> signifies that if any of the functions <b>setspent</b>(), <b>getspent</b>(), <b>getspent_r</b>(), or <b>endspent</b>() are used in parallel in different threads of a program, then data races could occur.</p> <h2>VERSIONS</h2>
<p>Many other systems provide a similar API.</p> <h2>STANDARDS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-getgrnam/">getgrnam</a></b>(3), <b><a href="/docs/linux/man/3-getpwnam/">getpwnam</a></b>(3), <b><a href="/docs/linux/man/3-getpwnam_r/">getpwnam_r</a></b>(3), <b><a href="/docs/linux/man/5-shadow/">shadow</a></b>(5)</p>
