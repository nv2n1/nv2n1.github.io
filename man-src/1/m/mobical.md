---
title: "mobical(1)"
name: "mobical"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mobical/"
description: "mobical – CaDiCaL Simplified Satisfiability Solver"
---

<p>mobical – CaDiCaL Simplified Satisfiability Solver</p> <h2>DESCRIPTION</h2>
<p>usage: mobical [ &lt;option&gt; ... ] [ &lt;mode&gt; ]</p>
<p>where '&lt;option&gt;' can be one of the following:</p>
<dl> 
<dt><b>--help</b></dt> 
<dd>| <b>-h</b> print this command line option summary and exit</dd> 
<dt><b>--version</b></dt> 
<dd>print CaDiCaL's three character version and exit</dd> 
<dt><b>--build</b></dt> 
<dd>print build configuration</dd> 
<dt><b>-v</b></dt> 
<dd>increase verbosity</dd> 
<dt><b>--colors</b></dt> 
<dd>force colors for both '&lt;stdout&gt;' and '&lt;stderr&gt;'</dd> 
<dt><b>--no-colors</b></dt> 
<dd>disable colors if '&lt;stderr&gt;' is connected to terminal</dd> 
<dt><b>--no-terminal</b></dt> 
<dd>assume '&lt;stderr&gt;' is not connected to terminal</dd> 
<dt><b>--no-seeds</b></dt> 
<dd>do not print seeds in random mode</dd> 
<dt>-&lt;n&gt;</dt> 
<dd>specify the number of solving phases explicitly</dd> 
<dt><b>--time</b> &lt;seconds&gt;</dt> 
<dd>set time limit per trace (none=0, default=10)</dd> 
<dt><b>--space</b> &lt;MB&gt;</dt> 
<dd>set space limit (none=0, default=1024)</dd> 
<dt><b>--bad-alloc</b></dt> 
<dd>generate failing memory allocations, monitor for crashes</dd> 
<dt><b>--leak-alloc</b></dt> 
<dd>generate failing memory allocations, monitor for leaks</dd> 
<dt><b>--do-not-ignore-resource-limits</b></dt> 
<dd>consider out-of-time or memory as error</dd> 
<dt><b>--tiny</b></dt> 
<dd>generate tiny formulas only</dd> 
<dt><b>--small</b></dt> 
<dd>generate small formulas only</dd> 
<dt><b>--medium</b></dt> 
<dd>generate medium sized formulas only</dd> 
<dt><b>--big</b></dt> 
<dd>generate big formulas only</dd>
</dl>
<p>Then '&lt;mode&gt;' is one of these</p>
<dl> 
<dt>&lt;seed&gt;</dt> 
<dd>generate and execute trace for given 64-bit seed</dd> 
<dt>&lt;seed&gt;</dt> 
<dd>&lt;output&gt; generate trace, shrink and write it to file</dd> 
<dt>&lt;input&gt; &lt;output&gt;</dt> 
<dd>read trace, shrink and write it to output file</dd> 
<dt>&lt;input&gt;</dt> 
<dd>read and replay the specified input trace</dd>
</dl>
<p>In order to let the test exectue '&lt;r&gt;' runs (starting from '&lt;seed&gt;') use:</p>
<dl> 
<dt><b>-L[</b> ]&lt;r&gt;</dt> 
<dd>execute '&lt;r&gt;' runs</dd>
</dl>
<p>The output trace is not shrunken if it is not failing. However, before it is written it is executed, unless '--do-not-execute' is specified:</p>
<dl> 
<dt><b>--do-not-execute</b></dt> 
<dd>just write to '&lt;output&gt;' without execution</dd>
</dl>
<p>In order to check memory issues or collect coverage you can force execution within the main process, which however also means that the model based tester aborts as soon a test fails</p>
<dl> 
<dt><b>--do-not-fork</b></dt> 
<dd>execute all tests in main process directly</dd>
</dl>
<p>In order to replay a trace which violates an API contract use</p>
<p><b>--do-not-enforce-contracts</b></p>
<p>To read from '&lt;stdin&gt;' use '-' as '&lt;input&gt;' and also '-' instead of '&lt;output&gt;' to write to '&lt;stdout&gt;'.</p>
<p>As the library is compiled with logging support ('-DLOGGING') one can force to add the 'set log 1' call to the trace with</p>
<dl> 
<dt><b>--log</b> | <b>-l</b></dt> 
<dd>force low-level logging for detailed debugging</dd>
</dl>
<p>Implicitly add 'dump' and 'stats' calls to traces:</p>
<dl> 
<dt><b>--dump</b></dt> 
<dd>| <b>-d</b> force dumping the CNF before every 'solve'</dd> 
<dt><b>--stats</b> | <b>-s</b></dt> 
<dd>force printing statistics after every 'solve'</dd>
</dl>
<p>Implicitly add 'configure plain' after setting options:</p>
<p><b>--plain</b> | <b>-p</b></p>
<p>Otherwise if no '&lt;mode&gt;' is specified the default is to generate random traces internally until the execution of a trace fails, which means it produces a non-zero exit code. Then the trace is rerun and shrunken through delta-debugging to produce a smaller trace. The shrunken failing trace is written as 'red-&lt;seed&gt;.trace' to the current working directory.</p>
<p>The following options disable certain parts of the shrinking algorithm:</p>
<p><b>--do-not-shrink[-at-all]</b></p>
<p><b>--do-not-add-options[-before-shrinking]</b></p>
<p><b>--do-not-shrink-phases</b></p>
<p><b>--do-not-shrink-clauses</b></p>
<p><b>--do-not-shrink-literals</b></p>
<p><b>--do-not-shrink-basic[-calls]</b></p>
<p><b>--do-not-disable[-options]</b></p>
<p><b>--do-not-reduce[[-option]-values]</b></p>
<p><b>--do-not-shrink-variables</b></p>
<p><b>--do-not-shrink-options</b></p>
<p>The standard mode of using the model based tester is to start it in random testing mode without '&lt;input&gt;', '&lt;seed&gt;' nor '&lt;output&gt;' option. If a failing trace is found it will be shrunken and the resulting trace written to the current working directory. Then the model based tester can be interrupted and then called again with the produced failing trace as single argument.</p>
<p>This second invocation will execute the trace within the same process and thus can directly be investigated with a symbolic debugger such as 'gdb' or maybe first checked for memory issues with 'valgrind' or recompilation with memory checking '-fsanitize=address'.</p>
