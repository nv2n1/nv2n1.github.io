---

title: "x86_64-linux-gnu-gcov(1)"
name: "x86_64-linux-gnu-gcov"
section: "1"
letter: "x"
url: "/docs/linux/man/1-x86_64-linux-gnu-gcov/"
description: "gcov – coverage testing tool"
---

<p>gcov – coverage testing tool</p> <h2>SYNOPSIS</h2>
<pre><code>gcov [-v|--version] [-h|--help]
[-a|--all-blocks]
[-b|--branch-probabilities]
[-c|--branch-counts]
[-g|--conditions]
[-e|--prime-paths]
[--prime-paths-lines[=type]]
[--prime-paths-source[=type]]
[-d|--display-progress]
[-f|--function-summaries]
[--include regex]
[--exclude regex]
[-j|--json-format]
[-H|--human-readable]
[-k|--use-colors]
[-l|--long-file-names]
[-m|--demangled-names]
[-M|--filter-on-demangled]
[-n|--no-output]
[-o|--object-directory directory|file]
[-p|--preserve-paths]
[-q|--use-hotness-colors]
[-r|--relative-only]
[-s|--source-prefix directory]
[-t|--stdout]
[-u|--unconditional-branches]
[-x|--hash-filenames]
files</code></pre><h2>DESCRIPTION</h2>
<p><b>gcov</b> is a test coverage program. Use it in concert with GCC to analyze your programs to help create more efficient, faster running code and to discover untested parts of your program. You can use <b>gcov</b> as a profiling tool to help discover where your optimization efforts will best affect your code. You can also use <b>gcov</b> along with the other profiling tool, <b>gprof</b>, to assess which parts of your code use the greatest amount of computing time.</p>
<p>Profiling tools help you analyze your code's performance. Using a profiler such as <b>gcov</b> or <b>gprof</b>, you can find out some basic performance statistics, such as:</p>
<ul> <li>how often each line of code executes</li> <li>what lines of code are actually executed</li> <li>how much computing time each section of code uses</li>
</ul>
<p>Once you know these things about how your code works when compiled, you can look at each module to see which modules should be optimized. <b>gcov</b> helps you determine where to work on optimization.</p>
<p>Software developers also use coverage testing in concert with testsuites, to make sure software is actually good enough for a release. Testsuites can verify that a program works as expected; a coverage program tests to see how much of the program is exercised by the testsuite. Developers can then determine what kinds of test cases need to be added to the testsuites to create both better testing and a better final product.</p>
<p>You should compile your code without optimization if you plan to use <b>gcov</b> because the optimization, by combining some lines of code into one function, may not give you as much information as you need to look for `hot spots' where the code is using a great deal of computer time. Likewise, because <b>gcov</b> accumulates statistics by line (at the lowest resolution), it works best with a programming style that places only one statement on each line. If you use complicated macros that expand to loops or to other control structures, the statistics are less helpful---they only report on the line where the macro call appears. If your complex macros behave like functions, you can replace them with inline functions to solve this problem.</p>
<p><b>gcov</b> creates a logfile called <i>sourcefile.gcov</i> which indicates how many times each line of a source file <i>sourcefile.c</i> has executed. You can use these logfiles along with <b>gprof</b> to aid in fine-tuning the performance of your programs. <b>gprof</b> gives timing information you can use along with the information you get from <b>gcov</b>.</p>
<p><b>gcov</b> works only on code compiled with GCC. It is not compatible with any other profiling or test coverage mechanism.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b></dt> 
 
<dt><b>--all-blocks</b></dt> 
<dd>Write individual execution counts for every basic block. Normally gcov outputs execution counts only for the main blocks of a line. With this option you can determine if blocks within a single line are not being executed.</dd> 
<dt><b>-b</b></dt> 
 
<dt><b>--branch-probabilities</b></dt> 
<dd>Write branch frequencies to the output file, and write branch summary info to the standard output. This option allows you to see how often each branch in your program was taken. Unconditional branches will not be shown, unless the <b>-u</b> option is given.</dd> 
<dt><b>-c</b></dt> 
 
<dt><b>--branch-counts</b></dt> 
<dd>Write branch frequencies as the number of branches taken, rather than the percentage of branches taken.</dd> 
<dt><b>-g</b></dt> 
 
<dt><b>--conditions</b></dt> 
<dd>Write condition coverage to the output file, and write condition summary info to the standard output. This option allows you to see if the conditions in your program at least once had an independent effect on the outcome of the boolean expression (modified condition/decision coverage). This requires you to compile the source with <b>-fcondition-coverage</b>.</dd> 
<dt><b>-e</b></dt> 
 
<dt><b>--prime-paths</b></dt> 
<dd>Write path coverage to the output file, and write path summary info to the standard output. This option allows you to see how many prime paths were taken at least once. A path is a sequence of basic blocks. A path is simple if it has no repeated blocks (no loops) except maybe the first and last block, and prime if it is a simple path of maximal length. For the regular output this option only includes the number of paths covered. For more fine grained information on paths you can use <b>--prime-paths-lines</b> or <b>--prime-paths-source</b>. With <b>--json-format</b> all path details are included in the output. This requires you to compile the source with <b>-fpath-coverage</b>.</dd> 
<dt><b>--prime-paths-lines [=</b><i>type</i><b>]</b></dt> 
<dd>Write path coverage to the output file, and write path summary info to the standard output. This option allows you to see how many prime paths were taken at least once, and dense report on the covered or uncovered paths and how to cover them. This mode is useful for automated reporting and progress tracking. <i>type</i> may be omitted, or one of:</dd>
</dl> <ul> <li><i>uncovered</i> - Include the uncovered (not taken) paths. This is the default.</li> <li><i>covered</i> - Include the covered (taken) paths.</li> <li><i>both</i> - Include all paths. This is equivalent to using both <i>covered</i> and <i>uncovered</i>.</li>
</ul> <p>This is an example of <b>--prime-paths-lines</b> output:</p>

<pre>        paths covered 12 of 15
        path  2 not covered: lines 8 8(false) 11(true) 11 13(true) 13(true) 14 17
        path  3 not covered: lines 8 8(false) 11(true) 11 13(true) 13(false) 16 17
        path  4 not covered: lines 8 8(false) 11(true) 11 13(false) 16 17
</pre>
<p>This means to cover path 2 you must run lines 8, 11, 13, 14, and 17, evaluting the decision at 8 false and the decisions at 11 and 13 to &quot;false&quot;.</p> <dl> 
<dt><b>--prime-paths-source [=</b><i>type</i><b>]</b></dt> 
<dd>Write path coverage to the output file, and write path summary info to the standard output. This option allows you to see how many prime paths were taken at least once, and detailed report on the uncovered paths an how to cover them. This mode is useful for understanding paths and interactions between sections of your program. <i>type</i> may be omitted, or one of:</dd>
</dl> <ul> <li><i>uncovered</i> - Include the uncovered (not taken) paths. This is the default.</li> <li><i>covered</i> - Include the covered (taken) paths.</li> <li><i>both</i> - Include all paths. This is equivalent to using both <i>covered</i> and <i>uncovered</i>.</li>
</ul> <p>This is an example of <b>--prime-paths-source</b> output:</p>

<pre>        path 10 not covered:
        BB  3:           8:  for (i = 0; i &lt; 10; i++)
        BB  3:           9:    total += i;
        BB  4: (false)   8:  for (i = 0; i &lt; 10; i++)
        BB  5: (true)   11:  int v = total &gt; 100 ? 1 : 2;
        BB  6:          11:  int v = total &gt; 100 ? 1 : 2;
        BB  8: (false)  13:  if (total != 45 &amp;&amp; v == 1)
        BB 11:          16:    printf (&quot;Success\n&quot;);
        BB 12:          17:  return 0;
</pre>
<p>The first (BB) column is the sequence of basic blocks (see <b>-w</b>). The middle column (true/false) is the decision for that line. The third column is the line number. The fourth column is the line itself. These lines must be run in this order to cover path 10.</p> <dl> 
<dt><b>-d</b></dt> 
 
<dt><b>--display-progress</b></dt> 
<dd>Display the progress on the standard output.</dd> 
<dt><b>-f</b></dt> 
 
<dt><b>--function-summaries</b></dt> 
<dd>Output summaries for each function in addition to the file level summary.</dd> 
<dt><b>--include</b> <i>regex</i></dt> 
<dd>Include functions matching <i>regex</i>. This option makes <b>gcov</b> only report on functions that match the extended regular expression <i>regex</i>. This flag can be combined with <b>--exclude</b>. If a function matches both includes and excludes, the last include/exclude applies. By default <b>gcov</b> reports on all functions, but if a <b>--include</b> is used then only functions matching the include will be reported.</dd> 
<dt><b>--exclude</b> <i>regex</i></dt> 
<dd>Exclude functions matching <i>regex</i>. This option makes <b>gcov</b> not report on functions that match the extended regular expression <i>regex</i>. This flag can be combined with <b>--include</b>. If a function matches both includes and excludes, the last include/exclude applies. By default <b>gcov</b> reports on all functions, and if <b>--exclude</b> is used then functions matching it will be omitted.</dd> 
<dt><b>-h</b></dt> 
 
<dt><b>--help</b></dt> 
<dd>Display help about using <b>gcov</b> (on the standard output), and exit without doing any further processing.</dd> 
<dt><b>-j</b></dt> 
 
<dt><b>--json-format</b></dt> 
<dd>Output gcov file in an easy-to-parse JSON intermediate format which does not require source code for generation. The JSON file is compressed with gzip compression algorithm and the files have <i>.gcov.json.gz</i> extension. <p>Structure of the JSON is following:</p>  <pre>        {
          &quot;current_working_directory&quot;: &quot;foo/bar&quot;,
          &quot;data_file&quot;: &quot;a.out&quot;,
          &quot;format_version&quot;: &quot;2&quot;,
          &quot;gcc_version&quot;: &quot;11.1.1 20210510&quot;
          &quot;files&quot;: [&quot;$file&quot;]
        }
    </pre> <p>Fields of the root element have following semantics:</p> </dd>
</dl> <ul> <li><i>current_working_directory</i>: working directory where a compilation unit was compiled</li> <li><i>data_file</i>: name of the data file (GCDA)</li> <li><i>format_version</i>: semantic version of the format <p>Changes in version <i>2</i>:</p> </li>
</ul> <dl> 
<dt>*</dt> 
<dd><i>calls</i>: information about function calls is added</dd>
</dl> 
<dl> 
<dt>*</dt> 
<dd><i>gcc_version</i>: version of the GCC compiler</dd>
</dl> <p>Each <i>file</i> has the following form:</p>

<pre>        {
          &quot;file&quot;: &quot;a.c&quot;,
          &quot;functions&quot;: [&quot;$function&quot;],
          &quot;lines&quot;: [&quot;$line&quot;]
        }
</pre>
<p>Fields of the <i>file</i> element have following semantics:</p>
<dl> 
<dt>*</dt> 
<dd><i>file_name</i>: name of the source file</dd>
</dl> <p>Each <i>function</i> has the following form:</p>

<pre>        {
          &quot;blocks&quot;: 2,
          &quot;blocks_executed&quot;: 2,
          &quot;demangled_name&quot;: &quot;foo&quot;,
          &quot;end_column&quot;: 1,
          &quot;end_line&quot;: 4,
          &quot;execution_count&quot;: 1,
          &quot;name&quot;: &quot;foo&quot;,
          &quot;start_column&quot;: 5,
          &quot;start_line&quot;: 1
        }
</pre>
<p>Fields of the <i>function</i> element have following semantics:</p>
<ul> <li><i>blocks</i>: number of blocks that are in the function</li> <li><i>blocks_executed</i>: number of executed blocks of the function</li> <li><i>demangled_name</i>: demangled name of the function</li> <li><i>end_column</i>: column in the source file where the function ends</li> <li><i>end_line</i>: line in the source file where the function ends</li> <li><i>execution_count</i>: number of executions of the function</li> <li><i>name</i>: name of the function</li> <li><i>start_column</i>: column in the source file where the function begins</li> <li><i>start_line</i>: line in the source file where the function begins</li>
</ul> <p>Note that line numbers and column numbers number from 1. In the current implementation, <i>start_line</i> and <i>start_column</i> do not include any template parameters and the leading return type but that this is likely to be fixed in the future.</p>
<p>Each <i>line</i> has the following form:</p>

<pre>        {
          &quot;block_ids&quot;: [&quot;$block_id&quot;],
          &quot;branches&quot;: [&quot;$branch&quot;],
          &quot;calls&quot;: [&quot;$call&quot;],
          &quot;count&quot;: 2,
          &quot;conditions&quot;: [&quot;$condition&quot;],
          &quot;line_number&quot;: 15,
          &quot;unexecuted_block&quot;: false,
          &quot;function_name&quot;: &quot;foo&quot;,
        }
</pre>
<p>Branches and calls are present only with <i>-b</i> option. Fields of the <i>line</i> element have following semantics:</p>
<ul> <li><i>block_ids</i>: IDs of basic blocks that belong to the line</li> <li><i>count</i>: number of executions of the line</li> <li><i>line_number</i>: line number</li> <li><i>unexecuted_block</i>: flag whether the line contains an unexecuted block (not all statements on the line are executed)</li> <li><i>function_name</i>: a name of a function this <i>line</i> belongs to (for a line with an inlined statements can be not set)</li>
</ul> <p>Each <i>branch</i> has the following form:</p>

<pre>        {
          &quot;count&quot;: 11,
          &quot;destination_block_id&quot;: 17,
          &quot;fallthrough&quot;: true,
          &quot;source_block_id&quot;: 13,
          &quot;throw&quot;: false
        }
</pre>
<p>Fields of the <i>branch</i> element have following semantics:</p>
<ul> <li><i>count</i>: number of executions of the branch</li> <li><i>fallthrough</i>: true when the branch is a fall through branch</li> <li><i>throw</i>: true when the branch is an exceptional branch</li> <li><i>isource_block_id</i>: ID of the basic block where this branch happens</li> <li><i>destination_block_id</i>: ID of the basic block this branch jumps to</li>
</ul> <p>Each <i>call</i> has the following form:</p>

<pre>        {
          &quot;destination_block_id&quot;: 1,
          &quot;returned&quot;: 11,
          &quot;source_block_id&quot;: 13
        }
</pre>
<p>Fields of the <i>call</i> element have following semantics:</p>
<ul> <li><i>returned</i>: number of times a function call returned (call count is equal to <i>line::count</i>)</li> <li><i>isource_block_id</i>: ID of the basic block where this call happens</li> <li><i>destination_block_id</i>: ID of the basic block this calls continues after return</li>
</ul> <p>Each <i>condition</i> has the following form:</p>

<pre>        {
          &quot;count&quot;: 4,
          &quot;covered&quot;: 2,
          &quot;not_covered_false&quot;: [],
          &quot;not_covered_true&quot;: [0, 1],
        }
</pre>
<p>Fields of the <i>condition</i> element have following semantics:</p>
<ul> <li><i>count</i>: number of condition outcomes in this expression</li> <li><i>covered</i>: number of covered condition outcomes in this expression</li> <li><i>not_covered_true</i>: terms, by index, not seen as true in this expression</li> <li><i>not_covered_false</i>: terms, by index, not seen as false in this expression</li>
</ul> 
<dl> 
<dt><b>-H</b></dt> 
 
<dt><b>--human-readable</b></dt> 
<dd>Write counts in human readable format (like 24.6k).</dd> 
<dt><b>-k</b></dt> 
 
<dt><b>--use-colors</b></dt> 
<dd>Use colors for lines of code that have zero coverage. We use red color for non-exceptional lines and cyan for exceptional. Same colors are used for basic blocks with <b>-a</b> option.</dd> 
<dt><b>-l</b></dt> 
 
<dt><b>--long-file-names</b></dt> 
<dd>Create long file names for included source files. For example, if the header file <i>x.h</i> contains code, and was included in the file <i>a.c</i>, then running <b>gcov</b> on the file <i>a.c</i> will produce an output file called <i>a.c##x.h.gcov</i> instead of <i>x.h.gcov</i>. This can be useful if <i>x.h</i> is included in multiple source files and you want to see the individual contributions. If you use the <b>-p</b> option, both the including and included file names will be complete path names.</dd> 
<dt><b>-m</b></dt> 
 
<dt><b>--demangled-names</b></dt> 
<dd>Display demangled function names in output. The default is to show mangled function names.</dd> 
<dt><b>-M</b></dt> 
 
<dt><b>--filter-on-demangled</b></dt> 
<dd>Make <b>--include</b> and <b>--exclude</b> match demangled names. This does only affects the matching and does not imply <b>--demangled-names</b>, but it can safely be combined with it.</dd> 
<dt><b>-n</b></dt> 
 
<dt><b>--no-output</b></dt> 
<dd>Do not create the <b>gcov</b> output file.</dd> 
<dt><b>-o</b> <i>directory|file</i></dt> 
 
<dt><b>--object-directory</b> <i>directory</i></dt> 
 
<dt><b>--object-file</b> <i>file</i></dt> 
<dd>Specify either the directory containing the gcov data files, or the object path name. The <i>.gcno</i>, and <i>.gcda</i> data files are searched for using this option. If a directory is specified, the data files are in that directory and named after the input file name, without its extension. If a file is specified here, the data files are named after that file, without its extension.</dd> 
<dt><b>-p</b></dt> 
 
<dt><b>--preserve-paths</b></dt> 
<dd>Preserve complete path information in the names of generated <i>.gcov</i> files. Without this option, just the filename component is used. With this option, all directories are used, with <b>/</b> characters translated to <b>#</b> characters, <i>.</i> directory components removed and unremoveable <i>..</i> components renamed to <b>^</b>. This is useful if sourcefiles are in several different directories.</dd> 
<dt><b>-q</b></dt> 
 
<dt><b>--use-hotness-colors</b></dt> 
<dd>Emit perf-like colored output for hot lines. Legend of the color scale is printed at the very beginning of the output file.</dd> 
<dt><b>-r</b></dt> 
 
<dt><b>--relative-only</b></dt> 
<dd>Only output information about source files with a relative pathname (after source prefix elision). Absolute paths are usually system header files and coverage of any inline functions therein is normally uninteresting.</dd> 
<dt><b>-s</b> <i>directory</i></dt> 
 
<dt><b>--source-prefix</b> <i>directory</i></dt> 
<dd>A prefix for source file names to remove when generating the output coverage files. This option is useful when building in a separate directory, and the pathname to the source directory is not wanted when determining the output file names. Note that this prefix detection is applied before determining whether the source file is absolute.</dd> 
<dt><b>-t</b></dt> 
 
<dt><b>--stdout</b></dt> 
<dd>Output to standard output instead of output files.</dd> 
<dt><b>-u</b></dt> 
 
<dt><b>--unconditional-branches</b></dt> 
<dd>When branch probabilities are given, include those of unconditional branches. Unconditional branches are normally not interesting.</dd> 
<dt><b>-v</b></dt> 
 
<dt><b>--version</b></dt> 
<dd>Display the <b>gcov</b> version number (on the standard output), and exit without doing any further processing.</dd> 
<dt><b>-w</b></dt> 
 
<dt><b>--verbose</b></dt> 
<dd>Print verbose informations related to basic blocks and arcs.</dd> 
<dt><b>-x</b></dt> 
 
<dt><b>--hash-filenames</b></dt> 
<dd>When using <i>--preserve-paths</i>, gcov uses the full pathname of the source files to create an output filename. This can lead to long filenames that can overflow filesystem limits. This option creates names of the form <i>source-file##md5.gcov</i>, where the <i>source-file</i> component is the final filename part and the <i>md5</i> component is calculated from the full mangled name that would have been used otherwise. The option is an alternative to the <i>--preserve-paths</i> on systems which have a filesystem limit.</dd>
</dl>
<p><b>gcov</b> should be run with the current directory the same as that when you invoked the compiler. Otherwise it will not be able to locate the source files. <b>gcov</b> produces files called <i>mangledname.gcov</i> in the current directory. These contain the coverage information of the source file they correspond to. One <i>.gcov</i> file is produced for each source (or header) file containing code, which was compiled to produce the data files. The <i>mangledname</i> part of the output file name is usually simply the source file name, but can be something more complicated if the <b>-l</b> or <b>-p</b> options are given. Refer to those options for details.</p>
<p>If you invoke <b>gcov</b> with multiple input files, the contributions from each input file are summed. Typically you would invoke it with the same list of files as the final link of your executable.</p>
<p>The <i>.gcov</i> files contain the <b>:</b> separated fields along with program source code. The format is</p>

<pre>        &lt;execution_count&gt;:&lt;line_number&gt;:&lt;source line text&gt;
</pre>
<p>Additional block information may succeed each line, when requested by command line option. The <i>execution_count</i> is <b>-</b> for lines containing no code. Unexecuted lines are marked <b>#####</b> or <b>=====</b>, depending on whether they are reachable by non-exceptional paths or only exceptional paths such as C++ exception handlers, respectively. Given the <b>-a</b> option, unexecuted blocks are marked <b>$$$$$</b> or <b>%%%%%</b>, depending on whether a basic block is reachable via non-exceptional or exceptional paths. Executed basic blocks having a statement with zero <i>execution_count</i> end with <b>*</b> character and are colored with magenta color with the <b>-k</b> option. This functionality is not supported in Ada.</p>
<p>Note that GCC can completely remove the bodies of functions that are not needed -- for instance if they are inlined everywhere. Such functions are marked with <b>-</b>, which can be confusing. Use the <b>-fkeep-inline-functions</b> and <b>-fkeep-static-functions</b> options to retain these functions and allow gcov to properly show their <i>execution_count</i>.</p>
<p>Some lines of information at the start have <i>line_number</i> of zero. These preamble lines are of the form</p>

<pre>        -:0:&lt;tag&gt;:&lt;value&gt;
</pre>
<p>The ordering and number of these preamble lines will be augmented as <b>gcov</b> development progresses --- do not rely on them remaining unchanged. Use <i>tag</i> to locate a particular preamble line.</p>
<p>The additional block information is of the form</p>

<pre>        &lt;tag&gt; &lt;information&gt;
</pre>
<p>The <i>information</i> is human readable, but designed to be simple enough for machine parsing too.</p>
<p>When printing percentages, 0% and 100% are only printed when the values are <i>exactly</i> 0% and 100% respectively. Other values which would conventionally be rounded to 0% or 100% are instead printed as the nearest non-boundary value.</p>
<p>When using <b>gcov</b>, you must first compile your program with a special GCC option <b>--coverage</b>. This tells the compiler to generate additional information needed by gcov (basically a flow graph of the program) and also includes additional code in the object files for generating the extra profiling information needed by gcov. These additional files are placed in the directory where the object file is located.</p>
<p>Running the program will cause profile output to be generated. For each source file compiled with <b>-fprofile-arcs</b>, an accompanying <i>.gcda</i> file will be placed in the object file directory.</p>
<p>Running <b>gcov</b> with your program's source file names as arguments will now produce a listing of the code along with frequency of execution for each line. For example, if your program is called <i>tmp.cpp</i>, this is what you see when you use the basic <b>gcov</b> facility:</p>

<pre>        $ g++ --coverage tmp.cpp -c
        $ g++ --coverage tmp.o
        $ a.out
        $ gcov tmp.cpp -m
        File 'tmp.cpp'
        Lines executed:92.86% of 14
        Creating 'tmp.cpp.gcov'
</pre>
<p>The file <i>tmp.cpp.gcov</i> contains output from <b>gcov</b>. Here is a sample:</p>

<pre>                -:    0:Source:tmp.cpp
                -:    0:Working directory:/home/gcc/testcase
                -:    0:Graph:tmp.gcno
                -:    0:Data:tmp.gcda
                -:    0:Runs:1
                -:    0:Programs:1
                -:    1:#include &lt;stdio.h&gt;
                -:    2:
                -:    3:template&lt;class T&gt;
                -:    4:class Foo
                -:    5:{
                -:    6:  public:
               1*:    7:  Foo(): b (1000) {}
        ------------------
        Foo&lt;char&gt;::Foo():
            #####:    7:  Foo(): b (1000) {}
        ------------------
        Foo&lt;int&gt;::Foo():
                1:    7:  Foo(): b (1000) {}
        ------------------
               2*:    8:  void inc () { b++; }
        ------------------
        Foo&lt;char&gt;::inc():
            #####:    8:  void inc () { b++; }
        ------------------
        Foo&lt;int&gt;::inc():
                2:    8:  void inc () { b++; }
        ------------------
                -:    9:
                -:   10:  private:
                -:   11:  int b;
                -:   12:};
                -:   13:
                -:   14:template class Foo&lt;int&gt;;
                -:   15:template class Foo&lt;char&gt;;
                -:   16:
                -:   17:int
                1:   18:main (void)
                -:   19:{
                -:   20:  int i, total;
                1:   21:  Foo&lt;int&gt; counter;
                -:   22:
                1:   23:  counter.inc();
                1:   24:  counter.inc();
                1:   25:  total = 0;
                -:   26:
               11:   27:  for (i = 0; i &lt; 10; i++)
               10:   28:    total += i;
                -:   29:
               1*:   30:  int v = total &gt; 100 ? 1 : 2;
                -:   31:
                1:   32:  if (total != 45)
            #####:   33:    printf (&quot;Failure\n&quot;);
                -:   34:  else
                1:   35:    printf (&quot;Success\n&quot;);
                1:   36:  return 0;
                -:   37:}
</pre>
<p>Note that line 7 is shown in the report multiple times. First occurrence presents total number of execution of the line and the next two belong to instances of class Foo constructors. As you can also see, line 30 contains some unexecuted basic blocks and thus execution count has asterisk symbol.</p>
<p>When you use the <b>-a</b> option, you will get individual block counts, and the output looks like this:</p>

<pre>                -:    0:Source:tmp.cpp
                -:    0:Working directory:/home/gcc/testcase
                -:    0:Graph:tmp.gcno
                -:    0:Data:tmp.gcda
                -:    0:Runs:1
                -:    0:Programs:1
                -:    1:#include &lt;stdio.h&gt;
                -:    2:
                -:    3:template&lt;class T&gt;
                -:    4:class Foo
                -:    5:{
                -:    6:  public:
               1*:    7:  Foo(): b (1000) {}
        ------------------
        Foo&lt;char&gt;::Foo():
            #####:    7:  Foo(): b (1000) {}
        ------------------
        Foo&lt;int&gt;::Foo():
                1:    7:  Foo(): b (1000) {}
        ------------------
               2*:    8:  void inc () { b++; }
        ------------------
        Foo&lt;char&gt;::inc():
            #####:    8:  void inc () { b++; }
        ------------------
        Foo&lt;int&gt;::inc():
                2:    8:  void inc () { b++; }
        ------------------
                -:    9:
                -:   10:  private:
                -:   11:  int b;
                -:   12:};
                -:   13:
                -:   14:template class Foo&lt;int&gt;;
                -:   15:template class Foo&lt;char&gt;;
                -:   16:
                -:   17:int
                1:   18:main (void)
                -:   19:{
                -:   20:  int i, total;
                1:   21:  Foo&lt;int&gt; counter;
                1:   21-block  0
                -:   22:
                1:   23:  counter.inc();
                1:   23-block  0
                1:   24:  counter.inc();
                1:   24-block  0
                1:   25:  total = 0;
                -:   26:
               11:   27:  for (i = 0; i &lt; 10; i++)
                1:   27-block  0
               11:   27-block  1
               10:   28:    total += i;
               10:   28-block  0
                -:   29:
               1*:   30:  int v = total &gt; 100 ? 1 : 2;
                1:   30-block  0
            %%%%%:   30-block  1
                1:   30-block  2
                -:   31:
                1:   32:  if (total != 45)
                1:   32-block  0
            #####:   33:    printf (&quot;Failure\n&quot;);
            %%%%%:   33-block  0
                -:   34:  else
                1:   35:    printf (&quot;Success\n&quot;);
                1:   35-block  0
                1:   36:  return 0;
                1:   36-block  0
                -:   37:}
</pre>
<p>In this mode, each basic block is only shown on one line -- the last line of the block. A multi-line block will only contribute to the execution count of that last line, and other lines will not be shown to contain code, unless previous blocks end on those lines. The total execution count of a line is shown and subsequent lines show the execution counts for individual blocks that end on that line. After each block, the branch and call counts of the block will be shown, if the <b>-b</b> option is given.</p>
<p>Because of the way GCC instruments calls, a call count can be shown after a line with no individual blocks. As you can see, line 33 contains a basic block that was not executed.</p>
<p>When you use the <b>-b</b> option, your output looks like this:</p>

<pre>                -:    0:Source:tmp.cpp
                -:    0:Working directory:/home/gcc/testcase
                -:    0:Graph:tmp.gcno
                -:    0:Data:tmp.gcda
                -:    0:Runs:1
                -:    0:Programs:1
                -:    1:#include &lt;stdio.h&gt;
                -:    2:
                -:    3:template&lt;class T&gt;
                -:    4:class Foo
                -:    5:{
                -:    6:  public:
               1*:    7:  Foo(): b (1000) {}
        ------------------
        Foo&lt;char&gt;::Foo():
        function Foo&lt;char&gt;::Foo() called 0 returned 0% blocks executed 0%
            #####:    7:  Foo(): b (1000) {}
        ------------------
        Foo&lt;int&gt;::Foo():
        function Foo&lt;int&gt;::Foo() called 1 returned 100% blocks executed 100%
                1:    7:  Foo(): b (1000) {}
        ------------------
               2*:    8:  void inc () { b++; }
        ------------------
        Foo&lt;char&gt;::inc():
        function Foo&lt;char&gt;::inc() called 0 returned 0% blocks executed 0%
            #####:    8:  void inc () { b++; }
        ------------------
        Foo&lt;int&gt;::inc():
        function Foo&lt;int&gt;::inc() called 2 returned 100% blocks executed 100%
                2:    8:  void inc () { b++; }
        ------------------
                -:    9:
                -:   10:  private:
                -:   11:  int b;
                -:   12:};
                -:   13:
                -:   14:template class Foo&lt;int&gt;;
                -:   15:template class Foo&lt;char&gt;;
                -:   16:
                -:   17:int
        function main called 1 returned 100% blocks executed 81%
                1:   18:main (void)
                -:   19:{
                -:   20:  int i, total;
                1:   21:  Foo&lt;int&gt; counter;
        call    0 returned 100%
        branch  1 taken 100% (fallthrough)
        branch  2 taken 0% (throw)
                -:   22:
                1:   23:  counter.inc();
        call    0 returned 100%
        branch  1 taken 100% (fallthrough)
        branch  2 taken 0% (throw)
                1:   24:  counter.inc();
        call    0 returned 100%
        branch  1 taken 100% (fallthrough)
        branch  2 taken 0% (throw)
                1:   25:  total = 0;
                -:   26:
               11:   27:  for (i = 0; i &lt; 10; i++)
        branch  0 taken 91% (fallthrough)
        branch  1 taken 9%
               10:   28:    total += i;
                -:   29:
               1*:   30:  int v = total &gt; 100 ? 1 : 2;
        branch  0 taken 0% (fallthrough)
        branch  1 taken 100%
                -:   31:
                1:   32:  if (total != 45)
        branch  0 taken 0% (fallthrough)
        branch  1 taken 100%
            #####:   33:    printf (&quot;Failure\n&quot;);
        call    0 never executed
        branch  1 never executed
        branch  2 never executed
                -:   34:  else
                1:   35:    printf (&quot;Success\n&quot;);
        call    0 returned 100%
        branch  1 taken 100% (fallthrough)
        branch  2 taken 0% (throw)
                1:   36:  return 0;
                -:   37:}
</pre>
<p>For each function, a line is printed showing how many times the function is called, how many times it returns and what percentage of the function's blocks were executed.</p>
<p>For each basic block, a line is printed after the last line of the basic block describing the branch or call that ends the basic block. There can be multiple branches and calls listed for a single source line if there are multiple basic blocks that end on that line. In this case, the branches and calls are each given a number. There is no simple way to map these branches and calls back to source constructs. In general, though, the lowest numbered branch or call will correspond to the leftmost construct on the source line.</p>
<p>For a branch, if it was executed at least once, then a percentage indicating the number of times the branch was taken divided by the number of times the branch was executed will be printed. Otherwise, the message &quot;never executed&quot; is printed.</p>
<p>For a call, if it was executed at least once, then a percentage indicating the number of times the call returned divided by the number of times the call was executed will be printed. This will usually be 100%, but may be less for functions that call &quot;exit&quot; or &quot;longjmp&quot;, and thus may not return every time they are called.</p>
<p>When you use the <b>-g</b> option, your output looks like this:</p>

<pre>        $ gcov -t -m -g tmp
                -:    0:Source:tmp.cpp
                -:    0:Graph:tmp.gcno
                -:    0:Data:tmp.gcda
                -:    0:Runs:1
                -:    1:#include &lt;stdio.h&gt;
                -:    2:
                -:    3:int
                1:    4:main (void)
                -:    5:{
                -:    6:  int i, total;
                1:    7:  total = 0;
                -:    8:
               11:    9:  for (i = 0; i &lt; 10; i++)
        condition outcomes covered 2/2
               10:   10:    total += i;
                -:   11:
               1*:   12:  int v = total &gt; 100 ? 1 : 2;
        condition outcomes covered 1/2
        condition  0 not covered (true)
                -:   13:
               1*:   14:  if (total != 45 &amp;&amp; v == 1)
        condition outcomes covered 1/4
        condition  0 not covered (true)
        condition  1 not covered (true false)
            #####:   15:    printf (&quot;Failure\n&quot;);
                -:   16:  else
                1:   17:    printf (&quot;Success\n&quot;);
                1:   18:  return 0;
                -:   19:}
</pre>
<p>For every condition the number of taken and total outcomes are printed, and if there are uncovered outcomes a line will be printed for each condition showing the uncovered outcome in parentheses. Conditions are identified by their index -- index 0 is the left-most condition. In &quot;a || (b &amp;&amp; c)&quot;, <i>a</i> is condition 0, <i>b</i> condition 1, and <i>c</i> condition 2.</p>
<p>An outcome is considered covered if it has an independent effect on the decision, also known as masking MC/DC (Modified Condition/Decision Coverage). In this example the decision evaluates to true and <i>a</i> is evaluated, but not covered. This is because <i>a</i> cannot affect the decision independently -- both <i>a</i> and <i>b</i> must change value for the decision to change.</p>

<pre>        $ gcov -t -m -g tmp
                -:    0:Source:tmp.c
                -:    0:Graph:tmp.gcno
                -:    0:Data:tmp.gcda
                -:    0:Runs:1
                -:    1:#include &lt;stdio.h&gt;
                -:    2:
                1:    3:int main()
                -:    4:{
                1:    5:  int a = 1;
                1:    6:  int b = 0;
                -:    7:
                1:    8:  if (a &amp;&amp; b)
        condition outcomes covered 1/4
        condition  0 not covered (true false)
        condition  1 not covered (true)
            #####:    9:    printf (&quot;Success!\n&quot;);
                -:   10:  else
                1:   11:    printf (&quot;Failure!\n&quot;);
                -:   12:}
</pre>
<p>When you compile with <b>--coverage -fpath-coverage</b> and use the option <b>-e</b> your output looks like this:</p>

<pre>        $ gcov -t -e tmp
                -:    0:Source:tmp.cpp
                -:    0:Graph:tmp.gcno
                -:    0:Data:tmp.gcda
                -:    0:Runs:1
                -:    1:#include &lt;stdio.h&gt;
                -:    2:
        paths covered 4 of 15
                1:    3:int main ()
                -:    4:{
                -:    5:  int i, total;
                1:    6:  total = 0;
                -:    7:
               11:    8:  for (i = 0; i &lt; 10; i++)
               10:    9:    total += i;
                -:   10:
               1*:   11:  int v = total &gt; 100 ? 1 : 2;
                -:   12:
               1*:   13:  if (total != 45 &amp;&amp; v == 1)
            #####:   14:    printf (&quot;Failure\n&quot;);
                -:   15:  else
                1:   16:    printf (&quot;Success\n&quot;);
                1:   17:  return 0;
                -:   18:}
</pre>
<p>This output is useful to figure out roughly where coverage is missing and testing how different inputs change the coverage. The <b>--prime-paths-source</b> is a useful tool for understanding paths.</p>

<pre>        $ gcov -t --prime-paths-source tmp
                -:    0:Source:tmp.cpp
                -:    0:Graph:tmp.gcno
                -:    0:Data:tmp.gcda
                -:    0:Runs:1
                -:    1:#include &lt;stdio.h&gt;
                -:    2:
        paths covered 4 of 15
        path 1:
        BB  2:           3:int main ()
        BB  2:           6:  total = 0;
        BB  2:           8:  for (i = 0; i &lt; 10; i++)
        BB  4: (false)   8:  for (i = 0; i &lt; 10; i++)
        BB  5: (true)   11:  int v = total &gt; 100 ? 1 : 2;
        BB  6:          11:  int v = total &gt; 100 ? 1 : 2;
        BB  8: (true)   13:  if (total != 45 &amp;&amp; v == 1)
        BB  9: (true)   13:  if (total != 45 &amp;&amp; v == 1)
        BB 10:          14:    printf (&quot;Failure\n&quot;);
        BB 12:          17:  return 0;
</pre>
<p>In this mode, gcov will print details on the missing paths. The first column lists the sequence of basic blocks (BB). The second column is the decision to take at that line if there is one. The final columns are the line number and the line itself. This is useful for understanding the paths, in particular those that are hard to cover or even unreachable. Lines may be repeated, for example the &quot;for&quot; loop, if the same line is a part of multiple basic blocks. This mode is intended for humans and good at understanding what code is exercised under testing or for given inputs. This output is quite verbose, and for focusing on specific functions it can be combined with the filters <b>--include</b> and <b>--exclude</b>.</p>
<p>A denser output is available with <b>--prime-paths-lines</b>, which looks like this:</p>

<pre>                -:    0:Source:tmp.cpp
                -:    0:Graph:tmp.gcno
                -:    0:Data:tmp.gcda
                -:    0:Runs:1
                -:    1:#include &lt;stdio.h&gt;
                -:    2:
        paths covered 4 of 15
        path  1 not covered: lines 8 8(false) 11(true) 11 13(true) 13(true) 14 17
        path  2 not covered: lines 8 8(false) 11(true) 11 13(true) 13(false) 16 17
        path  3 not covered: lines 8 8(false) 11(true) 11 13(false) 16 17
        path  4 not covered: lines 8 8(false) 11(false) 11 13(true) 13(true) 14 17
        path  5 not covered: lines 8 8(false) 11(false) 11 13(true) 13(false) 16 17
        path  6 not covered: lines 8 8(false) 11(false) 11 13(false) 16 17
        path  8 not covered: lines 9 8(false) 11(true) 11 13(true) 13(true) 14 17
        path  9 not covered: lines 9 8(false) 11(true) 11 13(true) 13(false) 16 17
        path 10 not covered: lines 9 8(false) 11(true) 11 13(false) 16 17
        path 11 not covered: lines 9 8(false) 11(false) 11 13(true) 13(true) 14 17
        path 12 not covered: lines 9 8(false) 11(false) 11 13(true) 13(false) 16 17
                1:    3:int main ()
                -:    4:{
</pre>
<p>In this mode, every missing path is expanded using the lines and decisions like <b>--prime-paths-source</b> but printed on a single line. This mode provides a good overview over the paths and for tracking how different tests and inputs exercises the code.</p>
<p>The execution counts are cumulative. If the example program were executed again without removing the <i>.gcda</i> file, the count for the number of times each line in the source was executed would be added to the results of the previous run(s). This is potentially useful in several ways. For example, it could be used to accumulate data over a number of program runs as part of a test verification suite, or to provide more accurate long-term information over a large number of program runs.</p>
<p>The data in the <i>.gcda</i> files is saved immediately before the program exits. For each source file compiled with <b>-fprofile-arcs</b>, the profiling code first attempts to read in an existing <i>.gcda</i> file; if the file doesn't match the executable (differing number of basic block counts) it will ignore the contents of the file. It then adds in the new execution counts and finally writes the data to the file.</p>
<p>You can report on a subset of functions by using <b>--include</b> and <b>--exclude</b>. This is very useful when combined with <b>--stdout</b> trying to understand behavior and coverage for a particular function by running a test, looking at <b>gcov</b> output, testing another input, and running <b>gcov</b> again.</p>

<pre>        $ gcov -m --stdout --include inc tmp
                -:    0:Source:tmp.cpp
                -:    0:Graph:tmp.gcno
                -:    0:Data:tmp.gcda
                -:    0:Runs:1
               2*:    8:  void inc () { b++; }
        ------------------
        Foo&lt;char&gt;::inc():
            #####:    8:  void inc () { b++; }
        ------------------
        Foo&lt;int&gt;::inc():
                2:    8:  void inc () { b++; }
        ------------------
</pre>
<p><b>gcov</b> will match on mangled names by default, which you can control with the <b>-M</b> flag. Note that matching and reporting are independent, so you can match on mangled names while printing demangled names, and vice versa. To report on the &quot;int&quot; instantiation of &quot;Foo&quot; matching on mangled and demangled names:</p>

<pre>        $ gcov -t -m -M tmp --include 'Foo&lt;int&gt;'
                -:    0:Source:tmp.cpp
                -:    0:Graph:tmp.gcno
                -:    0:Data:tmp.gcda
                -:    0:Runs:1
                1:    7:  Foo(): b (1000) {}
                2:    8:  void inc () { b++; }
        
        $ gcov -t -m tmp --include 'FooIi'
                -:    0:Source:tmp.cpp
                -:    0:Graph:tmp.gcno
                -:    0:Data:tmp.gcda
                -:    0:Runs:1
                1:    7:  Foo(): b (1000) {}
                2:    8:  void inc () { b++; }
</pre>
<p>The arguments to <b>--include</b> and <b>--exclude</b> are extended regular expressions (like <b>grep -E</b>), so the pattern &quot;in.?&quot; matches both &quot;inc&quot; and &quot;main&quot;. If used with <b>-M</b> then all &quot;int&quot; instantiations of &quot;Foo&quot; would match too. <b>--include</b> and <b>--exclude</b> can be used multiple times, and if a name matches multiple filters it is the last one to match which takes preference. For example, to match &quot;main&quot; and the &quot;int&quot; instatiation of &quot;inc&quot;, while omitting the &quot;Foo&quot; constructor:</p>

<pre>        $ gcov -t -m -M --include in --exclude Foo --include '&lt;int&gt;::inc' tmp
                -:    0:Source:tmp.cpp
                -:    0:Graph:tmp.gcno
                -:    0:Data:tmp.gcda
                -:    0:Runs:1
                2:    8:  void inc () { b++; }
                1:   18:main (void)
                -:   19:{
                -:   20:  int i, total;
                1:   21:  Foo&lt;int&gt; counter;
                -:   22:
                1:   23:  counter.inc();
                1:   24:  counter.inc();
                1:   25:  total = 0;
                -:   26:
               11:   27:  for (i = 0; i &lt; 10; i++)
               10:   28:    total += i;
                -:   29:
               1*:   30:  int v = total &gt; 100 ? 1 : 2;
                -:   31:
                1:   32:  if (total != 45)
            #####:   33:    printf (&quot;Failure\n&quot;);
                -:   34:  else
                1:   35:    printf (&quot;Success\n&quot;);
                1:   36:  return 0;
</pre> <h3>Using <b>gcov</b> with GCC Optimization</h3>
<p>If you plan to use <b>gcov</b> to help optimize your code, you must first compile your program with a special GCC option <b>--coverage</b>. Aside from that, you can use any other GCC options; but if you want to prove that every single line in your program was executed, you should not compile with optimization at the same time. On some machines the optimizer can eliminate some simple code lines by combining them with other lines. For example, code like this:</p>

<pre>        if (a != b)
          c = 1;
        else
          c = 0;
</pre>
<p>can be compiled into one instruction on some machines. In this case, there is no way for <b>gcov</b> to calculate separate execution counts for each line because there isn't separate code for each line. Hence the <b>gcov</b> output looks like this if you compiled the program with optimization:</p>

<pre>              100:   12:if (a != b)
              100:   13:  c = 1;
              100:   14:else
              100:   15:  c = 0;
</pre>
<p>The output shows that this block of code, combined by optimization, executed 100 times. In one sense this result is correct, because there was only one instruction representing all four of these lines. However, the output does not indicate how many times the result was 0 and how many times the result was 1.</p>
<p>Inlineable functions can create unexpected line counts. Line counts are shown for the source code of the inlineable function, but what is shown depends on where the function is inlined, or if it is not inlined at all.</p>
<p>If the function is not inlined, the compiler must emit an out of line copy of the function, in any object file that needs it. If <i>fileA.o</i> and <i>fileB.o</i> both contain out of line bodies of a particular inlineable function, they will also both contain coverage counts for that function. When <i>fileA.o</i> and <i>fileB.o</i> are linked together, the linker will, on many systems, select one of those out of line bodies for all calls to that function, and remove or ignore the other. Unfortunately, it will not remove the coverage counters for the unused function body. Hence when instrumented, all but one use of that function will show zero counts.</p>
<p>If the function is inlined in several places, the block structure in each location might not be the same. For instance, a condition might now be calculable at compile time in some instances. Because the coverage of all the uses of the inline function will be shown for the same source lines, the line counts themselves might seem inconsistent.</p>
<p>Long-running applications can use the &quot;__gcov_reset&quot; and &quot;__gcov_dump&quot; facilities to restrict profile collection to the program region of interest. Calling &quot;__gcov_reset(void)&quot; will clear all run-time profile counters to zero, and calling &quot;__gcov_dump(void)&quot; will cause the profile information collected at that point to be dumped to <i>.gcda</i> output files. Instrumented applications use a static destructor with priority 99 to invoke the &quot;__gcov_dump&quot; function. Thus &quot;__gcov_dump&quot; is executed after all user defined static destructors, as well as handlers registered with &quot;atexit&quot;.</p>
<p>If an executable loads a dynamic shared object via dlopen functionality, <b>-Wl,--dynamic-list-data</b> is needed to dump all profile data.</p>
<p>Profiling run-time library reports various errors related to profile manipulation and profile saving. Errors are printed into standard error output or <b>GCOV_ERROR_FILE</b> file, if environment variable is used. In order to terminate immediately after an errors occurs set <b>GCOV_EXIT_AT_ERROR</b> environment variable. That can help users to find profile clashing which leads to a misleading profile.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-gpl/">gpl</a></b>(7), <b><a href="/docs/linux/man/7-gfdl/">gfdl</a></b>(7), <b><a href="/docs/linux/man/7-fsf-funding/">fsf-funding</a></b>(7), <b><a href="/docs/linux/man/1-gcc/">gcc</a></b>(1) and the Info entry for <i>gcc</i>.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 1996-2025 Free Software Foundation, Inc.</p>
<p>Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License, Version 1.3 or any later version published by the Free Software Foundation; with the Invariant Sections being &quot;GNU General Public License&quot; and &quot;Funding Free Software&quot;, the Front-Cover texts being (a) (see below), and with the Back-Cover Texts being (b) (see below). A copy of the license is included in the <b><a href="/docs/linux/man/7-gfdl/">gfdl</a></b>(7) man page.</p>
<p>(a) The FSF's Front-Cover Text is:</p>

<pre>     A GNU Manual
</pre>
<p>(b) The FSF's Back-Cover Text is:</p>

<pre>     You have freedom to copy and modify this GNU Manual, like GNU
     software.  Copies published by the Free Software Foundation raise
     funds for GNU development.
</pre>
