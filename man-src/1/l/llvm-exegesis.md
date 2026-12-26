---
title: "llvm-exegesis(1)"
name: "llvm-exegesis"
section: "1"
letter: "l"
url: "/docs/linux/man/1-llvm-exegesis/"
description: "llvm-exegesis – LLVM Machine Instruction Benchmark"
---

<p>llvm-exegesis – LLVM Machine Instruction Benchmark</p> <h2>SYNOPSIS</h2>
<pre><code>llvm-exegesis [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>llvm-exegesis</b> is a benchmarking tool that uses information available in LLVM to measure host machine instruction characteristics like latency, throughput, or port decomposition.</p>
<p>Given an LLVM opcode name and a benchmarking mode, <b>llvm-exegesis</b> generates a code snippet that makes execution as serial (resp. as parallel) as possible so that we can measure the latency (resp. inverse throughput/uop decomposition) of the instruction. The code snippet is jitted and, unless requested not to, executed on the host subtarget. The time taken (resp. resource usage) is measured using hardware performance counters. The result is printed out as YAML to the standard output.</p>
<p>The main goal of this tool is to automatically (in)validate the LLVM’s TableDef scheduling models. To that end, we also provide analysis of the results.</p>
<p><b>llvm-exegesis</b> can also benchmark arbitrary user-provided code snippets.</p> <h2>SUPPORTED PLATFORMS</h2>
<p><b>llvm-exegesis</b> currently only supports X86 (64-bit only), ARM (AArch64 only, snippet generation is sparse), MIPS, PowerPC (PowerPC64LE only) and RISC-V (RV64I/E and RV32I/E) on Linux for benchmarking. Not all benchmarking functionality is guaranteed to work on every platform. <b>llvm-exegesis</b> also has a separate analysis mode that is supported on every platform that LLVM is.</p>
<p>To enable benchmarking in llvm-exegesis, LLVM must be configured and built with <i>LLVM_ENABLE_LIBPFM</i> enabled, as <b>llvm-exegesis</b> depends on libpfm4 for accessing performance counters. Benchmarking may fail if the target CPU is unsupported by libpfm. This can be verified by setting <i>LIBPFM_VERBOSE</i> and <i>LIBPFM_DEBUG</i> environment variables to enable verbose or debug mode for libpfm. If libpfm is installed in a non-standard directory, LLVM can be configured to locate the necessary library and header files by setting <i>LIBRARY_PATH</i>, <i>C_INCLUDE_PATH</i>, and <i>CPLUS_INCLUDE_PATH</i> environment variables. Additionally, <i>LD_LIBRARY_PATH</i> should be set so that <b>llvm-exegesis</b> can locate the libpfm library during execution.</p> <h2>SNIPPET ANNOTATIONS</h2>
<p><b>llvm-exegesis</b> supports benchmarking arbitrary snippets of assembly. However, benchmarking these snippets often requires some setup so that they can execute properly. <b>llvm-exegesis</b> has five annotations and some additional utilities to help with setup so that snippets can be benchmarked properly.</p> <ul> <li><i>LLVM-EXEGESIS-DEFREG &lt;register name&gt;</i> - Adding this annotation to the text assembly snippet to be benchmarked marks the register as requiring a definition. A value will automatically be provided unless a second parameter, a hex value, is passed in. This is done with the <i>LLVM-EXEGESIS-DEFREG &lt;register name&gt; &lt;hex value&gt;</i> format. <i>&lt;hex value&gt;</i> is a bit pattern used to fill the register. If it is a value smaller than the register, it is sign extended to match the size of the register.</li> <li><i>LLVM-EXEGESIS-LIVEIN &lt;register name&gt;</i> - This annotation allows specifying registers that should keep their value upon starting the benchmark. Values can be passed through registers from the benchmarking setup in some cases. The registers and the values assigned to them that can be utilized in the benchmarking script with a <i>LLVM-EXEGESIS-LIVEIN</i> are as follows:</li>
</ul> <dl> 
<dt>•</dt> 
<dd>Scratch memory register - The specific register that this value is put in is platform dependent (e.g., it is the RDI register on X86 Linux). Setting this register as a live in ensures that a pointer to a block of memory (1MB) is placed within this register that can be used by the snippet.</dd>
</dl>
<ul> <li><i>LLVM-EXEGESIS-MEM-DEF &lt;value name&gt; &lt;size&gt; &lt;value&gt;</i> - This annotation allows specifying memory definitions that can later be mapped into the execution process of a snippet with the <i>LLVM-EXEGESIS-MEM-MAP</i> annotation. Each value is named using the <i>&lt;value name&gt;</i> argument so that it can be referenced later within a map annotation. The size is specified in a decimal number of bytes and the value is given in hexadecimal. If the size of the value is less than the specified size, the value will be repeated until it fills the entire section of memory. Using this annotation requires using the subprocess execution mode.</li> <li><i>LLVM-EXEGESIS-MEM-MAP &lt;value name&gt; &lt;address&gt;</i> - This annotation allows for mapping previously defined memory definitions into the execution context of a process. The value name refers to a previously defined memory definition and the address is a decimal number that specifies the address the memory definition should start at. Note that a single memory definition can be mapped multiple times. Using this annotation requires the subprocess execution mode.</li> <li><i>LLVM-EXEGESIS-SNIPPET-ADDRESS &lt;address&gt;</i> - This annotation allows for setting the address where the beginning of the snippet to be executed will be mapped in at. The address is given in hexadecimal. Note that the snippet also includes setup code, so the instruction exactly at the specified address will not be the first instruction in the snippet. Using this annotation requires the subprocess execution mode. This is useful in cases where the memory accessed by the snippet depends on the location of the snippet, like RIP-relative addressing.</li> <li><i>LLVM-EXEGESIS-LOOP-REGISTER &lt;register name&gt;</i> - This annotation specifies the loop register to use for keeping track of the current iteration when using the loop repetition mode. <b>llvm-exegesis</b> needs to keep track of the current loop iteration within the loop repetition mode in a performant manner (i.e., no memory accesses), and uses a register to do this. This register has an architecture-specific default (e.g., <i>R8</i> on X86), but this might conflict with some snippets. This annotation allows changing the register to prevent interference between the loop index register and the snippet.</li>
</ul><h2>EXAMPLE 1: BENCHMARKING INSTRUCTIONS</h2>
<p>Assume you have an X86-64 machine. To measure the latency of a single instruction, run:</p> 
<pre>$ llvm-exegesis --mode=latency --opcode-name=ADD64rr
</pre>
<p>Measuring the uop decomposition or inverse throughput of an instruction works similarly:</p> 
<pre>$ llvm-exegesis --mode=uops --opcode-name=ADD64rr
$ llvm-exegesis --mode=inverse_throughput --opcode-name=ADD64rr
</pre>
<p>The output is a YAML document (the default is to write to stdout, but you can redirect the output to a file using <i>–benchmarks-file</i>):</p> 
<pre>---
key:
  opcode_name:     ADD64rr
  mode:            latency
  config:          ''
cpu_name:        haswell
llvm_triple:     x86_64-unknown-linux-gnu
num_repetitions: 10000
measurements:
  - { key: latency, value: 1.0058, debug_string: '' }
error:           ''
info:            'explicit self cycles, selecting one aliasing configuration.
Snippet:
ADD64rr R8, R8, R10
'
...
</pre>
<p>To measure the latency of all instructions for the host architecture, run:</p> 
<pre>$ llvm-exegesis --mode=latency --opcode-index=-1
</pre>
<h2>EXAMPLE 2: BENCHMARKING A CUSTOM CODE SNIPPET</h2>
<p>To measure the latency/uops of a custom piece of code, you can specify the <i>snippets-file</i> option (<i>-</i> reads from standard input).</p> 
<pre>$ echo &quot;vzeroupper&quot; | llvm-exegesis --mode=uops --snippets-file=-
</pre>
<p>Real-life code snippets typically depend on registers or memory. <b>llvm-exegesis</b> checks the liveliness of registers (i.e. any register use has a corresponding def or is a “live in”). If your code depends on the value of some registers, you need to use snippet annotations to ensure setup is performed properly.</p>
<p>For example, the following code snippet depends on the values of XMM1 (which will be set by the tool) and the memory buffer passed in RDI (live in).</p> 
<pre># LLVM-EXEGESIS-LIVEIN RDI
# LLVM-EXEGESIS-DEFREG XMM1 42
vmulps        (%rdi), %xmm1, %xmm2
vhaddps       %xmm2, %xmm2, %xmm3
addq $0x10, %rdi
</pre>
<h2>EXAMPLE 3: BENCHMARKING WITH MEMORY ANNOTATIONS</h2>
<p>Some snippets require memory setup in specific places to execute without crashing. Setting up memory can be accomplished with the <i>LLVM-EXEGESIS-MEM-DEF</i> and <i>LLVM-EXEGESIS-MEM-MAP</i> annotations. To execute the following snippet:</p> 
<pre>movq $8192, %rax
movq (%rax), %rdi
</pre>
<p>We need to have at least eight bytes of memory allocated starting <i>0x2000</i>. We can create the necessary execution environment with the following annotations added to the snippet:</p> 
<pre># LLVM-EXEGESIS-MEM-DEF test1 4096 7fffffff
# LLVM-EXEGESIS-MEM-MAP test1 8192
movq $8192, %rax
movq (%rax), %rdi
</pre>
<h2>EXAMPLE 4: ANALYSIS</h2>
<p>Assuming you have a set of benchmarked instructions (either latency or uops) as YAML in file <i>/tmp/benchmarks.yaml</i>, you can analyze the results using the following command:</p> 
<pre>  $ llvm-exegesis --mode=analysis \
--benchmarks-file=/tmp/benchmarks.yaml \
--analysis-clusters-output-file=/tmp/clusters.csv \
--analysis-inconsistencies-output-file=/tmp/inconsistencies.html
</pre>
<p>This will group the instructions into clusters with the same performance characteristics. The clusters will be written out to <i>/tmp/clusters.csv</i> in the following format:</p> 
<pre>cluster_id,opcode_name,config,sched_class
...
2,ADD32ri8_DB,,WriteALU,1.00
2,ADD32ri_DB,,WriteALU,1.01
2,ADD32rr,,WriteALU,1.01
2,ADD32rr_DB,,WriteALU,1.00
2,ADD32rr_REV,,WriteALU,1.00
2,ADD64i32,,WriteALU,1.01
2,ADD64ri32,,WriteALU,1.01
2,MOVSX64rr32,,BSWAP32r_BSWAP64r_MOVSX64rr32,1.00
2,VPADDQYrr,,VPADDBYrr_VPADDDYrr_VPADDQYrr_VPADDWYrr_VPSUBBYrr_VPSUBDYrr_VPSUBQYrr_VPSUBWYrr,1.02
2,VPSUBQYrr,,VPADDBYrr_VPADDDYrr_VPADDQYrr_VPADDWYrr_VPSUBBYrr_VPSUBDYrr_VPSUBQYrr_VPSUBWYrr,1.01
2,ADD64ri8,,WriteALU,1.00
2,SETBr,,WriteSETCC,1.01
...
</pre>
<p><b>llvm-exegesis</b> will also analyze the clusters to point out inconsistencies in the scheduling information. The output is an html file. For example, <i>/tmp/inconsistencies.html</i> will contain messages like the following : [image]</p>
<p>Note that the scheduling class names will be resolved only when <b>llvm-exegesis</b> is compiled in debug mode, else only the class id will be shown. This does not invalidate any of the analysis results though.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>--help</b></dt> 
<dd>Print a summary of command line options.</dd>
</dl><dl> 
<dt><b>--opcode-index=&lt;LLVM opcode index&gt;</b></dt> 
<dd>Specify the opcode to measure, by index. Specifying <i>-1</i> will result in measuring every existing opcode. See example 1 for details. Either <i>opcode-index</i>, <i>opcode-name</i> or <i>snippets-file</i> must be set.</dd>
</dl><dl> 
<dt><b>--opcode-name=&lt;opcode name 1&gt;,&lt;opcode name 2&gt;,...</b></dt> 
<dd>Specify the opcode to measure, by name. Several opcodes can be specified as a comma-separated list. See example 1 for details. Either <i>opcode-index</i>, <i>opcode-name</i> or <i>snippets-file</i> must be set.</dd>
</dl><dl> 
<dt><b>--snippets-file=&lt;filename&gt;</b></dt> 
<dd>Specify the custom code snippet to measure. See example 2 for details. Either <i>opcode-index</i>, <i>opcode-name</i> or <i>snippets-file</i> must be set.</dd>
</dl><dl> 
<dt><b>--mode=[latency|uops|inverse_throughput|analysis]</b></dt> 
<dd>Specify the run mode. Note that some modes have additional requirements and options. <p><i>latency</i> mode can be make use of either RDTSC or LBR. <i>latency[LBR]</i> is only available on X86 (at least <i>Skylake</i>). To run in <i>latency</i> mode, a positive value must be specified for <i>x86-lbr-sample-period</i> and <i>–repetition-mode=loop</i>.</p> <p>In <i>analysis</i> mode, you also need to specify at least one of the <i>-analysis-clusters-output-file=</i> and <i>-analysis-inconsistencies-output-file=</i>.</p> </dd>
</dl><dl> 
<dt><b>--benchmark-phase=[prepare-snippet|prepare-and-assemble-snippet|assemble-measured-code|measure]</b></dt> 
<dd>By default, when <i>-mode=</i> is specified, the generated snippet will be executed and measured, and that requires that we are running on the hardware for which the snippet was generated, and that supports performance measurements. However, it is possible to stop at some stage before measuring. Choices are: * <b>prepare-snippet</b>: Only generate the minimal instruction sequence. * <b>prepare-and-assemble-snippet</b>: Same as <b>prepare-snippet</b>, but also dumps an excerpt of the sequence (hex encoded). * <b>assemble-measured-code</b>: Same as <b>prepare-and-assemble-snippet</b>. but also creates the full sequence that can be dumped to a file using <b>--dump-object-to-disk</b>. * <b>measure</b>: Same as <b>assemble-measured-code</b>, but also runs the measurement.</dd>
</dl><dl> 
<dt><b>--x86-lbr-sample-period=&lt;nBranches/sample&gt;</b></dt> 
<dd>Specify the LBR sampling period - how many branches before we take a sample. When a positive value is specified for this option and when the mode is <i>latency</i>, we will use LBRs for measuring. On choosing the “right” sampling period, a small value is preferred, but throttling could occur if the sampling is too frequent. A prime number should be used to avoid consistently skipping certain blocks.</dd>
</dl><dl> 
<dt><b>--x86-disable-upper-sse-registers</b></dt> 
<dd>Using the upper xmm registers (xmm8-xmm15) forces a longer instruction encoding which may put greater pressure on the frontend fetch and decode stages, potentially reducing the rate that instructions are dispatched to the backend, particularly on older hardware. Comparing baseline results with this mode enabled can help determine the effects of the frontend and can be used to improve latency and throughput estimates.</dd>
</dl><dl> 
<dt><b>--repetition-mode=[duplicate|loop|min|middle-half-duplicate|middle-half-loop]</b></dt> 
<dd>Specify the repetition mode. <i>duplicate</i> will create a large, straight line basic block with <i>min-instructions</i> instructions (repeating the snippet <i>min-instructions</i>/<i>snippet size</i> times). <i>loop</i> will, optionally, duplicate the snippet until the loop body contains at least <i>loop-body-size</i> instructions, and then wrap the result in a loop which will execute <i>min-instructions</i> instructions (thus, again, repeating the snippet <i>min-instructions</i>/<i>snippet size</i> times). The <i>loop</i> mode, especially with loop unrolling tends to better hide the effects of the CPU frontend on architectures that cache decoded instructions, but consumes a register for counting iterations. If performing an analysis over many opcodes, it may be best to instead use the <i>min</i> mode, which will run each other mode, and produce the minimal measured result. The middle half repetition modes will either duplicate or run the snippet in a loop depending upon the specific mode. The middle half repetition modes will run two benchmarks, one twice the length of the first one, and then subtract the difference between them to get values without overhead.</dd>
</dl><dl> 
<dt><b>--min-instructions=&lt;Number of instructions&gt;</b></dt> 
<dd>Specify the target number of executed instructions. Note that the actual repetition count of the snippet will be <i>min-instructions</i>/<i>snippet size</i>. Higher values lead to more accurate measurements but lengthen the benchmark.</dd>
</dl><dl> 
<dt><b>--loop-body-size=&lt;Preferred loop body size&gt;</b></dt> 
<dd>Only effective for <i>-repetition-mode=[loop|min]</i>. Instead of looping over the snippet directly, first duplicate it so that the loop body contains at least this many instructions. This potentially results in loop body being cached in the CPU Op Cache / Loop Cache, which allows to which may have higher throughput than the CPU decoders.</dd>
</dl><dl> 
<dt><b>--max-configs-per-opcode=&lt;value&gt;</b></dt> 
<dd>Specify the maximum configurations that can be generated for each opcode. By default this is <i>1</i>, meaning that we assume that a single measurement is enough to characterize an opcode. This might not be true of all instructions: for example, the performance characteristics of the LEA instruction on X86 depends on the value of assigned registers and immediates. Setting a value of <i>-max-configs-per-opcode</i> larger than <i>1</i> allows <i>llvm-exegesis</i> to explore more configurations to discover if some register or immediate assignments lead to different performance characteristics.</dd>
</dl><dl> 
<dt><b>--benchmarks-file=&lt;/path/to/file&gt;</b></dt> 
<dd>File to read (<i>analysis</i> mode) or write (<i>latency</i>/<i>uops</i>/<i>inverse_throughput</i> modes) benchmark results. “-” uses stdin/stdout.</dd>
</dl><dl> 
<dt><b>--analysis-clusters-output-file=&lt;/path/to/file&gt;</b></dt> 
<dd>If provided, write the analysis clusters as CSV to this file. “-” prints to stdout. By default, this analysis is not run.</dd>
</dl><dl> 
<dt><b>--analysis-inconsistencies-output-file=&lt;/path/to/file&gt;</b></dt> 
<dd>If non-empty, write inconsistencies found during analysis to this file. <i>-</i> prints to stdout. By default, this analysis is not run.</dd>
</dl><dl> 
<dt><b>--analysis-filter=[all|reg-only|mem-only]</b></dt> 
<dd>By default, all benchmark results are analysed, but sometimes it may be useful to only look at those that to not involve memory, or vice versa. This option allows to either keep all benchmarks, or filter out (ignore) either all the ones that do involve memory (involve instructions that may read or write to memory), or the opposite, to only keep such benchmarks.</dd>
</dl><dl> 
<dt><b>--analysis-clustering=[dbscan,naive]</b></dt> 
<dd>Specify the clustering algorithm to use. By default DBSCAN will be used. Naive clustering algorithm is better for doing further work on the <i>-analysis-inconsistencies-output-file=</i> output, it will create one cluster per opcode, and check that the cluster is stable (all points are neighbours).</dd>
</dl><dl> 
<dt><b>--analysis-numpoints=&lt;dbscan numPoints parameter&gt;</b></dt> 
<dd>Specify the numPoints parameters to be used for DBSCAN clustering (<i>analysis</i> mode, DBSCAN only).</dd>
</dl><dl> 
<dt><b>--analysis-clustering-epsilon=&lt;dbscan epsilon parameter&gt;</b></dt> 
<dd>Specify the epsilon parameter used for clustering of benchmark points (<i>analysis</i> mode).</dd>
</dl><dl> 
<dt><b>--analysis-inconsistency-epsilon=&lt;epsilon&gt;</b></dt> 
<dd>Specify the epsilon parameter used for detection of when the cluster is different from the LLVM schedule profile values (<i>analysis</i> mode).</dd>
</dl><dl> 
<dt><b>--analysis-display-unstable-clusters</b></dt> 
<dd>If there is more than one benchmark for an opcode, said benchmarks may end up not being clustered into the same cluster if the measured performance characteristics are different. by default all such opcodes are filtered out. This flag will instead show only such unstable opcodes.</dd>
</dl><dl> 
<dt><b>--ignore-invalid-sched-class=false</b></dt> 
<dd>If set, ignore instructions that do not have a sched class (class idx = 0).</dd>
</dl><dl> 
<dt><b>--mtriple=&lt;triple name&gt;</b></dt> 
<dd>Target triple. See <i>-version</i> for available targets.</dd>
</dl><dl> 
<dt><b>--mcpu=&lt;cpu name&gt;</b></dt> 
<dd>If set, measure the cpu characteristics using the counters for this CPU. This is useful when creating new sched models (the host CPU is unknown to LLVM). (<i>-mcpu=help</i> for details)</dd>
</dl><dl> 
<dt><b>--analysis-override-benchmark-triple-and-cpu</b></dt> 
<dd>By default, llvm-exegesis will analyze the benchmarks for the triple/CPU they were measured for, but if you want to analyze them for some other combination (specified via <i>-mtriple</i>/<i>-mcpu</i>), you can pass this flag.</dd>
</dl><dl> 
<dt><b>--dump-object-to-disk=&lt;filename&gt;</b></dt> 
<dd>If set, llvm-exegesis will dump the generated code to a temporary file to enable code inspection. Disabled by default.</dd>
</dl><dl> 
<dt><b>--use-dummy-perf-counters</b></dt> 
<dd>If set, llvm-exegesis will not read any real performance counters and return a dummy value instead. This can be used to ensure a snippet doesn’t crash when hardware performance counters are unavailable and for debugging <b>llvm-exegesis</b> itself.</dd>
</dl><dl> 
<dt><b>--execution-mode=[inprocess,subprocess]</b></dt> 
<dd>This option specifies what execution mode to use. The <i>inprocess</i> execution mode is the default. The <i>subprocess</i> execution mode allows for additional features such as memory annotations but is currently restricted to X86-64 on Linux.</dd>
</dl><dl> 
<dt><b>--benchmark-repeat-count=&lt;repeat-count&gt;</b></dt> 
<dd>This option enables specifying the number of times to repeat the measurement when performing latency measurements. By default, llvm-exegesis will repeat a latency measurement enough times to balance run-time and noise reduction.</dd>
</dl><dl> 
<dt><b>--validation-counter=[instructions-retired,l1d-cache-load-misses,</b></dt> 
 
<dt><b>l1d-cache-store-misses,l1i-cache-load-misses,data-tlb-load-misses,</b></dt> 
 
<dt><b>data-tld-store-misses,instruction-tlb-load-misses]</b></dt> 
<dd>This option enables the use of validation counters, which measure additional microarchitectural events like cache misses to validate snippet execution conditions. These events are measured using the perf subsystem in a group with the performance counter used to measure the value of interest. This flag can be specified multiple times to measure multiple events. The maximum number of validation counters is platform dependent.</dd>
</dl><dl> 
<dt><b>--benchmark-process-cpu=&lt;cpu id&gt;</b></dt> 
<dd>This option specifies the number of the CPU that should be used to run the benchmarking subprocess. When starting the subprocess, <b>llvm-exegesis</b> will set the affinity of the subprocess to only include the specified CPU. This option only works in the subprocess execution mode.</dd>
</dl><h2>EXIT STATUS</h2>
<p><b>llvm-exegesis</b> returns 0 on success. Otherwise, an error message is printed to standard error, and the tool returns a non 0 value.</p> <h2>Author</h2>
<p>Maintained by the LLVM Team (https://llvm.org/).</p> <h2>Copyright</h2>
<p>2003-2026, LLVM Project</p>
