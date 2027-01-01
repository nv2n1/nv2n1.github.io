---
title: "jeprof(1)"
name: "jeprof"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jeprof/"
description: "jeprof – analyze and print jemalloc's heap profile dumps"
---

<p>jeprof – analyze and print jemalloc's heap profile dumps</p> <h2>SYNOPSIS</h2>
<dl> 
<dt><b>jeprof</b> [<i>options</i>] &lt;<i>program</i>&gt; &lt;<i>profiles</i>&gt;</dt> 
 
<dt><b>jeprof</b> [<i>options</i>] &lt;<i>symbolized-profiles</i>&gt;</dt> 
 
<dt><b>jeprof</b> [<i>options</i>] &lt;<i>profile</i>&gt;</dt> 
 
<dt><b>jeprof</b> --symbols <i>program</i></dt> 

</dl><h2>DESCRIPTION</h2>
<p>jeprof can be used to parse, analyze and generate user-readable output from jemalloc's memory profile dumps. Refer to <b><a href="/docs/linux/man/3-jemalloc/">jemalloc</a></b>(3) or the jemalloc website &lt;http://jemalloc.net/&gt; about jemalloc and the <b>opt.prof</b> option.</p>
<p>jeprof is based on <b><a href="/docs/linux/man/1-pprof/">pprof</a></b>(1) that is developed as part of the &lt;https://github.com/gperftools/gperftools&gt; gperftools package.</p>
<p>Common usage:</p>
<dl> 
<dt><b>jeprof</b> [<i>options</i>] &lt;<i>program</i>&gt; &lt;<i>profiles</i>&gt;</dt> 
<dd>Interactive mode. &lt;<i>profiles</i>&gt; is a space separated list of profile names.</dd> 
<dt><b>jeprof</b> [<i>options</i>] &lt;<i>symbolized-profiles</i>&gt;</dt> 
<dd>&lt;<i>symbolized-profiles</i>&gt; is a list of profile files where each file contains the necessary symbol mappings as well as profile data (likely generated with --raw).</dd> 
<dt><b>jeprof</b> [<i>options</i>] &lt;<i>profile</i>&gt;</dt> 
<dd>&lt;<i>profile</i>&gt; is a remote form. Each name can be:</dd>
</dl> <dl> 
<dt><i>/path/to/profile</i></dt> 
<dd>a path to a profile file</dd> 
<dt><i>host:port[/&lt;service</i>]&gt;</dt> 
<dd>a location of a service to get the profile from.</dd>
</dl> <p>/&lt;service&gt; can be /pprof/heap, /pprof/profile, /pprof/pmuprofile, /pprof/growth, /pprof/contention, /pprof/wall, /pprof/censusprofile, or /pprof/filteredprofile.</p>
<p>For instance:</p>

<p>jeprof http://myserver.example.com:80/pprof/heap</p> <p>If /&lt;service&gt; is omitted, the service defaults to /pprof/profile (CPU profiling).</p> <dl> 
<dt><b>jeprof</b> --symbols <i>program</i></dt> 
<dd>Maps addresses to symbol names. In this mode, stdin should be a list of library mappings, in the same format as is found in the heap- and CPU-profile files (this loosely matches that of /proc/self/maps on Linux), followed by a list of hex addresses to map, one per line.</dd>
</dl> <h2>OPTIONS AND ARGUMENTS</h2> <h3>Options</h3>
<dl> 
<dt><b>--cum</b></dt> 
<dd>Sort by cumulative data.</dd> 
<dt><b>--base=</b><i>base</i></dt> 
<dd>Subtract &lt;base&gt; from &lt;profile&gt; before display.</dd> 
<dt><b>--interactive</b></dt> 
<dd>Run in interactive mode. (interactive &quot;help&quot; gives help) [default]</dd> 
<dt><b>--seconds=</b><i>n</i></dt> 
<dd>Length of time for dynamic profiles. [default=30 secs]</dd> 
<dt><b>--add_lib=</b><i>file</i></dt> 
<dd>Read additional symbols and line info from the given library.</dd> 
<dt><b>--lib_prefix=</b><i>dir</i></dt> 
<dd>Comma separated list of library path prefixes.</dd>
</dl> <h3>Reporting granularity</h3>
<dl> 
<dt><b>--addresses</b></dt> 
<dd>Report at address level.</dd> 
<dt><b>--lines</b></dt> 
<dd>Report at source line level.</dd> 
<dt><b>--functions</b></dt> 
<dd>Report at function level. [default]</dd> 
<dt><b>--files</b></dt> 
<dd>Report at source file level.</dd>
</dl> <h3>Output type</h3>
<dl> 
<dt><b>--text</b></dt> 
<dd>Generate text report.</dd> 
<dt><b>--callgrind</b></dt> 
<dd>Generate callgrind format to stdout.</dd> 
<dt><b>--gv</b></dt> 
<dd>Generate Postscript and display.</dd> 
<dt><b>--evince</b></dt> 
<dd>Generate PDF and display.</dd> 
<dt><b>--web</b></dt> 
<dd>Generate SVG and display.</dd> 
<dt><b>--list=</b><i>regexp</i></dt> 
<dd>Generate source listing of matching routines.</dd> 
<dt><b>--disasm=</b><i>regexp</i></dt> 
<dd>Generate disassembly of matching routines.</dd> 
<dt><b>--symbols</b></dt> 
<dd>Print demangled symbol names found at given addresses.</dd> 
<dt><b>--dot</b></dt> 
<dd>Generate DOT file to stdout.</dd> 
<dt><b>--ps</b></dt> 
<dd>Generate PostScript to stdout.</dd> 
<dt><b>--pdf</b></dt> 
<dd>Generate PDF to stdout.</dd> 
<dt><b>--svg</b></dt> 
<dd>Generate SVG to stdout.</dd> 
<dt><b>--gif</b></dt> 
<dd>Generate GIF to stdout.</dd> 
<dt><b>--raw</b></dt> 
<dd>Generate symbolized jeprof data (useful with remote fetch).</dd>
</dl> <h3>Heap-profile options</h3>
<dl> 
<dt><b>--inuse_space</b></dt> 
<dd>Display in-use (mega)bytes. [default]</dd> 
<dt><b>--inuse_objects</b></dt> 
<dd>Display in-use objects.</dd> 
<dt><b>--alloc_space</b></dt> 
<dd>Display allocated (mega)bytes.</dd> 
<dt><b>--alloc_objects</b></dt> 
<dd>Display allocated objects.</dd> 
<dt><b>--show_bytes</b></dt> 
<dd>Display space in bytes.</dd> 
<dt><b>--drop_negative</b></dt> 
<dd>Ignore negative differences.</dd>
</dl> <h3>Contention-profile options</h3>
<dl> 
<dt><b>--total_delay</b></dt> 
<dd>Display total delay at each region. [default]</dd> 
<dt><b>--contentions</b></dt> 
<dd>Display number of delays at each region.</dd> 
<dt><b>--mean_delay</b></dt> 
<dd>Display mean delay at each region.</dd>
</dl> <h3>Call-graph options</h3>
<dl> 
<dt><b>--nodecount=</b><i>n</i></dt> 
<dd>Show at most so many nodes. [default=80]</dd> 
<dt><b>--nodefraction=</b><i>f</i></dt> 
<dd>Hide nodes below <i>f</i>*total. [default=.005]</dd> 
<dt><b>--edgefraction=</b><i>f</i></dt> 
<dd>Hide edges below <i>f</i>*total. [default=.001]</dd> 
<dt><b>--maxdegree=</b><i>n</i></dt> 
<dd>Max incoming/outgoing edges per node. [default=8]</dd> 
<dt><b>--focus=</b><i>regexp</i></dt> 
<dd>Focus on backtraces with nodes matching <i>regexp</i>.</dd> 
<dt><b>--thread=</b><i>n</i></dt> 
<dd>Show profile for thread <i>n</i>.</dd> 
<dt><b>--ignore=</b><i>regexp</i></dt> 
<dd>Ignore backtraces with nodes matching <i>regexp</i>.</dd> 
<dt><b>--scale=</b><i>n</i></dt> 
<dd>Set GV scaling. [default=0]</dd> 
<dt><b>--heapcheck</b></dt> 
<dd>Make nodes with non-0 object counts (i.e. direct leak generators) more visible.</dd> 
<dt><b>--retain=</b><i>regexp</i></dt> 
<dd>Retain only nodes that match <i>regexp</i>.</dd> 
<dt><b>--exclude=</b><i>regexp</i></dt> 
<dd>Exclude all nodes that match <i>regexp</i>.</dd>
</dl> <h3>Miscellaneous</h3>
<dl> 
<dt><b>--tools=</b><i>prefix</i> or <b>--tools=</b><i>binary:fullpath[,...]</i></dt> 
<dd>Path for object tool pathnames.</dd> 
<dt><b>--test</b></dt> 
<dd>Run unit tests.</dd> 
<dt><b>--help</b></dt> 
<dd>This message.</dd> 
<dt><b>--version</b></dt> 
<dd>Version information.</dd>
</dl> <h2>ENVIRONMENT</h2>
<p>The following environment variables affect the execution of jeprof:</p>
<dl> 
<dt><b>JEPROF_TMPDIR</b></dt> 
<dd>Profiles directory. Defaults to $HOME/jeprof.</dd> 
<dt><b>JEPROF_TOOLS</b></dt> 
<dd>Prefix for object tools pathnames.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>jeprof /bin/ls ls.prof</dt> 
<dd>Enters interactive mode.</dd> 
<dt>jeprof --text /bin/ls ls.prof</dt> 
<dd>Generates one line per procedure.</dd> 
<dt>jeprof --web /bin/ls ls.prof</dt> 
<dd>Displays annotated call-graph in web browser.</dd> 
<dt>jeprof --gv /bin/ls ls.prof</dt> 
<dd>Generates annotated call-graph and displays via <b>gv</b>.</dd> 
<dt>jeprof --gv --focus=Mutex /bin/ls ls.prof</dt> 
<dd>Restrict to code paths that involve an entry that matches <i>Mutex</i>.</dd> 
<dt>jeprof --gv --focus=Mutex --ignore=string /bin/ls ls.prof</dt> 
<dd>Restrict to code paths that involve an entry that matches <i>Mutex</i> and does not match <i>string</i>.</dd> 
<dt>jeprof --list=getdir /bin/ls ls.prof</dt> 
<dd>Generates disassembly listing of all routines with at least one sample that match <b>getdir()</b>. The listing is annotated with the flat and cumulative sample counts at each line.</dd> 
<dt>jeprof --disasm=getdir /bin/ls ls.prof</dt> 
<dd>Generates disassembly listing of all routines with at least one sample that match <b>getdir()</b>. The listing is annotated with the flat and cumulative sample counts at each PC value.</dd> 
<dt>jeprof http://localhost:1234/</dt> 
<dd>Enters interactive mode.</dd> 
<dt>jeprof --text localhost:1234</dt> 
<dd>Outputs one line per procedure for localhost:1234.</dd> 
<dt>jeprof --raw localhost:1234 &gt; ./local.raw; jeprof --text ./local.raw</dt> 
<dd>Fetches a remote profile for later analysis and then analyzes it in text mode.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-jemalloc/">jemalloc</a></b>(3)</p>
