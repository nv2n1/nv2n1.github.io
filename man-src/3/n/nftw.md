---
title: "nftw(3)"
name: "nftw"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nftw/"
description: "ftw, nftw – file tree walk"
---

<p>ftw, nftw – file tree walk</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ftw.h&gt;
int nftw(const char *dirpath,
        typeof(int (const char *fpath, const struct stat *sb,
                    int typeflag, struct FTW *ftwbuf))
            *fn,
        int nopenfd, int flags);
[[deprecated]]
int ftw(const char *dirpath,
        typeof(int (const char *fpath, const struct stat *sb,
                    int typeflag))
            *fn,
        int nopenfd);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>nftw():</p><pre><code>    _XOPEN_SOURCE &gt;= 500</code></pre><h2>DESCRIPTION</h2>
<p><b>nftw</b>() walks through the directory tree that is located under the directory <i>dirpath</i>, and calls <i>fn</i>() once for each entry in the tree. By default, directories are handled before the files and subdirectories they contain (preorder traversal).</p>
<p>To avoid using up all of the calling process's file descriptors, <i>nopenfd</i> specifies the maximum number of directories that <b>nftw</b>() will hold open simultaneously. When the search depth exceeds this, <b>nftw</b>() will become slower because directories have to be closed and reopened. <b>nftw</b>() uses at most one file descriptor for each level in the directory tree.</p>
<p>For each entry found in the tree, <b>nftw</b>() calls <i>fn</i>() with four arguments: <i>fpath</i>, <i>sb</i>, <i>typeflag</i>, and <i>ftwbuf</i>. <i>fpath</i> is the pathname of the entry, and is expressed either as a pathname relative to the calling process's current working directory at the time of the call to <b>nftw</b>(), if <i>dirpath</i> was expressed as a relative pathname, or as an absolute pathname, if <i>dirpath</i> was expressed as an absolute pathname. <i>sb</i> is a pointer to the <i>stat</i> structure returned by a call to <b><a href="/docs/linux/man/2-stat/">stat</a></b>(2) for <i>fpath</i>.</p>
<p>The <i>typeflag</i> argument passed to <i>fn</i>() is an integer that has one of the following values:</p>
<dl> 
<dt><b>FTW_F</b></dt> 
<dd><i>fpath</i> is a regular file.</dd> 
<dt><b>FTW_D</b></dt> 
<dd><i>fpath</i> is a directory.</dd> 
<dt><b>FTW_DNR</b></dt> 
<dd><i>fpath</i> is a directory which can't be read.</dd> 
<dt><b>FTW_DP</b></dt> 
<dd><i>fpath</i> is a directory, and <b>FTW_DEPTH</b> was specified in <i>flags</i>. (If <b>FTW_DEPTH</b> was not specified in <i>flags</i>, then directories will always be visited with <i>typeflag</i> set to <b>FTW_D</b>.) All of the files and subdirectories within <i>fpath</i> have been processed.</dd> 
<dt><b>FTW_NS</b></dt> 
<dd>The <b><a href="/docs/linux/man/2-stat/">stat</a></b>(2) call failed on <i>fpath</i>, which is not a symbolic link. The probable cause for this is that the caller had read permission on the parent directory, so that the filename <i>fpath</i> could be seen, but did not have execute permission, so that the file could not be reached for <b><a href="/docs/linux/man/2-stat/">stat</a></b>(2). The contents of the buffer pointed to by <i>sb</i> are undefined.</dd> 
<dt><b>FTW_SL</b></dt> 
<dd><i>fpath</i> is a symbolic link, and <b>FTW_PHYS</b> was set in <i>flags</i>.</dd> 
<dt><b>FTW_SLN</b></dt> 
<dd><i>fpath</i> is a symbolic link pointing to a nonexistent file. (This occurs only if <b>FTW_PHYS</b> is not set.) In this case the <i>sb</i> argument passed to <i>fn</i>() contains information returned by performing <b><a href="/docs/linux/man/2-lstat/">lstat</a></b>(2) on the &quot;dangling&quot; symbolic link. (But see BUGS.)</dd>
</dl>
<p>The fourth argument (<i>ftwbuf</i>) that <b>nftw</b>() supplies when calling <i>fn</i>() is a pointer to a structure of type <i>FTW</i>:</p>

<pre>struct FTW {
    int base;
    int level;
};
</pre><p><i>base</i> is the offset of the filename (i.e., basename component) in the pathname given in <i>fpath</i>. <i>level</i> is the depth of <i>fpath</i> in the directory tree, relative to the root of the tree (<i>dirpath</i>, which has depth 0).</p>
<p>To stop the tree walk, <i>fn</i>() returns a nonzero value; this value will become the return value of <b>nftw</b>(). As long as <i>fn</i>() returns 0, <b>nftw</b>() will continue either until it has traversed the entire tree, in which case it will return zero, or until it encounters an error (such as a <b><a href="/docs/linux/man/3-malloc/">malloc</a></b>(3) failure), in which case it will return -1.</p>
<p>Because <b>nftw</b>() uses dynamic data structures, the only safe way to exit out of a tree walk is to return a nonzero value from <i>fn</i>(). To allow a signal to terminate the walk without causing a memory leak, have the handler set a global flag that is checked by <i>fn</i>(). <i>Don't</i> use <b><a href="/docs/linux/man/3-longjmp/">longjmp</a></b>(3) unless the program is going to terminate.</p>
<p>The <i>flags</i> argument of <b>nftw</b>() is formed by ORing zero or more of the following flags:</p>
<dl> 
<dt><b>FTW_ACTIONRETVAL</b> (since glibc 2.3.3)</dt> 
<dd>If this glibc-specific flag is set, then <b>nftw</b>() handles the return value from <i>fn</i>() differently. <i>fn</i>() should return one of the following values:</dd>
</dl> <dl> 
<dt><b>FTW_CONTINUE</b></dt> 
<dd>Instructs <b>nftw</b>() to continue normally.</dd> 
<dt><b>FTW_SKIP_SIBLINGS</b></dt> 
<dd>If <i>fn</i>() returns this value, then siblings of the current entry will be skipped, and processing continues in the parent.</dd> 
<dt><b>FTW_SKIP_SUBTREE</b></dt> 
<dd>If <i>fn</i>() is called with an entry that is a directory (<i>typeflag</i> is <b>FTW_D</b>), this return value will prevent objects within that directory from being passed as arguments to <i>fn</i>(). <b>nftw</b>() continues processing with the next sibling of the directory.</dd> 
<dt><b>FTW_STOP</b></dt> 
<dd>Causes <b>nftw</b>() to return immediately with the return value <b>FTW_STOP</b>.</dd>
</dl>
<p>Other return values could be associated with new actions in the future; <i>fn</i>() should not return values other than those listed above.</p>
<p>The feature test macro <b>_GNU_SOURCE</b> must be defined (before including <i>any</i> header files) in order to obtain the definition of <b>FTW_ACTIONRETVAL</b> from <i>&lt;ftw.h&gt;</i>.</p> <dl> 
<dt><b>FTW_CHDIR</b></dt> 
<dd>If set, do a <b><a href="/docs/linux/man/2-chdir/">chdir</a></b>(2) to each directory before handling its contents. This is useful if the program needs to perform some action in the directory in which <i>fpath</i> resides. (Specifying this flag has no effect on the pathname that is passed in the <i>fpath</i> argument of <i>fn</i>.)</dd> 
<dt><b>FTW_DEPTH</b></dt> 
<dd>If set, do a post-order traversal, that is, call <i>fn</i>() for the directory itself <i>after</i> handling the contents of the directory and its subdirectories. (By default, each directory is handled <i>before</i> its contents.)</dd> 
<dt><b>FTW_MOUNT</b></dt> 
<dd>If set, stay within the same filesystem (i.e., do not cross mount points).</dd> 
<dt><b>FTW_PHYS</b></dt> 
<dd>If set, do not follow symbolic links. (This is what you want.) If not set, symbolic links are followed, but no file is reported twice.</dd>
<dd>If <b>FTW_PHYS</b> is not set, but <b>FTW_DEPTH</b> is set, then the function <i>fn</i>() is never called for a directory that would be a descendant of itself.</dd></dl> <h3>ftw()</h3>
<p><b>ftw</b>() is an older function that offers a subset of the functionality of <b>nftw</b>(). The notable differences are as follows:</p>
<dl> 
<dt>•</dt> 
<dd><b>ftw</b>() has no <i>flags</i> argument. It behaves the same as when <b>nftw</b>() is called with <i>flags</i> specified as zero.</dd> 
<dt>•</dt> 
<dd>The callback function, <i>fn</i>(), is not supplied with a fourth argument.</dd> 
<dt>•</dt> 
<dd>The range of values that is passed via the <i>typeflag</i> argument supplied to <i>fn</i>() is smaller: just <b>FTW_F</b>, <b>FTW_D</b>, <b>FTW_DNR</b>, <b>FTW_NS</b>, and (possibly) <b>FTW_SL</b>.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>These functions return 0 on success, and -1 if an error occurs.</p>
<p>If <i>fn</i>() returns nonzero, then the tree walk is terminated and the value returned by <i>fn</i>() is returned as the result of <b>ftw</b>() or <b>nftw</b>().</p>
<p>If <b>nftw</b>() is called with the <b>FTW_ACTIONRETVAL</b> flag, then the only nonzero value that should be used by <i>fn</i>() to terminate the tree walk is <b>FTW_STOP</b>, and that value is returned as the result of <b>nftw</b>().</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>nftw ()</td> <td>Thread safety</td> <td>MT-Safe cwd</td> </tr> <tr> <td>ftw ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>VERSIONS</h2>
<p>In some implementations (e.g., glibc), <b>ftw</b>() will never use <b>FTW_SL</b>; on other systems <b>FTW_SL</b> occurs only for symbolic links that do not point to an existing file; and again on other systems <b>ftw</b>() will use <b>FTW_SL</b> for each symbolic link. If <i>fpath</i> is a symbolic link and <b><a href="/docs/linux/man/2-stat/">stat</a></b>(2) failed, POSIX.1-2008 states that it is undefined whether <b>FTW_NS</b> or <b>FTW_SL</b> is passed in <i>typeflag</i>. For predictable results, use <b>nftw</b>().</p> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>HISTORY</h2>
<dl> 
<dt><b>ftw</b>()</dt> 
<dd>POSIX.1-2001, SVr4, SUSv1. POSIX.1-2008 marks it as obsolete.</dd> 
<dt><b>nftw</b>()</dt> 
<dd>glibc 2.1. POSIX.1-2001, SUSv1.</dd> 
<dt><b>FTW_SL</b></dt> 
<dd>POSIX.1-2001, SUSv1.</dd>
</dl> <h2>NOTES</h2>
<p>POSIX.1-2008 notes that the results are unspecified if <i>fn</i> does not preserve the current working directory.</p> <h2>BUGS</h2>
<p>According to POSIX.1-2008, when the <i>typeflag</i> argument passed to <i>fn</i>() contains <b>FTW_SLN</b>, the buffer pointed to by <i>sb</i> should contain information about the dangling symbolic link (obtained by calling <b><a href="/docs/linux/man/2-lstat/">lstat</a></b>(2) on the link). Early glibc versions correctly followed the POSIX specification on this point. However, as a result of a regression introduced in glibc 2.4, the contents of the buffer pointed to by <i>sb</i> were undefined when <b>FTW_SLN</b> is passed in <i>typeflag</i>. (More precisely, the contents of the buffer were left unchanged in this case.) This regression was eventually fixed in glibc 2.30, so that the glibc implementation (once more) follows the POSIX specification.</p> <h2>EXAMPLES</h2>
<p>The following program traverses the directory tree under the path named in its first command-line argument, or under the current directory if no argument is supplied. It displays various information about each file. The second command-line argument can be used to specify characters that control the value assigned to the <i>flags</i> argument when calling <b>nftw</b>().</p> <h3>Program source</h3>

<pre>#define _XOPEN_SOURCE 500
#include &lt;ftw.h&gt;
#include &lt;stdint.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;string.h&gt;
static int
display_info(const char *fpath, const struct stat *sb,
             int tflag, struct FTW *ftwbuf)
{
    printf(&quot;%-3s %2d &quot;,
           (tflag == FTW_D) ?   &quot;d&quot;   : (tflag == FTW_DNR) ? &quot;dnr&quot; :
           (tflag == FTW_DP) ?  &quot;dp&quot;  : (tflag == FTW_F) ?   &quot;f&quot; :
           (tflag == FTW_NS) ?  &quot;ns&quot;  : (tflag == FTW_SL) ?  &quot;sl&quot; :
           (tflag == FTW_SLN) ? &quot;sln&quot; : &quot;???&quot;,
           ftwbuf-&gt;level);
    if (tflag == FTW_NS)
        printf(&quot;-------&quot;);
    else
        printf(&quot;%7jd&quot;, (intmax_t) sb-&gt;st_size);
    printf(&quot;   %-40s %d %s\n&quot;,
           fpath, ftwbuf-&gt;base, fpath + ftwbuf-&gt;base);
    return 0;           /* To tell nftw() to continue */
}
int
main(int argc, char *argv[])
{
    int flags = 0;
    if (argc &gt; 2 &amp;&amp; strchr(argv[2], 'd') != NULL)
        flags |= FTW_DEPTH;
    if (argc &gt; 2 &amp;&amp; strchr(argv[2], 'p') != NULL)
        flags |= FTW_PHYS;
    if (nftw((argc &lt; 2) ? &quot;.&quot; : argv[1], display_info, 20, flags)
        == -1)
    {
        perror(&quot;nftw&quot;);
        exit(EXIT_FAILURE);
    }
    exit(EXIT_SUCCESS);
}
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-stat/">stat</a></b>(2), <b><a href="/docs/linux/man/3-fts/">fts</a></b>(3), <b><a href="/docs/linux/man/3-readdir/">readdir</a></b>(3)</p>
