---
title: "llvm-remarkutil(1)"
name: "llvm-remarkutil"
section: "1"
letter: "l"
url: "/docs/linux/man/1-llvm-remarkutil/"
description: "llvm-remarkutil – Remark utility"
---

<p>llvm-remarkutil – Remark utility</p> <h2>SYNOPSIS</h2>
<pre><code>llvm-remarkutil [subcommmand] [options]</code></pre><h2>DESCRIPTION</h2>
<p>Utility for displaying information from, and converting between different remark &lt;https://llvm.org/docs/Remarks.html&gt; formats.</p> <h2>SUBCOMMANDS</h2> <ul> <li>bitstream2yaml - Reserialize bitstream remarks to YAML.</li> <li>yaml2bitstream - Reserialize YAML remarks to bitstream.</li> <li>instruction-count - Output function instruction counts.</li> <li>annotation-count - Output remark type count from annotation remarks.</li> <li>size-diff - Compute diff in size remarks.</li>
</ul>
<h3>bitstream2yaml</h3>
<p>USAGE: <b>llvm-remarkutil</b> bitstream2yaml &lt;input file&gt; -o &lt;output file&gt;</p> <h3>Summary</h3>
<p>Takes a bitstream remark file as input, and reserializes that file as YAML.</p> <h3>yaml2bitstream</h3>
<p>USAGE: <b>llvm-remarkutil</b> yaml2bitstream &lt;input file&gt; -o &lt;output file&gt;</p> <h3>Summary</h3>
<p>Takes a YAML remark file as input, and reserializes that file in the bitstream format.</p> <h3>instruction-count</h3>
<p>USAGE: <b>llvm-remarkutil</b> instruction-count &lt;input file&gt; –parser=&lt;bitstream|yaml&gt; [–use-debug-loc] -o &lt;output file&gt;</p> <h3>Summary</h3>
<p>Outputs instruction count remarks for every function. Instruction count remarks encode the number of instructions in a function at assembly printing time.</p>
<p>Instruction count remarks require asm-printer remarks.</p>
<p>CSV format is as follows:</p> 
<pre>Function,InstructionCount
foo,123
</pre>
<p>if <i>–use-debug-loc</i> is passed then the CSV will include the source path, line number and column.</p> 
<pre>Source,Function,InstructionCount
path:line:column,foo,3
</pre>
<h3>annotation-count</h3>
<p>USAGE: <b>llvm-remarkutil</b> annotation-count &lt;input file&gt; –parser=&lt;bitstream|yaml&gt; –annotation-type=&lt;type&gt; [–use-debug-loc] -o &lt;output file&gt;</p> <h3>Summary</h3>
<p>Outputs a count for annotation-type <i>&lt;type&gt;</i> remark for every function. The count expresses the number of remark checks inserted at the function.</p>
<p>Annotation count remarks require AnnotationRemarksPass remarks.</p>
<p>CSV format is as follows:</p> 
<pre>Function,Count
foo,123
</pre>
<p>if <i>–use-debug-loc</i> is passed then the CSV will include the source path, line number and column.</p> 
<pre>Source,Function,Count
path:line:column,foo,3
</pre>
<h3>count</h3>
<p>USAGE: <b>llvm-remarkutil</b> count [<i>options</i>] &lt;input file&gt;</p> <h3>Summary</h3>
<p><b>llvm-remarkutil count</b> counts remarks &lt;https://llvm.org/docs/Remarks.html&gt; based on specified properties. By default the tool counts remarks based on how many occur in a source file or function or total for the generated remark file. The tool also supports collecting count based on specific remark arguments. The specified arguments should have an integer value to be able to report a count.</p>
<p>The tool contains utilities to filter the remark count based on remark name, pass name, argument value and remark type.</p> <h3>Options</h3> <dl> 
<dt><b>--parser=&lt;yaml|bitstream&gt;</b></dt> 
<dd>Select the type of input remark parser. Required.</dd>
</dl> <ul> <li><b>yaml</b> : The tool will parse YAML remarks.</li> <li><b>bitstream</b> : The tool will parse bitstream remarks.</li>
</ul>
<dl> 
<dt><b>--count-by=&lt;value&gt;</b></dt> 
<dd>Select option to collect remarks by.</dd>
</dl> <ul> <li><b>remark-name</b> : count how many individual remarks exist.</li> <li><b>arg</b> : count remarks based on specified arguments passed by –(r)args. The argument value must be a number.</li>
</ul>
<dl> 
<dt><b>--group-by=&lt;value&gt;</b></dt> 
<dd>group count of remarks by property.</dd>
</dl> <ul> <li><b>source</b> : Count will be collected per source path. Remarks with no debug location will not be counted.</li> <li><b>function</b> : Count is collected per function.</li> <li><b>function-with-loc</b> : Count is collected per function per source. Remarks with no debug location will not be counted.</li> <li><b>Total</b> : Report a count for the provided remark file.</li>
</ul>
<dl> 
<dt><b>--args[=arguments]</b></dt> 
<dd>If <i>count-by</i> is set to <i>arg</i> this flag can be used to collect from specified remark arguments represented as a comma separated string. The arguments must have a numeral value to be able to count remarks by</dd>
</dl><dl> 
<dt><b>--rargs[=arguments]</b></dt> 
<dd>If <i>count-by</i> is set to <i>arg</i> this flag can be used to collect from specified remark arguments using regular expression. The arguments must have a numeral value to be able to count remarks by</dd>
</dl><dl> 
<dt><b>--pass-name[=&lt;string&gt;]</b></dt> 
<dd>Filter count by pass name.</dd>
</dl><dl> 
<dt><b>--rpass-name[=&lt;string&gt;]</b></dt> 
<dd>Filter count by pass name using regular expressions.</dd>
</dl><dl> 
<dt><b>--remark-name[=&lt;string&gt;]</b></dt> 
<dd>Filter count by remark name.</dd>
</dl><dl> 
<dt><b>--rremark-name[=&lt;string&gt;]</b></dt> 
<dd>Filter count by remark name using regular expressions.</dd>
</dl><dl> 
<dt><b>--filter-arg-by[=&lt;string&gt;]</b></dt> 
<dd>Filter count by argument value.</dd>
</dl><dl> 
<dt><b>--rfilter-arg-by[=&lt;string&gt;]</b></dt> 
<dd>Filter count by argument value using regular expressions.</dd>
</dl><dl> 
<dt><b>--remark-type=&lt;value&gt;</b></dt> 
<dd>Filter remarks by type with the following options.</dd>
</dl> <ul> <li><b>unknown</b></li> <li><b>passed</b></li> <li><b>missed</b></li> <li><b>analysis</b></li> <li><b>analysis-fp-commute</b></li> <li><b>analysis-aliasing</b></li> <li><b>failure</b></li>
</ul>
<h3>size-diff</h3>
<p>USAGE: <b>llvm-remarkutil</b> size-diff [<i>options</i>] <i>file_a</i> <i>file_b</i> <b>–parser</b> <i>parser</i></p> <h3>Summary</h3>
<p><b>llvm-remarkutil size-diff</b> diffs size remarks &lt;https://llvm.org/docs/Remarks.html&gt; in two remark files: <b>file_a</b> and <b>file_b</b>.</p>
<p><b>llvm-remarkutil size-diff</b> can be used to gain insight into which functions were impacted the most by code generation changes.</p>
<p>In most common use-cases <b>file_a</b> and <b>file_b</b> will be remarks output by compiling a <b>fixed source</b> with <b>differing compilers</b> or <b>differing optimization settings</b>.</p>
<p><b>llvm-remarkutil size-diff</b> handles both YAML &lt;https://llvm.org/docs/Remarks.html#yaml-remarks&gt; and bitstream &lt;https://llvm.org/docs/Remarks.html#llvm-bitstream-remarks&gt; remarks.</p> <h3>Options</h3> <dl> 
<dt><b>--parser=&lt;yaml|bitstream&gt;</b></dt> 

</dl><p>Select the type of input remark parser. Required.</p> <ul> <li><b>yaml</b> : The tool will parse YAML remarks.</li> <li><b>bitstream</b> : The tool will parse bitstream remarks.</li>
</ul><dl> 
<dt><b>--report-style=&lt;human|json&gt;</b></dt> 
<dd>Output style.</dd>
</dl> <ul> <li><b>human</b> : Human-readable textual report. Default option.</li> <li><b>json</b> : JSON report.</li>
</ul>
<dl> 
<dt><b>--pretty</b></dt> 
<dd>Pretty-print JSON output. Optional. <p>If output is not set to JSON, this does nothing.</p> </dd>
</dl><dl> 
<dt><b>-o=&lt;file&gt;</b></dt> 
<dd>Output file for the report. Outputs to stdout by default.</dd>
</dl><h3>Human-Readable Output</h3>
<p>The human-readable format for <b>llvm-remarkutil size-diff</b> is composed of two sections:</p> <ul> <li>Per-function changes.</li> <li>A high-level summary of all changes.</li>
</ul><h3>Changed Function Section</h3>
<p>Suppose you are comparing two remark files OLD and NEW.</p>
<p>For each function with a <b>changed instruction count</b> in OLD and NEW, <b>llvm-remarkutil size-diff</b> will emit a line like below:</p> 
<pre>(++|--|==) (&gt;|&lt;) function_name, N instrs, M stack B
</pre>
<p>A breakdown of the format is below:</p> <dl> 
<dt><b><b>(++|--|==)</b></b></dt> 
<dd>Which of OLD and NEW the <b>function_name</b> is present in.</dd>
</dl> <ul> <li><b>++</b>: Only in NEW. (“Added”)</li> <li><b>--</b>: Only in OLD. (“Removed”)</li> <li><b>==</b>: In both.</li>
</ul>
<dl> 
<dt><b><b>(&gt;|&lt;)</b></b></dt> 
<dd>Denotes if <b>function_name</b> has more instructions or fewer instructions in the second file.</dd>
</dl> <ul> <li><b>&gt;</b>: More instructions in second file than first file.</li> <li><b>&lt;</b>: Fewer instructions in second file than in first file.</li>
</ul>
<dl> 
<dt><b><b>function_name</b></b></dt> 
<dd>The name of the changed function.</dd> 
<dt><b><b>N instrs</b></b></dt> 
<dd>Second file instruction count - first file instruction count.</dd> 
<dt><b><b>M stack B</b></b></dt> 
<dd>Second file stack byte count - first file stack byte count.</dd>
</dl><h3>Summary Section</h3>
<p><b>llvm-remarkutil size-diff</b> will output a high-level summary after printing all changed functions.</p> 
<pre>instruction count: N (inst_pct_change%)
stack byte usage: M (sb_pct_change%)
</pre>
<dl> 
<dt><b><b>N</b></b></dt> 
<dd>Sum of all instruction count changes between the second and first file.</dd> 
<dt><b><b>inst_pct_change%</b></b></dt> 
<dd>Percent increase or decrease in instruction count between the second and first file.</dd> 
<dt><b><b>M</b></b></dt> 
<dd>Sum of all stack byte count changes between the second and first file.</dd> 
<dt><b><b>sb_pct_change%</b></b></dt> 
<dd>Percent increase or decrease in stack byte usage between the second and first file.</dd>
</dl><h3>JSON OUTPUT</h3> <h3>High-Level view</h3>
<p>Suppose we are comparing two files, OLD and NEW.</p>
<p><b>llvm-remarkutil size-diff</b> will output JSON as follows.</p> 
<pre>&quot;Files&quot;: [
  &quot;A&quot;: &quot;path/to/OLD&quot;,
  &quot;B&quot;: &quot;path/to/NEW&quot;
]
&quot;InBoth&quot;: [
  ...
],
&quot;OnlyInA&quot;: [
  ...
],
&quot;OnlyInB&quot;: [
  ...
]
</pre>
<dl> 
<dt><b><b>Files</b></b></dt> 
<dd>Original paths to remark files.</dd>
</dl> <ul> <li><b>A</b>: Path to the first file.</li> <li><b>B</b>: Path to the second file.</li>
</ul>
<dl> 
<dt><b><b>InBoth</b></b></dt> 
<dd>Functions present in both files.</dd> 
<dt><b><b>OnlyInA</b></b></dt> 
<dd>Functions only present in the first file.</dd> 
<dt><b><b>OnlyInB</b></b></dt> 
<dd>Functions only present in the second file.</dd>
</dl><h3>Function JSON</h3>
<p>The <b>InBoth</b>, <b>OnlyInA</b>, and <b>OnlyInB</b> sections contain size information for each function in the input remark files.</p> 
<pre>{
  &quot;FunctionName&quot; : &quot;function_name&quot;
  &quot;InstCount&quot;: [
      INST_COUNT_A,
      INST_COUNT_B
    ],
  &quot;StackSize&quot;: [
      STACK_BYTES_A,
      STACK_BYTES_B
    ],
}
</pre>
<dl> 
<dt><b><b>FunctionName</b></b></dt> 
<dd>Name of the function.</dd> 
<dt><b><b>InstCount</b></b></dt> 
<dd>Instruction counts for the function.</dd>
</dl> <ul> <li><b>INST_COUNT_A</b>: Instruction count in OLD.</li> <li><b>INST_COUNT_B</b>: Instruction count in NEW.</li>
</ul>
<dl> 
<dt><b><b>StackSize</b></b></dt> 
<dd>Stack byte counts for the function.</dd>
</dl> <ul> <li><b>STACK_BYTES_A</b>: Stack bytes in OLD.</li> <li><b>STACK_BYTES_B</b>: Stack bytes in NEW.</li>
</ul>
<h3>Computing Diffs From Function JSON</h3>
<p>Function JSON does not contain the diffs. Tools consuming JSON output from <b>llvm-remarkutil size-diff</b> are responsible for computing the diffs separately.</p>
<p><b>To compute the diffs:</b></p> <ul> <li>Instruction count diff: <b>INST_COUNT_B - INST_COUNT_A</b></li> <li>Stack byte count diff: <b>STACK_BYTES_B - STACK_BYTES_A</b></li>
</ul><h3>EXIT STATUS</h3>
<p><b>llvm-remarkutil size-diff</b> returns 0 on success, and a non-zero value otherwise.</p> <h2>Author</h2>
<p>Maintained by the LLVM Team (https://llvm.org/).</p> <h2>Copyright</h2>
<p>2003-2026, LLVM Project</p>
