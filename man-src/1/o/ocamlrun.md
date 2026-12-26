---

title: "ocamlrun(1)"
name: "ocamlrun"
section: "1"
letter: "o"
url: "/docs/linux/man/1-ocamlrun/"
description: "ocamlrun – The OCaml bytecode interpreter"
---

<p>ocamlrun – The OCaml bytecode interpreter</p>
 <h2>SYNOPSIS</h2>
<pre><code>ocamlrun [ options ] filename argument
  ...</code></pre><h2>DESCRIPTION</h2>
<p>The <b><a href="/docs/linux/man/1-ocamlrun/">ocamlrun</a></b>(1) command executes bytecode files produced by the linking phase of the <b><a href="/docs/linux/man/1-ocamlc/">ocamlc</a></b>(1) command.</p>
<p>The first non-option argument is taken to be the name of the file containing the executable bytecode. (That file is searched in the executable path as well as in the current directory.) The remaining arguments are passed to the OCaml program, in the string array <b>Sys.argv</b>. Element 0 of this array is the name of the bytecode executable file; elements 1 to <i>n</i> are the remaining arguments.</p>
<p>In most cases, the bytecode executable files produced by the <b><a href="/docs/linux/man/1-ocamlc/">ocamlc</a></b>(1) command are self-executable, and manage to launch the <b><a href="/docs/linux/man/1-ocamlrun/">ocamlrun</a></b>(1) command on themselves automatically.</p>
 <h2>OPTIONS</h2>
<p>The following command-line options are recognized by <b><a href="/docs/linux/man/1-ocamlrun/">ocamlrun</a></b>(1).</p>
<dl> 
<dt><b>-b</b></dt> 
<dd>When the program aborts due to an uncaught exception, print a detailed &quot;back trace&quot; of the execution, showing where the exception was raised and which function calls were outstanding at this point. The back trace is printed only if the bytecode executable contains debugging information, i.e. was compiled and linked with the <b>-g</b> option to <b><a href="/docs/linux/man/1-ocamlc/">ocamlc</a></b>(1) set. This option is equivalent to setting the <b>b</b> flag in the OCAMLRUNPARAM environment variable (see below).</dd> 
<dt><b>-I</b><i> dir</i></dt> 
<dd>Search the directory <i>dir</i> for dynamically-loaded libraries, in addition to the standard search path.</dd> 
<dt><b>-m</b><i> file</i></dt> 
<dd>Print the magic number of the bytecode executable <i>file</i> and exit.</dd> 
<dt><b>-M</b></dt> 
<dd>Print the magic number expected for bytecode executables by this version of the runtime and exit.</dd> 
<dt><b>-p</b></dt> 
<dd>Print the names of the primitives known to this version of <b><a href="/docs/linux/man/1-ocamlrun/">ocamlrun</a></b>(1) and exit.</dd> 
<dt><b>-t</b></dt> 
<dd>Increment the trace level for the debug runtime (ignored by the standard runtime).</dd> 
<dt><b>-v</b></dt> 
<dd>Direct the memory manager to print verbose messages on standard error. This is equivalent to setting <b>v=63</b> in the OCAMLRUNPARAM environment variable (see below).</dd> 
<dt><b>-version</b></dt> 
<dd>Print version string and exit.</dd> 
<dt><b>-vnum</b></dt> 
<dd>Print short version number and exit.  </dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<p>The following environment variable are also consulted:</p>
<dl> 
<dt><b>CAML_LD_LIBRARY_PATH</b></dt> 
<dd>Additional directories to search for dynamically-loaded libraries.</dd> 
<dt><b>OCAMLLIB</b></dt> 
<dd>The directory containing the OCaml standard library. (If <b>OCAMLLIB</b> is not set, <b>CAMLLIB</b> will be used instead.) Used to locate the ld.conf configuration file for dynamic loading. If not set, default to the library directory specified when compiling OCaml.</dd> 
<dt><b>OCAMLRUNPARAM</b></dt> 
<dd>Set the runtime system options and garbage collection parameters. (If OCAMLRUNPARAM is not set, CAMLRUNPARAM will be used instead.) This variable must be a sequence of parameter specifications separated by commas. A parameter specification is a letter, optionally followed by an = sign, a decimal number (or a hexadecimal number prefixed by <b>0x</b>), and an optional multiplier. If the letter is followed by anything else, the corresponding option is set to 1. Unknown letters are ignored. The options are documented below; the options <b>a</b>,<b>i</b>,<b>l</b>,<b>m</b>,<b>M</b>,<b>n</b>,<b>o</b>,<b>O</b>,<b>s</b>,<b>v</b>,<b>w</b> correspond to the fields of the <b>control</b> record documented in <i>The OCaml user's manual</i>, chapter &quot;Standard Library&quot;, section &quot;Gc&quot;.  </dd>
</dl> <dl> 
<dt><b>a</b> (allocation_policy)</dt> 
<dd>The policy used for allocating in the OCaml heap. Possible values are 0 for the next-fit policy, 1 for the first-fit policy, and 2 for the best-fit policy. The default is 2. See the Gc module documentation for details.</dd> 
<dt><b>b</b></dt> 
<dd>Trigger the printing of a stack backtrace when an uncaught exception aborts the program. This option takes no argument.</dd> 
<dt><b>c</b></dt> 
<dd>(cleanup_on_exit) Shut the runtime down gracefully on exit. The option also enables pooling (as in caml_startup_pooled). This mode can be used to detect leaks with a third-party memory debugger.</dd> 
<dt><b>h</b></dt> 
<dd>The initial size of the major heap (in words).</dd> 
<dt><b>H</b></dt> 
<dd>Allocate heap chunks by mmapping huge pages. Huge pages are locked into memory, and are not swapped.</dd> 
<dt><b>i</b> (major_heap_increment)</dt> 
<dd>The default size increment for the major heap (in words if greater than 1000, else in percents of the heap size).</dd> 
<dt><b>l</b> (stack_limit)</dt> 
<dd>The limit (in words) of the stack size.</dd> 
<dt><b>m</b> (custom_minor_ratio)</dt> 
<dd>Bound on floating garbage for out-of-heap memory held by custom values in the minor heap. A minor GC is triggered when this much memory is held by custom values located in the minor heap. Expressed as a percentage of minor heap size. Note: this only applies to values allocated with <b>caml_alloc_custom_mem</b> (e.g. bigarrays). Default: 100.</dd> 
<dt><b>M</b> (custom_major_ratio)</dt> 
<dd>Target ratio of floating garbage to major heap size for out-of-heap memory held by custom values located in the major heap. The GC speed is adjusted to try to use this much memory for dead values that are not yet collected. Expressed as a percentage of major heap size. The default value keeps the out-of-heap floating garbage about the same size as the in-heap overhead. Note: this only applies to values allocated with <b>caml_alloc_custom_mem</b> (e.g. bigarrays). Default: 44.</dd> 
<dt><b>n</b> (custom_minor_max_size)</dt> 
<dd>Maximum amount of out-of-heap memory for each custom value allocated in the minor heap. When a custom value is allocated on the minor heap and holds more than this many bytes, only this value is counted against <b>custom_minor_ratio</b> and the rest is directly counted against <b>custom_major_ratio</b>. Note: this only applies to values allocated with <b>caml_alloc_custom_mem</b> (e.g. bigarrays). Default: 8192 bytes.</dd> 
<dt><b>o</b> (space_overhead)</dt> 
<dd>The major GC speed setting.</dd> 
<dt><b>O</b> (max_overhead)</dt> 
<dd>The heap compaction trigger setting.</dd> 
<dt><b>p</b></dt> 
<dd>Turn on debugging support for <b>ocamlyacc</b>-generated parsers. When this option is on, the pushdown automaton that executes the parsers prints a trace of its actions. This option takes no argument.</dd> 
<dt><b>R</b></dt> 
<dd>Turn on randomization of all hash tables by default (see the <b>Hashtbl</b> module of the standard library). This option takes no argument.</dd> 
<dt><b>s</b> (minor_heap_size)</dt> 
<dd>The size of the minor heap (in words).</dd> 
<dt><b>t</b></dt> 
<dd>Set the trace level for the debug runtime (ignored by the standard runtime).</dd> 
<dt><b>v</b> (verbose)</dt> 
<dd>What GC messages to print to stderr. This is a sum of values selected from the following: <p><b>0x001</b> Start and end of major GC cycle.</p> <p><b>0x002</b> Minor collection and major GC slice.</p> <p><b>0x004</b> Growing and shrinking of the heap.</p> <p><b>0x008</b> Resizing of stacks and memory manager tables.</p> <p><b>0x010</b> Heap compaction.</p> <p><b>0x020</b> Change of GC parameters.</p> <p><b>0x040</b> Computation of major GC slice size.</p> <p><b>0x080</b> Calling of finalisation functions.</p> <p><b>0x100</b> Startup messages (loading the bytecode executable file, resolving shared libraries).</p> <p><b>0x200</b> Computation of compaction-triggering condition.</p> <p><b>0x400</b> Output GC statistics at program exit, in the same format as Gc.print_stat.</p> <p><b>0x800</b> GC debugging messages.</p> <p><b>0x1000</b> Address space reservation changes.</p>  </dd> 
<dt><b>w</b> (window_size)</dt> 
<dd>Set size of the window used by major GC for smoothing out variations in its workload. This is an integer between 1 and 50. (Default: 1)</dd> 
<dt><b>W</b></dt> 
<dd>Print runtime warnings to stderr (such as Channel opened on file dies without being closed, unflushed data, etc.)  </dd>
</dl>
<p>The multiplier is <b>k</b>,<b>M</b>, or <b>G</b>, for multiplication by 2^10, 2^20, and 2^30 respectively.</p><p>If the option letter is not recognized, the whole parameter is ignored; if the equal sign or the number is missing, the value is taken as 1; if the multiplier is not recognized, it is ignored.</p>
<p>For example, on a 32-bit machine under bash, the command <b>export OCAMLRUNPARAM='s=256k,v=1'</b> tells a subsequent <b>ocamlrun</b> to set its initial minor heap size to 1 megabyte and to print a message at the start of each major GC cycle.</p>
<dl> 
<dt><b>CAMLRUNPARAM</b></dt> 
<dd>If OCAMLRUNPARAM is not found in the environment, then CAMLRUNPARAM will be used instead. If CAMLRUNPARAM is also not found, then the default values will be used.</dd> 
<dt><b>PATH</b></dt> 
<dd>List of directories searched to find the bytecode executable file.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-ocamlc/">ocamlc</a></b>(1). <br/> <i>The OCaml user's manual</i>, chapter &quot;Runtime system&quot;.</p>
