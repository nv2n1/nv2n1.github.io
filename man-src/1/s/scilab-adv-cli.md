---
title: "scilab-adv-cli(1)"
name: "scilab-adv-cli"
section: "1"
letter: "s"
url: "/docs/linux/man/1-scilab-adv-cli/"
description: "scilab, scilab-cli and scilab-adv-cli – Scilab shell"
---

<p>scilab, scilab-cli and scilab-adv-cli – Scilab shell</p> <h2>SYNOPSIS</h2>
<pre><code>scilab &lt;arguments&gt;</code></pre><h2>OPTIONS</h2>
<p>A complete list of options is included below.</p> <h3>General options</h3>
<dl> 
<dt><b>-args &lt;rest&gt;</b></dt> 
<dd>Accept all extra arguments and make them available through sciargs</dd> 
<dt><b>-display &lt;display&gt; (or <b>-d</b> &lt;display&gt;)</b></dt> 
<dd>Use the given server display (under Xwindow systems)</dd> 
<dt><b>-e &lt;instruction&gt;</b></dt> 
<dd>Execute the scilab instruction given in argument (<b>-e</b> and <b>-f</b> arguments are mutually exclusive.)</dd> 
<dt><b>-f &lt;file&gt;</b></dt> 
<dd>Execute the scilab script given in argument (<b>-e</b> and <b>-f</b> arguments are mutually exclusive.)</dd> 
<dt><b>-quit</b></dt> 
<dd>Force scilab exit after execution of script from <b>-e</b> or <b>-f</b> argument (this flag is ignored if it is not used with <b>-e</b> or <b>-f</b> argument)</dd> 
<dt><b>-l &lt;lang&gt;</b></dt> 
<dd>change the language of scilab (default : en_US)</dd> 
<dt><b>-nocolor</b></dt> 
<dd>Remove the color in the cli and adv-cli modes</dd> 
<dt><b>-nw</b></dt> 
<dd>Enable console mode</dd> 
<dt><b>-nwni (or <b>-nogui</b>)</b></dt> 
<dd>Enable terminal mode</dd>
</dl> <h3>Developer Trace arguments</h3>
<dl> 
<dt><b>--parse-trace</b></dt> 
<dd>Display bison state machine evolution</dd> 
<dt><b>--AST-trace</b></dt> 
<dd>Display ASCII-art AST to be human readable</dd> 
<dt><b>--pretty-print</b></dt> 
<dd>Display pretty-printed code, standard Scilab syntax.</dd>
</dl> <h3>Developer Timer arguments</h3>
<dl> 
<dt><b>--AST-timed</b></dt> 
<dd>Time each AST node</dd> 
<dt><b>--timed</b></dt> 
<dd>Time global execution</dd>
</dl> <h3>Developer Debug arguments</h3>
<dl> 
<dt><b>--context-dump</b></dt> 
<dd>Display context status</dd> 
<dt><b>--exec-verbose</b></dt> 
<dd>Display command before running it.</dd> 
<dt><b>-nb</b></dt> 
<dd>Do not display Scilab loading on start</dd> 
<dt><b>-noatomsautoload</b></dt> 
<dd>Do not load ATOMS installed module</dd> 
<dt><b>--no-exec</b></dt> 
<dd>Only do Lexing/parsing do not execute instructions</dd> 
<dt><b>-nouserstartup</b></dt> 
<dd>Do not execute the user startup files SCIHOME/.scilab or SCIHOME/scilab.ini</dd> 
<dt><b>-ns</b></dt> 
<dd>Don't execute etc/scilab.start (will disable many features - only use if you know what you are doing)</dd> 
<dt><b>--timeout &lt;delay&gt;</b></dt> 
<dd>Kill the Scilab process after the given delay</dd>
</dl> <h3>Developer arguments</h3>
<dl> 
<dt><b>-debug</b></dt> 
<dd>Start Scilab under gdb (define the variable SCILAB_GDB_OPT to add custom arguments to gdb)</dd> 
<dt><b>-debug-kdbg</b></dt> 
<dd>Start Scilab under kdbg</dd> 
<dt><b>-profiling</b></dt> 
<dd>Start Scilab under valgrind (define the variable SCILAB_VALGRIND_OPT to add custom arguments to valgrind and override the existing valgrind arguments)</dd> 
<dt><b>-profiling-visu</b></dt> 
<dd>Start Scilab under callgrind (define the variable SCILAB_VALGRIND_OPT to add custom arguments to callgrind and override the existing callgrind arguments)</dd> 
<dt><b>-disable-exception-catching</b></dt> 
<dd>Disable Scilab exception catching system.</dd> 
<dt><b>--parse-file &lt;file&gt;</b></dt> 
<dd>Only parse the given file argument without execution and exit</dd> 
<dt><b>--parse-trace</b></dt> 
<dd>Display bison state machine evolution</dd> 
<dt><b>--pretty-print</b></dt> 
<dd>Display pretty-printed code using standard Scilab syntax</dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt>SCIVERBOSE</dt> 
<dd>Provides debugging information of the startup</dd> 
<dt>JAVA_HOME</dt> 
<dd>Declares which Java Virtual Machine to use</dd> 
<dt>SCI_DISABLE_TK</dt> 
<dd>Disables Tk (but not Tcl) features</dd> 
<dt>SCI_JAVA_ENABLE_HEADLESS</dt> 
<dd>Runs Java Headless VM</dd> 
<dt>SCI_DISABLE_EXCEPTION_CATCHING</dt> 
<dd>Disable the catch by Scilab of exception (segfault, ...)</dd>
</dl> <h2>AUTHOR</h2>
<p>This manual page was written by Julien Puydt for Debian</p>
