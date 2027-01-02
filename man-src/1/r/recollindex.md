---
title: "recollindex(1)"
name: "recollindex"
section: "1"
letter: "r"
url: "/docs/linux/man/1-recollindex/"
description: "recollindex – indexing command for the Recoll full text search system"
---

<p>recollindex – indexing command for the Recoll full text search system</p> <h2>SYNOPSIS</h2>
<pre><code>recollindex -h
recollindex [ -z|-Z ] [ -k ] [ --nopurge ] [ -P ] [ --diagsfile &lt;diagpath&gt; ]
recollindex -m [ -w &lt;secs&gt;] [ -D ] [ -O ] [ -x ] [ -C ] [ -n|-k ]
recollindex -i [ -Z -k -f -P ] [&lt;path [path ...]&gt;]
recollindex -r [ -Z -K -e -f ] [ -p pattern ] &lt;dirpath&gt;
recollindex -e [&lt;path [path ...]&gt;]
recollindex -l|-S|-E
recollindex -s &lt;lang&gt;
recollindex --webcache-compact
recollindex --webcache-burst &lt;destdir&gt;
recollindex --notindexed [path [path ...]]</code></pre><h2>DESCRIPTION</h2>
<p>Create or update a Recoll index.</p>
<p>There are several modes of operation. All modes support an optional <b>-c</b> &lt;cfgdir&gt; option to specify the configuration directory name, overriding the default or $RECOLL_CONFDIR (or $HOME/.recoll by default).</p>

<p>The normal mode will index the set of files described in the configuration. This will incrementally update the index with files that changed since the last run. If option <b>-z</b> is given, the index will be erased before starting. If option <b>-Z</b> is given, the index will not be reset, but all files will be considered as needing reindexing (in place reset).</p>
<p><b>recollindex</b> does not process again files which previously failed to index (for example because of a missing helper program). If option <b>-k</b> is given, <b>recollindex</b> will try again to process all failed files. Please note that <b>recollindex</b> may also decide to retry failed files if the auxiliary checking script defined by the &quot;checkneedretryindexscript&quot; configuration variable indicates that this should happen.</p>
<p>The <b>--nopurge</b> option will disable the normal erasure of deleted documents from the index. This can be useful in special cases (when it is known that part of the document set is temporarily not accessible).</p>
<p>The <b>-P</b> option will force the purge pass. This is useful only if the <b>idxnoautopurge</b> parameter is set in the configuration file.</p>
<p>If the option <b>--diagsfile</b> is given, the path given as parameter will be truncated and indexing diagnostics will be written to it. Each line in the file will have a diagnostic type (reason for the file not to be indexed), the file path, and a possible additional piece of information, which can be the MIME type or the archive internal path depending on the issue. The following diagnostic types are currently defined:</p>
<dl> 
 
<dd><b>Skipped</b> : the path matches an element of <b>skippedPaths or</b> <b>skippedNames.</b></dd> 
 
<dd><b>NoContentSuffix</b> : the file name suffix is found in the <b>noContentSuffixes</b> list.</dd> 
 
<dd><b>MissingHelper</b> : a helper program is missing.</dd> 
 
<dd><b>Error</b> : general error (see the log).</dd> 
 
<dd><b>NoHandler: no handler is defined for the MIME type.</b></dd> 
 
<dd><b>ExcludedMime</b> : the MIME type is part of the <b>excludedmimetypes</b> list.</dd> 
 
<dd><b>NotIncludedMime</b> : the <b>onlymimetypes</b> list is not empty and the the MIME type is not in it.</dd>
</dl>
<p>Option <b>-R</b> allows specifying a temporary file for writing error messages in case indexing fails. The same messages go to stderr, and the option is mostly of use to the GUI, for displaying an error popup.</p>
<p>If option <b>-m</b> is given, recollindex is started for real time monitoring, using the file system monitoring package it was configured for (inotify on linux, gamin on xBSD, fsevents on MacOS and ReadDirectoryChanges on Windows). The program will normally detach from the controlling terminal and become a daemon. If option <b>-D</b> is given, it will stay in the foreground. Option <b>-w</b> &lt;seconds&gt; can be used to specify that the program should sleep for the specified time before indexing begins. The default value is 60. The daemon normally monitors the X11 session and exits when it is reset. This can be disabled with option <b>-x</b>  . You can use option <b>-n</b> to skip the initial incrementing pass which is normally performed before monitoring starts. Once monitoring is started, the daemon monitors the configuration and restarts from scratch if a change is made. You can disable this with option <b>-C</b>  . Option <b>-O</b> also keeps the process in foreground and in addition will have the process exit if its parent process disappears.</p>
<p><b>recollindex -i</b> will index individual files into the index. The stem expansion and aspell databases will not be updated. The skippedPaths and skippedNames configuration variables will be used, so that some files may be skipped. You can tell recollindex to ignore skippedPaths and skippedNames by setting the <b>-f option. This allows fully custom file selection for a given subtree,</b> for which you would add the top directory to skippedPaths, and use any custom tool to generate the file list (ie: a tool from a source code control system). When run this way, the indexer normally does not perform the deleted files purge pass, because it cannot be sure to have seen all the existing files. You can force a purge pass with <b>-P.</b></p>
<p><b>recollindex -e</b> will erase data for individual files from the index. The stem expansion databases will not be updated.</p>
<p>Options <b>-i</b> and <b>-e</b> can be combined. This will first perform the purge, then the indexing.</p>
<p>With options <b>-i</b> or <b>-e</b> , if no file names are given on the command line, they will be read from stdin, so that you could for example run:</p>
<p>find /path/to/dir -print | recollindex -e -i</p>
<p>to force the reindexing of a directory tree (which has to exist inside the file system area defined by <i>topdirs</i> in recoll.conf). You could mostly accomplish the same thing with</p>
<p>find /path/to/dir -print | recollindex -Z -i</p>
<p>The latter will perform a less thorough job of purging stale sub-documents though.</p>
<p><b>recollindex -r</b> mostly works like <b>-i</b> , but the parameter is a single directory, which will be recursively updated. This mostly does nothing more than <b>find topdir | recollindex -i</b> but it may be more convenient to use when started from another program. This retries failed files by default, use option <b>-K</b> to change. One or multiple <b>-p</b> options can be used to set shell-type selection patterns (e.g.: *.pdf).</p>
<p><b>recollindex -l</b> will list the names of available language stemmers.</p>
<p><b>recollindex -s</b> will build the stem expansion database for a given language, which may or may not be part of the list in the configuration file. If the language is not part of the configuration, the stem expansion database will be deleted at the end of the next normal indexing run. You can get the list of stemmer names from the <b>recollindex -l</b> command. Note that this is mostly for experimental use, the normal way to add a stemming language is to set it in the configuration, either by editing &quot;recoll.conf&quot; or by using the GUI indexing configuration dialog. <br/> At the time of this writing, the following languages are recognized (out of Xapian's stem.h):</p>
<ul> <li>danish</li> <li>dutch</li> <li>english Martin Porter's 2002 revision of his stemmer</li> <li>english_lovins Lovin's stemmer</li> <li>english_porter Porter's stemmer as described in his 1980 paper</li> <li>finnish</li> <li>french</li> <li>german</li> <li>italian</li> <li>norwegian</li> <li>portuguese</li> <li>russian</li> <li>spanish</li> <li>swedish</li>
</ul>
<p><b>recollindex -S</b> will rebuild the phonetic/orthographic index. This feature uses the <b>aspell</b> package, which must be installed on the system.</p>
<p><b>recollindex -E</b> will check the configuration file for topdirs and other relevant paths existence (to help catch typos).</p>
<p><b>recollindex --webcache-compact</b> will recover the space wasted by erased page instances inside the Web cache. It may temporarily need to use twice the disk space used by the Web cache.</p>
<p><b>recollindex --webcache-burst &lt;destdir&gt;</b> will extract all entries from the Web cache to files created inside &lt;destdir&gt;. Each cache entry is extracted as two files, for the data and metadata.</p>
<p><b>recollindex --notindexed [path [path ...]]</b> will check each path and print out those which are absent from the index (with an &quot;ABSENT&quot; prefix), or caused an indexing error (with an &quot;ERROR&quot; prefix). If no paths are given on the command line, the command will read them, one per line, from stdin. The paths must be absolute and consistent with those in the index, there is no attempt to be clever about them.</p>
<p>Interrupting the command: as indexing can sometimes take a long time, the command can be interrupted by sending an interrupt (Ctrl-C, SIGINT) or terminate (SIGTERM) signal. Some time may elapse before the process exits, because it needs to properly flush and close the index. This can also be done from the recoll GUI (menu entry: File/Stop_Indexing). After such an interruption, the index will be somewhat inconsistent because some operations which are normally performed at the end of the indexing pass will have been skipped (for example, the stemming and spelling databases will be inexistent or out of date). You just need to restart indexing at a later time to restore consistency. The indexing will restart at the interruption point (the full file tree will be traversed, but files that were indexed up to the interruption and for which the index is still up to date will not need to be reindexed).</p>
 <h2>SEE ALSO</h2>
<p>recoll(1) recoll.conf(5)</p>
