---
title: "ef_list_expansions(3)"
name: "ef_list_expansions"
section: "3"
letter: "e"
url: "/docs/linux/man/3-ef_list_expansions/"
description: "ef_expand_file, del_ExpandFile, ef_last_error, ef_list_expansions, new_ExpandFile – expand filenames containing ~user/$envvar and wildcard expressions"
---

<p>ef_expand_file, del_ExpandFile, ef_last_error, ef_list_expansions, new_ExpandFile – expand filenames containing ~user/$envvar and wildcard expressions</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libtecla.h&gt;
ExpandFile *new_ExpandFile(void);
ExpandFile *del_ExpandFile(ExpandFile *ef);
FileExpansion *ef_expand_file(ExpandFile *ef,
                              const char *path,
                              int pathlen);
int ef_list_expansions(FileExpansion *result, FILE *fp,
                       int term_width);
const char *ef_last_error(ExpandFile *ef);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>ef_expand_file()</b> function is part of the tecla library (see the libtecla(3) man page). It expands a specified filename, converting <b>~user/</b> and <b>~/</b> expressions at the start of the filename to the corresponding home directories, replacing <b>$envvar</b> with the value of the corresponding environment variable, and then, if there are any wildcards, matching these against existing filenames. Backslashes in the input filename are interpreted as escaping any special meanings of the characters that follow them. Only backslahes that are themselves preceded by backslashes are preserved in the expanded filename.</p>
<p>In the presence of wildcards, the returned list of filenames only includes the names of existing files which match the wildcards. Otherwise, the original filename is returned after expansion of tilde and dollar expressions, and the result is not checked against existing files. This mimics the file-globbing behavior of the unix <b>tcsh</b> shell.</p>
<p>The supported wildcards and their meanings are:</p>
<pre>  *        -  Match any sequence of zero or more characters.
  ?        -  Match any single character.
  [chars]  -  Match any single character that appears in
              'chars'.  If 'chars' contains an expression of
              the form a-b, then any character between a and
              b, including a and b, matches. The '-'
              character looses its special meaning as a
              range specifier when it appears at the start
              of the sequence of characters. The ']'
              character also looses its significance as the
              terminator of the range expression if it
              appears immediately after the opening '[', at
              which point it is treated one of the
              characters of the range. If you want both '-'
              and ']' to be part of the range, the '-'
              should come first and the ']' second.
              
  [^chars] -  The same as [chars] except that it matches any
              single character that doesn't appear in
              'chars'.</pre>
<p>Note that wildcards never match the initial dot in filenames that start with '.'. The initial '.' must be explicitly specified in the filename. This again mimics the globbing behavior of most unix shells, and its rational is based in the fact that in unix, files with names that start with '.' are usually hidden configuration files, which are not listed by default by the ls command.</p>
<p>The following is a complete example of how to use the file expansion function.</p>

<pre>  #include &lt;stdio.h&gt;
  #include &lt;libtecla.h&gt;
  int main(int argc, char *argv[])
  {
    ExpandFile *ef;      /* The expansion resource object */
    char *filename;      /* The filename being expanded */
    FileExpansion *expn; /* The results of the expansion */
    int i;
    ef = new_ExpandFile();
    if(!ef)
      return 1;
    for(arg = *(argv++); arg; arg = *(argv++)) {
      if((expn = ef_expand_file(ef, arg, -1)) == NULL) {
        fprintf(stderr, &quot;Error expanding %s (%s).\n&quot;, arg,
                         ef_last_error(ef));
      } else {
        printf(&quot;%s matches the following files:\n&quot;, arg);
        for(i=0; i&lt;expn-&gt;nfile; i++)
          printf(&quot; %s\n&quot;, expn-&gt;files[i]);
      }
    }
    ef = del_ExpandFile(ef);
    return 0;
  }</pre>
<p>Descriptions of the functions used above are as follows:</p>

<pre>  ExpandFile *new_ExpandFile(void)</pre>
<p>This function creates the resources used by the <b>ef_expand_file()</b> function. In particular, it maintains the memory that is used to record the array of matching filenames that is returned by <b>ef_expand_file()</b>. This array is expanded as needed, so there is no built in limit to the number of files that can be matched.</p>

<pre>  ExpandFile *del_ExpandFile(ExpandFile *ef)</pre>
<p>This function deletes the resources that were returned by a previous call to <b>new_ExpandFile()</b>. It always returns <b>NULL</b> (ie a deleted object). It does nothing if the <b>ef</b> argument is <b>NULL</b>.</p>
<p>A container of the following type is returned by <b>ef_expand_file()</b>.</p>

<pre>  typedef struct {
    int exists;   /* True if the files in files[] exist */
    int nfile;    /* The number of files in files[] */
    char **files; /* An array of 'nfile' filenames. */
  } FileExpansion;</pre>

<pre>  FileExpansion *ef_expand_file(ExpandFile *ef,
                                const char *path,
                                int pathlen)</pre>
<p>The <b>ef_expand_file()</b> function performs filename expansion, as documented at the start of this section. Its first argument is a resource object returned by <b>new_ExpandFile()</b>. A pointer to the start of the filename to be matched is passed via the <b>path</b> argument. This must be a normal <b>NUL</b> terminated string, but unless a length of -1 is passed in <b>pathlen</b>, only the first <b>pathlen</b> characters will be used in the filename expansion. If the length is specified as -1, the whole of the string will be expanded.</p>
<p>The function returns a pointer to a container who's contents are the results of the expansion. If there were no wildcards in the filename, the <b>nfile</b> member will be 1, and the <b>exists</b> member should be queried if it is important to know if the expanded file currently exists or not. If there were wildcards, then the contained <b>files[]</b> array will contain the names of the <b>nfile</b> existing files that matched the wildcarded filename, and the <b>exists</b> member will have the value 1. Note that the returned container belongs to the specified <b>ef</b> object, and its contents will change on each call, so if you need to retain the results of more than one call to <b>ef_expand_file()</b>, you should either make a private copy of the returned results, or create multiple file-expansion resource objects via multiple calls to <b>new_ExpandFile()</b>.</p>
<p>On error, <b>NULL</b> is returned, and an explanation of the error can be determined by calling <b>ef_last_error(ef)</b>.</p>

<pre>  const char *ef_last_error(ExpandFile *ef)</pre>
<p>This function returns the message which describes the error that occurred on the last call to <b>ef_expand_file()</b>, for the given <b>(ExpandFile *ef)</b> resource object.</p>

<pre>  int ef_list_expansions(FileExpansion *result, FILE *fp,
                         int terminal_width);</pre>
<p>The <b>ef_list_expansions()</b> function provides a convenient way to list the filename expansions returned by <b>ef_expand_file()</b>. Like the unix <b>ls</b> command, it arranges the filenames into equal width columns, each column having the width of the largest file. The number of columns used is thus determined by the length of the longest filename, and the specified terminal width. Beware that filenames that are longer than the specified terminal width are printed without being truncated, so output longer than the specified terminal width can occur. The list is written to the stdio stream specified by the <b>fp</b> argument.</p>
 <h2>THREAD SAFETY</h2>
<p>In multi-threaded programs, you should use the <b>libtecla_r.a</b> version of the library. This uses POSIX reentrant functions where available (hence the <b>_r</b> suffix), and disables features that rely on non-reentrant system functions. Currently there are no features disabled in this module.</p>
<p>Using the <b>libtecla_r.a</b> version of the library, it is safe to use the facilities of this module in multiple threads, provided that each thread uses a separately allocated <b>ExpandFile</b> object. In other words, if two threads want to do file expansion, they should each call <b>new_ExpandFile()</b> to allocate their own file-expansion objects.</p>
 <h2>FILES</h2>
<pre>libtecla.a    -    The tecla library
libtecla.h    -    The tecla header file.</pre>
 <h2>SEE ALSO</h2>
<pre>libtecla(3), gl_get_line(3), cpl_complete_word(3),
pca_lookup_file(3)</pre>
 <h2>AUTHOR</h2>
<p>Martin Shepherd (mcs@astro.caltech.edu)</p>
