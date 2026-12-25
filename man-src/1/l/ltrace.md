---

title: "ltrace(1)"
name: "ltrace"
section: "1"
letter: "l"
url: "/docs/linux/man/1-ltrace/"
description: "ltrace – A library call tracer"
---

<p>ltrace – A library call tracer</p>
 <h2>SYNOPSIS</h2>
<p>ltrace [-e filter|-L] [-l|--library=library_pattern] [-x filter] [-S] [-b|--no-signals] [-i] [-w|--where=nr] [-r|-t|-tt|-ttt] [-T] [[-F|--config] pathlist] [-A maxelts] [-s strsize] [-C|--demangle] [-a|--align column] [-n|--indent nr] [-o|--output filename] [-D|--debug mask] [-u username] [-f] [-p pid] [[--] command [arg ...]]</p><p>ltrace -c [-e filter|-L] [-l|--library=library_pattern] [-x filter] [-S] [-o|--output filename] [-f] [-p pid] [[--] command [arg ...]]</p><p>ltrace -V|--version</p><p>ltrace -h|--help</p><h2>DESCRIPTION</h2>
<p><b>ltrace</b> is a program that simply runs the specified <i>command</i> until it exits. It intercepts and records the dynamic library calls which are called by the executed process and the signals which are received by that process. It can also intercept and print the system calls executed by the program.</p>
<p>Its use is very similar to <b><a href="/docs/linux/man/1-strace/">strace</a>(1)</b>.</p>
<p><b>ltrace</b> shows parameters of invoked functions and system calls. To determine what arguments each function has, it needs external declaration of function prototypes. Those are stored in files called <i>prototype</i> <i>libraries</i>--see <a href="/docs/linux/man/5-ltrace-conf/">ltrace.conf</a>(5) for details on the syntax of these files. See the section <b>PROTOTYPE LIBRARY DISCOVERY</b> to learn how <b>ltrace</b> finds prototype libraries.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>-a, --align <i>column</i></dt> 
<dd>Align return values in a specific <i>column</i> (default column is 5/8 of screen width).</dd> 
<dt>-A <i>maxelts</i></dt> 
<dd>Maximum number of array elements to print before suppressing the rest with an ellipsis (&quot;...&quot;). This also limits number of recursive structure expansions.</dd> 
<dt>-b, --no-signals</dt> 
<dd>Disable printing of signals received by the traced process.</dd> 
<dt>-c</dt> 
<dd>Count time and calls for each library call and report a summary on program exit.</dd> 
<dt>-C, --demangle</dt> 
<dd>Decode (demangle) low-level symbol names into user-level names. Besides removing any initial underscore prefix used by the system, this makes C++ function names readable.</dd> 
<dt>-D, --debug mask<i></i></dt> 
<dd>Show debugging output of <b>ltrace</b> itself. <i>mask</i> is a number describing which debug messages should be displayed. Use the option -Dh to see what can be used, but note that currently the only reliable debugmask is 77, which shows all debug messages.</dd> 
<dt>-e <i>filter</i></dt> 
<dd>A qualifying expression which modifies which library calls (i.e. calls done through PLT slots, which are typically calls from the main binary to a library, or inter-library calls) to trace. Usage examples and the syntax description appear below in sections <b>FILTER SPECIFICATIONS</b> and <b>FILTER</b> <b>EXPRESSIONS</b>. If more than one -e option appears on the command line, the library calls that match any of them are traced. If no -e is given, <b>@MAIN</b> is assumed as a default.</dd> 
<dt>-f</dt> 
<dd>Trace child processes as they are created by currently traced processes as a result of the <a href="/docs/linux/man/2-fork/">fork</a>(2) or <a href="/docs/linux/man/2-clone/">clone</a>(2) system calls. The new process is attached immediately.</dd> 
<dt>-F, --config <i>pathlist</i></dt> 
<dd>Contains a colon-separated list of paths. If a path refers to a directory, that directory is considered when prototype libraries are searched (see the section <b>PROTOTYPE LIBRARY DISCOVERY</b>). If it refers to a file, that file is imported implicitly to all loaded prototype libraries.</dd> 
<dt>-h, --help</dt> 
<dd>Show a summary of the options to ltrace and exit.</dd> 
<dt>-i</dt> 
<dd>Print the instruction pointer at the time of the library call.</dd> 
<dt>-l, --library <i>library_pattern</i></dt> 
<dd>Display only calls to functions implemented by libraries that match <i>library_pattern.</i> This is as if you specified one -e for every symbol implemented in a library specified by <i>library_pattern.</i> Multiple library patters can be specified with several instances of this option. Usage examples and the syntax description of library_pattern appear below in sections <b>FILTER SPECIFICATIONS</b> and <b>FILTER EXPRESSIONS</b>. <p>Note that while this option selects calls that might be directed to the selected libraries, there's no actual guarantee that the call won't be directed elsewhere due to e.g. LD_PRELOAD or simply dependency ordering. If you want to make sure that symbols in given library are actually called, use <b>-x @</b><i>library_pattern</i> instead.</p> </dd> 
<dt>-L</dt> 
<dd>When no -e option is given, don't assume the default action of <b>@MAIN</b>. In practice this means that library calls will not be traced.</dd> 
<dt>-n, --indent <i>nr</i></dt> 
<dd>Indent trace output by <i>nr</i> spaces for each level of call nesting. Using this option makes the program flow visualization easy to follow. This indents uselessly also functions that never return, such as service functions for throwing exceptions in the C++ runtime.</dd> 
<dt>-o, --output <i>filename</i></dt> 
<dd>Write the trace output to the file <i>filename</i> rather than to stderr.</dd> 
<dt>-p <i>pid</i></dt> 
<dd>Attach to the process with the process ID <i>pid</i> and begin tracing. This option can be used together with passing a command to execute. It is possible to attach to several processes by passing more than one option -p.</dd> 
<dt>-r</dt> 
<dd>Print a relative timestamp with each line of the trace. This records the time difference between the beginning of successive lines.</dd> 
<dt>-s <i>strsize</i></dt> 
<dd>Specify the maximum string size to print (the default is 32).</dd> 
<dt>-S</dt> 
<dd>Display system calls as well as library calls</dd> 
<dt>-t</dt> 
<dd>Prefix each line of the trace with the time of day.</dd> 
<dt>-tt</dt> 
<dd>If given twice, the time printed will include the microseconds.</dd> 
<dt>-ttt</dt> 
<dd>If given thrice, the time printed will include the microseconds and the leading portion will be printed as the number of seconds since the epoch.</dd> 
<dt>-T</dt> 
<dd>Show the time spent inside each call. This records the time difference between the beginning and the end of each call.</dd> 
<dt>-u <i>username</i></dt> 
<dd>Run command with the userid, groupid and supplementary groups of <i>username</i>. This option is only useful when running as root and enables the correct execution of setuid and/or setgid binaries.</dd> 
<dt>-w, --where <i>nr</i></dt> 
<dd>Show backtrace of <i>nr</i> stack frames for each traced function. This option enabled only if elfutils or libunwind support was enabled at compile time.</dd> 
<dt>-x <i>filter</i></dt> 
<dd>A qualifying expression which modifies which symbol table entry points to trace (those are typically calls inside a library or main binary, though PLT calls, traced by -e, land on entry points as well). Usage examples and the syntax description appear below in sections <b>FILTER SPECIFICATIONS</b> and <b>FILTER</b> <b>EXPRESSIONS</b>. If more than one -x option appears on the command line, the symbols that match any of them are traced. No entry points are traced if no -x is given.</dd> 
<dt>-V, --version</dt> 
<dd>Show the version number of ltrace and exit.  </dd>
</dl> <h2>FILTER SPECIFICATIONS</h2>
<p>Filters are specified with the -l, -e and -x options. In short they mean:</p>
<dl> 
<dt><i>-x</i> is ´show me what calls these symbols (including local calls)´</dt> 
 
<dt><i>-e</i> is ´show me what calls these symbols (inter-library calls only)´</dt> 
 
<dt><i>-l</i> is ´show me what calls into this library´</dt> 

</dl>
<p>Suppose I have a library defined with this header <b>tstlib.h</b>:</p>

<pre> void func_f_lib(void);
 void func_g_lib(void);
</pre>
<p>and this implementation <b>tstlib.c</b>:</p>

<pre> #include &quot;tstlib.h&quot;
 void func_f_lib(void)
 {
     func_g_lib();
 }
 void func_g_lib(void)
 {
 }
</pre>
<p>Suppose I have an executable that uses this library defined like this <b>tst.c</b>:</p>

<pre> #include &quot;tstlib.h&quot;
 void func_f_main(void)
 {
 }
 void main(void)
 {
     func_f_main();
     func_f_lib();
 }
</pre>
<p>If linking without <b>-Bsymbolic</b>, the internal <b>func_g_lib()</b> call uses the PLT like external calls, and thus ltrace says:</p>

<pre> <b>$ ltrace -x 'func*' -L ./tst</b>
 func_f_main()                             = &lt;void&gt;
 func_f_lib@tstlib.so( &lt;unfinished ...&gt;
 func_g_lib@tstlib.so()                    = &lt;void&gt;
 &lt;... func_f_lib resumed&gt; )                = &lt;void&gt;
 +++ exited (status 163) +++
</pre>

<pre> <b>$ ltrace -e 'func*' ./tst</b>
 tst-&gt;func_f_lib( &lt;unfinished ...&gt;
 tstlib.so-&gt;func_g_lib()                   = &lt;void&gt;
 &lt;... func_f_lib resumed&gt; )                = &lt;void&gt;
 +++ exited (status 163) +++
</pre>

<pre> <b>$ ltrace -l tstlib.so ./tst</b>
 tst-&gt;func_f_lib( &lt;unfinished ...&gt;
 tstlib.so-&gt;func_g_lib()                   = &lt;void&gt;
 &lt;... func_f_lib resumed&gt; )                = &lt;void&gt;
 +++ exited (status 163) +++
</pre>
<p>By contrast, if linking with <b>-Bsymbolic</b>, then the internal <b>func_g_lib()</b> call bypasses the PLT, and ltrace says:</p>

<pre> <b>$ ltrace -x 'func*' -L ./tst</b>
 func_f_main() = &lt;void&gt;
 func_f_lib@tstlib.so( &lt;unfinished ...&gt;
 func_g_lib@tstlib.so()                    = &lt;void&gt;
 &lt;... func_f_lib resumed&gt; )                = &lt;void&gt;
 +++ exited (status 163) +++
</pre>

<pre> <b>$ ltrace -e 'func*' ./tst</b>
 tst-&gt;func_f_lib()                         = &lt;void&gt;
 +++ exited (status 163) +++
</pre>

<pre> <b>$ ltrace -l tstlib.so ./tst</b>
 tst-&gt;func_f_lib()                         = &lt;void&gt;
 +++ exited (status 163) +++
</pre> <h2>FILTER EXPRESSIONS</h2>
<p>Filter expression is a chain of glob- or regexp-based rules that are used to pick symbols for tracing from libraries that the process uses. Most of it is intuitive, so as an example, the following would trace calls to malloc and free, except those done by libc:</p>
<p>-e malloc+free-@libc.so*</p>
<p>This reads: trace malloc and free, but don't trace anything that comes from libc. Semi-formally, the syntax of the above example looks approximately like this:</p>
<p>{[+-][<i>symbol_pattern</i>][@<i>library_pattern</i>]}</p>
<p><i>Symbol_pattern</i> is used to match symbol names, <i>library_pattern</i> to match library SONAMEs. Both are implicitly globs, but can be regular expressions as well (see below). The glob syntax supports meta-characters <b>*</b> and <b>?</b> and character classes, similarly to what basic bash globs support. <b>^</b> and <b>$</b> are recognized to mean, respectively, start and end of given name.</p>
<p>Both <i>symbol_pattern</i> and <i>library_pattern</i> have to match the whole name. If you want to match only part of the name, surround it with one or two *'s as appropriate. The exception is if the pattern is not mentioned at all, in which case it's as if the corresponding pattern were <b>*</b>. (So <b>malloc</b> is really <b>malloc@*</b> and <b>@libc.*</b> is really <b>*@libc.*</b>.)</p>
<p>In libraries that don't have an explicit SONAME, basename is taken for SONAME. That holds for main binary as well: <b>/bin/echo</b> has an implicit SONAME of <b>echo</b>. In addition to that, special library pattern <b>MAIN</b> always matches symbols in the main binary and never a library with actual SONAME <b>MAIN</b> (use e.g. <b>^MAIN</b> or <b>[M]AIN</b> for that).</p>
<p>If the symbol or library pattern is surrounded in slashes (/like this/), then it is considered a regular expression instead. As a shorthand, instead of writing <b>/x/@/y/</b>, you can write <b>/x@y/</b>.</p>
<p>If the library pattern starts with a slash, it is not a SONAME expression, but a path expression, and is matched against the library path name.</p>
<p>The first rule may lack a sign, in which case <b>+</b> is assumed. If, on the other hand, the first rule has a <b>-</b> sign, it is as if there was another rule <b>@</b> in front of it, which has the effect of tracing complement of given rule.</p>
<p>The above rules are used to construct the set of traced symbols. Each candidate symbol is passed through the chain of above rules. Initially, the symbol is <i>unmarked</i>. If it matches a <b>+</b> rule, it becomes <i>marked</i>, if it matches a <b>-</b> rule, it becomes <i>unmarked</i> again. If, after applying all rules, the symbol is <i>marked</i>, it will be traced.</p>
 <h2>PROTOTYPE LIBRARY DISCOVERY</h2>
<p>When a library is mapped into the address space of a traced process, ltrace needs to know what the prototypes are of functions that this library implements. For purposes of ltrace, prototype really is a bit more than just type signature: it's also formatting of individual parameters and of return value. These prototypes are stored in files called prototype libraries.</p>
<p>After a library is mapped, ltrace finds out what its SONAME is. It then looks for a file named SONAME.conf--e.g. protolib for libc.so.6 would be in a file called libc.so.6.conf. When such file is found (more about where ltrace looks for these files is below), ltrace reads all prototypes stored therein. When a symbol table entry point (such as those traced by -x) is hit, the prototype is looked up in a prototype library corresponding to the library where the hit occurred. When a library call (such as those traced by -e and -l) is hit, the prototype is looked up in all prototype libraries loaded for given process. That is necessary, because a library call is traced in a PLT table of a caller library, but the prototype is described at callee library.</p>
<p>If a library has no SONAME, basename of library file is considered instead. For the main program binary, basename is considered as well (e.g. protolib for /bin/echo would be called echo.conf). If a name corresponding to soname (e.g. libc.so.6.conf) is not found, and the module under consideration is a shared library, ltrace also tries partial matches. Ltrace snips one period after another, retrying the search, until either a protolib is found, or X.so is all that's left. Thus libc.so.conf would be considered, but libc.conf not.</p>
<p>When looking for a prototype library, ltrace potentially looks into several directories. On Linux, those are $XDG_CONFIG_HOME/ltrace, $HOME/.ltrace, <i>X</i>/ltrace for each <i>X</i> in $XDG_CONFIG_DIRS and /usr/share/ltrace. If the environment variable XDG_CONFIG_HOME is not defined, ltrace looks into $HOME/.config/ltrace instead.</p>
<p>There's also a mechanism for loading legacy config files. If $HOME/.ltrace.conf exists it is imported to every loaded prototype library. Similarly for /etc/ltrace.conf. If both exist, both are imported, and $HOME/.ltrace.conf is consulted before /etc/ltrace.conf.</p>
<p>If -F contains any directories, those are searched in precedence to the above system directories, in the same order in which they are mentioned in -F. Any files passed in -F are imported similarly to above legacy config files, before them.</p>
<p>See <a href="/docs/linux/man/5-ltrace-conf/">ltrace.conf</a>(5) for details on the syntax of ltrace prototype library files.</p>
 <h2>BUGS</h2>
<p>It has most of the bugs stated in <b><a href="/docs/linux/man/1-strace/">strace</a>(1)</b>.</p>
<p>It only works on Linux and in some architectures.</p>
<p>If you would like to report a bug, send a message to the mailing list (ltrace-devel@lists.alioth.debian.org), or use the <b>reportbug(1)</b> program if you are under the Debian GNU/Linux distribution.</p>
 <h2>FILES</h2>
<dl> 
<dt><i>/etc/ltrace.conf</i></dt> 
<dd>System configuration file</dd> 
<dt><i>~/.ltrace.conf</i></dt> 
<dd>Personal config file, overrides <i>/etc/ltrace.conf</i>  </dd>
</dl> <h2>AUTHOR</h2>
<p>Juan Cespedes &lt;cespedes@debian.org&gt; <br/> Petr Machata &lt;pmachata@redhat.com&gt;</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-ltrace-conf/">ltrace.conf</a>(5),</b> <b><a href="/docs/linux/man/1-strace/">strace</a>(1)</b>, <b><a href="/docs/linux/man/2-ptrace/">ptrace</a>(2)</b></p>
