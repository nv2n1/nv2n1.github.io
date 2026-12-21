---

title: "llistxattr(2)"
name: "llistxattr"
section: "2"
letter: "l"
url: "/docs/linux/man/2-llistxattr/"
description: "listxattr, llistxattr, flistxattr – list extended attribute names"
---

<p>listxattr, llistxattr, flistxattr – list extended attribute names</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/xattr.h&gt;
ssize_t listxattr(const char *path, char *_Nullable list, size_t size);
ssize_t llistxattr(const char *path, char *_Nullable list, size_t size);
ssize_t flistxattr(int fd, char *_Nullable list, size_t size);</code></pre><h2>DESCRIPTION</h2>
<p>Extended attributes are <i>name</i>:<i>value</i> pairs associated with inodes (files, directories, symbolic links, etc.). They are extensions to the normal attributes which are associated with all inodes in the system (i.e., the <b><a href="/docs/linux/man/2-stat/">stat</a></b>(2) data). A complete overview of extended attributes concepts can be found in <b><a href="/docs/linux/man/7-xattr/">xattr</a></b>(7).</p>
<p><b>listxattr</b>() retrieves the list of extended attribute names associated with the given <i>path</i> in the filesystem. The retrieved list is placed in <i>list</i>, a caller-allocated buffer whose size (in bytes) is specified in the argument <i>size</i>. The list is the set of (null-terminated) names, one after the other. Names of extended attributes to which the calling process does not have access may be omitted from the list. The length of the attribute name <i>list</i> is returned.</p>
<p><b>llistxattr</b>() is identical to <b>listxattr</b>(), except in the case of a symbolic link, where the list of names of extended attributes associated with the link itself is retrieved, not the file that it refers to.</p>
<p><b>flistxattr</b>() is identical to <b>listxattr</b>(), only the open file referred to by <i>fd</i> (as returned by <b><a href="/docs/linux/man/2-open/">open</a></b>(2)) is interrogated in place of <i>path</i>.</p>
<p>A single extended attribute <i>name</i> is a null-terminated string. The name includes a namespace prefix; there may be several, disjoint namespaces associated with an individual inode.</p>
<p>If <i>size</i> is specified as zero, these calls return the current size of the list of extended attribute names (and leave <i>list</i> unchanged). This can be used to determine the size of the buffer that should be supplied in a subsequent call. (But, bear in mind that there is a possibility that the set of extended attributes may change between the two calls, so that it is still necessary to check the return status from the second call.)</p> <h3>Example</h3>
<p>The <i>list</i> of names is returned as an unordered array of null-terminated character strings (attribute names are separated by null bytes ('\0')), like this:</p>

<pre>user.name1\0system.name1\0user.name2\0
</pre><p>Filesystems that implement POSIX ACLs using extended attributes might return a <i>list</i> like this:</p>

<pre>system.posix_acl_access\0system.posix_acl_default\0
</pre><h2>RETURN VALUE</h2>
<p>On success, a nonnegative number is returned indicating the size of the extended attribute name list. On failure, -1 is returned and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>E2BIG</b></dt> 
<dd>The size of the list of extended attribute names is larger than the maximum size allowed; the list cannot be retrieved. This can happen on filesystems that support an unlimited number of extended attributes per file, such as XFS, for example. See BUGS.</dd> 
<dt><b>ENOTSUP</b></dt> 
<dd>Extended attributes are not supported by the filesystem, or are disabled.</dd> 
<dt><b>ERANGE</b></dt> 
<dd>The <i>size</i> of the <i>list</i> buffer is too small to hold the result.</dd>
</dl>
<p>In addition, the errors documented in <b><a href="/docs/linux/man/2-stat/">stat</a></b>(2) can also occur.</p> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 2.4, glibc 2.3.</p> <h2>BUGS</h2>
<p>As noted in <b><a href="/docs/linux/man/7-xattr/">xattr</a></b>(7), the VFS imposes a limit of 64 kB on the size of the extended attribute name list returned by <b>listxattr</b>(). If the total size of attribute names attached to a file exceeds this limit, it is no longer possible to retrieve the list of attribute names.</p> <h2>EXAMPLES</h2>
<p>The following program demonstrates the usage of <b>listxattr</b>() and <b><a href="/docs/linux/man/2-getxattr/">getxattr</a></b>(2). For the file whose pathname is provided as a command-line argument, it lists all extended file attributes and their values.</p>
<p>To keep the code simple, the program assumes that attribute keys and values are constant during the execution of the program. A production program should expect and handle changes during execution of the program. For example, the number of bytes required for attribute keys might increase between the two calls to <b>listxattr</b>(). An application could handle this possibility using a loop that retries the call (perhaps up to a predetermined maximum number of attempts) with a larger buffer each time it fails with the error <b>ERANGE</b>. Calls to <b><a href="/docs/linux/man/2-getxattr/">getxattr</a></b>(2) could be handled similarly.</p>
<p>The following output was recorded by first creating a file, setting some extended file attributes, and then listing the attributes with the example program.</p> <h3>Example output</h3><pre>$<b> touch /tmp/foo</b>;
$<b> setfattr -n user.fred -v chocolate /tmp/foo</b>;
$<b> setfattr -n user.frieda -v bar /tmp/foo</b>;
$<b> setfattr -n user.empty /tmp/foo</b>;
$<b> ./listxattr /tmp/foo</b>;
user.fred: chocolate
user.frieda: bar
user.empty: &lt;no value&gt;
</pre><h3>Program source (listxattr.c)</h3>
<pre>#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;string.h&gt;
#include &lt;sys/xattr.h&gt;
int
main(int argc, char *argv[])
{
    char     *buf, *key, *val;
    ssize_t  buflen, keylen, vallen;
    if (argc != 2) {
        fprintf(stderr, &quot;Usage: %s path\n&quot;, argv[0]);
        exit(EXIT_FAILURE);
    }
    /*
     * Determine the length of the buffer needed.
     */
    buflen = listxattr(argv[1], NULL, 0);
    if (buflen == -1) {
        perror(&quot;listxattr&quot;);
        exit(EXIT_FAILURE);
    }
    if (buflen == 0) {
        printf(&quot;%s has no attributes.\n&quot;, argv[1]);
        exit(EXIT_SUCCESS);
    }
    /*
     * Allocate the buffer.
     */
    buf = malloc(buflen);
    if (buf == NULL) {
        perror(&quot;malloc&quot;);
        exit(EXIT_FAILURE);
    }
    /*
     * Copy the list of attribute keys to the buffer.
     */
    buflen = listxattr(argv[1], buf, buflen);
    if (buflen == -1) {
        perror(&quot;listxattr&quot;);
        exit(EXIT_FAILURE);
    }
    /*
     * Loop over the list of zero terminated strings with the
     * attribute keys.  Use the remaining buffer length to determine
     * the end of the list.
     */
    key = buf;
    while (buflen &gt; 0) {
        /*
         * Output attribute key.
         */
        printf(&quot;%s: &quot;, key);
        /*
         * Determine length of the value.
         */
        vallen = getxattr(argv[1], key, NULL, 0);
        if (vallen == -1)
            perror(&quot;getxattr&quot;);
        if (vallen &gt; 0) {
            /*
             * Allocate value buffer.
             * One extra byte is needed to append 0x00.
             */
            val = malloc(vallen + 1);
            if (val == NULL) {
                perror(&quot;malloc&quot;);
                exit(EXIT_FAILURE);
            }
            /*
             * Copy value to buffer.
             */
            vallen = getxattr(argv[1], key, val, vallen);
            if (vallen == -1) {
                perror(&quot;getxattr&quot;);
            } else {
                /*
                 * Output attribute value.
                 */
                val[vallen] = 0;
                printf(&quot;%s&quot;, val);
            }
            free(val);
        } else if (vallen == 0) {
            printf(&quot;&lt;no value&gt;&quot;);
        }
        printf(&quot;\n&quot;);
        /*
         * Forward to next attribute key.
         */
        keylen = strlen(key) + 1;
        buflen -= keylen;
        key += keylen;
    }
    free(buf);
    exit(EXIT_SUCCESS);
}
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-getfattr/">getfattr</a></b>(1), <b><a href="/docs/linux/man/1-setfattr/">setfattr</a></b>(1), <b><a href="/docs/linux/man/2-getxattr/">getxattr</a></b>(2), <b><a href="/docs/linux/man/2-open/">open</a></b>(2), <b><a href="/docs/linux/man/2-removexattr/">removexattr</a></b>(2), <b><a href="/docs/linux/man/2-setxattr/">setxattr</a></b>(2), <b><a href="/docs/linux/man/2-stat/">stat</a></b>(2), <b><a href="/docs/linux/man/7-symlink/">symlink</a></b>(7), <b><a href="/docs/linux/man/7-xattr/">xattr</a></b>(7)</p>
