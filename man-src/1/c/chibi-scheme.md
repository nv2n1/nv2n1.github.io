---
title: "chibi-scheme(1)"
name: "chibi-scheme"
section: "1"
letter: "c"
url: "/docs/linux/man/1-chibi-scheme/"
description: "chibi-scheme – a tiny Scheme interpreter"
---

<p>chibi-scheme – a tiny Scheme interpreter</p>
 <h2>SYNOPSIS</h2>
<table> <tr> <td><code>chibi-scheme</code></td> <td>[<i>options</i>] [--] [<i>script</i> <i>argument</i> ...]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><b>chibi-scheme</b> is a sample interactive Scheme interpreter for the <i>chibi-scheme</i> library. It serves as an example of how to embed <i>chibi-scheme</i> in applications, and can be useful on its own for writing scripts and interactive development.</p>
<p>When <i>script</i> is given, it will be loaded with SRFI-22 semantics, calling the procedure <i>main</i> (if defined) with a single parameter as a list of the command-line arguments, beginning with the script name. This works as expected with shell #! semantics.</p>
<p>Otherwise, if no script given and no <b>-e</b> or <b>-p</b> options are present, an interactive REPL is entered, reading, evaluating, and then printing expressions until EOF is reached. The provided REPL is very minimal. For a more sophisticated REPL with readline support, signal handling, module management and smarter read/write you may want to use the (chibi repl) module. It can be launched automatically with <b>chibi-scheme -R</b>.</p>
<p>For convenience the default language is the (scheme small) module which includes every library in the R7RS small standard, and some other dependencies. All of this together is actually quite large, so for a more minimal startup language you'll want to use the <b>-x</b><i>module</i> option described below. The get mostly R5RS-compatible language, use <b>chibi-scheme -xscheme.r5rs,</b> or to get just the core language used for bootstrapping, use <b>chibi-scheme -xchibi</b> (or its shortcut <b>chibi-scheme -q</b>).</p>
 <h2>OPTIONS</h2>
<p>Space is optional between options and their arguments. Options without arguments <i>may not</i> be chained together.</p>
<p>To reduce the need for shell escapes, options with module arguments (<b>-m</b>, <b>-x</b> and <b>-R</b>) are written in dot notation. That is, spell module name (<i>foo bar</i>) as <i>foo.bar</i> on the command line.</p>

<dl> 
<dt><b>-V</b></dt> 
<dd>Print the version information and exit immediately.  </dd> 
<dt><b>-q</b></dt> 
<dd>&quot;Quick&quot; load, a shortcut for <b>chibi-scheme -xchibi.</b> This is slightly different from (scheme base) -- which may load faster -- and is guaranteed to not load any additional shared libraries.  </dd> 
<dt><b>-Q</b></dt> 
<dd>&quot;Extra quick&quot; load, a shortcut for <b>chibi-scheme -xchibi.primitive.</b> The resulting environment will only contain the core syntactic forms and primitives coded in C. This is very fast and is guaranteed to not load any external files, but is also very limited.  </dd> 
<dt><b>-r</b><i>[<i>main</i>]</i></dt> 
<dd>Run the &quot;main&quot; procedure when the script finishes loading as in SRFI-22.  </dd> 
<dt><b>-R</b><i>[<i>module</i>]</i></dt> 
<dd>Load the given module and run the &quot;main&quot; procedure it defines (which need not be exported) with a single argument of the list of command-line arguments as in SRFI-22. The name &quot;main&quot; can be overridden with the <b>-r</b> option. <i>module</i> may be omitted, in which case it defaults to &quot;chibi.repl&quot;. Thus <b>chibi-scheme -R</b> is the recommended way to get an advanced REPL.  </dd> 
<dt><b>-s</b></dt> 
<dd>Strict mode, treating warnings as fatal errors.  </dd> 
<dt><b>-f</b></dt> 
<dd>Enable case-folding of symbols by the reader as in R5RS.  </dd> 
<dt><b>-T</b></dt> 
<dd>Disable tail-call optimization. This can be useful for debugging in some cases, but also makes it very easy to overflow the stack.  </dd> 
<dt><b>-h</b><i>size[/<i>max_size</i>]</i></dt> 
<dd>Specify the initial size of the heap in bytes, optionally followed by the maximum size the heap can grow up to. <i>size</i> can be any integer value, optionally suffixed with &quot;K&quot; for kilobytes, &quot;M&quot; for megabytes, or &quot;G&quot; for gigabytes (all powers of 1024). <b>-h</b> must be specified before any options which load or evaluate Scheme code.  </dd> 
<dt><b>-I</b><i>path</i></dt> 
<dd>Insert <i>path</i> in front of the load path list.  </dd> 
<dt><b>-A</b><i>path</i></dt> 
<dd>Append <i>path</i> to the load path list.  </dd> 
<dt><b>-D</b><i>feature</i></dt> 
<dd>Add <i>feature</i> to the feature list, useful for cond-expanding different library code.  </dd> 
<dt><b>-m</b><i>module</i></dt> 
 
<dt><b>-x</b><i>module</i></dt> 
<dd>Import <i>module</i> as if &quot;(import <i>module</i>)&quot; were evaluated. If the <b>-x</b> version is used, then <i>module</i> replaces the current environment instead of extending it.  </dd> 
<dt><b>-l</b><i>file</i></dt> 
<dd>Load Scheme code from <i>file</i> searched for in the default load path.  </dd> 
<dt><b>-e</b><i>expr</i></dt> 
<dd>Evaluate Scheme expression <i>expr.</i>  </dd> 
<dt><b>-p</b><i>expr</i></dt> 
<dd>Evaluate Scheme expression <i>expr</i> and print the result to stdout.  </dd> 
<dt><b>-t</b><i>module.id</i></dt> 
<dd>Enable tracing for the given identifier <i>id</i> in <i>module</i>.  </dd> 
<dt><b>-d</b><i>image-file</i></dt> 
<dd>Dump the current Scheme heap to <i>image-file</i> and exit. <p>This feature is experimental.</p>  </dd> 
<dt><b>-i</b><i>image-file</i></dt> 
<dd>Load the Scheme heap from <i>image-file</i> instead of compiling the init file on the fly. <p>This feature is experimental.</p>  </dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>CHIBI_MODULE_PATH</b></dt> 
<dd>A colon-separated list of directories to search for module files, inserted before the system default load paths. <b>chibi-scheme</b> searches for modules in directories in the following order:  </dd>
</dl> <dl> 
<dt>•</dt> 
<dd>directories specified with the <b>-I</b> path option</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>directories from CHIBI_MODULE_PATH</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>system default directories</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>directories specified with the <b>-A</b> path option</dd>
</dl> 
<p>If CHIBI_MODULE_PATH is not set, directories &quot;./lib&quot; and &quot;.&quot; are searched before the system defaults (in that order).</p> <h2>AUTHORS</h2>
<p>Alex Shinn</p>
 <h2>REPORTING BUGS</h2>
<p>Please report bugs <a href="https://github.com/ashinn/chibi-scheme">on Github</a>.</p>
 <h2>SEE ALSO</h2>
<p><b>chibi-doc</b>(1) <b>chibi-ffi</b>(1) <b>snow-chibi</b>(1)</p>
