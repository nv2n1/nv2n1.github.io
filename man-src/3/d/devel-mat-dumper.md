---
title: "Devel::MAT::Dumper(3)"
name: "devel-mat-dumper"
section: "3"
letter: "d"
url: "/docs/linux/man/3-devel-mat-dumper/"
description: "\"Devel::MAT::Dumper\" – write a heap dump file for later analysis"
---

<p>&quot;Devel::MAT::Dumper&quot; – write a heap dump file for later analysis</p> <h2>SYNOPSIS</h2>
<pre><code>   use Devel::MAT::Dumper;
   Devel::MAT::Dumper::dump( "path/to/the/file.pmat" );</code></pre><h2>DESCRIPTION</h2>
<p>This module provides the memory-dumping function that creates a heap dump file which can later be read by Devel::MAT::Dumpfile. It provides a single function which is not exported, which writes a file to the given path.</p>
<p>The dump file will contain a representation of every SV in Perl's arena, providing information about pointers between them, as well as other information about the state of the process at the time it was created. It contains a snapshot of the process at that moment in time, which can later be loaded and analysed by various tools using &quot;Devel::MAT::Dumpfile&quot;.</p>
<p>This module used to be part of the main Devel::MAT distribution but is now in its own one so that it can be installed independently on servers or other locations where perl processes need to inspected but analysis tools can be run elsewhere.</p> <h2>IMPORT OPTIONS</h2>
<p>The following &quot;import&quot; options control the behaviour of the module. They may primarily be useful when used in the &quot;-M&quot; perl option:</p> <h3>-dump_at_DIE</h3>
<p>Installs a handler for the special &quot;__DIE__&quot; signal to write a dump file when die() is about to cause a fatal signal. This is more reliable at catching the callstack and memory state than using an &quot;END&quot; block.</p>

<pre>   $ perl -MDevel::MAT::Dumper=-dump_at_DIE ...
</pre> <h3>-dump_at_WARN</h3>
<p>Installs a handler for the special &quot;__WARN__&quot; signal to write a dump file when perl prints a warning.</p>

<pre>   $ perl -MDevel::MAT::Dumper=-dump_at_WARN ...
</pre>
<p>It is likely useful to combine this with the &quot;NNN&quot; numbering feature of the &quot;-file&quot; argument, to ensure that later warnings don't overwrite a particular file.</p> <h3>-dump_at_END</h3>
<p>Installs an &quot;END&quot; block which writes a dump file at &quot;END&quot; time, just before the interpreter exits.</p>

<pre>   $ perl -MDevel::MAT::Dumper=-dump_at_END ...
</pre> <h3>-dump_at_SIGQUIT</h3>
<p>Installs a handler for &quot;SIGQUIT&quot; to write a dump file if the signal is received. The signal handler will remain in place and can be used several times.</p>

<pre>   $ perl -MDevel::MAT::Dumper=-dump_at_SIGQUIT ...
</pre>
<p>Take care if you are using the &quot;&lt;Ctrl-\&gt;&quot; key combination on a terminal to send this signal to a foreground process, because if it has fork()ed any background workers or similar, the signal will also be delivered to those as well.</p> <h3>-dump_at_SIG<i>NAME</i></h3>
<p>Installs a handler for the named signal (e.g. &quot;SIGABRT&quot;, &quot;SIGINT&quot;) to write a dump file if the signal is received. After dumping the file, the signal handler is removed and the signal re-raised.</p>

<pre>   $ perl -MDevel::MAT::Dumper=-dump_at_SIGABRT ...
</pre>
<p>Note that &quot;SIGABRT&quot; uses an &quot;unsafe&quot; signal handler (i.e. not deferred until the next perl op), so it can capture the full context of any ongoing XS or C library operations.</p> <h3>-file $PATH</h3>
<p>Sets the name of the file which is automatically dumped; defaults to basename <i>$0</i><i>.pmat</i> if not supplied.</p>

<pre>   $ perl -MDevel::MAT::Dumper=-file,foo.pmat ...
</pre>
<p>In the special case that $0 is exactly the string &quot;-e&quot; or &quot;-E&quot;, the filename will be prefixed with &quot;perl&quot; so as not to create files whose names begin with a leading hyphen, as this confuses some commandline parsers.</p>

<pre>   $ perl -MDevel::MAT::Dumper=-dump_at_END -E 'say &quot;hello&quot;'
   hello
   Dumping to perl-e.pmat because of END
</pre>
<p>If the pattern contains &quot;NNN&quot;, this will be replaced by a unique serial number per written file, starting from 0. This may be helpful in the case of &quot;DIE&quot;, &quot;WARN&quot; or &quot;SIGQUIT&quot; handlers, which could be invoked multiple times.</p>
<p>The file name is converted to an absolute path immediately, so if the running program later calls chdir(), it will still be generated in the directory the program started from rather than the one it happens to be in at the time.</p> <h3>-max_string</h3>
<p>Sets the maximum length of string buffer to dump from PVs; defaults to 256 if not supplied. Use a negative size to dump the entire buffer of every PV regardless of size.</p> <h3>-eager_open</h3>
<p>Opens the dump file immediately at &quot;import&quot; time, instead of waiting until the time it actually writes the heap dump. This may be useful if the process changes user ID, or to debug problems involving too many open filehandles.</p> <h2>FUNCTIONS</h2>
<p>These functions are not exported, they must be called fully-qualified.</p> <h3>dump</h3>
<pre>   dump( $path );
</pre>
<p>Writes a heap dump to the named file</p> <h3>dumpfh</h3>
<pre>   dumpfh( $fh );
</pre>
<p>Writes a heap dump to the given filehandle (which must be a plain OS-level filehandle, though does not need to be a regular file, or seekable).</p> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
