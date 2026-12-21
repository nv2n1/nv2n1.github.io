---

title: "crypt(3)"
name: "crypt"
section: "3"
letter: "c"
url: "/docs/linux/man/3-crypt/"
description: "crypt – string encoding function (CRYPT)"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>crypt – string encoding function (<b>CRYPT</b>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;unistd.h&gt;
char *crypt(const char *key, const char *salt);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>crypt</i>() function is a string encoding function. The algorithm is implementation-defined.</p>
<p>The <i>key</i> argument points to a string to be encoded. The <i>salt</i> argument shall be a string of at least two bytes in length not including the null character chosen from the set:</p>
 <pre>a b c d e f g h i j k l m n o p q r s t u v w x y z
A B C D E F G H I J K L M N O P Q R S T U V W X Y Z
0 1 2 3 4 5 6 7 8 9 . /</pre> <p>The first two bytes of this string may be used to perturb the encoding algorithm.</p>
<p>The return value of <i>crypt</i>() points to static data that is overwritten by each call.</p>
<p>The <i>crypt</i>() function need not be thread-safe.</p> <h2>RETURN VALUE</h2>
<p>Upon successful completion, <i>crypt</i>() shall return a pointer to the encoded string. The first two bytes of the returned value shall be those of the <i>salt</i> argument. Otherwise, it shall return a null pointer and set <i>errno</i> to indicate the error.</p> <h2>ERRORS</h2>
<p>The <i>crypt</i>() function shall fail if:</p>
<dl> 
<dt><b>ENOSYS</b></dt> 
<dd>The functionality is not supported on this implementation.</dd>
</dl>
<p><i>The following sections are informative.</i></p> <h2>EXAMPLES</h2> <h3>Encoding Passwords</h3>
<p>The following example finds a user database entry matching a particular user name and changes the current password to a new password. The <i>crypt</i>() function generates an encoded version of each password. The first call to <i>crypt</i>() produces an encoded version of the old password; that encoded password is then compared to the password stored in the user database. The second call to <i>crypt</i>() encodes the new password before it is stored.</p>
<p>The <i>putpwent</i>() function, used in the following example, is not part of POSIX.1‐2008.</p>
 <pre>#include &lt;unistd.h&gt;
#include &lt;pwd.h&gt;
#include &lt;string.h&gt;
#include &lt;stdio.h&gt;
...
int valid_change;
int pfd;  /* Integer for file descriptor returned by open(). */
FILE *fpfd;  /* File pointer for use in putpwent(). */
struct passwd *p;
char user[100];
char oldpasswd[100];
char newpasswd[100];
char savepasswd[100];
...
valid_change = 0;
while ((p = getpwent()) != NULL) {
    /* Change entry if found. */
    if (strcmp(p-&gt;pw_name, user) == 0) {
        if (strcmp(p-&gt;pw_passwd, crypt(oldpasswd, p-&gt;pw_passwd)) == 0) {
            strcpy(savepasswd, crypt(newpasswd, user));
            p-&gt;pw_passwd = savepasswd;
            valid_change = 1;
        }
        else {
            fprintf(stderr, &quot;Old password is not valid\n&quot;);
        }
    }
    /* Put passwd entry into ptmp. */
    putpwent(p, fpfd);
}</pre> <h2>APPLICATION USAGE</h2>
<p>The values returned by this function need not be portable among XSI-conformant systems.</p>
<p>Several implementations offer extensions via characters outside of the set specified for the <i>salt</i> argument for specifying alternative algorithms; while not portable, these extensions may offer better security. The use of <i>crypt</i>() for anything other than password hashing is not recommended.</p> <h2>RATIONALE</h2>
<p>None.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i><i>encrypt</i>()</i>, <i><i>setkey</i>()</i></p>
<p>The Base Definitions volume of POSIX.1‐2017, <i><b>&lt;unistd.h&gt;</b></i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
