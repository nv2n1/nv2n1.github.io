---

title: "fts_children(3)"
name: "fts_children"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fts_children/"
description: "fts, fts_open, fts_read, fts_children, fts_set, fts_close – traverse a file hierarchy"
---

<p>fts, fts_open, fts_read, fts_children, fts_set, fts_close – traverse a file hierarchy</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/types.h&gt;
#include &lt;sys/stat.h&gt;
#include &lt;fts.h&gt;
FTS *fts_open(char *const *path_argv, int options,
              typeof(int (const FTSENT **, const FTSENT **))
                  *_Nullable compar);
FTSENT *fts_read(FTS *ftsp);
FTSENT *fts_children(FTS *ftsp, int instr);
int fts_set(FTS *ftsp, FTSENT *f, int instr);
int fts_close(FTS *ftsp);</code></pre><h2>DESCRIPTION</h2>
<p>The fts functions are provided for traversing file hierarchies. A simple overview is that the <b>fts_open</b>() function returns a &quot;handle&quot; (of type <i>FTS *</i>) that refers to a file hierarchy &quot;stream&quot;. This handle is then supplied to the other fts functions. The function <b>fts_read</b>() returns a pointer to a structure describing one of the files in the file hierarchy. The function <b>fts_children</b>() returns a pointer to a linked list of structures, each of which describes one of the files contained in a directory in the hierarchy.</p>
<p>In general, directories are visited two distinguishable times; in preorder (before any of their descendants are visited) and in postorder (after all of their descendants have been visited). Files are visited once. It is possible to walk the hierarchy &quot;logically&quot; (visiting the files that symbolic links point to) or physically (visiting the symbolic links themselves), order the walk of the hierarchy or prune and/or revisit portions of the hierarchy.</p>
<p>Two structures (and associated types) are defined in the include file <i>&lt;fts.h&gt;</i>. The first type is <i>FTS</i>, the structure that represents the file hierarchy itself. The second type is <i>FTSENT</i>, the structure that represents a file in the file hierarchy. Normally, an <i>FTSENT</i> structure is returned for every file in the file hierarchy. In this manual page, &quot;file&quot; and &quot;FTSENT structure&quot; are generally interchangeable.</p>
<p>The <i>FTSENT</i> structure contains fields describing a file. The structure contains at least the following fields (there are additional fields that should be considered private to the implementation):</p>

<pre>typedef struct _ftsent {
    unsigned short  fts_info;     /* flags for FTSENT structure */
    char           *fts_accpath;  /* access path */
    char           *fts_path;     /* root path */
    short           fts_pathlen;  /* strlen(fts_path) +
                                     strlen(fts_name) */
    char           *fts_name;     /* filename */
    short           fts_namelen;  /* strlen(fts_name) */
    short           fts_level;    /* depth (-1 to N) */
    int             fts_errno;    /* file errno */
    long            fts_number;   /* local numeric value */
    void           *fts_pointer;  /* local address value */
    struct _ftsent *fts_parent;   /* parent directory */
    struct _ftsent *fts_link;     /* next file structure */
    struct _ftsent *fts_cycle;    /* cycle structure */
    struct stat    *fts_statp;    /* [l]stat(2) information */
} FTSENT;
</pre><p>These fields are defined as follows:</p>
<dl> 
<dt><i>fts_info</i></dt> 
<dd>One of the following values describing the returned <i>FTSENT</i> structure and the file it represents. With the exception of directories without errors (<b>FTS_D</b>), all of these entries are terminal, that is, they will not be revisited, nor will any of their descendants be visited.</dd>
</dl> <dl> 
<dt><b>FTS_D</b></dt> 
<dd>A directory being visited in preorder.</dd> 
<dt><b>FTS_DC</b></dt> 
<dd>A directory that causes a cycle in the tree. (The <i>fts_cycle</i> field of the <i>FTSENT</i> structure will be filled in as well.)</dd> 
<dt><b>FTS_DEFAULT</b></dt> 
<dd>Any <i>FTSENT</i> structure that represents a file type not explicitly described by one of the other <i>fts_info</i> values.</dd> 
<dt><b>FTS_DNR</b></dt> 
<dd>A directory which cannot be read. This is an error return, and the <i>fts_errno</i> field will be set to indicate what caused the error.</dd> 
<dt><b>FTS_DOT</b></dt> 
<dd>A file named &quot;.&quot; or &quot;..&quot; which was not specified as a filename to <b>fts_open</b>() (see <b>FTS_SEEDOT</b>).</dd> 
<dt><b>FTS_DP</b></dt> 
<dd>A directory being visited in postorder. The contents of the <i>FTSENT</i> structure will be unchanged from when it was returned in preorder, that is, with the <i>fts_info</i> field set to <b>FTS_D</b>.</dd> 
<dt><b>FTS_ERR</b></dt> 
<dd>This is an error return, and the <i>fts_errno</i> field will be set to indicate what caused the error.</dd> 
<dt><b>FTS_F</b></dt> 
<dd>A regular file.</dd> 
<dt><b>FTS_NS</b></dt> 
<dd>A file for which no [<b>l</b>]<b><a href="/docs/linux/man/2-stat/">stat</a></b>(2) information was available. The contents of the <i>fts_statp</i> field are undefined. This is an error return, and the <i>fts_errno</i> field will be set to indicate what caused the error.</dd> 
<dt><b>FTS_NSOK</b></dt> 
<dd>A file for which no [<b>l</b>]<b><a href="/docs/linux/man/2-stat/">stat</a></b>(2) information was requested. The contents of the <i>fts_statp</i> field are undefined.</dd> 
<dt><b>FTS_SL</b></dt> 
<dd>A symbolic link.</dd> 
<dt><b>FTS_SLNONE</b></dt> 
<dd>A symbolic link with a nonexistent target. The contents of the <i>fts_statp</i> field reference the file characteristic information for the symbolic link itself.</dd>
</dl> <dl> 
<dt><i>fts_accpath</i></dt> 
<dd>A path for accessing the file from the current directory.</dd> 
<dt><i>fts_path</i></dt> 
<dd>The path for the file relative to the root of the traversal. This path contains the path specified to <b>fts_open</b>() as a prefix.</dd> 
<dt><i>fts_pathlen</i></dt> 
<dd>The sum of the lengths of the strings referenced by <i>fts_path</i> and <i>fts_name</i>.</dd> 
<dt><i>fts_name</i></dt> 
<dd>The name of the file.</dd> 
<dt><i>fts_namelen</i></dt> 
<dd>The length of the string referenced by <i>fts_name</i>.</dd> 
<dt><i>fts_level</i></dt> 
<dd>The depth of the traversal, numbered from -1 to N, where this file was found. The <i>FTSENT</i> structure representing the parent of the starting point (or root) of the traversal is numbered -1, and the <i>FTSENT</i> structure for the root itself is numbered 0.</dd> 
<dt><i>fts_errno</i></dt> 
<dd>If <b>fts_children</b>() or <b>fts_read</b>() returns an <i>FTSENT</i> structure whose <i>fts_info</i> field is set to <b>FTS_DNR</b>, <b>FTS_ERR</b>, or <b>FTS_NS</b>, the <i>fts_errno</i> field contains the error number (i.e., the <i>errno</i> value) specifying the error. Otherwise, the contents of the <i>fts_errno</i> field are undefined.</dd> 
<dt><i>fts_number</i></dt> 
<dd>This field is provided for the use of the application program and is not modified by the fts functions. It is initialized to 0.</dd> 
<dt><i>fts_pointer</i></dt> 
<dd>This field is provided for the use of the application program and is not modified by the fts functions. It is initialized to NULL.</dd> 
<dt><i>fts_parent</i></dt> 
<dd>A pointer to the <i>FTSENT</i> structure referencing the file in the hierarchy immediately above the current file, that is, the directory of which this file is a member. A parent structure for the initial entry point is provided as well, however, only the <i>fts_level</i>, <i>fts_number</i>, and <i>fts_pointer</i> fields are guaranteed to be initialized.</dd> 
<dt><i>fts_link</i></dt> 
<dd>Upon return from the <b>fts_children</b>() function, the <i>fts_link</i> field points to the next structure in the NULL-terminated linked list of directory members. Otherwise, the contents of the <i>fts_link</i> field are undefined.</dd> 
<dt><i>fts_cycle</i></dt> 
<dd>If a directory causes a cycle in the hierarchy (see <b>FTS_DC</b>), either because of a hard link between two directories, or a symbolic link pointing to a directory, the <i>fts_cycle</i> field of the structure will point to the <i>FTSENT</i> structure in the hierarchy that references the same file as the current <i>FTSENT</i> structure. Otherwise, the contents of the <i>fts_cycle</i> field are undefined.</dd> 
<dt><i>fts_statp</i></dt> 
<dd>A pointer to [<b>l</b>]<b><a href="/docs/linux/man/2-stat/">stat</a></b>(2) information for the file.</dd>
</dl>
<p>A single buffer is used for all of the paths of all of the files in the file hierarchy. Therefore, the <i>fts_path</i> and <i>fts_accpath</i> fields are guaranteed to be null-terminated <i>only</i> for the file most recently returned by <b>fts_read</b>(). To use these fields to reference any files represented by other <i>FTSENT</i> structures will require that the path buffer be modified using the information contained in that <i>FTSENT</i> structure's <i>fts_pathlen</i> field. Any such modifications should be undone before further calls to <b>fts_read</b>() are attempted. The <i>fts_name</i> field is always null-terminated.</p> <h3>fts_open()</h3>
<p>The <b>fts_open</b>() function takes a pointer to an array of character pointers naming one or more paths which make up a logical file hierarchy to be traversed. The array must be terminated by a null pointer.</p>
<p>There are a number of options, at least one of which (either <b>FTS_LOGICAL</b> or <b>FTS_PHYSICAL</b>) must be specified. The options are selected by ORing the following values:</p>
<dl> 
<dt><b>FTS_LOGICAL</b></dt> 
<dd>This option causes the fts routines to return <i>FTSENT</i> structures for the targets of symbolic links instead of the symbolic links themselves. If this option is set, the only symbolic links for which <i>FTSENT</i> structures are returned to the application are those referencing nonexistent files: the <i>fts_statp</i> field is obtained via <b><a href="/docs/linux/man/2-stat/">stat</a></b>(2) with a fallback to <b><a href="/docs/linux/man/2-lstat/">lstat</a></b>(2).</dd> 
<dt><b>FTS_PHYSICAL</b></dt> 
<dd>This option causes the fts routines to return <i>FTSENT</i> structures for symbolic links themselves instead of the target files they point to. If this option is set, <i>FTSENT</i> structures for all symbolic links in the hierarchy are returned to the application: the <i>fts_statp</i> field is obtained via <b><a href="/docs/linux/man/2-lstat/">lstat</a></b>(2).</dd> 
<dt><b>FTS_COMFOLLOW</b></dt> 
<dd>This option causes any symbolic link specified as a root path to be followed immediately, as if via <b>FTS_LOGICAL</b>, regardless of the primary mode.</dd> 
<dt><b>FTS_NOCHDIR</b></dt> 
<dd>As a performance optimization, the fts functions change directories as they walk the file hierarchy. This has the side-effect that an application cannot rely on being in any particular directory during the traversal. This option turns off this optimization, and the fts functions will not change the current directory. Note that applications should not themselves change their current directory and try to access files unless <b>FTS_NOCHDIR</b> is specified and absolute pathnames were provided as arguments to <b>fts_open</b>().</dd> 
<dt><b>FTS_NOSTAT</b></dt> 
<dd>By default, returned <i>FTSENT</i> structures reference file characteristic information (the <i>fts_statp</i> field) for each file visited. This option relaxes that requirement as a performance optimization, allowing the fts functions to set the <i>fts_info</i> field to <b>FTS_NSOK</b> and leave the contents of the <i>fts_statp</i> field undefined.</dd> 
<dt><b>FTS_SEEDOT</b></dt> 
<dd>By default, unless they are specified as path arguments to <b>fts_open</b>(), any files named &quot;.&quot; or &quot;..&quot; encountered in the file hierarchy are ignored. This option causes the fts routines to return <i>FTSENT</i> structures for them.</dd> 
<dt><b>FTS_XDEV</b></dt> 
<dd>This option prevents fts from descending into directories that have a different device number than the file from which the descent began.</dd>
</dl>
<p>The argument <b>compar</b>() specifies a user-defined function which may be used to order the traversal of the hierarchy. It takes two pointers to pointers to <i>FTSENT</i> structures as arguments and should return a negative value, zero, or a positive value to indicate if the file referenced by its first argument comes before, in any order with respect to, or after, the file referenced by its second argument. The <i>fts_accpath</i>, <i>fts_path</i>, and <i>fts_pathlen</i> fields of the <i>FTSENT</i> structures may <i>never</i> be used in this comparison. If the <i>fts_info</i> field is set to <b>FTS_NS</b> or <b>FTS_NSOK</b>, the <i>fts_statp</i> field may not either. If the <b>compar</b>() argument is NULL, the directory traversal order is in the order listed in <i>path_argv</i> for the root paths, and in the order listed in the directory for everything else.</p> <h3>fts_read()</h3>
<p>The <b>fts_read</b>() function returns a pointer to an <i>FTSENT</i> structure describing a file in the hierarchy. Directories (that are readable and do not cause cycles) are visited at least twice, once in preorder and once in postorder. All other files are visited at least once. (Hard links between directories that do not cause cycles or symbolic links to symbolic links may cause files to be visited more than once, or directories more than twice.)</p>
<p>If all the members of the hierarchy have been returned, <b>fts_read</b>() returns NULL and sets <i>errno</i> to 0. If an error unrelated to a file in the hierarchy occurs, <b>fts_read</b>() returns NULL and sets <i>errno</i> to indicate the error. If an error related to a returned file occurs, a pointer to an <i>FTSENT</i> structure is returned, and <i>errno</i> may or may not have been set (see <i>fts_info</i>).</p>
<p>The <i>FTSENT</i> structures returned by <b>fts_read</b>() may be overwritten after a call to <b>fts_close</b>() on the same file hierarchy stream, or, after a call to <b>fts_read</b>() on the same file hierarchy stream unless they represent a file of type directory, in which case they will not be overwritten until after a call to <b>fts_read</b>() after the <i>FTSENT</i> structure has been returned by the function <b>fts_read</b>() in postorder.</p> <h3>fts_children()</h3>
<p>The <b>fts_children</b>() function returns a pointer to an <i>FTSENT</i> structure describing the first entry in a NULL-terminated linked list of the files in the directory represented by the <i>FTSENT</i> structure most recently returned by <b>fts_read</b>(). The list is linked through the <i>fts_link</i> field of the <i>FTSENT</i> structure, and is ordered by the user-specified comparison function, if any. Repeated calls to <b>fts_children</b>() will re-create this linked list.</p>
<p>As a special case, if <b>fts_read</b>() has not yet been called for a hierarchy, <b>fts_children</b>() will return a pointer to the files in the logical directory specified to <b>fts_open</b>(), that is, the arguments specified to <b>fts_open</b>(). Otherwise, if the <i>FTSENT</i> structure most recently returned by <b>fts_read</b>() is not a directory being visited in preorder, or the directory does not contain any files, <b>fts_children</b>() returns NULL and sets <i>errno</i> to zero. If an error occurs, <b>fts_children</b>() returns NULL and sets <i>errno</i> to indicate the error.</p>
<p>The <i>FTSENT</i> structures returned by <b>fts_children</b>() may be overwritten after a call to <b>fts_children</b>(), <b>fts_close</b>(), or <b>fts_read</b>() on the same file hierarchy stream.</p>
<p>The <i>instr</i> argument is either zero or the following value:</p>
<dl> 
<dt><b>FTS_NAMEONLY</b></dt> 
<dd>Only the names of the files are needed. The contents of all the fields in the returned linked list of structures are undefined with the exception of the <i>fts_name</i> and <i>fts_namelen</i> fields.</dd>
</dl> <h3>fts_set()</h3>
<p>The function <b>fts_set</b>() allows the user application to determine further processing for the file <i>f</i> of the stream <i>ftsp</i>. The <b>fts_set</b>() function returns 0 on success, and -1 if an error occurs.</p>
<p>The <i>instr</i> argument is either 0 (meaning &quot;do nothing&quot;) or one of the following values:</p>
<dl> 
<dt><b>FTS_AGAIN</b></dt> 
<dd>Revisit the file; any file type may be revisited. The next call to <b>fts_read</b>() will return the referenced file. The <i>fts_stat</i> and <i>fts_info</i> fields of the structure will be reinitialized at that time, but no other fields will have been changed. This option is meaningful only for the most recently returned file from <b>fts_read</b>(). Normal use is for postorder directory visits, where it causes the directory to be revisited (in both preorder and postorder) as well as all of its descendants.</dd> 
<dt><b>FTS_FOLLOW</b></dt> 
<dd>The referenced file must be a symbolic link. If the referenced file is the one most recently returned by <b>fts_read</b>(), the next call to <b>fts_read</b>() returns the file with the <i>fts_info</i> and <i>fts_statp</i> fields reinitialized to reflect the target of the symbolic link instead of the symbolic link itself. If the file is one of those most recently returned by <b>fts_children</b>(), the <i>fts_info</i> and <i>fts_statp</i> fields of the structure, when returned by <b>fts_read</b>(), will reflect the target of the symbolic link instead of the symbolic link itself. In either case, if the target of the symbolic link does not exist, the fields of the returned structure will be unchanged and the <i>fts_info</i> field will be set to <b>FTS_SLNONE</b>.</dd>
<dd>If the target of the link is a directory, the preorder return, followed by the return of all of its descendants, followed by a postorder return, is done.</dd></dl>
<dl> 
<dt><b>FTS_SKIP</b></dt> 
<dd>No descendants of this file are visited. The file may be one of those most recently returned by either <b>fts_children</b>() or <b>fts_read</b>().</dd>
</dl> <h3>fts_close()</h3>
<p>The <b>fts_close</b>() function closes the file hierarchy stream referred to by <i>ftsp</i> and restores the current directory to the directory from which <b>fts_open</b>() was called to open <i>ftsp</i>. The <b>fts_close</b>() function returns 0 on success, and -1 if an error occurs.</p> <h2>ERRORS</h2>
<p>The function <b>fts_open</b>() may fail and set <i>errno</i> for any of the errors specified for <b><a href="/docs/linux/man/2-open/">open</a></b>(2) and <b><a href="/docs/linux/man/3-malloc/">malloc</a></b>(3).</p>
<p>In addition, <b>fts_open</b>() may fail and set <i>errno</i> as follows:</p>
<dl> 
<dt><b>ENOENT</b></dt> 
<dd>Any element of <i>path_argv</i> was an empty string.</dd>
</dl>
<p>The function <b>fts_close</b>() may fail and set <i>errno</i> for any of the errors specified for <b><a href="/docs/linux/man/2-chdir/">chdir</a></b>(2) and <b><a href="/docs/linux/man/2-close/">close</a></b>(2).</p>
<p>The functions <b>fts_read</b>() and <b>fts_children</b>() may fail and set <i>errno</i> for any of the errors specified for <b><a href="/docs/linux/man/2-chdir/">chdir</a></b>(2), <b><a href="/docs/linux/man/3-malloc/">malloc</a></b>(3), <b>opendir</b>(3), <b><a href="/docs/linux/man/3-readdir/">readdir</a></b>(3), and [<b>l</b>]<b><a href="/docs/linux/man/2-stat/">stat</a></b>(2).</p>
<p>In addition, <b>fts_children</b>(), <b>fts_open</b>(), and <b>fts_set</b>() may fail and set <i>errno</i> as follows:</p>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd><i>options</i> or <i>instr</i> was invalid.</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>fts_open (), fts_set (), fts_close ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr> <tr> <td>fts_read (), fts_children ()</td> <td>Thread safety</td> <td>MT-Unsafe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>None.</p> <h2>HISTORY</h2>
<p>glibc 2. 4.4BSD.</p> <h2>BUGS</h2>
<p>Before glibc 2.23, all of the APIs described in this man page are not safe when compiling a program using the LFS APIs (e.g., when compiling with <i>-D_FILE_OFFSET_BITS=64</i>).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-find/">find</a></b>(1), <b><a href="/docs/linux/man/2-chdir/">chdir</a></b>(2), <b><a href="/docs/linux/man/2-lstat/">lstat</a></b>(2), <b><a href="/docs/linux/man/2-stat/">stat</a></b>(2), <b><a href="/docs/linux/man/3-ftw/">ftw</a></b>(3), <b><a href="/docs/linux/man/3-qsort/">qsort</a></b>(3)</p>
