---
title: "cindex(1)"
name: "cindex"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cindex/"
description: "cindex – prepares the trigram index for csearch(1)"
---

<p>cindex – prepares the trigram index for csearch(1)</p> <h2>SYNOPSIS</h2>
<pre><code>cindex [-list] [-reset] [ path... ]</code></pre><h2>DESCRIPTION</h2>
<p>Cindex prepares the trigram index for use by csearch. The index is the file named by $CSEARCHINDEX, or else $HOME/.csearchindex.</p>
<p>The simplest invocation is</p>

<pre>    cindex path...
</pre>
<p>which adds the file or directory tree named by each path to the index. For example:</p>

<pre>    cindex $HOME/src /usr/include
</pre>
<p>or, equivalently:</p>

<pre>    cindex $HOME/src
    cindex /usr/include
</pre>
<p>If cindex is invoked with no paths, it reindexes the paths that have already been added, in case the files have changed. Thus, 'cindex' by itself is a useful command to run in a nightly cron job.</p>
<p>The -list flag causes cindex to list the paths it has indexed and exit.</p>
<p>By default cindex adds the named paths to the index but preserves information about other paths that might already be indexed (the ones printed by cindex -list). The -reset flag causes cindex to delete the existing index before indexing the new paths. With no path arguments, cindex -reset removes the index.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-list</b></dt> 
<dd>List the indexed paths and exit.</dd> 
<dt><b>-reset</b></dt> 
<dd>Delete the existing index before indexing the new paths. With no path arguments, -reset removes the index.  </dd>
</dl> <h2>ENVIRONMENT</h2>
<p>Cindex uses the index stored in $CSEARCHINDEX or, if that variable is unset or empty, $HOME/.csearchindex.</p>
<p>Furthermore, cindex honors the standard TMPDIR environment variable when creating its temporary files. In case the temporary files exceed the space you have in /tmp, possibly because /tmp is a tmpfs and thus using your RAM, feel free to set TMPDIR to a different path than /tmp.</p>
 <h2>SEE ALSO</h2>
<p><b>csearch</b>(1), <b>cgrep</b>(1).</p> <h2>AUTHOR</h2>
<p>This manual page was written by Michael Stapelberg &lt;stapelberg@debian.org&gt;, for the Debian project (and may be used by others).</p>
