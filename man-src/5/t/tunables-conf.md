---
title: "tunables.conf(5)"
name: "tunables-conf"
section: "5"
letter: "t"
url: "/docs/linux/man/5-tunables-conf/"
description: "tunables.conf – tunables configuration file"
---

<p>tunables.conf – tunables configuration file</p> <h2>SYNOPSIS</h2>
<pre><code>/etc/tunables.conf</code></pre><h2>DESCRIPTION</h2>
<p>Tunables are a feature in the GNU C Library that allows application authors and distribution maintainers to alter the runtime library behavior to match their workload.</p>
<p>The file is parsed by <b><a href="/docs/linux/man/8-ldconfig/">ldconfig</a></b>(8) and the results stored in <i>/etc/ld.so.cache</i>. The resulting data is read when the program starts execution.</p>
<p>Each line in the file <i>/etc/tunables.conf</i> specifies a tunable, a directive, or a filter.</p> <h3>Tunables</h3>
<p>A tunable is specified with a string of the form <i>name</i><b>=</b><i>value</i><b>.</b></p>
<p>For a list of supported tunables, please consult the glibc manual that corresponds to your installed version of glibc, or run the following command:</p>

<pre>$<b> ld.so --list-tunables</b>;
</pre> <h3>Directives</h3>
<dl> 
<dt><b>include </b><i>path</i></dt> 
<dd>The syntax allows lines to start with the keyword <b>include</b> followed by a <b><a href="/docs/linux/man/7-glob/">glob</a></b>(7) pattern. Files matching that pattern will be processed as if their contents were included at that point.</dd>
</dl> <h3>Modifiers</h3>
<p>Each line may include zero or more keywords or symbols at the beginning, which affect how each tunable affects each processes. The keywords must be separated by whitespace, but the symbols need not be.</p>
<dl> 
<dt><b>overridable</b></dt> 
 
<dt><b>+</b></dt> 
<dd>Allow the tunable to be overridden by the <b>GLIBC_TUNABLES</b> environment variable when the process runs (this is the default).</dd> 
<dt><b>nonoverridable</b></dt> 
 
<dt><b>-</b></dt> 
<dd>Do not allow the tunable to be overridden by the environment variable.</dd> 
<dt><b>onlysecure</b></dt> 
 
<dt><b>@</b></dt> 
<dd>The tunable applies only to <b>AT_SECURE</b> processes, such as one started from a set-user-ID program, or one with elevated capabilities.</dd> 
<dt><b>nonsecure</b></dt> 
 
<dt><b>$</b></dt> 
<dd>The tunable applies only to non-<b>AT_SECURE</b> processes (this is the default).</dd> 
<dt><b>anysecure</b></dt> 
 
<dt><b>*</b></dt> 
<dd>The tunable applies to both <b>AT_SECURE</b> and non-<b>AT_SECURE</b> processes.</dd>
</dl> <h3>Filters</h3>
<p>Filters limit the tunables following it. The effects of a filter are terminated by any of the following:</p>
<dl> 
<dt>•</dt> 
<dd>The end of the file.</dd> 
<dt>•</dt> 
<dd>The end of an included file.</dd> 
<dt>•</dt> 
<dd>An <b>include</b> directive.</dd> 
<dt>•</dt> 
<dd>A new (possibly empty) filter.</dd>
</dl>
<p>The syntax is:</p>

<pre><b>[</b><i>filter</i><b>:</b><i>pattern</i><b>]</b>
</pre><dl> 
<dt><b>proc</b></dt> 
<dd>The <b>proc</b> filter limits the following tunables to processes whose name matches the pattern. The pattern may be an absolute path or just the base name.</dd>
</dl>
<p>A filter can also be empty: <b>[]</b>. Such a filter has no effects.</p> <h2>FILES</h2>
<dl> 
<dt><i>/etc/tunables.conf</i></dt> 
 
<dt><i>/etc/ld.so.cache</i></dt> 
<dd>Cached copy of tunables.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Example configuration file:</p>

<pre>glibc.malloc.arenas_max=5
onlysecure glibc.malloc.arenas_max=1
-glibc.pthread.rseq=1
[proc:/bin/bad.program]
-glibc.pthread.rseq=0
[proc:some.program]
-glibc.malloc.mmap_threshold=65536
</pre><h2>SEE ALSO</h2>
<p><b>ld.so</b>(8), <b><a href="/docs/linux/man/8-ldconfig/">ldconfig</a></b>(8)</p>
