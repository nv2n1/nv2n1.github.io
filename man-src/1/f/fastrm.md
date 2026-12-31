---

title: "fastrm(1)"
name: "fastrm"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fastrm/"
description: "fastrm – Quickly remove a list of files"
---

<p>fastrm – Quickly remove a list of files</p> <h2>SYNOPSIS</h2>
<pre><code>fastrm [-de] [-c|-cI] [-s|-sM] [-u|-uN] base-directory</code></pre><h2>DESCRIPTION</h2>
<p><b>fastrm</b> reads a list of either file names or storage API tokens, one per line, from its standard input and removes them. Storage API tokens are removed via the SMcancel() interface. <b>fastrm</b> does not delete files safely or with an eye to security, but rather cuts every corner it can to delete files as fast as it can. It should therefore never be run on publicly writable directories, or in any other environment where a hostile party may control the directory structure in which it is working.</p>
<p>If a file name is not an absolute path name, it is considered to be relative to <i>base-directory</i> as given on the command line. The <i>base-directory</i> parameter must be a simple absolute pathname (it must not contain multiple consecutive slashes or references to the special directories &quot;.&quot; or &quot;..&quot;).</p>
<p><b>fastrm</b> is designed to be faster than the typical &quot;| xargs rm&quot; pipeline when given a sorted list of file names as input. For example, <b>fastrm</b> will usually <a href="/docs/linux/man/2-chdir/">chdir</a>(2) into a directory before removing files from it, meaning that if its input is sorted, most names passed to <a href="/docs/linux/man/2-unlink/">unlink</a>(2) will be simple names. This can substantially reduce the operating system overhead from directory lookups.</p>
<p><b>fastrm</b> assumes that its input is valid and that it is safe to call <a href="/docs/linux/man/2-unlink/">unlink</a>(2) on every file name it is given. As a safety measure, however, <b>fastrm</b> when running as root will check with <a href="/docs/linux/man/2-stat/">stat</a>(2) that a file name doesn't specify a directory before removing it. (In some operating systems, root is allowed to unlink directories, even directories which aren't empty, which can cause file system corruption.)</p>
<p>The input to <b>fastrm</b> should always be sorted -- or even better be in the order file names are output by <a href="/docs/linux/man/1-find/">find</a>(1) -- if speed is an issue and the input isn't solely storage API tokens. (It deals fine with unsorted input, but is unlikely to be any faster in that case than a simple &quot;| xargs rm&quot; command.) Sorting may even slightly speed up the removal of storage API tokens due to caching effects, since sorting will tend to keep all of the tokens from a particular storage method together.</p>
<p>Various additional optimizations for removing files can be turned on and/or tuned with options (see below). Which options will be most effective depends heavily on the underlying structure of the file system, the way in which directories are stored and searched, and similar, often underdocumented, operating system implementation details. The more sophisticated the underlying operating system and file system, the more likely that it will already perform the equivalent of these optimizations internally.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-c</b>[<i>I</i>]</dt> 
<dd>Controls when <b>fastrm</b> calls <a href="/docs/linux/man/2-chdir/">chdir</a>(2). If the number of files to be unlinked from a given directory is at least <i>I</i>, then <b>fastrm</b> will change to that directory before unlinking those files. Otherwise, it will use either the absolute path names or a path name relative to the current directory (whichever is likely more efficient). The <i>I</i> parameter is optional; if just <b>-c</b> is given, <b>-c1</b> is assumed, which will cause <b>fastrm</b> to always chdir before calling <a href="/docs/linux/man/2-unlink/">unlink</a>(2). The default is <b>-c3</b>. Use <b>-c0</b> to prevent <b>fastrm</b> from ever using <a href="/docs/linux/man/2-chdir/">chdir</a>(2).</dd> 
<dt><b>-d</b></dt> 
<dd>Don't remove any files. Instead, print a list of the files that would be removed to standard output. Each line contains either the current directory of <b>fastrm</b> at the time it would do the unlink and the relative path name it would pass to <a href="/docs/linux/man/2-unlink/">unlink</a>(2) as two fields separated by whitespace and a &quot;/&quot;, the absolute path name (as a single field) that would be passed to <a href="/docs/linux/man/2-unlink/">unlink</a>(2), or the string &quot;Token&quot; and the storage API token that would be removed.</dd> 
<dt><b>-e</b></dt> 
<dd>Treat an empty input file as an error. This is most useful when <b>fastrm</b> is last in a pipeline after a preceding <a href="/docs/linux/man/1-sort/">sort</a>(1) command, ensuring that <b>fastrm</b> will fail if the sort fails.</dd> 
<dt><b>-s</b>[<i>M</i>]</dt> 
<dd>When <b>-s</b> is given and the number of files to remove in a directory is greater than <i>M</i>, rather than remove files in the order given, <b>fastrm</b> will open the directory and read it, unlinking files in the order that they appear in the directory. On systems with a per-process directory cache or that use a linear search to find files in a directory, this should make directory lookups faster. The <i>M</i> parameter is optional; if just <b>-s</b> is given, <b>-s5</b> is assumed. <p>When this option is in effect, <b>fastrm</b> won't attempt to remove files that it doesn't see in the directory, possibly significantly speeding it up if most of the files to be removed have already been deleted. However, using this option requires <b>fastrm</b> to do more internal work and it also assumes that the order of directory listings is stable in the presence of calls to <a href="/docs/linux/man/2-unlink/">unlink</a>(2) between calls to <a href="/docs/linux/man/3-readdir/">readdir</a>(3). This may be a dangerous assumption with some sophisticated file systems (and in general this option is only useful with file systems that use unindexed linear searches to find files in directories or when most of the files to be removed have already been deleted).</p> <p>This optimization is off by default.</p> </dd> 
<dt><b>-u</b>[<i>N</i>]</dt> 
<dd>Specifying this option promises that there are no symbolic links in the directory tree from which files are being removed. This allows <b>fastrm</b> to make an additional optimization to its calls to <a href="/docs/linux/man/2-chdir/">chdir</a>(2), constructing a relative path using &quot;../..&quot; and the like to pass to <a href="/docs/linux/man/2-chdir/">chdir</a>(2) rather than always using absolute paths. Since this reduces the number of directory lookups needed with deeply nested directory structures (such as that typically created by traditional news spool storage), it can be a significant optimization, but it breaks horribly in the presence of symbolic links to directories. <p>When <b>-u</b> is given, <b>fastrm</b> will use at most <i>N</i> levels of &quot;..&quot; segments to construct paths. <i>N</i> is optional; if just <b>-u</b> is given, <b>-u1</b> is assumed.</p> <p>This optimization is off by default.</p> </dd>
</dl>
<p><b>fastrm</b> also accepts <b>-a</b> and <b>-r</b> options, which do nothing at all except allow you to say &quot;fastrm -usa&quot;, &quot;fastrm -usr&quot;, or &quot;fastrm -user&quot;. These happen to often be convenient sets of options to use.</p> <h2>EXIT STATUS</h2>
<p><b>fastrm</b> exits with a status of zero if there were no problems, and an exit status of 1 if something went wrong. Attempting to remove a file that does not exist is not considered a problem.</p> <h2>EXAMPLES</h2>
<p><b>fastrm</b> is typically invoked by INN via <a href="/docs/linux/man/8-expirerm/">expirerm</a>(8) using a command like:</p>

<pre>    fastrm -e &lt;patharticles in inn.conf&gt; &lt; expire.list
</pre>
<p>To enable all optimizations and see the effect on the order of removal caused by <b>-s</b>, use:</p>

<pre>    fastrm -d -s -e -u &lt;patharticles&gt; &lt; expire.list
</pre>
<p>If your file system has indexed directory lookups, but you have a deeply nested directory structure, you may want to use a set of flags like:</p>

<pre>    fastrm -e -u3 &lt;patharticles&gt; &lt; expire.list
</pre>
<p>to strongly prefer relative paths but not to use <a href="/docs/linux/man/2-readdir/">readdir</a>(2) to order the calls to <a href="/docs/linux/man/2-unlink/">unlink</a>(2).</p>
<p>You may want to edit <a href="/docs/linux/man/8-expirerm/">expirerm</a>(8) to change the flags passed to <b>fastrm</b>.</p> <h2>WARNINGS</h2>
<p><b>fastrm</b> cuts corners and does not worry about security, so it does not use <a href="/docs/linux/man/2-chdir/">chdir</a>(2) safely and could be tricked into removing files other than those that were intended if run on a specially constructed file tree or a file tree that is being modified while it is running. It should therefore never be used with world-writable directories or any other directory that might be controlled or modified by an attacker.</p> <h2>NOTES</h2>
<p><b>fastrm</b> defers opening the storage subsystem or attempting to parse any INN configuration files until it encounters a token in the list of files to remove. It's therefore possible to use <b>fastrm</b> outside of INN as a general fast file removal program.</p> <h2>HISTORY</h2>
<p><b>fastrm</b> was originally written by &lt;kre@munnari.oz.au&gt;. This manual page was rewritten in POD by Russ Allbery &lt;eagle@eyrie.org&gt; for InterNetNews.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-expirerm/">expirerm</a>(8).</p>
