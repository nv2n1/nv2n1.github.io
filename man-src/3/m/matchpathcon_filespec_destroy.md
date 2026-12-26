---

title: "matchpathcon_filespec_destroy(3)"
name: "matchpathcon_filespec_destroy"
section: "3"
letter: "m"
url: "/docs/linux/man/3-matchpathcon_filespec_destroy/"
description: "matchpathcon_checkmatches, matchpathcon_filespec_add, matchpathcon_filespec_destroy, matchpathcon_filespec_eval – check and report whether any specification index has no matches with any inode. Maintenance and statistics on inode associations"
---

<p>matchpathcon_checkmatches, matchpathcon_filespec_add, matchpathcon_filespec_destroy, matchpathcon_filespec_eval – check and report whether any specification index has no matches with any inode. Maintenance and statistics on inode associations</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;selinux/selinux.h&gt;
void matchpathcon_checkmatches(char
  *str);
int matchpathcon_filespec_add(ino_t ino, int
    specind, const char *file);
void matchpathcon_filespec_destroy(void);
void matchpathcon_filespec_eval(void);</code></pre><h2>DESCRIPTION</h2>
<p><b>matchpathcon_checkmatches</b>() checks whether any specification has no matches and reports them. The <i>str</i> argument is used as a prefix for any warning messages.</p>
<p><b>matchpathcon_filespec_add</b>() maintains an association between an inode <i>ino</i> and a specification index <i>specind</i>, and checks whether a conflicting specification is already associated with the same inode (e.g., due to multiple hard links). If so, then it uses the latter of the two specifications based on their order in the <i>file</i> context configuration. Returns the specification index used or -1 on error.</p>
<p><b>matchpathcon_filespec_destroy</b>() destroys any inode associations that have been added, e.g., to restart for a new filesystem.</p>
<p><b>matchpathcon_filespec_eval</b>() displays statistics on the hash table usage for the inode associations.</p> <h2>RETURN VALUE</h2>
<p>Returns zero on success or -1 otherwise.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-selinux/">selinux</a></b>(8), <b><a href="/docs/linux/man/3-matchpathcon/">matchpathcon</a></b>(3), <b><a href="/docs/linux/man/3-matchpathcon_index/">matchpathcon_index</a></b>(3), <b><a href="/docs/linux/man/3-freecon/">freecon</a></b>(3), <b><a href="/docs/linux/man/3-setfilecon/">setfilecon</a></b>(3), <b><a href="/docs/linux/man/3-setfscreatecon/">setfscreatecon</a></b>(3)</p>
