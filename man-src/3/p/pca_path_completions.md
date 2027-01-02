---
title: "pca_path_completions(3)"
name: "pca_path_completions"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pca_path_completions/"
description: "pca_path_completions – lookup a file in a list of directories"
---

<p>pca_lookup_file, del_PathCache, del_PcaPathConf, new_PathCache, new_PcaPathConf, pca_last_error, pca_path_completions, pca_scan_path, pca_set_check_fn, ppc_file_start, ppc_literal_escapes – lookup a file in a list of directories</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libtecla.h&gt;
PathCache *new_PathCache(void);
PathCache *del_PathCache(PathCache *pc);
int pca_scan_path(PathCache *pc, const char *path);
void pca_set_check_fn(PathCache *pc, CplCheckFn *check_fn,
                      void *data);
char *pca_lookup_file(PathCache *pc, const char *name,
                      int name_len, int literal);
const char *pca_last_error(PathCache *pc);
CPL_MATCH_FN(pca_path_completions);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>PathCache</b> object is part of the tecla library (see the libtecla(3) man page).</p>
<p><b>PathCache</b> objects allow an application to search for files in any colon separated list of directories, such as the unix execution PATH environment variable. Files in absolute directories are cached in a <b>PathCache</b> object, whereas relative directories are scanned as needed. Using a <b>PathCache</b> object, you can look up the full pathname of a simple filename, or you can obtain a list of the possible completions of a given filename prefix. By default all files in the list of directories are targets for lookup and completion, but a versatile mechanism is provided for only selecting specific types of files. The obvious application of this facility is to provide Tab-completion and lookup of executable commands in the unix PATH, so an optional callback which rejects all but executable files, is provided.</p>
 <h2>AN EXAMPLE</h2>
<p>Under UNIX, the following example program looks up and displays the full pathnames of each of the command names on the command line.</p>

<pre>  #include &lt;stdio.h&gt;
  #include &lt;stdlib.h&gt;
  #include &lt;libtecla.h&gt;
  int main(int argc, char *argv[])
  {
    int i;
  /*
   * Create a cache for executable files.
   */
    PathCache *pc = new_PathCache();
    if(!pc)
      exit(1);
  /*
   * Scan the user's PATH for executables.
   */
    if(pca_scan_path(pc, getenv(&quot;PATH&quot;))) {
      fprintf(stderr, &quot;%s\n&quot;, pca_last_error(pc));
      exit(1);
    }
  /*
   * Arrange to only report executable files.
   */
   pca_set_check_fn(pc, cpl_check_exe, NULL);
  /*
   * Lookup and display the full pathname of each of the
   * commands listed on the command line.
   */
    for(i=1; i&lt;argc; i++) {
      char *cmd = pca_lookup_file(pc, argv[i], -1, 0);
      printf(&quot;The full pathname of '%s' is %s\n&quot;, argv[i],
             cmd ? cmd : &quot;unknown&quot;);
    }
    pc = del_PathCache(pc);  /* Clean up */
    return 0;
  }</pre>
<p>The following is an example of what this does on my laptop under linux:</p>

<pre>  $ ./example less more blob
  The full pathname of 'less' is /usr/bin/less
  The full pathname of 'more' is /bin/more
  The full pathname of 'blob' is unknown
  $ </pre>
 <h2>FUNCTION DESCRIPTIONS</h2>
<p>In order to use the facilities of this module, you must first allocate a <b>PathCache</b> object by calling the <b>new_PathCache()</b> constructor function.</p>

<pre>  PathCache *new_PathCache(void)</pre>
<p>This function creates the resources needed to cache and lookup files in a list of directories. It returns <b>NULL</b> on error.</p>
 <h2>POPULATING THE CACHE</h2>
<p>Once you have created a cache, it needs to be populated with files. To do this, call the <b>pca_scan_path()</b> function.</p>

<pre>  int pca_scan_path(PathCache *pc, const char *path);</pre>
<p>Whenever this function is called, it discards the current contents of the cache, then scans the list of directories specified in its <b>path</b> argument for files. The <b>path</b> argument must be a string containing a colon-separated list of directories, such as <b>&quot;/usr/bin:/home/mcs/bin:.&quot;</b>. This can include directories specified by absolute pathnames such as <b>&quot;/usr/bin&quot;</b>, as well as sub-directories specified by relative pathnames such as <b>&quot;.&quot;</b> or <b>&quot;bin&quot;</b>. Files in the absolute directories are immediately cached in the specified <b>PathCache</b> object, whereas sub-directories, whose identities obviously change whenever the current working directory is changed, are marked to be scanned on the fly whenever a file is looked up.</p>
<p>On success this function return <b>0</b>. On error it returns <b>1</b>, and a description of the error can be obtained by calling <b>pca_last_error(pc)</b>.</p>
 <h2>LOOKING UP FILES</h2>
<p>Once the cache has been populated with files, you can look up the full pathname of a file, simply by specifying its filename to <b>pca_lookup_file()</b>.</p>

<pre>  char *pca_lookup_file(PathCache *pc, const char *name,
                        int name_len, int literal);</pre>
<p>To make it possible to pass this function a filename which is actually part of a longer string, the <b>name_len</b> argument can be used to specify the length of the filename at the start of the <b>name[]</b> argument. If you pass <b>-1</b> for this length, the length of the string will be determined with <b>strlen()</b>. If the <b>name[]</b> string might contain backslashes that escape the special meanings of spaces and tabs within the filename, give the <b>literal</b> argument, the value <b>0</b>. Otherwise, if backslashes should be treated as normal characters, pass <b>1</b> for the value of the <b>literal</b> argument.</p>
 <h2>FILENAME COMPLETION</h2>
<p>Looking up the potential completions of a filename-prefix in the filename cache, is achieved by passing the provided <b>pca_path_completions()</b> callback function to the <b>cpl_complete_word()</b> function (see the <b>cpl_complete_word(3)</b> man page).</p>

<pre>  CPL_MATCH_FN(pca_path_completions);</pre>
<p>This callback requires that its <b>data</b> argument be a pointer to a <b>PcaPathConf</b> object. Configuration objects of this type are allocated by calling <b>new_PcaPathConf()</b>.</p>

<pre>  PcaPathConf *new_PcaPathConf(PathCache *pc);</pre>
<p>This function returns an object initialized with default configuration parameters, which determine how the <b>cpl_path_completions()</b> callback function behaves. The functions which allow you to individually change these parameters are discussed below.</p>
<p>By default, the <b>pca_path_completions()</b> callback function searches backwards for the start of the filename being completed, looking for the first un-escaped space or the start of the input line. If you wish to specify a different location, call <b>ppc_file_start()</b> with the index at which the filename starts in the input line. Passing <b>start_index=-1</b> re-enables the default behavior.</p>

<pre>  void ppc_file_start(PcaPathConf *ppc, int start_index);</pre>
<p>By default, when <b>pca_path_completions()</b> looks at a filename in the input line, each lone backslash in the input line is interpreted as being a special character which removes any special significance of the character which follows it, such as a space which should be taken as part of the filename rather than delimiting the start of the filename. These backslashes are thus ignored while looking for completions, and subsequently added before spaces, tabs and literal backslashes in the list of completions. To have unescaped backslashes treated as normal characters, call <b>ppc_literal_escapes()</b> with a non-zero value in its <b>literal</b> argument.</p>

<pre>  void ppc_literal_escapes(PcaPathConf *ppc, int literal);</pre>
<p>When you have finished with a <b>PcaPathConf</b> variable, you can pass it to the <b>del_PcaPathConf()</b> destructor function to reclaim its memory.</p>

<pre>  PcaPathConf *del_PcaPathConf(PcaPathConf *ppc);</pre>

 <h2>BEING SELECTIVE</h2>
<p>If you are only interested in certain types or files, such as, for example, executable files, or files whose names end in a particular suffix, you can arrange for the file completion and lookup functions to be selective in the filenames that they return. This is done by registering a callback function with your <b>PathCache</b> object. Thereafter, whenever a filename is found which either matches a filename being looked up, or matches a prefix which is being completed, your callback function will be called with the full pathname of the file, plus any application-specific data that you provide, and if the callback returns <b>1</b> the filename will be reported as a match, and if it returns <b>0</b>, it will be ignored. Suitable callback functions and their prototypes should be declared with the following macro. The <b>CplCheckFn</b> <b>typedef</b> is also provided in case you wish to declare pointers to such functions.</p>

<pre>  #define CPL_CHECK_FN(fn) int (fn)(void *data, \
                                    const char *pathname)
  typedef CPL_CHECK_FN(CplCheckFn);</pre>
<p>Registering one of these functions involves calling the <b>pca_set_check_fn()</b> function. In addition to the callback function, passed via the <b>check_fn</b> argument, you can pass a pointer to anything via the <b>data</b> argument. This pointer will be passed on to your callback function, via its own <b>data</b> argument, whenever it is called, so this provides a way to pass appplication specific data to your callback.</p>

<pre>  void pca_set_check_fn(PathCache *pc, CplCheckFn *check_fn,
                        void *data);</pre>
<p>Note that these callbacks are passed the full pathname of each matching file, so the decision about whether a file is of interest can be based on any property of the file, not just its filename. As an example, the provided <b>cpl_check_exe()</b> callback function looks at the executable permissions of the file and the permissions of its parent directories, and only returns <b>1</b> if the user has execute permission to the file. This callback function can thus be used to lookup or complete command names found in the directories listed in the user's <b>PATH</b> environment variable. The example program given earlier in this man page provides a demonstration of this.</p>
<p>Beware that if somebody tries to complete an empty string, your callback will get called once for every file in the cache, which could number in the thousands. If your callback does anything time consuming, this could result in an unacceptable delay for the user, so callbacks should be kept short.</p>
<p>To improve performance, whenever one of these callbacks is called, the choice that it makes is cached, and the next time the corresponding file is looked up, instead of calling the callback again, the cached record of whether it was accepted or rejected is used. Thus if somebody tries to complete an empty string, and hits tab a second time when nothing appears to happen, there will only be one long delay, since the second pass will operate entirely from the cached dispositions of the files. These cached dipositions are discarded whenever <b>pca_scan_path()</b> is called, and whenever <b>pca_set_check_fn()</b> is called with changed callback function or data arguments.</p>
 <h2>ERROR HANDLING</h2>
<p>If <b>pca_scan_path()</b> reports that an error occurred by returning <b>1</b>, you can obtain a terse description of the error by calling <b>pca_last_error(pc)</b>. This returns an internal string containing an error message.</p>

<pre>  const char *pca_last_error(PathCache *pc);</pre>

 <h2>CLEANING UP</h2>
<p>Once you have finished using a <b>PathCache</b> object, you can reclaim its resources by passing it to the <b>del_PathCache()</b> destructor function. This takes a pointer to one of these objects, and always returns <b>NULL</b>.</p>

<pre>  PathCache *del_PathCache(PathCache *pc);</pre>
 <h2>THREAD SAFETY</h2>
<p>In multi-threaded programs, you should use the <b>libtecla_r.a</b> version of the library. This uses POSIX reentrant functions where available (hence the <b>_r</b> suffix), and disables features that rely on non-reentrant system functions. In the case of this module, the only disabled feature is username completion in <b>~username/</b> expressions, in <b>cpl_path_completions()</b>.</p>
<p>Using the <b>libtecla_r.a</b> version of the library, it is safe to use the facilities of this module in multiple threads, provided that each thread uses a separately allocated <b>PathCache</b> object. In other words, if two threads want to do path searching, they should each call <b>new_PathCache()</b> to allocate their own caches.</p>
 <h2>FILES</h2>
<pre>libtecla.a    -    The tecla library
libtecla.h    -    The tecla header file.</pre>
 <h2>SEE ALSO</h2>
<pre>libtecla(3), gl_get_line(3), ef_expand_file(3),
cpl_complete_word(3)</pre>
 <h2>AUTHOR</h2>
<p>Martin Shepherd (mcs@astro.caltech.edu)</p>
