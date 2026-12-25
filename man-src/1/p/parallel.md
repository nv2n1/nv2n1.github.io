---

title: "parallel(1)"
name: "parallel"
section: "1"
letter: "p"
url: "/docs/linux/man/1-parallel/"
description: "parallel – build and execute shell command lines from standard input in parallel"
---

<p>parallel – build and execute shell command lines from standard input in parallel</p> <h2>SYNOPSIS</h2>
<p>parallel [options] [command [arguments]] &lt; list_of_arguments</p><p>parallel [options] [command [arguments]] ( ::: arguments | :::+ arguments | :::: argfile(s) | ::::+ argfile(s) ) ...</p><p>parallel --semaphore [options] command</p><p>#!/usr/bin/parallel --shebang [options] [command [arguments]]</p><p>#!/usr/bin/parallel --shebang-wrap [options] [command [arguments]]</p><h2>DESCRIPTION</h2>
<p>STOP!</p>
<p>Read the <b>Reader's guide</b> below if you are new to GNU <b>parallel</b>.</p>
<p>GNU <b>parallel</b> is a shell tool for executing jobs in parallel using one or more computers. A job can be a single command or a small script that has to be run for each of the lines in the input. The typical input is a list of files, a list of hosts, a list of users, a list of URLs, or a list of tables. A job can also be a command that reads from a pipe. GNU <b>parallel</b> can then split the input into blocks and pipe a block into each command in parallel.</p>
<p>If you use xargs and tee today you will find GNU <b>parallel</b> very easy to use as GNU <b>parallel</b> is written to have the same options as xargs. If you write loops in shell, you will find GNU <b>parallel</b> may be able to replace most of the loops and make them run faster by running several jobs in parallel.</p>
<p>GNU <b>parallel</b> makes sure output from the commands is the same output as you would get had you run the commands sequentially. This makes it possible to use output from GNU <b>parallel</b> as input for other programs.</p>
<p>For each line of input GNU <b>parallel</b> will execute <i>command</i> with the line as arguments. If no <i>command</i> is given, the line of input is executed. Several lines will be run in parallel. GNU <b>parallel</b> can often be used as a substitute for <b>xargs</b> or <b>cat | bash</b>.</p> <h3>Reader's guide</h3>
<p>GNU <b>parallel</b> includes the 4 types of documentation: Tutorial, how-to, reference and explanation/design.</p>
<p><i>Tutorial</i></p>
<p>If you prefer reading a book buy <b>GNU Parallel 2018</b> at https://www.lulu.com/shop/ole-tange/gnu-parallel-2018/paperback/product-23558902.html or download it at: https://doi.org/10.5281/zenodo.1146014 Read at least chapter 1+2. It should take you less than 20 minutes.</p>
<p>Otherwise start by watching the intro videos for a quick introduction: https://youtube.com/playlist?list=PL284C9FF2488BC6D1</p>
<p>If you want to dive deeper: spend a couple of hours walking through the tutorial (<b>man parallel_tutorial</b>). Your command line will love you for it.</p>
<p><i>How-to</i></p>
<p>You can find a lot of examples of use in <b>man</b> <b>parallel_examples</b>. They will give you an idea of what GNU <b>parallel</b> is capable of, and you may find a solution you can simply adapt to your situation.</p>
<p>If the example do not cover your exact needs, the options map (https://www.gnu.org/software/parallel/parallel_options_map.pdf) can help you identify options that are related, so you can look these up in the man page.</p>
<p><i>Reference</i></p>
<p>If you need a one page printable cheat sheet you can find it on: https://www.gnu.org/software/parallel/parallel_cheat.pdf</p>
<p>The man page is the reference for all options, and reading the man page from cover to cover is probably not what you need.</p>
<p><i>Design discussion</i></p>
<p>If you want to know the design decisions behind GNU <b>parallel</b>, try: <b>man parallel_design</b>. This is also a good intro if you intend to change GNU <b>parallel</b>.</p> <h2>OPTIONS</h2>
<dl> 
<dt><i>command</i></dt> 
<dd>Command to execute. <p>If <i>command</i> or the following arguments contain replacement strings (such as <b>{}</b>) every instance will be substituted with the input.</p> <p>If <i>command</i> is given, GNU <b>parallel</b> solve the same tasks as <b>xargs</b>. If <i>command</i> is not given GNU <b>parallel</b> will behave similar to <b>cat | sh</b>.</p> <p>The <i>command</i> must be an executable, a script, a composed command, an alias, or a function.</p> <p><b>Bash functions</b>: <b>export -f</b> the function first or use <b>env_parallel</b>.</p> <p><b>Bash, Csh, or Tcsh aliases</b>: Use <b>env_parallel</b>.</p> <p><b>Zsh, Fish, Ksh, and Pdksh functions and aliases</b>: Use <b>env_parallel</b>.</p> </dd> 
<dt><b>{}</b></dt> 
<dd>Input line. <p>This replacement string will be replaced by a full line read from the input source. The input source is normally stdin (standard input), but can also be given with <b>--arg-file</b>, <b>:::</b>, or <b>::::</b>.</p> <p>The replacement string <b>{}</b> can be changed with <b>-I</b>.</p> <p>If the command line contains no replacement strings then <b>{}</b> will be appended to the command line.</p> <p>Replacement strings are normally quoted, so special characters are not parsed by the shell. The exception is if the command starts with a replacement string; then the string is not quoted.</p> <p>See also: <b>--plus</b> <b>{.}</b> <b>{/}</b> <b>{//}</b> <b>{/.}</b> <b>{#}</b> <b>{%}</b> <b>{</b><i>n</i><b>}</b> <b>{=</b><i>perl expression</i><b>=}</b></p> </dd> 
<dt><b>{.}</b></dt> 
<dd>Input line without extension. <p>This replacement string will be replaced by the input with the extension removed. If the input line contains <b>.</b> after the last <b>/</b>, the last <b>.</b> until the end of the string will be removed and <b>{.}</b> will be replaced with the remaining. E.g. <i>foo.jpg</i> becomes <i>foo</i>, <i>subdir/foo.jpg</i> becomes <i>subdir/foo</i>, <i>sub.dir/foo.jpg</i> becomes <i>sub.dir/foo</i>, <i>sub.dir/bar</i> remains <i>sub.dir/bar</i>. If the input line does not contain <b>.</b> it will remain unchanged.</p> <p>The replacement string <b>{.}</b> can be changed with <b>--extensionreplace</b></p> <p>See also: <b>{}</b> <b>--extensionreplace</b></p> </dd> 
<dt><b>{/}</b></dt> 
<dd>Basename of input line. <p>This replacement string will be replaced by the input with the directory part removed.</p> <p>See also: <b>{}</b> <b>--basenamereplace</b></p> </dd> 
<dt><b>{//}</b></dt> 
<dd>Dirname of input line. <p>This replacement string will be replaced by the dir of the input line. See <b><a href="/docs/linux/man/1-dirname/">dirname</a></b>(1).</p> <p>See also: <b>{}</b> <b>--dirnamereplace</b></p> </dd> 
<dt><b>{/.}</b></dt> 
<dd>Basename of input line without extension. <p>This replacement string will be replaced by the input with the directory and extension part removed. <b>{/.}</b> is a combination of <b>{/}</b> and <b>{.}</b>.</p> <p>See also: <b>{}</b> <b>--basenameextensionreplace</b></p> </dd> 
<dt><b>{#}</b></dt> 
<dd>Sequence number of the job to run. <p>This replacement string will be replaced by the sequence number of the job being run. It contains the same number as $PARALLEL_SEQ.</p> <p>See also: <b>{}</b> <b>--seqreplace</b></p> </dd> 
<dt><b>{%}</b></dt> 
<dd>Job slot number. <p>This replacement string will be replaced by the job's slot number between 1 and number of jobs to run in parallel. There will never be 2 jobs running at the same time with the same job slot number.</p> <p>If the job needs to be retried (e.g using <b>--retries</b> or <b>--retry-failed</b>) the job slot is not automatically updated. You should then instead use <b>$PARALLEL_JOBSLOT</b><b></b>:</p>  <pre>  $ do_test() {
      id=&quot;$3 {%}=$1 PARALLEL_JOBSLOT=$2&quot;
      echo run &quot;$id&quot;;
      sleep 1
      # fail if {%} is odd
      return `echo $1%2 | bc`
    }
  $ export -f do_test
  $ parallel -j3 --jl mylog do_test {%} \$PARALLEL_JOBSLOT {} ::: A B C D
  run A {%}=1 PARALLEL_JOBSLOT=1
  run B {%}=2 PARALLEL_JOBSLOT=2
  run C {%}=3 PARALLEL_JOBSLOT=3
  run D {%}=1 PARALLEL_JOBSLOT=1
  $ parallel --retry-failed -j3 --jl mylog do_test {%} \$PARALLEL_JOBSLOT {} ::: A B C D
  run A {%}=1 PARALLEL_JOBSLOT=1
  run C {%}=3 PARALLEL_JOBSLOT=2
  run D {%}=1 PARALLEL_JOBSLOT=3
    </pre> <p>Notice how {%} and $PARALLEL_JOBSLOT differ in the retry run of C and D.</p> <p>See also: <b>{}</b> <b>--jobs</b> <b>--slotreplace</b></p> </dd> 
<dt><b>{</b><i>n</i><b>}</b></dt> 
<dd>Argument from input source <i>n</i> or the <i>n</i>'th argument. <p>This positional replacement string will be replaced by the input from input source <i>n</i> (when used with <b>--arg-file</b> or <b>::::</b>) or with the <i>n</i>'th argument (when used with <b>-N</b>). If <i>n</i> is negative it refers to the <i>n</i>'th last argument.</p> <p>See also: <b>{}</b> <b>{</b><i>n</i>.<b>}</b> <b>{</b><i>n</i>/<b>}</b> <b>{</b><i>n</i>//<b>}</b> <b>{</b><i>n</i>/.<b>}</b></p> </dd> 
<dt><b>{</b><i>n</i>.<b>}</b></dt> 
<dd>Argument from input source <i>n</i> or the <i>n</i>'th argument without extension. <p><b>{</b><i>n</i>.<b>}</b> is a combination of <b>{</b><i>n</i><b>}</b> and <b>{.}</b>.</p> <p>This positional replacement string will be replaced by the input from input source <i>n</i> (when used with <b>--arg-file</b> or <b>::::</b>) or with the <i>n</i>'th argument (when used with <b>-N</b>). The input will have the extension removed.</p> <p>See also: <b>{</b><i>n</i><b>}</b> <b>{.}</b></p> </dd> 
<dt><b>{</b><i>n</i>/<b>}</b></dt> 
<dd>Basename of argument from input source <i>n</i> or the <i>n</i>'th argument. <p><b>{</b><i>n</i>/<b>}</b> is a combination of <b>{</b><i>n</i><b>}</b> and <b>{/}</b>.</p> <p>This positional replacement string will be replaced by the input from input source <i>n</i> (when used with <b>--arg-file</b> or <b>::::</b>) or with the <i>n</i>'th argument (when used with <b>-N</b>). The input will have the directory (if any) removed.</p> <p>See also: <b>{</b><i>n</i><b>}</b> <b>{/}</b></p> </dd> 
<dt><b>{</b><i>n</i>//<b>}</b></dt> 
<dd>Dirname of argument from input source <i>n</i> or the <i>n</i>'th argument. <p><b>{</b><i>n</i>//<b>}</b> is a combination of <b>{</b><i>n</i><b>}</b> and <b>{//}</b>.</p> <p>This positional replacement string will be replaced by the dir of the input from input source <i>n</i> (when used with <b>--arg-file</b> or <b>::::</b>) or with the <i>n</i>'th argument (when used with <b>-N</b>). See <b><a href="/docs/linux/man/1-dirname/">dirname</a></b>(1).</p> <p>See also: <b>{</b><i>n</i><b>}</b> <b>{//}</b></p> </dd> 
<dt><b>{</b><i>n</i>/.<b>}</b></dt> 
<dd>Basename of argument from input source <i>n</i> or the <i>n</i>'th argument without extension. <p><b>{</b><i>n</i>/.<b>}</b> is a combination of <b>{</b><i>n</i><b>}</b>, <b>{/}</b>, and <b>{.}</b>.</p> <p>This positional replacement string will be replaced by the input from input source <i>n</i> (when used with <b>--arg-file</b> or <b>::::</b>) or with the <i>n</i>'th argument (when used with <b>-N</b>). The input will have the directory (if any) and extension removed.</p> <p>See also: <b>{</b><i>n</i><b>}</b> <b>{/.}</b></p> </dd> 
<dt><b>{=</b><i>perl expression</i><b>=}</b></dt> 
<dd>Replace with calculated <i>perl expression</i>. <p><b>$_</b><b></b> will contain the same as <b>{}</b>. After evaluating <i>perl</i> <i>expression</i> <b></b><b>$_</b><b></b> will be used as the value. It is recommended to only change $_ but you have full access to all of GNU <b>parallel</b>'s internal functions and data structures.</p> <p>The expression must give the same result if evaluated twice - otherwise the behaviour is undefined. E.g. in some versions of GNU <b>parallel</b> this will not work as expected:</p>  <pre>    parallel echo '{= $_= ++$wrong_counter =}' ::: a b c
    </pre> <p>A few convenience functions and data structures have been made:</p> </dd>
</dl> <dl> 
<dt> <b>Q(</b><i>string</i><b>)</b></dt> 
<dd>Shell quote a string. Example:  <pre>  parallel echo {} is quoted as '{= $_=Q($_) =}' ::: \$PWD
    </pre> </dd> 
<dt> <b>pQ(</b><i>string</i><b>)</b></dt> 
<dd>Perl quote a string. Example:  <pre>  parallel echo {} is quoted as '{= $_=pQ($_) =}' ::: \$PWD
    </pre> </dd> 
<dt> <b>uq()</b> (or <b>uq</b>)</dt> 
<dd>Do not quote current replacement string. Example:  <pre>  parallel echo {} has the value '{= uq =}' ::: \$PWD
    </pre> </dd> 
<dt> <b>hash(val)</b></dt> 
<dd>Compute B::hash(val). Example:  <pre>  parallel echo Hash of {} is '{= $_=hash($_) =}' ::: a b c
    </pre> </dd> 
<dt> <b>total_jobs()</b></dt> 
<dd>Number of jobs in total. Example:  <pre>  parallel echo Number of jobs: '{= $_=total_jobs() =}' ::: a b c
    </pre> </dd> 
<dt> <b>slot()</b></dt> 
<dd>Slot number of job. Example:  <pre>  parallel echo Job slot of {} is '{= $_=slot() =}' ::: a b c
    </pre> </dd> 
<dt> <b>seq()</b></dt> 
<dd>Sequence number of job. Example:  <pre>  parallel echo Seq number of {} is '{= $_=seq() =}' ::: a b c
    </pre> </dd> 
<dt> <b>@arg</b><b></b></dt> 
<dd>The arguments counting from 1 ($arg[1] = {1} = first argument). Example:  <pre>  parallel echo {1}+{2}='{=1 $_=$arg[1]+$arg[2] =}' \
    ::: 1 2 3 ::: 2 3 4
    </pre> <p>('{=1' forces this to be a positional replacement string, and therefore will not repeat the value for each arg.)</p> </dd> 
<dt> <b>skip()</b></dt> 
<dd>Skip this job (see also <b>--filter</b>). Example:  <pre>  parallel echo '{= $arg[1] &gt;= $arg[2] and skip =}' \
    ::: 1 2 3 ::: 2 3 4
    </pre> </dd> 
<dt> <b>yyyy_mm_dd_hh_mm_ss(sec)</b></dt> 
 
<dt> <b>yyyy_mm_dd_hh_mm(sec)</b></dt> 
 
<dt> <b>yyyy_mm_dd(sec)</b></dt> 
 
<dt> <b>hh_mm_ss(sec)</b></dt> 
 
<dt> <b>hh_mm(sec)</b></dt> 
 
<dt> <b>yyyymmddhhmmss(sec)</b></dt> 
 
<dt> <b>yyyymmddhhmm(sec)</b></dt> 
 
<dt> <b>yyyymmdd(sec)</b></dt> 
 
<dt> <b>hhmmss(sec)</b></dt> 
 
<dt> <b>hhmm(sec)</b></dt> 
<dd>Time functions. <i>sec</i> is number of seconds since epoch. If left out it will use current local time. Example:  <pre>  parallel echo 'Now: {= $_=yyyy_mm_dd_hh_mm_ss() =}' ::: Dummy
  parallel echo 'The end: {= $_=yyyy_mm_dd_hh_mm_ss($_) =}' \
    ::: 2147483648
    </pre> </dd>
</dl> <p>Example:</p>

<pre>  seq 10 | parallel echo {} + 1 is {= '$_++' =}
  parallel csh -c {= '$_=&quot;mkdir &quot;.Q($_)' =} ::: '12&quot; dir'
  seq 50 | parallel echo job {#} of {= '$_=total_jobs()' =}
</pre>
<p>See also: <b>--rpl</b> <b>--parens</b> <b>{}</b> <b>{=</b><i>n</i> <i>perl expression</i><b>=}</b> <b>--filter</b></p> <dl> 
<dt><b>{=</b><i>n</i> <i>perl expression</i><b>=}</b></dt> 
<dd>Positional equivalent to <b>{=</b><i>perl expression</i><b>=}</b>. <p>To understand positional replacement strings see <b>{</b><i>n</i><b>}</b>.</p> <p>See also: <b>{=</b><i>perl expression</i><b>=}</b> <b>{</b><i>n</i><b>}</b></p> </dd> 
<dt><b>:::</b> <i>arguments</i></dt> 
<dd>Use arguments on the command line as input source. <p>Unlike other options for GNU <b>parallel</b> <b>:::</b> is placed after the <i>command</i> and before the arguments.</p> <p>The following are equivalent:</p>  <pre>  (echo file1; echo file2) | parallel gzip
  parallel gzip ::: file1 file2
  parallel gzip {} ::: file1 file2
  parallel --arg-sep ,, gzip {} ,, file1 file2
  parallel --arg-sep ,, gzip ,, file1 file2
  parallel ::: &quot;gzip file1&quot; &quot;gzip file2&quot;
    </pre> <p>To avoid treating <b>:::</b> as special use <b>--arg-sep</b> to set the argument separator to something else.</p> <p>If multiple <b>:::</b> are given, each group will be treated as an input source, and all combinations of input sources will be generated. E.g. ::: 1 2 ::: a b c will result in the combinations (1,a) (1,b) (1,c) (2,a) (2,b) (2,c). This is useful for replacing nested for-loops.</p> <p><b>:::</b>, <b>::::</b>, and <b>--arg-file</b> can be mixed. So these are equivalent:</p>  <pre>  parallel echo {1} {2} {3} ::: 6 7 ::: 4 5 ::: 1 2 3
  parallel echo {1} {2} {3} :::: &lt;(seq 6 7) &lt;(seq 4 5) \
    :::: &lt;(seq 1 3)
  parallel -a &lt;(seq 6 7) echo {1} {2} {3} :::: &lt;(seq 4 5) \
    :::: &lt;(seq 1 3)
  parallel -a &lt;(seq 6 7) -a &lt;(seq 4 5) echo {1} {2} {3} \
    ::: 1 2 3
  seq 6 7 | parallel -a - -a &lt;(seq 4 5) echo {1} {2} {3} \
    ::: 1 2 3
  seq 4 5 | parallel echo {1} {2} {3} :::: &lt;(seq 6 7) - \
    ::: 1 2 3
    </pre> <p>See also: <b>--arg-sep</b> <b>--arg-file</b> <b>::::</b> <b>:::+</b> <b>::::+</b> <b>--link</b></p> </dd> 
<dt><b>:::+</b> <i>arguments</i></dt> 
<dd>Like <b>:::</b> but linked like <b>--link</b> to the previous input source. <p>Contrary to <b>--link</b>, values do not wrap: The shortest input source determines the length.</p> <p>Example:</p>  <pre>  parallel echo ::: a b c :::+ 1 2 3 ::: X Y :::+ 11 22
    </pre> <p>See also: <b>::::+</b> <b>--link</b></p> </dd> 
<dt><b>::::</b> <i>argfiles</i></dt> 
<dd>Another way to write <b>--arg-file</b> <i>argfile1</i> <b>--arg-file</b> <i>argfile2</i> ... <p><b>:::</b> and <b>::::</b> can be mixed.</p> <p>See also: <b>--arg-file</b> <b>:::</b> <b>::::+</b> <b>--link</b></p> </dd> 
<dt><b>::::+</b> <i>argfiles</i></dt> 
<dd>Like <b>::::</b> but linked like <b>--link</b> to the previous input source. <p>Contrary to <b>--link</b>, values do not wrap: The shortest input source determines the length.</p> <p>See also: <b>--arg-file</b> <b>:::+</b> <b>--link</b></p> </dd> 
<dt><b>--null</b></dt> 
 
<dt><b>-0</b></dt> 
<dd>Use NUL as delimiter. <p>Normally input lines will end in \n (newline). If they end in \0 (NUL), then use this option. It is useful for processing arguments that may contain \n (newline).</p> <p>Shorthand for <b>--delimiter '\0'</b>.</p> <p>See also: <b>--delimiter</b></p> </dd> 
<dt><b>--arg-file</b> <i>input-file</i></dt> 
 
<dt><b>-a</b> <i>input-file</i></dt> 
<dd>Use <i>input-file</i> as input source. <p>If multiple <b>--arg-file</b> are given, each <i>input-file</i> will be treated as an input source, and all combinations of input sources will be generated. E.g. The file <b>foo</b> contains <b>1 2</b>, the file <b>bar</b> contains <b>a b c</b>. <b>-a foo</b> <b>-a bar</b> will result in the combinations (1,a) (1,b) (1,c) (2,a) (2,b) (2,c). This is useful for replacing nested for-loops.</p> <p>If <i>input-file</i> starts with <b>+</b> the file will be linked to the previous <b>--arg-file</b> E.g. The file <b>foo</b> contains <b>1 2</b>, the file <b>bar</b> contains <b>a b</b>. <b>-a foo</b> <b>-a +bar</b> will result in the combinations (1,a) (2,b) like <b>--link</b> instead of generating all combinations.</p> <p>See also: <b>--link</b> <b>{</b><i>n</i><b>}</b> <b>::::</b> <b>::::+</b> <b>:::</b></p> </dd> 
<dt><b>--arg-file-sep</b> <i>sep-str</i></dt> 
<dd>Use <i>sep-str</i> instead of <b>::::</b> as separator string between command and argument files. <p>Useful if <b>::::</b> is used for something else by the command.</p> <p>See also: <b>::::</b></p> </dd> 
<dt><b>--arg-sep</b> <i>sep-str</i></dt> 
<dd>Use <i>sep-str</i> instead of <b>:::</b> as separator string. <p>Useful if <b>:::</b> is used for something else by the command.</p> <p>Also useful if you command uses <b>:::</b> but you still want to read arguments from stdin (standard input): Simply change <b>--arg-sep</b> to a string that is not in the command line.</p> <p>See also: <b>:::</b></p> </dd> 
<dt><b>--bar</b></dt> 
<dd>Show progress as a progress bar. <p>In the bar is shown: % of jobs completed, estimated seconds left, and number of jobs started.</p> <p>It is compatible with <b>zenity</b>:</p>  <pre>  seq 1000 | parallel -j30 --bar '(echo {};sleep 0.1)' \
    2&gt; &gt;(perl -pe 'BEGIN{$/=&quot;\r&quot;;$|=1};s/\r/\n/g' |
         zenity --progress --auto-kill) | wc
    </pre> <p>See also: <b>--eta</b> <b>--progress</b> <b>--total-jobs</b></p> </dd> 
<dt><b>--basefile</b> <i>file</i></dt> 
 
<dt><b>--bf</b> <i>file</i></dt> 
<dd><i>file</i> will be transferred to each sshlogin before first job is started. <p>It will be removed if <b>--cleanup</b> is active. The file may be a script to run or some common base data needed for the job. Multiple <b>--bf</b> can be specified to transfer more basefiles. The <i>file</i> will be transferred the same way as <b>--transferfile</b>.</p> <p>See also: <b>--sshlogin</b> <b>--transfer</b> <b>--return</b> <b>--cleanup</b> <b>--workdir</b></p> </dd> 
<dt><b>--basenamereplace</b> <i>replace-str</i></dt> 
 
<dt><b>--bnr</b> <i>replace-str</i></dt> 
<dd>Use the replacement string <i>replace-str</i> instead of <b>{/}</b> for basename of input line. <p>See also: <b>{/}</b></p> </dd> 
<dt><b>--basenameextensionreplace</b> <i>replace-str</i></dt> 
 
<dt><b>--bner</b> <i>replace-str</i></dt> 
<dd>Use the replacement string <i>replace-str</i> instead of <b>{/.}</b> for basename of input line without extension. <p>See also: <b>{/.}</b></p> </dd> 
<dt><b>--bin</b> <i>binexpr</i></dt> 
<dd>Use <i>binexpr</i> as binning key and bin input to the jobs. <p><i>binexpr</i> is [column number|column name] [perlexpression] e.g.:</p>  <pre>  3
  Address
  3 $_%=100
  Address s/\D//g
    </pre> <p>Each input line is split using <b>--colsep</b>. The value of the column is put into $_, the perl expression is executed, the resulting value is is the job slot that will be given the line. If the value is bigger than the number of jobslots the value will be modulo number of jobslots.</p> <p>This is similar to <b>--shard</b> but the hashing algorithm is a simple modulo, which makes it predictible which jobslot will receive which value.</p> <p>The performance is in the order of 100K rows per second. Faster if the <i>bincol</i> is small (&lt;10), slower if it is big (&gt;100).</p> <p><b>--bin</b> requires <b>--pipe</b> and a fixed numeric value for <b>--jobs</b>.</p> <p>See also: SPREADING BLOCKS OF DATA <b>--group-by</b> <b>--round-robin</b> <b>--shard</b></p> </dd> 
<dt><b>--bg</b></dt> 
<dd>Run command in background. <p>GNU <b>parallel</b> will normally wait for the completion of a job. With <b>--bg</b> GNU <b>parallel</b> will not wait for completion of the command before exiting.</p> <p>This is the default if <b>--semaphore</b> is set.</p> <p>Implies <b>--semaphore</b>.</p> <p>See also: <b>--fg</b> <b>man sem</b></p> </dd> 
<dt><b>--block</b> <i>size</i></dt> 
 
<dt><b>--block-size</b> <i>size</i></dt> 
<dd>Size of block in bytes to read at a time. <p>The <i>size</i> can be postfixed with K, M, G, T, P, k, m, g, t, or p.</p> <p>GNU <b>parallel</b> tries to meet the block size but can be off by the length of one record. For performance reasons <i>size</i> should be bigger than a two records. GNU <b>parallel</b> will warn you and automatically increase the size if you choose a <i>size</i> that is too small.</p> <p>If you use <b>-N</b>, <b>--block</b> should be bigger than N+1 records.</p> <p><i>size</i> defaults to 1M.</p> <p>When using <b>--pipe-part</b> a negative block size is not interpreted as a blocksize but as the number of blocks each jobslot should have. So this will run 10*5 = 50 jobs in total:</p>  <pre>  parallel --pipe-part -a myfile --block -10 -j5 wc
    </pre> <p>This is an efficient alternative to <b>--round-robin</b> because data is never read by GNU <b>parallel</b>, but you can still have very few jobslots process large amounts of data.</p> <p>See also: UNIT PREFIX <b>-N</b> <b>--pipe</b> <b>--pipe-part</b> <b>--round-robin</b> <b>--block-timeout</b></p> </dd> 
<dt><b>--block-timeout</b> <i>duration</i></dt> 
 
<dt><b>--bt</b> <i>duration</i></dt> 
<dd>Timeout for reading block when using <b>--pipe</b>. <p>If it takes longer than <i>duration</i> to read a full block, use the partial block read so far.</p> <p><i>duration</i> is in seconds, but can be postfixed with s, m, h, or d.</p> <p>See also: TIME POSTFIXES <b>--pipe</b> <b>--block</b></p> </dd> 
<dt><b>--cat</b></dt> 
<dd>Create a temporary file with content. <p>Normally <b>--pipe</b>/<b>--pipe-part</b> will give data to the program on stdin (standard input). With <b>--cat</b> GNU <b>parallel</b> will create a temporary file with the name in <b>{}</b>, so you can do: <b>parallel</b> <b>--pipe --cat wc {}</b>.</p> <p>Implies <b>--pipe</b> unless <b>--pipe-part</b> is used.</p> <p>See also: <b>--pipe</b> <b>--pipe-part</b> <b>--fifo</b></p> </dd> 
<dt><b>--cleanup</b></dt> 
<dd>Remove transferred files. <p><b>--cleanup</b> will remove the transferred files on the remote computer after processing is done.</p>  <pre>  find log -name '*gz' | parallel \
    --sshlogin server.example.com --transferfile {} \
    --return {.}.bz2 --cleanup &quot;zcat {} | bzip -9 &gt;{.}.bz2&quot;
    </pre> <p>With <b>--transferfile {}</b> the file transferred to the remote computer will be removed on the remote computer. Directories on the remote computer containing the file will be removed if they are empty.</p> <p>With <b>--return</b> the file transferred from the remote computer will be removed on the remote computer. Directories on the remote computer containing the file will be removed if they are empty.</p> <p><b>--cleanup</b> is ignored when not used with <b>--basefile</b>, <b>--transfer</b>, <b>--transferfile</b> or <b>--return</b>.</p> <p>See also: <b>--basefile</b> <b>--transfer</b> <b>--transferfile</b> <b>--sshlogin</b> <b>--return</b></p> </dd> 
<dt><b>--color</b></dt> 
<dd>Colour output. <p>Colour the output. Each job gets its own colour combination (background+foreground).</p> <p><b>--color</b> is ignored when using <b>-u</b>.</p> <p>See also: <b>--color-failed</b></p> </dd> 
<dt><b>--color-failed</b></dt> 
 
<dt><b>--cf</b></dt> 
<dd>Colour the output from failing jobs white on red. <p>Useful if you have a lot of jobs and want to focus on the failing jobs.</p> <p><b>--color-failed</b> is ignored when using <b>-u</b>, <b>--line-buffer</b> and unreliable when using <b>--latest-line</b>.</p> <p>See also: <b>--color</b></p> </dd> 
<dt><b>--colsep</b> <i>regexp</i></dt> 
 
<dt><b>-C</b> <i>regexp</i></dt> 
<dd>Column separator. <p>The input will be treated as a table with <i>regexp</i> separating the columns. The n'th column can be accessed using <b>{</b><i>n</i><b>}</b> or <b>{</b><i>n</i>.<b>}</b>. E.g. <b>{3}</b> is the 3rd column.</p> <p>If there are more input sources, each input source will be separated, but the columns from each input source will be linked.</p>  <pre>  parallel --colsep '-' echo {4} {3} {2} {1} \
    ::: A-B C-D ::: e-f g-h
    </pre> <p><b>--colsep</b> implies <b>--trim rl</b>, which can be overridden with <b>--trim n</b>.</p> <p><i>regexp</i> is a Perl Regular Expression: https://perldoc.perl.org/perlre.html</p> <p>See also: <b>--csv</b> <b>{</b><i>n</i><b>}</b> <b>--trim</b> <b>--link</b></p> </dd> 
<dt><b>--combineexec</b> <i>name</i> (beta testing)</dt> 
 
<dt><b>--combine-executable</b> <i>name</i> (beta testing)</dt> 
<dd>Combine GNU <b>parallel</b> with another program into a single executable. <p>Let us say you have developed <i>myprg</i> which takes a single argument. You do not want to parallelize it yourself.</p> <p>You could write a wrapper that uses GNU <b>parallel</b> called <b>myparprg</b>:</p>  <pre>   #!/bin/sh
   parallel myprg ::: &quot;$@&quot;
    </pre> <p>But for others to use this, they need to install: GNU <b>parallel</b>, <b>myprg</b>, and <b>myparprg</b>.</p> <p>It would be easier to install if all could be packed into a single executable.</p> <p>If <b>myprg</b> is written in shell, you can use <b>--embed</b>.</p> <p>If <b>myprg</b> is a binary you can use <b>--combineexec</b>.</p> <p>Here we use <b>gzip</b> as example:</p>  <pre>   parallel --combineexec pargzip gzip -9 :::
    </pre> <p>You can now do:</p>  <pre>   ./pargzip foo bar baz
    </pre> <p>If you want to pass options to <b>gzip</b> you can do:</p>  <pre>   parallel --combineexec pargzip gzip
    </pre> <p>Followed by:</p>  <pre>   ./pargzip -1 ::: foo bar baz
    </pre> <p>See also: <b>--embed</b> <b>--shebang</b> <b>--shebang-wrap</b></p> </dd> 
<dt><b>--compress</b></dt> 
<dd>Compress temporary files. <p>If the output is big and very compressible this will take up less disk space in $TMPDIR and possibly be faster due to less disk I/O.</p> <p>GNU <b>parallel</b> will try <b>pzstd</b>, <b>lbzip2</b>, <b>pbzip2</b>, <b>zstd</b>, <b>pigz</b>, <b>lz4</b>, <b>lzop</b>, <b>plzip</b>, <b>lzip</b>, <b>lrz</b>, <b>gzip</b>, <b>pxz</b>, <b>lzma</b>, <b>bzip2</b>, <b>xz</b>, <b>clzip</b>, in that order, and use the first available.</p> <p>GNU <b>parallel</b> will use up to 8 processes per job waiting to be printed. See <b>man parallel_design</b> for details.</p> <p>See also: <b>--compress-program</b></p> </dd> 
<dt><b>--compress-program</b> <i>prg</i></dt> 
 
<dt><b>--decompress-program</b> <i>prg</i></dt> 
<dd>Use <i>prg</i> for (de)compressing temporary files. <p>It is assumed that <i>prg -dc</i> will decompress stdin (standard input) to stdout (standard output) unless <b>--decompress-program</b> is given.</p> <p>See also: <b>--compress</b></p> </dd> 
<dt><b>--csv</b></dt> 
<dd>Treat input as CSV-format. <p><b>--colsep</b> sets the field delimiter. It works very much like <b>--colsep</b> except it deals correctly with quoting. Compare:</p>  <pre>   echo '&quot;1 big, 2 small&quot;,&quot;2&quot;&quot;x4&quot;&quot; plank&quot;,12.34' |
     parallel --csv echo {1} of {2} at {3}
   echo '&quot;1 big, 2 small&quot;,&quot;2&quot;&quot;x4&quot;&quot; plank&quot;,12.34' |
     parallel --colsep ',' echo {1} of {2} at {3}
    </pre> <p>Even quoted newlines are parsed correctly:</p>  <pre>   (echo '&quot;Start of field 1 with newline'
    echo 'Line 2 in field 1&quot;;value 2') |
     parallel --csv --colsep ';' echo Field 1: {1} Field 2: {2}
    </pre> <p>When used with <b>--pipe</b> only pass full CSV-records.</p> <p>See also: <b>--pipe</b> <b>--link</b> <b>{</b><i>n</i><b>}</b> <b>--colsep</b> <b>--header</b></p> </dd> 
<dt><b>--ctag</b> (obsolete: use <b>--color</b> <b>--tag</b>)</dt> 
<dd>Color tag. <p>If the values look very similar looking at the output it can be hard to tell when a new value is used. <b>--ctag</b> gives each value a random color.</p> <p>See also: <b>--color</b> <b>--tag</b></p> </dd> 
<dt><b>--ctagstring</b> <i>str</i> (obsolete: use <b>--color</b> <b>--tagstring</b>)</dt> 
<dd>Color tagstring. <p>See also: <b>--color</b> <b>--ctag</b> <b>--tagstring</b></p> </dd> 
<dt><b>--delay</b> <i>duration</i></dt> 
<dd>Delay starting next job by <i>duration</i>. <p>GNU <b>parallel</b> will not start another job for the next <i>duration</i>.</p> <p><i>duration</i> is in seconds, but can be postfixed with s, m, h, or d.</p> <p>If you append 'auto' to <i>duration</i> (e.g. 13m3sauto) GNU <b>parallel</b> will automatically try to find the optimal value: If a job fails, <i>duration</i> is increased by 30%. If a job succeeds, <i>duration</i> is decreased by 10%.</p> <p>See also: TIME POSTFIXES <b>--retries</b> <b>--ssh-delay</b></p> </dd> 
<dt><b>--delimiter</b> <i>delim</i></dt> 
 
<dt><b>-d</b> <i>delim</i></dt> 
<dd>Input items are terminated by <i>delim</i>. <p>The specified delimiter may be characters, C-style character escapes such as \n, or octal or hexadecimal escape codes. Octal and hexadecimal escape codes are understood as for the printf command.</p> <p>See also: <b>--colsep</b></p> </dd> 
<dt><b>--dirnamereplace</b> <i>replace-str</i></dt> 
 
<dt><b>--dnr</b> <i>replace-str</i></dt> 
<dd>Use the replacement string <i>replace-str</i> instead of <b>{//}</b> for dirname of input line. <p>See also: <b>{//}</b></p> </dd> 
<dt><b>--dry-run</b></dt> 
<dd>Print the job to run on stdout (standard output), but do not run the job. <p>Use <b>-v -v</b> to include the wrapping that GNU <b>parallel</b> generates (for remote jobs, <b>--tmux</b>, <b>--nice</b>, <b>--pipe</b>, <b>--pipe-part</b>, <b>--fifo</b> and <b>--cat</b>). Do not count on this literally, though, as the job may be scheduled on another computer or the local computer if : is in the list.</p> <p>See also: <b>-v</b></p> </dd> 
<dt><b>-E</b> <i>eof-str</i></dt> 
<dd>Set the end of file string to <i>eof-str</i>. <p>If the end of file string occurs as a line of input, the rest of the input is not read. If neither <b>-E</b> nor <b>-e</b> is used, no end of file string is used.</p> </dd> 
<dt><b>--eof</b>[=<i>eof-str</i>]</dt> 
 
<dt><b>-e</b>[<i>eof-str</i>]</dt> 
<dd>This option is a synonym for the <b>-E</b> option. <p>Use <b>-E</b> instead, because it is POSIX compliant for <b>xargs</b> while this option is not. If <i>eof-str</i> is omitted, there is no end of file string. If neither <b>-E</b> nor <b>-e</b> is used, no end of file string is used.</p> </dd> 
<dt><b>--embed</b></dt> 
<dd>Embed GNU <b>parallel</b> in a shell script. <p>If you need to distribute your script to someone who does not want to install GNU <b>parallel</b> you can embed GNU <b>parallel</b> in your own shell script:</p>  <pre>  parallel --embed &gt; new_script
    </pre> <p>After which you add your code at the end of <b>new_script</b>. This is tested on <b>ash</b>, <b>bash</b>, <b>dash</b>, <b>ksh</b>, <b>sh</b>, and <b>zsh</b>.</p> </dd> 
<dt><b>--env</b> <i>var</i></dt> 
<dd>Copy exported environment variable <i>var</i>. <p>This will copy <i>var</i> to the environment that the command is run in. This is especially useful for remote execution.</p> <p>In Bash <i>var</i> can also be a Bash function - just remember to <b>export</b> <b>-f</b> the function.</p> <p>The variable '_' is special. It will copy all exported environment variables except for the ones mentioned in ~/.parallel/ignored_vars.</p> <p>To copy the full environment (both exported and not exported variables, arrays, and functions) use <b>env_parallel</b>.</p> <p>See also: <b>--record-env</b> <b>--session</b> <b>--sshlogin</b> <i>command</i> <b>env_parallel</b></p> </dd> 
<dt><b>--eta</b></dt> 
<dd>Show the estimated number of seconds before finishing. <p>This forces GNU <b>parallel</b> to read all jobs before starting to find the number of jobs (unless you use <b>--total-jobs</b>). GNU <b>parallel</b> normally only reads the next job to run.</p> <p>The estimate is based on the runtime of finished jobs, so the first estimate will only be shown when the first job has finished.</p> <p>Implies <b>--progress</b>.</p> <p>See also: <b>--bar</b> <b>--progress</b> <b>--total-jobs</b></p> </dd> 
<dt><b>--fg</b></dt> 
<dd>Run command in foreground. <p>With <b>--tmux</b> and <b>--tmuxpane</b> GNU <b>parallel</b> will start <b>tmux</b> in the foreground.</p> <p>With <b>--semaphore</b> GNU <b>parallel</b> will run the command in the foreground (opposite <b>--bg</b>), and wait for completion of the command before exiting. Exit code will be that of the command.</p> <p>See also: <b>--bg</b> <b>man sem</b></p> </dd> 
<dt><b>--fifo</b></dt> 
<dd>Create a temporary fifo with content. <p>Normally <b>--pipe</b> and <b>--pipe-part</b> will give data to the program on stdin (standard input). With <b>--fifo</b> GNU <b>parallel</b> will create a temporary fifo with the name in <b>{}</b>, so you can do:</p>  <pre>  parallel --pipe --fifo wc {}
    </pre> <p>Beware: If the fifo is never opened for reading, the job will block forever:</p>  <pre>  seq 1000000 | parallel --fifo echo This will block forever
  seq 1000000 | parallel --fifo 'echo This will not block &lt; {}'
    </pre> <p>By using <b>--fifo</b> instead of <b>--cat</b> you may save I/O as <b>--cat</b> will write to a temporary file, whereas <b>--fifo</b> will not.</p> <p>Implies <b>--pipe</b> unless <b>--pipe-part</b> is used.</p> <p>See also: <b>--cat</b> <b>--pipe</b> <b>--pipe-part</b></p> </dd> 
<dt><b>--filter</b> <i>filter</i></dt> 
<dd>Only run jobs where <i>filter</i> is true. <p><i>filter</i> can contain replacement strings and Perl code. Example:</p>  <pre>  parallel --filter '{1}+{2}+{3} &lt; 10' echo {1},{2},{3} \
    ::: {1..10} ::: {3..8} ::: {3..10}
    </pre> <p>Outputs: 1,3,3 1,3,4 1,3,5 1,4,3 1,4,4 1,5,3 2,3,3 2,3,4 2,4,3 3,3,3</p>  <pre>  parallel --filter '{1} &lt; {2}*{2}' echo {1},{2} \
    ::: {1..10} ::: {1..3}
    </pre> <p>Outputs: 1,2 1,3 2,2 2,3 3,2 3,3 4,3 5,3 6,3 7,3 8,3</p>  <pre>  parallel --filter '{choose_k}' --plus echo {1},{2},{3} \
    ::: {1..5} ::: {1..5} ::: {1..5}
    </pre> <p>Outputs: 1,2,3 1,2,4 1,2,5 1,3,4 1,3,5 1,4,5 2,3,4 2,3,5 2,4,5 3,4,5</p> <p>See also: <b>skip()</b> <b>--no-run-if-empty</b> <b>{choose_k}</b></p> </dd> 
<dt><b>--filter-hosts</b></dt> 
<dd>Remove down hosts. <p>For each remote host: check that login through ssh works. If not: do not use this host.</p> <p>For performance reasons, this check is performed only at the start and every time <b>--sshloginfile</b> is changed. If an host goes down after the first check, it will go undetected until <b>--sshloginfile</b> is changed; <b>--retries</b> can be used to mitigate this.</p> <p>Currently you can <i>not</i> put <b>--filter-hosts</b> in a profile, $PARALLEL, /etc/parallel/config or similar. This is because GNU <b>parallel</b> uses GNU <b>parallel</b> to compute this, so you will get an infinite loop. This will likely be fixed in a later release.</p> <p>See also: <b>--sshloginfile</b> <b>--sshlogin</b> <b>--retries</b></p> </dd> 
<dt><b>--gnu</b></dt> 
<dd>Behave like GNU <b>parallel</b>. <p>This option historically took precedence over <b>--tollef</b>. The <b>--tollef</b> option is now retired, and therefore may not be used. <b>--gnu</b> is kept for compatibility, but does nothing.</p> </dd> 
<dt><b>--group</b></dt> 
<dd>Group output. <p>Output from each job is grouped together and is only printed when the command is finished. Stdout (standard output) first followed by stderr (standard error).</p> <p>This takes in the order of 0.5ms CPU time per job and depends on the speed of your disk for larger output.</p> <p><b>--group</b> is the default.</p> <p>See also: <b>--line-buffer</b> <b>--ungroup</b> <b>--tag</b></p> </dd> 
<dt><b>--group-by</b> <i>val</i></dt> 
<dd>Group input by value. <p>Combined with <b>--pipe</b>/<b>--pipe-part</b> <b>--group-by</b> groups lines with the same value into a record.</p> <p>The value can be computed from the full line or from a single column.</p> <p><i>val</i> can be:</p> </dd>
</dl> <dl> 
<dt> column number</dt> 
<dd>Use the value in the column numbered.</dd> 
<dt> column name</dt> 
<dd>Treat the first line as a header and use the value in the column named. <p>(Not supported with <b>--pipe-part</b>).</p> </dd> 
<dt> perl expression</dt> 
<dd>Run the perl expression and use $_ as the value.</dd> 
<dt> column number perl expression</dt> 
<dd>Put the value of the column put in $_, run the perl expression, and use $_ as the value.</dd> 
<dt> column name perl expression</dt> 
<dd>Put the value of the column put in $_, run the perl expression, and use $_ as the value. <p>(Not supported with <b>--pipe-part</b>).</p> </dd>
</dl> <p>Example:</p>

<pre>  UserID, Consumption
  123,    1
  123,    2
  12-3,   1
  221,    3
  221,    1
  2/21,   5
</pre>
<p>If you want to group 123, 12-3, 221, and 2/21 into 4 records and pass one record at a time to <b>wc</b>:</p>

<pre>  tail -n +2 table.csv | \
    parallel --pipe --colsep , --group-by 1 -kN1 wc
</pre>
<p>Make GNU <b>parallel</b> treat the first line as a header:</p>

<pre>  cat table.csv | \
    parallel --pipe --colsep , --header : --group-by 1 -kN1 wc
</pre>
<p>Address column by column name:</p>

<pre>  cat table.csv | \
    parallel --pipe --colsep , --header : --group-by UserID -kN1 wc
</pre>
<p>If 12-3 and 123 are really the same UserID, remove non-digits in UserID when grouping:</p>

<pre>  cat table.csv | parallel --pipe --colsep , --header : \
    --group-by 'UserID s/\D//g' -kN1 wc
</pre>
<p>See also: SPREADING BLOCKS OF DATA <b>--pipe</b> <b>--pipe-part</b> <b>--bin</b> <b>--shard</b> <b>--round-robin</b></p> <dl> 
<dt><b>--help</b></dt> 
 
<dt><b>-h</b></dt> 
<dd>Print a summary of the options to GNU <b>parallel</b> and exit.</dd> 
<dt><b>--halt-on-error</b> <i>val</i></dt> 
 
<dt><b>--halt</b> <i>val</i></dt> 
<dd>When should GNU <b>parallel</b> terminate? <p>In some situations it makes no sense to run all jobs. GNU <b>parallel</b> should simply stop as soon as a condition is met.</p> <p><i>val</i> defaults to <b>never</b>, which runs all jobs no matter what.</p> <p><i>val</i> can also take on the form of <i>when</i>,<i>why</i>.</p> <p><i>when</i> can be 'now' which means kill all running jobs and halt immediately, or it can be 'soon' which means wait for all running jobs to complete, but start no new jobs.</p> <p><i>why</i> can be 'fail=X', 'fail=Y%', 'success=X', 'success=Y%', 'done=X', or 'done=Y%' where X is the number of jobs that has to fail, succeed, or be done before halting, and Y is the percentage of jobs that has to fail, succeed, or be done before halting.</p> <p>Example:</p> </dd>
</dl> <dl> 
<dt> --halt now,fail=1</dt> 
<dd>exit when a job has failed. Kill running jobs.</dd> 
<dt> --halt soon,fail=3</dt> 
<dd>exit when 3 jobs have failed, but wait for running jobs to complete.</dd> 
<dt> --halt soon,fail=3%</dt> 
<dd>exit when 3% of the jobs have failed, but wait for running jobs to complete.</dd> 
<dt> --halt now,success=1</dt> 
<dd>exit when a job has succeeded. Kill running jobs.</dd> 
<dt> --halt soon,success=3</dt> 
<dd>exit when 3 jobs have succeeded, but wait for running jobs to complete.</dd> 
<dt> --halt now,success=3%</dt> 
<dd>exit when 3% of the jobs have succeeded. Kill running jobs.</dd> 
<dt> --halt now,done=1</dt> 
<dd>exit when a job has finished. Kill running jobs.</dd> 
<dt> --halt soon,done=3</dt> 
<dd>exit when 3 jobs have finished, but wait for running jobs to complete.</dd> 
<dt> --halt now,done=3%</dt> 
<dd>exit when 3% of the jobs have finished. Kill running jobs.</dd>
</dl> <p>For backwards compatibility these also work:</p>
<dl> 
<dt>0</dt> 
<dd>never</dd> 
<dt>1</dt> 
<dd>soon,fail=1</dd> 
<dt>2</dt> 
<dd>now,fail=1</dd> 
<dt>-1</dt> 
<dd>soon,success=1</dd> 
<dt>-2</dt> 
<dd>now,success=1</dd> 
<dt>1-99%</dt> 
<dd>soon,fail=1-99%</dd>
</dl> 
<dl> 
<dt><b>--header</b> <i>regexp</i></dt> 
<dd>Use regexp as header. <p>For normal usage the matched header (typically the first line: <b>--header '.*\n'</b>) will be split using <b>--colsep</b> (which will default to '\t') and column names can be used as replacement variables: <b>{column name}</b>, <b>{column name/}</b>, <b>{column name//}</b>, <b>{column name/.}</b>, <b>{column name.}</b>, <b>{=column name perl expression</b> <b>=}</b>, ..</p> <p>For <b>--pipe</b> the matched header will be prepended to each output.</p> <p><b>--header :</b> is an alias for <b>--header '.*\n'</b>.</p> <p>If <i>regexp</i> is a number, it is a fixed number of lines.</p> <p><b>--header 0</b> is special: It will make replacement strings for files given with <b>--arg-file</b> or <b>::::</b>. It will make <b>{foo/bar}</b> for the file <b>foo/bar</b>.</p> <p>See also: <b>--colsep</b> <b>--pipe</b> <b>--pipe-part</b> <b>--arg-file</b></p> </dd> 
<dt><b>--hostgroups</b></dt> 
 
<dt><b>--hgrp</b></dt> 
<dd>Enable hostgroups on arguments. <p>If an argument contains '@' the string after '@' will be removed and treated as a list of hostgroups on which this job is allowed to run. If there is no <b>--sshlogin</b> with a corresponding group, the job will run on any hostgroup.</p> <p>Example:</p>  <pre>  parallel --hostgroups \
    --sshlogin @grp1/myserver1 -S @grp1+grp2/myserver2 \
    --sshlogin @grp3/myserver3 \
    echo ::: my_grp1_arg@grp1 arg_for_grp2@grp2 third@grp1+grp3
    </pre> <p><b>my_grp1_arg</b> may be run on either <b>myserver1</b> or <b>myserver2</b>, <b>third</b> may be run on either <b>myserver1</b> or <b>myserver3</b>, but <b>arg_for_grp2</b> will only be run on <b>myserver2</b>.</p> <p>See also: <b>--sshlogin</b> <b>$PARALLEL_HOSTGROUPS</b><b></b> <b></b><b>$PARALLEL_ARGHOSTGROUPS</b><b></b></p> </dd> 
<dt><b>-I</b> <i>replace-str</i></dt> 
<dd>Use the replacement string <i>replace-str</i> instead of <b>{}</b>. <p>See also: <b>{}</b></p> </dd> 
<dt><b>--replace</b> [<i>replace-str</i>]</dt> 
 
<dt><b>-i</b> [<i>replace-str</i>]</dt> 
<dd>This option is deprecated; use <b>-I</b> instead. <p>This option is a synonym for <b>-I</b><i>replace-str</i> if <i>replace-str</i> is specified, and for <b>-I {}</b> otherwise.</p> <p>See also: <b>{}</b></p> </dd> 
<dt><b>--joblog</b> <i>logfile</i></dt> 
 
<dt><b>--jl</b> <i>logfile</i></dt> 
<dd>Logfile for executed jobs. <p>Save a list of the executed jobs to <i>logfile</i> in the following TAB separated format: sequence number, sshlogin, start time as seconds since epoch, run time in seconds, bytes in files transferred, bytes in files returned, exit status, signal, and command run.</p> <p>For <b>--pipe</b> bytes transferred and bytes returned are number of input and output of bytes.</p> <p>If <b>logfile</b> is prepended with '+' log lines will be appended to the logfile.</p> <p>To convert the times into ISO-8601 strict do:</p>  <pre>  cat logfile | perl -a -F&quot;\t&quot; -ne \
    'chomp($F[2]=`date -d \@$F[2] +%FT%T`); print join(&quot;\t&quot;,@F)'
    </pre> <p>If the host is long, you can use <b>column -t</b> to pretty print it:</p>  <pre>  cat joblog | column -t
    </pre> <p>See also: <b>--resume</b> <b>--resume-failed</b></p> </dd> 
<dt><b>--jobs</b> <i>num</i></dt> 
 
<dt><b>-j</b> <i>num</i></dt> 
 
<dt><b>--max-procs</b> <i>num</i></dt> 
 
<dt><b>-P</b> <i>num</i></dt> 
<dd>Number of jobslots on each machine. <p>Run up to <i>num</i> jobs in parallel. Default is 100%.</p> </dd>
</dl> <dl> 
<dt><i>num</i></dt> 
<dd>Run up to <i>num</i> jobs in parallel.</dd> 
<dt>0</dt> 
<dd>Run as many as possible (this can take a while to determine). <p>Due to a bug <b>-j 0</b> will also evaluate replacement strings twice up to the number of joblots:</p>  <pre>  # This will not count from 1 but from number-of-jobslots
  seq 10000 | parallel -j0   echo '{= $_ = $foo++; =}' | head
  # This will count from 1
  seq 10000 | parallel -j100 echo '{= $_ = $foo++; =}' | head
    </pre> </dd> 
<dt><i>num</i>%</dt> 
<dd>Multiply the number of CPU threads by <i>num</i> percent. E.g. 100% means one job per CPU thread on each machine.</dd> 
<dt>+<i>num</i></dt> 
<dd>Add <i>num</i> to the number of CPU threads.</dd> 
<dt>-<i>num</i></dt> 
<dd>Subtract <i>num</i> from the number of CPU threads.</dd> 
<dt><i>expr</i></dt> 
<dd>Evaluate <i>expr</i>. E.g. '12/2' to get 6, '+25%' gives the same as '125%', or complex expressions like '+3*log(55)%' which means: multiply 3 by log(55), multiply that by the number of CPU threads and divide by 100, add this to the number of CPU threads. <p>An expression that evalutates to less that 1 is replaced with 1.</p> </dd> 
<dt><i>procfile</i></dt> 
<dd>Read parameter from file. <p>Use the content of <i>procfile</i> as parameter for <i>-j</i>. E.g. <i>procfile</i> could contain the string 100% or +2 or 10.</p> <p>If <i>procfile</i> is changed when a job completes, <i>procfile</i> is read again and the new number of jobs is computed. If the number is lower than before, running jobs will be allowed to finish but new jobs will not be started until the wanted number of jobs has been reached. This makes it possible to change the number of simultaneous running jobs while GNU <b>parallel</b> is running.</p> </dd>
</dl> <p>If the evaluated number is less than 1 then 1 will be used.</p>
<p>If <b>--semaphore</b> is set, the default is 1 thus making a mutex.</p>
<p>See also: <b>--use-cores-instead-of-threads</b> <b>--use-sockets-instead-of-threads</b></p> <dl> 
<dt><b>--keep-order</b></dt> 
 
<dt><b>-k</b></dt> 
<dd>Keep sequence of output same as the order of input. <p>Normally the output of a job will be printed as soon as the job completes. Try this to see the difference:</p>  <pre>  parallel -j4 sleep {}\; echo {} ::: 2 1 4 3
  parallel -j4 -k sleep {}\; echo {} ::: 2 1 4 3
    </pre> <p>If used with <b>--onall</b> or <b>--nonall</b> the output will grouped by sshlogin in sorted order.</p> <p><b>--keep-order</b> cannot keep the output order when used with <b>--pipe</b> <b>--round-robin</b>. Here it instead means, that the jobslots will get the same blocks as input in the same order in every run if the input is kept the same. Run each of these twice and compare:</p>  <pre>  seq 10000000 | parallel --pipe --round-robin 'sleep 0.$RANDOM; wc'
  seq 10000000 | parallel --pipe -k --round-robin 'sleep 0.$RANDOM; wc'
    </pre> <p><b>-k</b> only affects the order in which the output is printed - not the order in which jobs are run.</p> <p>See also: <b>--group</b> <b>--line-buffer</b></p> </dd> 
<dt><b>-L</b> <i>recsize</i></dt> 
<dd>When used with <b>--pipe</b>: Read records of <i>recsize</i>. <p>When used otherwise: Use at most <i>recsize</i> nonblank input lines per command line. Trailing blanks cause an input line to be logically continued on the next input line.</p> <p><b>-L 0</b> means read one line, but insert 0 arguments on the command line.</p> <p><i>recsize</i> can be postfixed with K, M, G, T, P, k, m, g, t, or p.</p> <p>Implies <b>-X</b> unless <b>-m</b>, <b>--xargs</b>, or <b>--pipe</b> is set.</p> <p>See also: UNIT PREFIX <b>-N</b> <b>--max-lines</b> <b>--block</b> <b>-X</b> <b>-m</b> <b>--xargs</b> <b>--pipe</b></p> </dd> 
<dt><b>--max-lines</b> [<i>recsize</i>]</dt> 
 
<dt><b>-l</b>[<i>recsize</i>]</dt> 
<dd>When used with <b>--pipe</b>: Read records of <i>recsize</i> lines. <p>When used otherwise: Synonym for the <b>-L</b> option. Unlike <b>-L</b>, the <i>recsize</i> argument is optional. If <i>recsize</i> is not specified, it defaults to one. The <b>-l</b> option is deprecated since the POSIX standard specifies <b>-L</b> instead.</p> <p><b>-l 0</b> is an alias for <b>-l 1</b>.</p> <p>Implies <b>-X</b> unless <b>-m</b>, <b>--xargs</b>, or <b>--pipe</b> is set.</p> <p>See also: UNIT PREFIX <b>-N</b> <b>--block</b> <b>-X</b> <b>-m</b> <b>--xargs</b> <b>--pipe</b></p> </dd> 
<dt><b>--limit</b> &quot;<i>command</i> <i>args</i>&quot;</dt> 
<dd>Dynamic job limit. <p>Before starting a new job run <i>command</i> with <i>args</i>. The exit value of <i>command</i> determines what GNU <b>parallel</b> will do:</p> </dd>
</dl> <dl> 
<dt>0</dt> 
<dd>Below limit. Start another job.</dd> 
<dt>1</dt> 
<dd>Over limit. Start no jobs.</dd> 
<dt>2</dt> 
<dd>Way over limit. Kill the youngest job.</dd>
</dl> <p>You can use any shell command. There are 3 predefined commands:</p>
<dl> 
<dt>&quot;io <i>n</i>&quot;</dt> 
<dd>Limit for I/O. The amount of disk I/O will be computed as a value 0-100, where 0 is no I/O and 100 is at least one disk is 100% saturated.</dd> 
<dt>&quot;load <i>n</i>&quot;</dt> 
<dd>Similar to <b>--load</b>.</dd> 
<dt>&quot;mem <i>n</i>&quot;</dt> 
<dd>Similar to <b>--memfree</b>.</dd>
</dl> <p>See also: <b>--memfree</b> <b>--load</b></p> <dl> 
<dt><b>--latest-line</b></dt> 
 
<dt><b>--ll</b></dt> 
<dd>Print the lastest line. Each job gets a single line that is updated with the lastest output from the job. <p>Example:</p>  <pre>  slow_seq() {
    seq &quot;$@&quot; |
      perl -ne '$|=1; for(split//){ print; select($a,$a,$a,0.03);}'
  }
  export -f slow_seq
  parallel --shuf -j99 --ll --tag --bar --color slow_seq {} ::: {1..300}
    </pre> <p>See also: <b>--line-buffer</b></p> </dd> 
<dt><b>--line-buffer</b></dt> 
 
<dt><b>--lb</b></dt> 
<dd>Buffer output on line basis. <p><b>--group</b> will keep the output together for a whole job. <b>--ungroup</b> allows output to mixup with half a line coming from one job and half a line coming from another job. <b>--line-buffer</b> fits between these two: GNU <b>parallel</b> will print a full line, but will allow for mixing lines of different jobs.</p> <p><b>--line-buffer</b> takes more CPU power than both <b>--group</b> and <b>--ungroup</b>, but can be much faster than <b>--group</b> if the CPU is not the limiting factor.</p> <p>Normally <b>--line-buffer</b> does not buffer on disk, and can thus process an infinite amount of data, but it will buffer on disk when combined with: <b>--keep-order</b>, <b>--results</b>, <b>--compress</b>, and <b>--files</b>. This will make it as slow as <b>--group</b> and will limit output to the available disk space.</p> <p>With <b>--keep-order</b> <b>--line-buffer</b> will output lines from the first job continuously while it is running, then lines from the second job while that is running. It will buffer full lines, but jobs will not mix. Compare:</p>  <pre>  parallel -j0 'echo [{};sleep {};echo {}]' ::: 1 3 2 4
  parallel -j0 --lb 'echo [{};sleep {};echo {}]' ::: 1 3 2 4
  parallel -j0 -k --lb 'echo [{};sleep {};echo {}]' ::: 1 3 2 4
    </pre> <p>See also: <b>--group</b> <b>--ungroup</b> <b>--keep-order</b> <b>--tag</b></p> </dd> 
<dt><b>--link</b></dt> 
 
<dt><b>--xapply</b></dt> 
<dd>Link input sources. <p>Read multiple input sources like the command <b>xapply</b>. If multiple input sources are given, one argument will be read from each of the input sources. The arguments can be accessed in the command as <b>{1}</b> .. <b>{</b><i>n</i><b>}</b>, so <b>{1}</b> will be a line from the first input source, and <b>{6}</b> will refer to the line with the same line number from the 6th input source.</p> <p>Compare these two:</p>  <pre>  parallel echo {1} {2} ::: 1 2 3 ::: a b c
  parallel --link echo {1} {2} ::: 1 2 3 ::: a b c
    </pre> <p>Arguments will be recycled if one input source has more arguments than the others:</p>  <pre>  parallel --link echo {1} {2} {3} \
    ::: 1 2 ::: I II III ::: a b c d e f g
    </pre> <p>See also: <b>--header</b> <b>:::+</b> <b>::::+</b></p> </dd> 
<dt><b>--load</b> <i>max-load</i></dt> 
<dd>Only start jobs if load is less than max-load. <p>Do not start new jobs on a given computer unless the number of running processes on the computer is less than <i>max-load</i>. <i>max-load</i> uses the same syntax as <b>--jobs</b>, so <i>100%</i> for one per CPU is a valid setting. Only difference is 0 which is interpreted as 0.01.</p> <p>See also: <b>--limit</b> <b>--jobs</b></p> </dd> 
<dt><b>--controlmaster</b></dt> 
 
<dt><b>-M</b></dt> 
<dd>Use ssh's ControlMaster to make ssh connections faster. <p>Useful if jobs run remote and are very fast to run. This is disabled for sshlogins that specify their own ssh command.</p> <p>See also: <b>--ssh</b> <b>--sshlogin</b></p> </dd> 
<dt><b>-m</b></dt> 
<dd>Multiple arguments. <p>Insert as many arguments as the command line length permits. If multiple jobs are being run in parallel: distribute the arguments evenly among the jobs. Use <b>-j1</b> or <b>--xargs</b> to avoid this.</p> <p>If <b>{}</b> is not used the arguments will be appended to the line. If <b>{}</b> is used multiple times each <b>{}</b> will be replaced with all the arguments.</p> <p>Support for <b>-m</b> with <b>--sshlogin</b> is limited and may fail.</p> <p>If in doubt use <b>-X</b> as that will most likely do what is needed.</p> <p>See also: <b>-X</b> <b>--xargs</b></p> </dd> 
<dt><b>--memfree</b> <i>size</i></dt> 
<dd>Minimum memory free when starting another job. <p>The <i>size</i> can be postfixed with K, M, G, T, P, k, m, g, t, or p.</p> <p>If the jobs take up very different amount of RAM, GNU <b>parallel</b> will only start as many as there is memory for. If less than <i>size</i> bytes are free, no more jobs will be started. If less than 50% <i>size</i> bytes are free, the youngest job will be killed (as per <b>--term-seq</b>), and put back on the queue to be run later.</p> <p><b>--retries</b> must be set to determine how many times GNU <b>parallel</b> should retry a given job.</p> <p>See also: UNIT PREFIX <b>--term-seq</b> <b>--retries</b> <b>--memsuspend</b></p> </dd> 
<dt><b>--memsuspend</b> <i>size</i></dt> 
<dd>Suspend jobs when there is less memory available. <p>If the available memory falls below 2 * <i>size</i>, GNU <b>parallel</b> will suspend some of the running jobs. If the available memory falls below <i>size</i>, only one job will be running.</p> <p>If a single job fits in the given size, all jobs will complete without running out of memory. If you have swap available, you can usually lower <i>size</i> to around half the size of a single job - with the slight risk of swapping a little.</p> <p>Jobs will be resumed when more RAM is available - typically when the oldest job completes.</p> <p><b>--memsuspend</b> only works on local jobs because there is no obvious way to suspend remote jobs.</p> <p><i>size</i> can be postfixed with K, M, G, T, P, k, m, g, t, or p.</p> <p>See also: UNIT PREFIX <b>--memfree</b></p> </dd> 
<dt><b>--minversion</b> <i>version</i></dt> 
<dd>Print the version GNU <b>parallel</b> and exit. <p>If the current version of GNU <b>parallel</b> is less than <i>version</i> the exit code is 255. Otherwise it is 0.</p> <p>This is useful for scripts that depend on features only available from a certain version of GNU <b>parallel</b>:</p>  <pre>   parallel --minversion 20170422 &amp;&amp;
     echo halt done=50% supported from version 20170422 &amp;&amp;
     parallel --halt now,done=50% echo ::: {1..100}
    </pre> <p>See also: <b>--version</b></p> </dd> 
<dt><b>--max-args</b> <i>max-args</i></dt> 
 
<dt><b>-n</b> <i>max-args</i></dt> 
<dd>Use at most <i>max-args</i> arguments per command line. <p>Fewer than <i>max-args</i> arguments will be used if the size (see the <b>-s</b> option) is exceeded, unless the <b>-x</b> option is given, in which case GNU <b>parallel</b> will exit.</p> <p><b>-n 0</b> means read one argument, but insert 0 arguments on the command line.</p> <p><i>max-args</i> can be postfixed with K, M, G, T, P, k, m, g, t, or p (see UNIT PREFIX).</p> <p>Implies <b>-X</b> unless <b>-m</b> is set.</p> <p>See also: <b>-X</b> <b>-m</b> <b>--xargs</b> <b>--max-replace-args</b></p> </dd> 
<dt><b>--max-replace-args</b> <i>max-args</i></dt> 
 
<dt><b>-N</b> <i>max-args</i></dt> 
<dd>Use at most <i>max-args</i> arguments per command line. <p>Like <b>-n</b> but also makes replacement strings <b>{1}</b> .. <b>{</b><i>max-args</i><b>}</b> that represents argument 1 .. <i>max-args</i>. If too few args the <b>{</b><i>n</i><b>}</b> will be empty.</p> <p><b>-N 0</b> means read one argument, but insert 0 arguments on the command line.</p> <p>This will set the owner of the homedir to the user:</p>  <pre>  tr ':' '\n' &lt; /etc/passwd | parallel -N7 chown {1} {6}
    </pre> <p>Implies <b>-X</b> unless <b>-m</b> or <b>--pipe</b> is set.</p> <p><i>max-args</i> can be postfixed with K, M, G, T, P, k, m, g, t, or p.</p> <p>When used with <b>--pipe</b> <b>-N</b> is the number of records to read. This is somewhat slower than <b>--block</b>.</p> <p>See also: UNIT PREFIX <b>--pipe</b> <b>--block</b> <b>-m</b> <b>-X</b> <b>--max-args</b></p> </dd> 
<dt><b>--nonall</b></dt> 
<dd><b>--onall</b> with no arguments. <p>Run the command on all computers given with <b>--sshlogin</b> but take no arguments. GNU <b>parallel</b> will log into <b>--jobs</b> number of computers in parallel and run the job on the computer. <b>-j</b> adjusts how many computers to log into in parallel.</p> <p>This is useful for running the same command (e.g. uptime) on a list of servers.</p> <p>See also: <b>--onall</b> <b>--sshlogin</b></p> </dd> 
<dt><b>--onall</b></dt> 
<dd>Run all the jobs on all computers given with <b>--sshlogin</b>. <p>GNU <b>parallel</b> will log into <b>--jobs</b> number of computers in parallel and run one job at a time on the computer. The order of the jobs will not be changed, but some computers may finish before others.</p> <p>When using <b>--group</b> the output will be grouped by each server, so all the output from one server will be grouped together.</p> <p><b>--joblog</b> will contain an entry for each job on each server, so there will be several job sequence 1.</p> <p>See also: <b>--nonall</b> <b>--sshlogin</b></p> </dd> 
<dt><b>--open-tty</b></dt> 
 
<dt><b>-o</b></dt> 
<dd>Open terminal tty. <p>Similar to <b>--tty</b> but does not set <b>--jobs</b> or <b>--ungroup</b>.</p> <p>See also: <b>--tty</b></p> </dd> 
<dt><b>--output-as-files</b></dt> 
 
<dt><b>--outputasfiles</b></dt> 
 
<dt><b>--files</b></dt> 
 
<dt><b>--files0</b></dt> 
<dd>Save output to files. <p>Instead of printing the output to stdout (standard output) the output of each job is saved in a file and the filename is then printed.</p> <p><b>--files0</b> uses NUL (\0) instead of newline (\n) as separator.</p> <p>See also: <b>--results</b></p> </dd> 
<dt><b>--pipe</b></dt> 
 
<dt><b>--spreadstdin</b></dt> 
<dd>Spread input to jobs on stdin (standard input). <p>Read a block of data from stdin (standard input) and give one block of data as input to one job.</p> <p>The block size is determined by <b>--block</b> (default: 1M).</p> <p>Except for the first and last record GNU <b>parallel</b> only passes full records to the job. The strings <b>--recstart</b> and <b>--recend</b> determine where a record starts and ends: The border between two records is defined as <b>--recend</b> immediately followed by <b>--recstart</b>. GNU <b>parallel</b> splits exactly after <b>--recend</b> and before <b>--recstart</b>. The block will have the last partial record removed before the block is passed on to the job. The partial record will be prepended to next block.</p> <p>You can limit the number of records to be passed with <b>-N</b>, and set the record size with <b>-L</b>.</p> <p><b>--pipe</b> maxes out at around 1 GB/s input, and 100 MB/s output. If performance is important use <b>--pipe-part</b>.</p> <p><b>--fifo</b> and <b>--cat</b> will give stdin (standard input) on a fifo or a temporary file.</p> <p>If data is arriving slowly, you can use <b>--block-timeout</b> to finish reading a block early.</p> <p>The data can be spread between the jobs in specific ways using <b>--round-robin</b>, <b>--bin</b>, <b>--shard</b>, <b>--group-by</b>. See the section: SPREADING BLOCKS OF DATA</p> <p>See also: <b>--block</b> <b>--block-timeout</b> <b>--recstart</b> <b>--recend</b> <b>--fifo</b> <b>--cat</b> <b>--pipe-part</b> <b>-N</b> <b>-L</b> <b>--round-robin</b></p> </dd> 
<dt><b>--pipe-part</b></dt> 
<dd>Pipe parts of a physical file. <p><b>--pipe-part</b> works similar to <b>--pipe</b>, but is much faster. 5 GB/s can easily be delivered.</p> <p><b>--pipe-part</b> has a few limitations:</p> </dd>
</dl> <ul> <li>The file must be a normal file or a block device (technically it must be seekable) and must be given using <b>--arg-file</b> or <b>::::</b>. The file cannot be a pipe, a fifo, or a stream as they are not seekable. <p>If using a block device with lot of NUL bytes, remember to set <b>--recend ''</b>.</p> </li> <li>Record counting (<b>-N</b>) and line counting (<b>-L</b>/<b>-l</b>) do not work. Instead use <b>--recstart</b> and <b>--recend</b> to determine where records end.</li>
</ul> <p>See also: <b>--pipe</b> <b>--recstart</b> <b>--recend</b> <b>--arg-file</b> <b>::::</b></p> <dl> 
<dt><b>--plain</b></dt> 
<dd>Ignore <b>--profile</b>, $PARALLEL, and ~/.parallel/config. <p>Ignore any <b>--profile</b>, $PARALLEL, and ~/.parallel/config to get full control on the command line (used by GNU <b>parallel</b> internally when called with <b>--sshlogin</b>).</p> <p>See also: <b>--profile</b></p> </dd> 
<dt><b>--plus</b></dt> 
<dd>Add more replacement strings. <p>Activate additional replacement strings: {+/} {+.} {+..} {+...} {..} {...} {/..} {/...} {##}. The idea being that '{+foo}' matches the opposite of '{foo}' so that:</p> <p>{} = {+/}/{/} = {.}.{+.} = {+/}/{/.}.{+.} = {..}.{+..} = {+/}/{/..}.{+..} = {...}.{+...} = {+/}/{/...}.{+...}</p> <p><b>{##}</b> is the total number of jobs to be run. It is incompatible with <b>-X</b>/<b>-m</b>/<b>--xargs</b>.</p> <p><b>{0%}</b> zero-padded jobslot.</p> <p><b>{0#}</b> zero-padded sequence number.</p> <p><b>{slot-1}</b> jobslot - 1 (i.e. counting from 0). -1 can be any perl expression: {slot**2-1} = slot*slot-1.</p> <p><b>{seq-1}</b> sequence number - 1 (i.e. counting from 0). -1 can be any perl expression.</p> <p><b>{choose_k}</b> is inspired by n choose k: Given a list of n elements, choose k. k is the number of input sources and n is the number of arguments in an input source. The content of the input sources must be the same and the arguments must be unique.</p> <p><b>{uniq}</b> skips jobs where values from two input sources are the same.</p> <p>Shorthands for variables:</p>  <pre>  {slot}         $PARALLEL_JOBSLOT (see {%})
  {sshlogin}     $PARALLEL_SSHLOGIN
  {host}         $PARALLEL_SSHHOST
  {agrp}         $PARALLEL_ARGHOSTGROUPS
  {hgrp}         $PARALLEL_HOSTGROUPS
    </pre> <p>The following dynamic replacement strings are also activated. They are inspired by bash's parameter expansion:</p>  <pre>  {:-str}        str if the value is empty
  {:num}         remove the first num characters
  {:pos:len}     substring from position pos length len
  {#regexp}      remove prefix regexp (non-greedy)
  {##regexp}     remove prefix regexp (greedy)
  {%regexp}      remove postfix regexp (non-greedy)
  {%%regexp}     remove postfix regexp (greedy)
  {/regexp/str}  replace one regexp with str
  {//regexp/str} replace every regexp with str
  {^str}         uppercase str if found at the start
  {^^str}        uppercase str
  {,str}         lowercase str if found at the start
  {,,str}        lowercase str
    </pre> <p>See also: <b>--rpl</b> <b>{}</b></p> </dd> 
<dt><b>--process-slot-var</b> <i>varname</i></dt> 
<dd>Set the environment variable <i>varname</i> to the jobslot number-1.  <pre>  seq 10 | parallel --process-slot-var=name echo '$name' {}
    </pre> </dd> 
<dt><b>--progress</b></dt> 
<dd>Show progress of computations. <p>List the computers involved in the task with number of CPUs detected and the max number of jobs to run. After that show progress for each computer: number of running jobs, number of completed jobs, and percentage of all jobs done by this computer. The percentage will only be available after all jobs have been scheduled as GNU <b>parallel</b> only read the next job when ready to schedule it - this is to avoid wasting time and memory by reading everything at startup.</p> <p>By sending GNU <b>parallel</b> SIGUSR2 you can toggle turning on/off <b>--progress</b> on a running GNU <b>parallel</b> process.</p> <p>See also: <b>--eta</b> <b>--bar</b></p> </dd> 
<dt><b>--max-line-length-allowed</b></dt> 
<dd>Print maximal command line length. <p>Print the maximal number of characters allowed on the command line and exit (used by GNU <b>parallel</b> itself to determine the line length on remote computers).</p> <p>See also: <b>--show-limits</b></p> </dd> 
<dt><b>--number-of-cpus</b> (obsolete)</dt> 
<dd>Print the number of physical CPU cores and exit.</dd> 
<dt><b>--number-of-cores</b></dt> 
<dd>Print the number of physical CPU cores and exit (used by GNU <b>parallel</b> itself to determine the number of physical CPU cores on remote computers). <p>See also: <b>--number-of-sockets</b> <b>--number-of-threads</b> <b>--use-cores-instead-of-threads</b> <b>--jobs</b></p> </dd> 
<dt><b>--number-of-sockets</b></dt> 
<dd>Print the number of filled CPU sockets and exit (used by GNU <b>parallel</b> itself to determine the number of filled CPU sockets on remote computers). <p>See also: <b>--number-of-cores</b> <b>--number-of-threads</b> <b>--use-sockets-instead-of-threads</b> <b>--jobs</b></p> </dd> 
<dt><b>--number-of-threads</b></dt> 
<dd>Print the number of hyperthreaded CPU cores and exit (used by GNU <b>parallel</b> itself to determine the number of hyperthreaded CPU cores on remote computers). <p>See also: <b>--number-of-cores</b> <b>--number-of-sockets</b> <b>--jobs</b></p> </dd> 
<dt><b>--no-keep-order</b></dt> 
<dd>Overrides an earlier <b>--keep-order</b> (e.g. if set in <b>~/.parallel/config</b>).</dd> 
<dt><b>--nice</b> <i>niceness</i></dt> 
<dd>Run the command at this niceness. <p>By default GNU <b>parallel</b> will run jobs at the same nice level as GNU <b>parallel</b> is started - both on the local machine and remote servers, so you are unlikely to ever use this option.</p> <p>Setting <b>--nice</b> will override this nice level. If the nice level is smaller than the current nice level, it will only affect remote jobs (e.g. if current level is 10 then <b>--nice 5</b> will cause local jobs to be run at level 10, but remote jobs run at nice level 5).</p> </dd> 
<dt><b>--interactive</b></dt> 
 
<dt><b>-p</b></dt> 
<dd>Ask user before running a job. <p>Prompt the user about whether to run each command line and read a line from the terminal. Only run the command line if the response starts with 'y' or 'Y'. Implies <b>-t</b>.</p> </dd> 
<dt><b>--_parset</b> <i>type</i>,<i>varname</i></dt> 
<dd>Used internally by <b>parset</b>. <p>Generate shell code to be eval'ed which will set the variable(s) <i>varname</i>. <i>type</i> can be 'assoc' for associative array or 'var' for normal variables.</p> <p>The only supported use is as part of <b>parset</b>.</p> </dd> 
<dt><b>--parens</b> <i>parensstring</i></dt> 
<dd>Use <i>parensstring</i> instead of <b>{==}</b>. <p>Define start and end parenthesis for <b>{=perl expression=}</b>. The left and the right parenthesis can be multiple characters and are assumed to be the same length. The default is <b>{==}</b> giving <b>{=</b> as the start parenthesis and <b>=}</b> as the end parenthesis.</p> <p>Another useful setting is <b>,,,,</b> which would make both parenthesis <b>,,</b>:</p>  <pre>  parallel --parens ,,,, echo foo is ,,s/I/O/g,, ::: FII
    </pre> <p>See also: <b>--rpl</b> <b>{=</b><i>perl expression</i><b>=}</b></p> </dd> 
<dt><b>--profile</b> <i>profilename</i></dt> 
 
<dt><b>-J</b> <i>profilename</i></dt> 
<dd>Use profile <i>profilename</i> for options. <p>This is useful if you want to have multiple profiles. You could have one profile for running jobs in parallel on the local computer and a different profile for running jobs on remote computers.</p> <p><i>profilename</i> corresponds to the file ~/.parallel/<i>profilename</i>.</p> <p>You can give multiple profiles by repeating <b>--profile</b>. If parts of the profiles conflict, the later ones will be used.</p> <p>Default: ~/.parallel/config</p> <p>See also: PROFILE FILES</p> </dd> 
<dt><b>--quote</b></dt> 
 
<dt><b>-q</b></dt> 
<dd>Quote <i>command</i>. <p>If your command contains special characters that should not be interpreted by the shell (e.g. ; \ | *), use <b>--quote</b> to escape these. The command must be a simple command (see <b>man bash</b>) without redirections and without variable assignments.</p> <p>Most people will not need this. Quoting is disabled by default.</p> <p>See also: QUOTING <i>command</i> <b>--shell-quote</b> <b>uq()</b> <b>Q()</b></p> </dd> 
<dt><b>--no-run-if-empty</b></dt> 
 
<dt><b>-r</b></dt> 
<dd>Do not run empty input. <p>If the stdin (standard input) only contains whitespace, do not run the command.</p> <p>If used with <b>--pipe</b> this is slow.</p> <p>See also: <i>command</i> <b>--pipe</b> <b>--interactive</b></p> </dd> 
<dt><b>--noswap</b></dt> 
<dd>Do not start job is computer is swapping. <p>Do not start new jobs on a given computer if there is both swap-in and swap-out activity.</p> <p>The swap activity is only sampled every 10 seconds as the sampling takes 1 second to do.</p> <p>Swap activity is computed as (swap-in)*(swap-out) which in practice is a good value: swapping out is not a problem, swapping in is not a problem, but both swapping in and out usually indicates a problem.</p> <p><b>--memfree</b> and <b>--memsuspend</b> may give better results, so try using those first.</p> <p>See also: <b>--memfree</b> <b>--memsuspend</b></p> </dd> 
<dt><b>--record-env</b></dt> 
<dd>Record exported environment. <p>Record current exported environment variables in <b>~/.parallel/ignored_vars</b>. This will ignore variables currently set when using <b>--env _</b>. So you should set the variables/fuctions, you want to use <i>after</i> running <b>--record-env</b>.</p> <p>See also: <b>--env</b> <b>--session</b> <b>env_parallel</b></p> </dd> 
<dt><b>--recstart</b> <i>startstring</i></dt> 
 
<dt><b>--recend</b> <i>endstring</i></dt> 
<dd>Split record between <i>endstring</i> and <i>startstring</i>. <p>If <b>--recstart</b> is given <i>startstring</i> will be used to split at record start.</p> <p>If <b>--recend</b> is given <i>endstring</i> will be used to split at record end.</p> <p>If both <b>--recstart</b> and <b>--recend</b> are given the combined string <i>endstring</i><i>startstring</i> will have to match to find a split position. This is useful if either <i>startstring</i> or <i>endstring</i> match in the middle of a record.</p> <p>If neither <b>--recstart</b> nor <b>--recend</b> are given, then <b>--recend</b> defaults to '\n'. To have no record separator (e.g. for binary files) use <b>--recend &quot;&quot;</b>.</p> <p><b>--recstart</b> and <b>--recend</b> are used with <b>--pipe</b>.</p> <p>Use <b>--regexp</b> to interpret <b>--recstart</b> and <b>--recend</b> as regular expressions. This is slow, however.</p> <p>Use <b>--remove-rec-sep</b> to remove <b>--recstart</b> and <b>--recend</b> before passing the block to the job.</p> <p>See also: <b>--pipe</b> <b>--regexp</b> <b>--remove-rec-sep</b></p> </dd> 
<dt><b>--regexp</b></dt> 
<dd>Use <b>--regexp</b> to interpret <b>--recstart</b> and <b>--recend</b> as regular expressions. This is slow, however. <p>See also: <b>--pipe</b> <b>--regexp</b> <b>--remove-rec-sep</b> <b>--recstart</b> <b>--recend</b></p> </dd> 
<dt><b>--remove-rec-sep</b></dt> 
 
<dt><b>--removerecsep</b></dt> 
 
<dt><b>--rrs</b></dt> 
<dd>Remove record separator. <p>Remove the text matched by <b>--recstart</b> and <b>--recend</b> before piping it to the command.</p> <p>Only used with <b>--pipe</b>/<b>--pipe-part</b>.</p> <p>See also: <b>--pipe</b> <b>--regexp</b> <b>--pipe-part</b> <b>--recstart</b> <b>--recend</b></p> </dd> 
<dt><b>--results</b> <i>name</i></dt> 
 
<dt><b>--res</b> <i>name</i></dt> 
<dd>Save the output into files. <p><b>Simple string output dir</b></p> <p>If <i>name</i> does not contain replacement strings and does not end in <b>.csv/.tsv</b>, the output will be stored in a directory tree rooted at <i>name</i>. Within this directory tree, each command will result in three files: <i>name</i>/&lt;ARGS&gt;/stdout and <i>name</i>/&lt;ARGS&gt;/stderr, <i>name</i>/&lt;ARGS&gt;/seq, where &lt;ARGS&gt; is a sequence of directories representing the header of the input source (if using <b>--header :</b>) or the number of the input source and corresponding values.</p> <p>E.g:</p>  <pre>  parallel --header : --results foo echo {a} {b} \
    ::: a I II ::: b III IIII
    </pre> <p>will generate the files:</p>  <pre>  foo/a/II/b/III/seq
  foo/a/II/b/III/stderr
  foo/a/II/b/III/stdout
  foo/a/II/b/IIII/seq
  foo/a/II/b/IIII/stderr
  foo/a/II/b/IIII/stdout
  foo/a/I/b/III/seq
  foo/a/I/b/III/stderr
  foo/a/I/b/III/stdout
  foo/a/I/b/IIII/seq
  foo/a/I/b/IIII/stderr
  foo/a/I/b/IIII/stdout
    </pre> <p>and</p>  <pre>  parallel --results foo echo {1} {2} ::: I II ::: III IIII
    </pre> <p>will generate the files:</p>  <pre>  foo/1/II/2/III/seq
  foo/1/II/2/III/stderr
  foo/1/II/2/III/stdout
  foo/1/II/2/IIII/seq
  foo/1/II/2/IIII/stderr
  foo/1/II/2/IIII/stdout
  foo/1/I/2/III/seq
  foo/1/I/2/III/stderr
  foo/1/I/2/III/stdout
  foo/1/I/2/IIII/seq
  foo/1/I/2/IIII/stderr
  foo/1/I/2/IIII/stdout
    </pre> <p><b>CSV file output</b></p> <p>If <i>name</i> ends in <b>.csv</b>/<b>.tsv</b> the output will be a CSV-file named <i>name</i>.</p> <p><b>.csv</b> gives a comma separated value file. <b>.tsv</b> gives a TAB separated value file.</p> <p><b>-.csv</b>/<b>-.tsv</b> are special: It will give the file on stdout (standard output).</p> <p><b>JSON file output</b></p> <p>If <i>name</i> ends in <b>.json</b> the output will be a JSON-file named <i>name</i>.</p> <p><b>-.json</b> is special: It will give the file on stdout (standard output).</p> <p><b>Replacement string output file</b></p> <p>If <i>name</i> contains a replacement string and the replaced result does not end in /, then the standard output will be stored in a file named by this result. Standard error will be stored in the same file name with '.err' added, and the sequence number will be stored in the same file name with '.seq' added.</p> <p>E.g.</p>  <pre>  parallel --results my_{} echo ::: foo bar baz
    </pre> <p>will generate the files:</p>  <pre>  my_bar
  my_bar.err
  my_bar.seq
  my_baz
  my_baz.err
  my_baz.seq
  my_foo
  my_foo.err
  my_foo.seq
    </pre> <p><b>Replacement string output dir</b></p> <p>If <i>name</i> contains a replacement string and the replaced result ends in /, then output files will be stored in the resulting dir.</p> <p>E.g.</p>  <pre>  parallel --results my_{}/ echo ::: foo bar baz
    </pre> <p>will generate the files:</p>  <pre>  my_bar/seq
  my_bar/stderr
  my_bar/stdout
  my_baz/seq
  my_baz/stderr
  my_baz/stdout
  my_foo/seq
  my_foo/stderr
  my_foo/stdout
    </pre> <p>See also: <b>--output-as-files</b> <b>--tag</b> <b>--header</b> <b>--joblog</b></p> </dd> 
<dt><b>--resume</b></dt> 
<dd>Resumes from the last unfinished job. <p>By reading <b>--joblog</b> or the <b>--results</b> dir GNU <b>parallel</b> will figure out the last unfinished job and continue from there. As GNU <b>parallel</b> only looks at the sequence numbers in <b>--joblog</b> then the input, the command, and <b>--joblog</b> all have to remain unchanged; otherwise GNU <b>parallel</b> may run wrong commands.</p> <p>See also: <b>--joblog</b> <b>--results</b> <b>--resume-failed</b> <b>--retries</b></p> </dd> 
<dt><b>--resume-failed</b></dt> 
<dd>Retry all failed and resume from the last unfinished job. <p>By reading <b>--joblog</b> GNU <b>parallel</b> will figure out the failed jobs and run those again. After that it will resume last unfinished job and continue from there. As GNU <b>parallel</b> only looks at the sequence numbers in <b>--joblog</b> then the input, the command, and <b>--joblog</b> all have to remain unchanged; otherwise GNU <b>parallel</b> may run wrong commands.</p> <p>See also: <b>--joblog</b> <b>--resume</b> <b>--retry-failed</b> <b>--retries</b></p> </dd> 
<dt><b>--retry-failed</b></dt> 
<dd>Retry all failed jobs in joblog. <p>By reading <b>--joblog</b> GNU <b>parallel</b> will figure out the failed jobs and run those again.</p> <p><b>--retry-failed</b> ignores the command and arguments on the command line: It only looks at the joblog.</p> <p><b>Differences between --resume, --resume-failed, --retry-failed</b></p> <p>In this example <b>exit {= </b><b>$_</b><b>%=2 =}</b> will cause every other job to fail.</p>  <pre>  timeout -k 1 4 parallel --joblog log -j10 \
    'sleep {}; exit {= $_%=2 =}' ::: {10..1}
    </pre> <p>4 jobs completed. 2 failed:</p>  <pre>  Seq   [...]   Exitval Signal  Command
  10    [...]   1       0       sleep 1; exit 1
  9     [...]   0       0       sleep 2; exit 0
  8     [...]   1       0       sleep 3; exit 1
  7     [...]   0       0       sleep 4; exit 0
    </pre> <p><b>--resume</b> does not care about the Exitval, but only looks at Seq. If the Seq is run, it will not be run again. So if needed, you can change the command for the seqs not run yet:</p>  <pre>  parallel --resume --joblog log -j10 \
    'sleep .{}; exit {= $_%=2 =}' ::: {10..1}
  Seq   [...]   Exitval Signal  Command
  [... as above ...]
  1     [...]   0       0       sleep .10; exit 0
  6     [...]   1       0       sleep .5; exit 1
  5     [...]   0       0       sleep .6; exit 0
  4     [...]   1       0       sleep .7; exit 1
  3     [...]   0       0       sleep .8; exit 0
  2     [...]   1       0       sleep .9; exit 1
    </pre> <p><b>--resume-failed</b> cares about the Exitval, but also only looks at Seq to figure out which commands to run. Again this means you can change the command, but not the arguments. It will run the failed seqs and the seqs not yet run:</p>  <pre>  parallel --resume-failed --joblog log -j10 \
    'echo {};sleep .{}; exit {= $_%=3 =}' ::: {10..1}
  Seq   [...]   Exitval Signal  Command
  [... as above ...]
  10    [...]   1       0       echo 1;sleep .1; exit 1
  8     [...]   0       0       echo 3;sleep .3; exit 0
  6     [...]   2       0       echo 5;sleep .5; exit 2
  4     [...]   1       0       echo 7;sleep .7; exit 1
  2     [...]   0       0       echo 9;sleep .9; exit 0
    </pre> <p><b>--retry-failed</b> cares about the Exitval, but takes the command from the joblog. It ignores any arguments or commands given on the command line:</p>  <pre>  parallel --retry-failed --joblog log -j10 this part is ignored
  Seq   [...]   Exitval Signal  Command
  [... as above ...]
  10    [...]   1       0       echo 1;sleep .1; exit 1
  6     [...]   2       0       echo 5;sleep .5; exit 2
  4     [...]   1       0       echo 7;sleep .7; exit 1
    </pre> <p>See also: <b>--joblog</b> <b>--resume</b> <b>--resume-failed</b> <b>--retries</b></p> </dd> 
<dt><b>--retries</b> <i>n</i></dt> 
<dd>Try failing jobs <i>n</i> times. <p>If a job fails, retry it on another computer on which it has not failed. Do this <i>n</i> times. If there are fewer than <i>n</i> computers in <b>--sshlogin</b> GNU <b>parallel</b> will re-use all the computers. This is useful if some jobs fail for no apparent reason (such as network failure).</p> <p><i>n</i>=0 means infinite.</p> <p>See also: <b>--term-seq</b> <b>--sshlogin</b></p> </dd> 
<dt><b>--return</b> <i>filename</i></dt> 
<dd>Transfer files from remote computers. <p><b>--return</b> is used with <b>--sshlogin</b> when the arguments are files on the remote computers. When processing is done the file <i>filename</i> will be transferred from the remote computer using <b>rsync</b> and will be put relative to the default login dir. E.g.</p>  <pre>  echo foo/bar.txt | parallel --return {.}.out \
    --sshlogin server.example.com touch {.}.out
    </pre> <p>This will transfer the file <i>$HOME</i><i>/foo/bar.out</i> from the computer <i>server.example.com</i> to the file <i>foo/bar.out</i> after running <b>touch foo/bar.out</b> on <i>server.example.com</i>.</p>  <pre>  parallel -S server --trc out/./{}.out touch {}.out ::: in/file
    </pre> <p>This will transfer the file <i>in/file.out</i> from the computer <i>server.example.com</i> to the files <i>out/in/file.out</i> after running <b>touch in/file.out</b> on <i>server</i>.</p>  <pre>  echo /tmp/foo/bar.txt | parallel --return {.}.out \
    --sshlogin server.example.com touch {.}.out
    </pre> <p>This will transfer the file <i>/tmp/foo/bar.out</i> from the computer <i>server.example.com</i> to the file <i>/tmp/foo/bar.out</i> after running <b>touch /tmp/foo/bar.out</b> on <i>server.example.com</i>.</p> <p>Multiple files can be transferred by repeating the option multiple times:</p>  <pre>  echo /tmp/foo/bar.txt | parallel \
    --sshlogin server.example.com \
    --return {.}.out --return {.}.out2 touch {.}.out {.}.out2
    </pre> <p><b>--return</b> is ignored when used with <b>--sshlogin :</b> or when not used with <b>--sshlogin</b>.</p> <p>For details on transferring see <b>--transferfile</b>.</p> <p>See also: <b>--transfer</b> <b>--transferfile</b> <b>--sshlogin</b> <b>--cleanup</b> <b>--workdir</b></p> </dd> 
<dt><b>--round-robin</b></dt> 
 
<dt><b>--round</b></dt> 
<dd>Distribute chunks of standard input in a round robin fashion. <p>Normally <b>--pipe</b> will give a single block to each instance of the command. With <b>--round-robin</b> all blocks will at random be written to commands already running. This is useful if the command takes a long time to initialize.</p> <p>With <b>--keep-order</b> and <b>--round-robin</b> the jobslots will get the same blocks as input in the same order in every run if the input is kept the same. See details under <b>--keep-order</b>.</p> <p><b>--round-robin</b> implies <b>--pipe</b>, except if <b>--pipe-part</b> is given.</p> <p>See the section: SPREADING BLOCKS OF DATA.</p> <p>See also: <b>--bin</b> <b>--group-by</b> <b>--shard</b></p> </dd> 
<dt><b>--rpl</b> '<i>tag</i> <i>perl expression</i>'</dt> 
<dd>Define replacement string. <p>Use <i>tag</i> as a replacement string for <i>perl expression</i>. This makes it possible to define your own replacement strings. GNU <b>parallel</b>'s 7 replacement strings are implemented as:</p>  <pre>  --rpl '{} '
  --rpl '{#} 1 $_=$job-&gt;seq()'
  --rpl '{%} 1 $_=$job-&gt;slot()'
  --rpl '{/} s:.*/::'
  --rpl '{//} $Global::use{&quot;File::Basename&quot;} ||=
              eval &quot;use File::Basename; 1;&quot;; $_ = dirname($_);'
  --rpl '{/.} s:.*/::; s:\.[^/.]+$::;'
  --rpl '{.} s:\.[^/.]+$::'
    </pre> <p>The <b>--plus</b> replacement strings are implemented as:</p>  <pre>  --rpl '{+/} s:/[^/]*$:: || s:.*$::'
  --rpl '{+.} s:.*\.:: || s:.*$::'
  --rpl '{+..} s:.*\.([^/.]+\.[^/.]+)$:$1: || s:.*$::'
  --rpl '{+...} s:.*\.([^/.]+\.[^/.]+\.[^/.]+)$:$1: || s:.*$::'
  --rpl '{..} s:\.[^/.]+\.[^/.]+$::'
  --rpl '{...} s:\.[^/.]+\.[^/.]+\.[^/.]+$::'
  --rpl '{/..} s:.*/::; s:\.[^/.]+\.[^/.]+$::'
  --rpl '{/...} s:.*/::; s:\.[^/.]+\.[^/.]+\.[^/.]+$::'
  --rpl '{choose_k}
         for $t (2..$#arg){ if($arg[$t-1] ge $arg[$t]) { skip() } }'
  --rpl '{##} 1 $_=total_jobs()'
  --rpl '{0%} 1 $f=1+int((log($Global::max_jobs_running||1)/
                          log(10))); $_=sprintf(&quot;%0${f}d&quot;,slot())'
  --rpl '{0#} 1 $f=1+int((log(total_jobs())/log(10)));
              $_=sprintf(&quot;%0${f}d&quot;,seq())'
  --rpl '{seq(.*?)} $_=eval q{$job-&gt;seq()}.qq{$$1}'
  --rpl '{slot(.*?)} $_=eval q{$job-&gt;slot()}.qq{$$1}'
  --rpl '{:-([^}]+?)} $_ ||= $$1'
  --rpl '{:(\d+?)} substr($_,0,$$1) = &quot;&quot;'
  --rpl '{:(\d+?):(\d+?)} $_ = substr($_,$$1,$$2);'
  --rpl '{#([^#}][^}]*?)} $nongreedy=::make_regexp_ungreedy($$1);
                          s/^$nongreedy(.*)/$1/;'
  --rpl '{##([^#}][^}]*?)} s/^$$1//;'
  --rpl '{%([^}]+?)} $nongreedy=::make_regexp_ungreedy($$1);
                     s/(.*)$nongreedy$/$1/;'
  --rpl '{%%([^}]+?)} s/$$1$//;'
  --rpl '{/([^}]+?)/([^}]*?)} s/$$1/$$2/;'
  --rpl '{^([^}]+?)} s/^($$1)/uc($1)/e;'
  --rpl '{^^([^}]+?)} s/($$1)/uc($1)/eg;'
  --rpl '{,([^}]+?)} s/^($$1)/lc($1)/e;'
  --rpl '{,,([^}]+?)} s/($$1)/lc($1)/eg;'
  --rpl '{slot} 1 $_=&quot;\${PARALLEL_JOBSLOT}&quot;;uq()'
  --rpl '{host} 1 $_=&quot;\${PARALLEL_SSHHOST}&quot;;uq()'
  --rpl '{sshlogin} 1 $_=&quot;\${PARALLEL_SSHLOGIN}&quot;;uq()'
  --rpl '{hgrp} 1 $_=&quot;\${PARALLEL_HOSTGROUPS}&quot;;uq()'
  --rpl '{agrp} 1 $_=&quot;\${PARALLEL_ARGHOSTGROUPS}&quot;;uq()'
    </pre> <p>If the user defined replacement string starts with '{' it can also be used as a positional replacement string (like <b>{2.}</b>).</p> <p>It is recommended to only change $_ but you have full access to all of GNU <b>parallel</b>'s internal functions and data structures.</p> <p>Here are a few examples:</p>  <pre>  Is the job sequence even or odd?
  --rpl '{odd} $_ = seq() % 2 ? &quot;odd&quot; : &quot;even&quot;'
  Pad job sequence with leading zeros to get equal width
  --rpl '{0#} $f=1+int(&quot;&quot;.(log(total_jobs())/log(10)));
    $_=sprintf(&quot;%0${f}d&quot;,seq())'
  Job sequence counting from 0
  --rpl '{#0} $_ = seq() - 1'
  Job slot counting from 2
  --rpl '{%1} $_ = slot() + 1'
  Remove all extensions
  --rpl '{:} s:(\.[^/]+)*$::'
    </pre> <p>You can have dynamic replacement strings by including parenthesis in the replacement string and adding a regular expression between the parenthesis. The matching string will be inserted as $$1:</p>  <pre>  parallel --rpl '{%(.*?)} s/$$1//' echo {%.tar.gz} ::: my.tar.gz
  parallel --rpl '{:%(.+?)} s:$$1(\.[^/]+)*$::' \
    echo {:%_file} ::: my_file.tar.gz
  parallel -n3 --rpl '{/:%(.*?)} s:.*/(.*)$$1(\.[^/]+)*$:$1:' \
    echo job {#}: {2} {2.} {3/:%_1} ::: a/b.c c/d.e f/g_1.h.i
    </pre> <p>You can even use multiple matches:</p>  <pre>  parallel --rpl '{/(.+?)/(.*?)} s/$$1/$$2/;'
    echo {/replacethis/withthis} {/b/C} ::: a_replacethis_b
  parallel --rpl '{(.*?)/(.*?)} $_=&quot;$$2$_$$1&quot;' \
    echo {swap/these} ::: -middle-
    </pre> <p>See also: <b>{=</b><i>perl expression</i><b>=}</b> <b>--parens</b></p> </dd> 
<dt><b>--rsync-opts</b> <i>options</i></dt> 
<dd>Options to pass on to <b>rsync</b>. <p>Setting <b>--rsync-opts</b> takes precedence over setting the environment variable $PARALLEL_RSYNC_OPTS.</p> </dd> 
<dt><b>--max-chars</b> <i>max-chars</i></dt> 
 
<dt><b>-s</b> <i>max-chars</i></dt> 
<dd>Limit length of command. <p>Use at most <i>max-chars</i> characters per command line, including the command and initial-arguments and the terminating nulls at the ends of the argument strings. The largest allowed value is system-dependent, and is calculated as the argument length limit for exec, less the size of your environment. The default value is the maximum.</p> <p><i>max-chars</i> can be postfixed with K, M, G, T, P, k, m, g, t, or p (see UNIT PREFIX).</p> <p>Implies <b>-X</b> unless <b>-m</b> or <b>--xargs</b> is set.</p> <p>See also: <b>-X</b> <b>-m</b> <b>--xargs</b> <b>--max-line-length-allowed</b> <b>--show-limits</b></p> </dd> 
<dt><b>--show-limits</b></dt> 
<dd>Display limits given by the operating system. <p>Display the limits on the command-line length which are imposed by the operating system and the <b>-s</b> option. Pipe the input from /dev/null (and perhaps specify --no-run-if-empty) if you don't want GNU <b>parallel</b> to do anything.</p> <p>See also: <b>--max-chars</b> <b>--max-line-length-allowed</b> <b>--version</b></p> </dd> 
<dt><b>--semaphore</b></dt> 
<dd>Work as a counting semaphore. <p><b>--semaphore</b> will cause GNU <b>parallel</b> to start <i>command</i> in the background. When the number of jobs given by <b>--jobs</b> is reached, GNU <b>parallel</b> will wait for one of these to complete before starting another command.</p> <p><b>--semaphore</b> implies <b>--bg</b> unless <b>--fg</b> is specified.</p> <p>The command <b>sem</b> is an alias for <b>parallel --semaphore</b>.</p> <p>See also: <b>man sem</b> <b>--bg</b> <b>--fg</b> <b>--semaphore-name</b> <b>--semaphore-timeout</b> <b>--wait</b></p> </dd> 
<dt><b>--semaphore-name</b> <i>name</i></dt> 
 
<dt><b>--id</b> <i>name</i></dt> 
<dd>Use <b>name</b> as the name of the semaphore. <p>The default is the name of the controlling tty (output from <b>tty</b>).</p> <p>The default normally works as expected when used interactively, but when used in a script <i>name</i> should be set. <i>$$</i> or <i>my_task_name</i> are often a good value.</p> <p>The semaphore is stored in ~/.parallel/semaphores/</p> <p>Implies <b>--semaphore</b>.</p> <p>See also: <b>man sem</b> <b>--semaphore</b></p> </dd> 
<dt><b>--semaphore-timeout</b> <i>secs</i></dt> 
 
<dt><b>--st</b> <i>secs</i></dt> 
<dd>If <i>secs</i> &gt; 0: If the semaphore is not released within <i>secs</i> seconds, take it anyway. <p>If <i>secs</i> &lt; 0: If the semaphore is not released within <i>secs</i> seconds, exit.</p> <p><i>secs</i> is in seconds, but can be postfixed with s, m, h, or d (see the section TIME POSTFIXES).</p> <p>Implies <b>--semaphore</b>.</p> <p>See also: <b>man sem</b></p> </dd> 
<dt><b>--seqreplace</b> <i>replace-str</i></dt> 
<dd>Use the replacement string <i>replace-str</i> instead of <b>{#}</b> for job sequence number. <p>See also: <b>{#}</b></p> </dd> 
<dt><b>--session</b></dt> 
<dd>Record names in current environment in <b>$PARALLEL_IGNORED_NAMES</b><b></b> and exit. <p>Only used with <b>env_parallel</b>. Aliases, functions, and variables with names in <b>$PARALLEL_IGNORED_NAMES</b><b></b> will not be copied. So you should set variables/function you want copied <i>after</i> running <b>--session</b>.</p> <p>It is similar to <b>--record-env</b>, but only for this session.</p> <p>Only supported in <b>Ash, Bash, Dash, Ksh, Sh, and Zsh</b>.</p> <p>See also: <b>--env</b> <b>--record-env</b> <b>env_parallel</b></p> </dd> 
<dt><b>--shard</b> <i>shardexpr</i></dt> 
<dd>Use <i>shardexpr</i> as shard key and shard input to the jobs. <p><i>shardexpr</i> is [column number|column name] [perlexpression] e.g.:</p>  <pre>  3
  Address
  3 $_%=100
  Address s/\d//g
    </pre> <p>Each input line is split using <b>--colsep</b>. The string of the column is put into $_, the perl expression is executed, the resulting string is hashed so that all lines of a given value is given to the same job slot.</p> <p>This is similar to sharding in databases.</p> <p>The performance is in the order of 100K rows per second. Faster if the <i>shardcol</i> is small (&lt;10), slower if it is big (&gt;100).</p> <p><b>--shard</b> requires <b>--pipe</b> and a fixed numeric value for <b>--jobs</b>.</p> <p>See the section: SPREADING BLOCKS OF DATA.</p> <p>See also: <b>--bin</b> <b>--group-by</b> <b>--round-robin</b></p> </dd> 
<dt><b>--shebang</b></dt> 
 
<dt><b>--hashbang</b></dt> 
<dd>GNU <b>parallel</b> can be called as a shebang (#!) command as the first line of a script. The content of the file will be treated as inputsource. <p>Like this:</p>  <pre>  #!/usr/bin/parallel --shebang -r wget
  https://ftpmirror.gnu.org/parallel/parallel-20120822.tar.bz2
  https://ftpmirror.gnu.org/parallel/parallel-20130822.tar.bz2
  https://ftpmirror.gnu.org/parallel/parallel-20140822.tar.bz2
    </pre> <p><b>--shebang</b> must be set as the first option.</p> <p>On FreeBSD <b>env</b> is needed:</p>  <pre>  #!/usr/bin/env -S parallel --shebang -r wget
  https://ftpmirror.gnu.org/parallel/parallel-20120822.tar.bz2
  https://ftpmirror.gnu.org/parallel/parallel-20130822.tar.bz2
  https://ftpmirror.gnu.org/parallel/parallel-20140822.tar.bz2
    </pre> <p>There are many limitations of shebang (#!) depending on your operating system. See details on https://www.in-ulm.de/~mascheck/various/shebang/</p> <p>See also: <b>--shebang-wrap</b></p> </dd> 
<dt><b>--shebang-wrap</b></dt> 
<dd>GNU <b>parallel</b> can parallelize scripts by wrapping the shebang line. If the program can be run like this:  <pre>  cat arguments | parallel the_program
    </pre> <p>then the script can be changed to:</p>  <pre>  #!/usr/bin/parallel --shebang-wrap /original/parser --options
    </pre> <p>E.g.</p>  <pre>  #!/usr/bin/parallel --shebang-wrap /usr/bin/python
    </pre> <p>If the program can be run like this:</p>  <pre>  cat data | parallel --pipe the_program
    </pre> <p>then the script can be changed to:</p>  <pre>  #!/usr/bin/parallel --shebang-wrap --pipe /orig/parser --opts
    </pre> <p>E.g.</p>  <pre>  #!/usr/bin/parallel --shebang-wrap --pipe /usr/bin/perl -w
    </pre> <p><b>--shebang-wrap</b> must be set as the first option.</p> <p>See also: <b>--shebang</b></p> </dd> 
<dt><b>--shell-completion</b> <i>shell</i></dt> 
<dd>Generate shell completion code for interactive shells. <p>Supported shells: bash zsh.</p> <p>Use <i>auto</i> as <i>shell</i> to automatically detect running shell.</p> <p>Activate the completion code with:</p>  <pre>  zsh% eval &quot;$(parallel --shell-completion auto)&quot;
  bash$ eval &quot;$(parallel --shell-completion auto)&quot;
    </pre> <p>Or put this `/usr/share/zsh/site-functions/_parallel`, then `compinit` to generate `~/.zcompdump`:</p>  <pre>  #compdef parallel
  
  (( $+functions[_comp_parallel] )) ||
    eval &quot;$(parallel --shell-completion auto)&quot; &amp;&amp;
    _comp_parallel
    </pre> </dd> 
<dt><b>--shell-quote</b></dt> 
<dd>Does not run the command but quotes it. Useful for making quoted composed commands for GNU <b>parallel</b>. <p>Multiple <b>--shell-quote</b> with quote the string multiple times, so <b>parallel --shell-quote | parallel --shell-quote</b> can be written as <b>parallel --shell-quote --shell-quote</b>.</p> <p>See also: <b>--quote</b></p> </dd> 
<dt><b>--shuf</b></dt> 
<dd>Shuffle jobs. <p>When having multiple input sources it is hard to randomize jobs. <b>--shuf</b> will generate all jobs, and shuffle them before running them. This is useful to get a quick preview of the results before running the full batch.</p> <p>Combined with <b>--halt soon,done=1%</b> you can run a random 1% sample of all jobs:</p>  <pre>  parallel --shuf --halt soon,done=1% echo ::: {1..100} ::: {1..100}
    </pre> <p>See also: <b>--halt</b></p> </dd> 
<dt><b>--skip-first-line</b></dt> 
<dd>Do not use the first line of input (used by GNU <b>parallel</b> itself when called with <b>--shebang</b>).</dd> 
<dt><b>--sql</b> <i>DBURL</i> (obsolete)</dt> 
<dd>Use <b>--sql-master</b> instead.</dd> 
<dt><b>--sql-master</b> <i>DBURL</i></dt> 
<dd>Submit jobs via SQL server. <i>DBURL</i> must point to a table, which will contain the same information as <b>--joblog</b>, the values from the input sources (stored in columns V1 .. Vn), and the output (stored in columns Stdout and Stderr). <p>If <i>DBURL</i> is prepended with '+' GNU <b>parallel</b> assumes the table is already made with the correct columns and appends the jobs to it.</p> <p>If <i>DBURL</i> is not prepended with '+' the table will be dropped and created with the correct amount of V-columns unless</p> <p><b>--sqlmaster</b> does not run any jobs, but it creates the values for the jobs to be run. One or more <b>--sqlworker</b> must be run to actually execute the jobs.</p> <p>If <b>--wait</b> is set, GNU <b>parallel</b> will wait for the jobs to complete.</p> <p>The format of a DBURL is:</p>  <pre>  [sql:]vendor://[[user][:pwd]@][host][:port]/[db]/table
    </pre> <p>E.g.</p>  <pre>  sql:mysql://hr:hr@localhost:3306/hrdb/jobs
  mysql://scott:tiger@my.example.com/pardb/paralleljobs
  sql:oracle://scott:tiger@ora.example.com/xe/parjob
  postgresql://scott:tiger@pg.example.com/pgdb/parjob
  pg:///parjob
  sqlite3:///%2Ftmp%2Fpardb.sqlite/parjob
  csv:///%2Ftmp%2Fpardb/parjob
    </pre> <p>Notice how / in the path of sqlite and CVS must be encoded as %2F. Except the last / in CSV which must be a /.</p> <p>It can also be an alias from ~/.sql/aliases:</p>  <pre>  :myalias mysql:///mydb/paralleljobs
    </pre> <p>See also: <b>--sql-and-worker</b> <b>--sql-worker</b> <b>--joblog</b></p> </dd> 
<dt><b>--sql-and-worker</b> <i>DBURL</i></dt> 
<dd>Shorthand for: <b>--sql-master</b> <i>DBURL</i> <b>--sql-worker</b> <i>DBURL</i>. <p>See also: <b>--sql-master</b> <b>--sql-worker</b></p> </dd> 
<dt><b>--sql-worker</b> <i>DBURL</i></dt> 
<dd>Execute jobs via SQL server. Read the input sources variables from the table pointed to by <i>DBURL</i>. The <i>command</i> on the command line should be the same as given by <b>--sqlmaster</b>. <p>If you have more than one <b>--sqlworker</b> jobs may be run more than once.</p> <p>If <b>--sqlworker</b> runs on the local machine, the hostname in the SQL table will not be ':' but instead the hostname of the machine.</p> <p>See also: <b>--sql-master</b> <b>--sql-and-worker</b></p> </dd> 
<dt><b>--ssh</b> <i>sshcommand</i></dt> 
<dd>GNU <b>parallel</b> defaults to using <b>ssh</b> for remote access. This can be overridden with <b>--ssh</b>. It can also be set on a per server basis with <b>--sshlogin</b>. <p>See also: <b>--sshlogin</b></p> </dd> 
<dt><b>--ssh-delay</b> <i>duration</i></dt> 
<dd>Delay starting next ssh by <i>duration</i>. <p>GNU <b>parallel</b> will not start another ssh for the next <i>duration</i>.</p> <p><i>duration</i> is in seconds, but can be postfixed with s, m, h, or d.</p> <p>See also: TIME POSTFIXES <b>--sshlogin</b> <b>--delay</b></p> </dd> 
<dt><b>--sshlogin</b> <i>[@hostgroups/][ncpus/]sshlogin[,[@hostgroups/][ncpus/]sshlogin[,...]]</i></dt> 
 
<dt><b>--sshlogin</b> <i>@hostgroup</i><i></i></dt> 
 
<dt><b>-S</b> <i>[@hostgroups/][ncpus/]sshlogin[,[@hostgroups/][ncpus/]sshlogin[,...]]</i></dt> 
 
<dt><b>-S</b> <i>@hostgroup</i><i></i></dt> 
<dd>Distribute jobs to remote computers. <p>The jobs will be run on a list of remote computers.</p> <p>If <i>hostgroups</i> is given, the <i>sshlogin</i> will be added to that hostgroup. Multiple hostgroups are separated by '+'. The <i>sshlogin</i> will always be added to a hostgroup named the same as <i>sshlogin</i>.</p> <p>If only the <i>@hostgroup</i><i></i> is given, only the sshlogins in that hostgroup will be used. Multiple <i></i><i>@hostgroup</i><i></i> can be given.</p> <p>GNU <b>parallel</b> will determine the number of CPUs on the remote computers and run the number of jobs as specified by <b>-j</b>. If the number <i>ncpus</i> is given GNU <b>parallel</b> will use this number for number of CPUs on the host. Normally <i>ncpus</i> will not be needed.</p> <p>An <i>sshlogin</i> is of the form:</p>  <pre>  [sshcommand [options]] [username[:password]@]hostname
    </pre> <p>If <i>password</i> is given, <b>sshpass</b> will be used. Otherwise the sshlogin must not require a password (<b>ssh-agent</b> and <b>ssh-copy-id</b> may help with that).</p> <p>If the hostname is an IPv6 address, the port can be given separated with p or #. If the address is enclosed in [] you can also use :. E.g. ::1p2222 ::1#2222 [::1]:2222</p> <p>Ranges of hostnames can be given in [] like this: server[1,3,8-10] (for server1, server3, server8, server9, server10) or server[001,003,008-010] (for server001, server003, server008, server009, server010). With Bash's brace expansion you can do: -S{dev,prod}[001-100] to get -Sdev[001-100] -Sprod[001-100] More [] are allowed: server[1-10].cluster[1-5].example.net</p> <p>The sshlogin ':' is special, it means 'no ssh' and will therefore run on the local computer.</p> <p>The sshlogin '..' is special, it read sshlogins from ~/.parallel/sshloginfile or $XDG_CONFIG_HOME/parallel/sshloginfile</p> <p>The sshlogin '-' is special, too, it read sshlogins from stdin (standard input).</p> <p>To specify more sshlogins separate the sshlogins by comma, newline (in the same string), or repeat the options multiple times.</p> <p>GNU <b>parallel</b> splits on , (comma) so if your sshlogin contains , (comma) you need to replace it with \, or ,,</p> <p>For examples: see <b>--sshloginfile</b>.</p> <p>The remote host must have GNU <b>parallel</b> installed.</p> <p><b>--sshlogin</b> is known to cause problems with <b>-m</b> and <b>-X</b>.</p> <p>See also: <b>--basefile</b> <b>--transferfile</b> <b>--return</b> <b>--cleanup</b> <b>--trc</b> <b>--sshloginfile</b> <b>--workdir</b> <b>--filter-hosts</b> <b>--ssh</b></p> </dd> 
<dt><b>--sshloginfile</b> <i>filename</i></dt> 
 
<dt><b>--slf</b> <i>filename</i></dt> 
<dd>File with sshlogins. The file consists of sshlogins on separate lines. Empty lines and lines starting with '#' are ignored. Example:  <pre>  server.example.com
  username@server2.example.com
  8/my-8-cpu-server.example.com
  2/my_other_username@my-dualcore.example.net
  # This server has SSH running on port 2222
  ssh -p 2222 server.example.net
  4/ssh -p 2222 quadserver.example.net
  # Use a different ssh program
  myssh -p 2222 -l myusername hexacpu.example.net
  # Use a different ssh program with default number of CPUs
  //usr/local/bin/myssh -p 2222 -l myusername hexacpu
  # Use a different ssh program with 6 CPUs
  6//usr/local/bin/myssh -p 2222 -l myusername hexacpu
  # Assume 16 CPUs on the local computer
  16/:
  # Put server1 in hostgroup1
  @hostgroup1/server1
  # Put myusername@server2 in hostgroup1+hostgroup2
  @hostgroup1+hostgroup2/myusername@server2
  # Force 4 CPUs and put 'ssh -p 2222 server3' in hostgroup1
  @hostgroup1/4/ssh -p 2222 server3
    </pre> <p>When using a different ssh program the last argument must be the hostname.</p> <p>Multiple <b>--sshloginfile</b> are allowed.</p> <p>GNU <b>parallel</b> will first look for the file in current dir; if that fails it look for the file in ~/.parallel.</p> <p>The sshloginfile '..' is special, it read sshlogins from ~/.parallel/sshloginfile</p> <p>The sshloginfile '.' is special, it read sshlogins from /etc/parallel/sshloginfile</p> <p>The sshloginfile '-' is special, too, it read sshlogins from stdin (standard input).</p> <p>If the sshloginfile is changed it will be re-read when a job finishes though at most once per second. This makes it possible to add and remove hosts while running.</p> <p>This can be used to have a daemon that updates the sshloginfile to only contain servers that are up:</p>  <pre>    cp original.slf tmp2.slf
    while [ 1 ] ; do
      nice parallel --nonall -j0 -k --slf original.slf \
        --tag echo | perl 's/\t$//' &gt; tmp.slf
      if diff tmp.slf tmp2.slf; then
        mv tmp.slf tmp2.slf
      fi
      sleep 10
    done &amp;
    parallel --slf tmp2.slf ...
    </pre> <p>See also: <b>--filter-hosts</b></p> </dd> 
<dt><b>--slotreplace</b> <i>replace-str</i></dt> 
<dd>Use the replacement string <i>replace-str</i> instead of <b>{%}</b> for job slot number. <p>See also: <b>{%}</b></p> </dd> 
<dt><b>--silent</b></dt> 
<dd>Silent. <p>The job to be run will not be printed. This is the default. Can be reversed with <b>-v</b>.</p> <p>See also: <b>-v</b></p> </dd> 
<dt><b>--template</b> <i>file</i>=<i>repl</i></dt> 
 
<dt><b>--tmpl</b> <i>file</i>=<i>repl</i></dt> 
<dd>Replace replacement strings in <i>file</i> and save it in <i>repl</i>. <p>All replacement strings in the contents of <i>file</i> will be replaced. All replacement strings in the name <i>repl</i> will be replaced.</p> <p>With <b>--cleanup</b> the new file will be removed when the job is done.</p> <p>If <i>my.tmpl</i> contains this:</p>  <pre>  Xval: {x}
  Yval: {y}
  FixedValue: 9
  # x with 2 decimals
  DecimalX: {=x $_=sprintf(&quot;%.2f&quot;,$_) =}
  TenX: {=x $_=$_*10 =}
  RandomVal: {=1 $_=rand() =}
    </pre> <p>it can be used like this:</p>  <pre>  myprog() { echo Using &quot;$@&quot;; cat &quot;$@&quot;; }
  export -f myprog
  parallel --cleanup --header : --tmpl my.tmpl={#}.t myprog {#}.t \
    ::: x 1.234 2.345 3.45678 ::: y 1 2 3
    </pre> <p>See also: <b>{}</b> <b>--cleanup</b></p> </dd> 
<dt><b>--tty</b></dt> 
<dd>Open terminal tty. <p>If GNU <b>parallel</b> is used for starting a program that accesses the tty (such as an interactive program) then this option may be needed. It will default to starting only one job at a time (i.e. <b>-j1</b>), not buffer the output (i.e. <b>-u</b>), and it will open a tty for the job.</p> <p>You can of course override <b>-j1</b> and <b>-u</b>.</p> <p>Using <b>--tty</b> unfortunately means that GNU <b>parallel</b> cannot kill the jobs (with <b>--timeout</b>, <b>--memfree</b>, or <b>--halt</b>). This is due to GNU <b>parallel</b> giving each child its own process group, which is then killed. Process groups are dependant on the tty.</p> <p>See also: <b>--ungroup</b> <b>--open-tty</b></p> </dd> 
<dt><b>--tag</b></dt> 
<dd>Tag lines with arguments. <p>Each output line will be prepended with the arguments and TAB (\t). When combined with <b>--onall</b> or <b>--nonall</b> the lines will be prepended with the sshlogin instead.</p> <p><b>--tag</b> is ignored when using <b>-u</b>.</p> <p>See also: <b>--tagstring</b> <b>--ctag</b></p> </dd> 
<dt><b>--tagstring</b> <i>str</i></dt> 
<dd>Tag lines with a string. <p>Each output line will be prepended with <i>str</i> and TAB (\t). <i>str</i> can contain replacement strings such as <b>{}</b>.</p> <p><b>--tagstring</b> is ignored when using <b>-u</b>, <b>--onall</b>, and <b>--nonall</b>.</p> <p>See also: <b>--tag</b> <b>--ctagstring</b></p> </dd> 
<dt><b>--tee</b></dt> 
<dd>Pipe all data to all jobs. <p>Used with <b>--pipe</b>/<b>--pipe-part</b> and <b>:::</b>.</p>  <pre>  seq 1000 | parallel --pipe --tee -v wc {} ::: -w -l -c
    </pre> <p>How many numbers in 1..1000 contain 0..9, and how many bytes do they fill:</p>  <pre>  seq 1000 | parallel --pipe --tee --tag \
    'grep {1} | wc {2}' ::: {0..9} ::: -l -c
    </pre> <p>How many words contain a..z and how many bytes do they fill?</p>  <pre>  parallel -a /usr/share/dict/words --pipe-part --tee --tag \
    'grep {1} | wc {2}' ::: {a..z} ::: -l -c
    </pre> <p>See also: <b>:::</b> <b>--pipe</b> <b>--pipe-part</b></p> </dd> 
<dt><b>--term-seq</b> <i>sequence</i></dt> 
<dd>Termination sequence. <p>When a job is killed due to <b>--timeout</b>, <b>--memfree</b>, <b>--halt</b>, or abnormal termination of GNU <b>parallel</b>, <i>sequence</i> determines how the job is killed. The default is:</p>  <pre>    TERM,200,TERM,100,TERM,50,KILL,25
    </pre> <p>which sends a TERM signal, waits 200 ms, sends another TERM signal, waits 100 ms, sends another TERM signal, waits 50 ms, sends a KILL signal, waits 25 ms, and exits. GNU <b>parallel</b> detects if a process dies before the waiting time is up.</p> <p>See also: <b>--halt</b> <b>--timeout</b> <b>--memfree</b></p> </dd> 
<dt><b>--total-jobs</b> <i>jobs</i></dt> 
 
<dt><b>--total</b> <i>jobs</i></dt> 
<dd>Provide the total number of jobs for computing ETA which is also used for <b>--bar</b>. <p>Without <b>--total-jobs</b> GNU Parallel will read all jobs before starting a job. <b>--total-jobs</b> is useful if the input is generated slowly.</p> <p>See also: <b>--bar</b> <b>--eta</b></p> </dd> 
<dt><b>--tmpdir</b> <i>dirname</i></dt> 
<dd>Directory for temporary files. <p>GNU <b>parallel</b> normally buffers output into temporary files in /tmp. By setting <b>--tmpdir</b> you can use a different dir for the files. Setting <b>--tmpdir</b> is equivalent to setting $TMPDIR.</p> <p>See also: <b>--compress</b> <b>$TMPDIR</b><b></b> <b></b><b>$PARALLEL_REMOTE_TMPDIR</b><b></b></p> </dd> 
<dt><b>--tmux</b> (Long beta testing)</dt> 
<dd>Use <b>tmux</b> for output. Start a <b>tmux</b> session and run each job in a window in that session. No other output will be produced. <p>See also: <b>--tmuxpane</b></p> </dd> 
<dt><b>--tmuxpane</b> (Long beta testing)</dt> 
<dd>Use <b>tmux</b> for output but put output into panes in the first window. Useful if you want to monitor the progress of less than 100 concurrent jobs. <p>See also: <b>--tmux</b></p> </dd> 
<dt><b>--timeout</b> <i>duration</i></dt> 
<dd>Time out for command. If the command runs for longer than <i>duration</i> seconds it will get killed as per <b>--term-seq</b>. <p>If <i>duration</i> is followed by a % then the timeout will dynamically be computed as a percentage of the median average runtime of successful jobs. Only values &gt; 100% will make sense.</p> <p><i>duration</i> is in seconds, but can be postfixed with s, m, h, or d.</p> <p>See also: TIME POSTFIXES <b>--term-seq</b> <b>--retries</b></p> </dd> 
<dt><b>--verbose</b></dt> 
 
<dt><b>-t</b></dt> 
<dd>Print the job to be run on stderr (standard error). <p>See also: <b>-v</b> <b>--interactive</b></p> </dd> 
<dt><b>--transfer</b></dt> 
<dd>Transfer files to remote computers. <p>Shorthand for: <b>--transferfile {}</b>.</p> <p>See also: <b>--transferfile</b>.</p> </dd> 
<dt><b>--transferfile</b> <i>filename</i></dt> 
 
<dt><b>--tf</b> <i>filename</i></dt> 
<dd>Transfer <i>filename</i> to remote computers. <p><b>--transferfile</b> is used with <b>--sshlogin</b> to transfer files to the remote computers. The files will be transferred using <b>rsync</b> and will be put relative to the work dir.</p> <p>The <i>filename</i> will normally contain a replacement string.</p> <p>If the path contains /./ the remaining path will be relative to the work dir (for details: see <b>rsync</b>). If the work dir is <b>/home/user</b>, the transferring will be as follows:</p>  <pre>  /tmp/foo/bar   =&gt; /tmp/foo/bar
  tmp/foo/bar    =&gt; /home/user/tmp/foo/bar
  /tmp/./foo/bar =&gt; /home/user/foo/bar
  tmp/./foo/bar  =&gt; /home/user/foo/bar
    </pre> <p><i>Examples</i></p> <p>This will transfer the file <i>foo/bar.txt</i> to the computer <i>server.example.com</i> to the file <i>$HOME</i><i>/foo/bar.txt</i> before running <b>wc foo/bar.txt</b> on <i>server.example.com</i>:</p>  <pre>  echo foo/bar.txt | parallel --transferfile {} \
    --sshlogin server.example.com wc
    </pre> <p>This will transfer the file <i>/tmp/foo/bar.txt</i> to the computer <i>server.example.com</i> to the file <i>/tmp/foo/bar.txt</i> before running <b>wc /tmp/foo/bar.txt</b> on <i>server.example.com</i>:</p>  <pre>  echo /tmp/foo/bar.txt | parallel --transferfile {} \
    --sshlogin server.example.com wc
    </pre> <p>This will transfer the file <i>/tmp/foo/bar.txt</i> to the computer <i>server.example.com</i> to the file <i>foo/bar.txt</i> before running <b>wc ./foo/bar.txt</b> on <i>server.example.com</i>:</p>  <pre>  echo /tmp/./foo/bar.txt | parallel --transferfile {} \
    --sshlogin server.example.com wc {= s:.*/\./:./: =}
    </pre> <p><b>--transferfile</b> is often used with <b>--return</b> and <b>--cleanup</b>. A shorthand for <b>--transferfile {}</b> is <b>--transfer</b>.</p> <p><b>--transferfile</b> is ignored when used with <b>--sshlogin :</b> or when not used with <b>--sshlogin</b>.</p> <p>See also: <b>--workdir</b> <b>--sshlogin</b> <b>--basefile</b> <b>--return</b> <b>--cleanup</b></p> </dd> 
<dt><b>--trc</b> <i>filename</i></dt> 
<dd>Transfer, Return, Cleanup. Shorthand for: <b>--transfer</b> <b>--return</b> <i>filename</i> <b>--cleanup</b> <p>See also: <b>--transfer</b> <b>--return</b> <b>--cleanup</b></p> </dd> 
<dt><b>--trim</b> &lt;n|l|r|lr|rl&gt;</dt> 
<dd>Trim white space in input.</dd>
</dl> <dl> 
<dt>n</dt> 
<dd>No trim. Input is not modified. This is the default.</dd> 
<dt>l</dt> 
<dd>Left trim. Remove white space from start of input. E.g. &quot; a bc &quot; -&gt; &quot;a bc &quot;.</dd> 
<dt>r</dt> 
<dd>Right trim. Remove white space from end of input. E.g. &quot; a bc &quot; -&gt; &quot; a bc&quot;.</dd> 
<dt>lr</dt> 
 
<dt>rl</dt> 
<dd>Both trim. Remove white space from both start and end of input. E.g. &quot; a bc &quot; -&gt; &quot;a bc&quot;. This is the default if <b>--colsep</b> is used.</dd>
</dl> <p>See also: <b>--no-run-if-empty</b> <b>{}</b> <b>--colsep</b></p> <dl> 
<dt><b>--ungroup</b></dt> 
 
<dt><b>-u</b></dt> 
<dd>Ungroup output. <p>Output is printed as soon as possible and bypasses GNU <b>parallel</b> internal processing. This may cause output from different commands to be mixed thus should only be used if you do not care about the output. Compare these:</p>  <pre>  seq 4 | parallel -j0 \
    'sleep {};echo -n start{};sleep {};echo {}end'
  seq 4 | parallel -u -j0 \
    'sleep {};echo -n start{};sleep {};echo {}end'
    </pre> <p>It also disables <b>--tag</b>. GNU <b>parallel</b> outputs faster with <b>-u</b>. Compare the speeds of these:</p>  <pre>  parallel seq ::: 300000000 &gt;/dev/null
  parallel -u seq ::: 300000000 &gt;/dev/null
  parallel --line-buffer seq ::: 300000000 &gt;/dev/null
    </pre> <p>Can be reversed with <b>--group</b>.</p> <p>See also: <b>--line-buffer</b> <b>--group</b></p> </dd> 
<dt><b>--extensionreplace</b> <i>replace-str</i></dt> 
 
<dt><b>--er</b> <i>replace-str</i></dt> 
<dd>Use the replacement string <i>replace-str</i> instead of <b>{.}</b> for input line without extension. <p>See also: <b>{.}</b></p> </dd> 
<dt><b>--use-sockets-instead-of-threads</b></dt> 
<dd>See also: <b>--use-cores-instead-of-threads</b></dd> 
<dt><b>--use-cores-instead-of-threads</b></dt> 
 
<dt><b>--use-cpus-instead-of-cores</b> (obsolete)</dt> 
<dd>Determine how GNU <b>parallel</b> counts the number of CPUs. <p>GNU <b>parallel</b> uses this number when the number of jobslots (<b>--jobs</b>) is computed relative to the number of CPUs (e.g. 100% or +1).</p> <p>CPUs can be counted in three different ways:</p> </dd>
</dl> <dl> 
<dt>sockets</dt> 
<dd>The number of filled CPU sockets (i.e. the number of physical chips).</dd> 
<dt>cores</dt> 
<dd>The number of physical cores (i.e. the number of physical compute cores).</dd> 
<dt>threads</dt> 
<dd>The number of hyperthreaded cores (i.e. the number of virtual cores - with some of them possibly being hyperthreaded)</dd>
</dl> <p>Normally the number of CPUs is computed as the number of CPU threads. With <b>--use-sockets-instead-of-threads</b> or <b>--use-cores-instead-of-threads</b> you can force it to be computed as the number of filled sockets or number of cores instead.</p>
<p>Most users will not need these options.</p>
<p><b>--use-cpus-instead-of-cores</b> is a (misleading) alias for <b>--use-sockets-instead-of-threads</b> and is kept for backwards compatibility.</p>
<p>See also: <b>--number-of-threads</b> <b>--number-of-cores</b> <b>--number-of-sockets</b></p> <dl> 
<dt><b>-v</b></dt> 
<dd>Verbose. <p>Print the job to be run on stdout (standard output). Can be reversed with <b>--silent</b>.</p> <p>Use <b>-v</b> <b>-v</b> to print the wrapping ssh command when running remotely.</p> <p>See also: <b>-t</b></p> </dd> 
<dt><b>--version</b></dt> 
 
<dt><b>-V</b></dt> 
<dd>Print the version GNU <b>parallel</b> and exit.</dd> 
<dt><b>--workdir</b> <i>mydir</i></dt> 
 
<dt><b>--wd</b> <i>mydir</i></dt> 
<dd>Jobs will be run in the dir <i>mydir</i>. The default is the current dir for the local machine, and the login dir for remote computers. <p>Files transferred using <b>--transferfile</b> and <b>--return</b> will be relative to <i>mydir</i> on remote computers.</p> <p>The special <i>mydir</i> value <b>...</b> will create working dirs under <b>~/.parallel/tmp/</b>. If <b>--cleanup</b> is given these dirs will be removed.</p> <p>The special <i>mydir</i> value <b>.</b> uses the current working dir. If the current working dir is beneath your home dir, the value <b>.</b> is treated as the relative path to your home dir. This means that if your home dir is different on remote computers (e.g. if your login is different) the relative path will still be relative to your home dir.</p> <p>To see the difference try:</p>  <pre>  parallel -S server pwd ::: &quot;&quot;
  parallel --wd . -S server pwd ::: &quot;&quot;
  parallel --wd ... -S server pwd ::: &quot;&quot;
    </pre> <p><i>mydir</i> can contain GNU <b>parallel</b>'s replacement strings.</p> </dd> 
<dt><b>--wait</b></dt> 
<dd>Wait for all commands to complete. <p>Used with <b>--semaphore</b> or <b>--sqlmaster</b>.</p> <p>See also: <b>man sem</b></p> </dd> 
<dt><b>-X</b></dt> 
<dd>Multiple arguments with context replace. Insert as many arguments as the command line length permits. If multiple jobs are being run in parallel: distribute the arguments evenly among the jobs. Use <b>-j1</b> to avoid this. <p>If <b>{}</b> is not used the arguments will be appended to the line. If <b>{}</b> is used as part of a word (like <i>pic{}.jpg</i>) then the whole word will be repeated. If <b>{}</b> is used multiple times each <b>{}</b> will be replaced with the arguments.</p> <p>Normally <b>-X</b> will do the right thing, whereas <b>-m</b> can give unexpected results if <b>{}</b> is used as part of a word.</p> <p>Support for <b>-X</b> with <b>--sshlogin</b> is limited and may fail.</p> <p>See also: <b>-m</b></p> </dd> 
<dt><b>--exit</b></dt> 
 
<dt><b>-x</b></dt> 
<dd>Exit if the size (see the <b>-s</b> option) is exceeded.</dd> 
<dt><b>--xargs</b></dt> 
<dd>Multiple arguments. Insert as many arguments as the command line length permits. <p>If <b>{}</b> is not used the arguments will be appended to the line. If <b>{}</b> is used multiple times each <b>{}</b> will be replaced with all the arguments.</p> <p>Support for <b>--xargs</b> with <b>--sshlogin</b> is limited and may fail.</p> <p>See also: <b>-X</b></p> </dd>
</dl> <h2>EXAMPLES</h2>
<p>See: <b>man parallel_examples</b></p> <h2>SPREADING BLOCKS OF DATA</h2>
<p><b>--round-robin</b>, <b>--pipe-part</b>, <b>--shard</b>, <b>--bin</b> and <b>--group-by</b> are all specialized versions of <b>--pipe</b>.</p>
<p>In the following <i>n</i> is the number of jobslots given by <b>--jobs</b>. A record starts with <b>--recstart</b> and ends with <b>--recend</b>. It is typically a full line. A chunk is a number of full records that is approximately the size of a block. A block can contain half records, a chunk cannot.</p>
<p><b>--pipe</b> starts one job per chunk. It reads blocks from stdin (standard input). It finds a record end near a block border and passes a chunk to the program.</p>
<p><b>--pipe-part</b> starts one job per chunk - just like normal <b>--pipe</b>. It first finds record endings near all block borders in the file and then starts the jobs. By using <b>--block -1</b> it will set the block size to size-of-file/<i>n</i>. Used this way it will start <i>n</i> jobs in total.</p>
<p><b>--round-robin</b> starts <i>n</i> jobs in total. It reads a block and passes a chunk to whichever job is ready to read. It does not parse the content except for identifying where a record ends to make sure it only passes full records.</p>
<p><b>--shard</b> starts <i>n</i> jobs in total. It parses each line to read the string in the given column. Based on this string the line is passed to one of the <i>n</i> jobs. All lines having this string will be given to the same jobslot.</p>
<p><b>--bin</b> works like <b>--shard</b> but the value of the column must be numeric and is the jobslot number it will be passed to. If the value is bigger than <i>n</i>, then <i>n</i> will be subtracted from the value until the value is smaller than or equal to <i>n</i>.</p>
<p><b>--group-by</b> starts one job per chunk. Record borders are not given by <b>--recend</b>/<b>--recstart</b>. Instead a record is defined by a group of lines having the same string in a given column. So the string of a given column changes at a chunk border. With <b>--pipe</b> every line is parsed, with <b>--pipe-part</b> only a few lines are parsed to find the chunk border.</p>
<p><b>--group-by</b> can be combined with <b>--round-robin</b> or <b>--pipe-part</b>.</p> <h2>TIME POSTFIXES</h2>
<p>Arguments that give a duration are given in seconds, but can be expressed as floats postfixed with <b>s</b>, <b>m</b>, <b>h</b>, or <b>d</b> which would multiply the float by 1, 60, 60*60, or 60*60*24. Thus these are equivalent: 100000 and 1d3.5h16.6m4s.</p> <h2>UNIT PREFIX</h2>
<p>Many numerical arguments in GNU <b>parallel</b> can be postfixed with K, M, G, T, P, k, m, g, t, or p which would multiply the number with 1024, 1048576, 1073741824, 1099511627776, 1125899906842624, 1000, 1000000, 1000000000, 1000000000000, or 1000000000000000, respectively.</p>
<p>You can even give it as a math expression. E.g. 1000000 can be written as 1M-12*2.024*2k.</p> <h2>QUOTING</h2>
<p>GNU <b>parallel</b> is very liberal in quoting. You only need to quote characters that have special meaning in shell:</p>

<pre>  ( ) $ ` ' &quot; &lt; &gt; ; | \
</pre>
<p>and depending on context these needs to be quoted, too:</p>

<pre>  ~ &amp; # ! ? space * {
</pre>
<p>Therefore most people will never need more quoting than putting '\' in front of the special characters.</p>
<p>Often you can simply put \' around every ':</p>

<pre>  perl -ne '/^\S+\s+\S+$/ and print $ARGV,&quot;\n&quot;' file
</pre>
<p>can be quoted:</p>

<pre>  parallel perl -ne \''/^\S+\s+\S+$/ and print $ARGV,&quot;\n&quot;'\' ::: file
</pre>
<p>However, when you want to use a shell variable you need to quote the $-sign. Here is an example using $PARALLEL_SEQ. This variable is set by GNU <b>parallel</b> itself, so the evaluation of the $ must be done by the sub shell started by GNU <b>parallel</b>:</p>

<pre>  seq 10 | parallel -N2 echo seq:\$PARALLEL_SEQ arg1:{1} arg2:{2}
</pre>
<p>If the variable is set before GNU <b>parallel</b> starts you can do this:</p>

<pre>  VAR=this_is_set_before_starting
  echo test | parallel echo {} $VAR
</pre>
<p>Prints: <b>test this_is_set_before_starting</b></p>
<p>It is a little more tricky if the variable contains more than one space in a row:</p>

<pre>  VAR=&quot;two  spaces  between  each  word&quot;
  echo test | parallel echo {} \'&quot;$VAR&quot;\'
</pre>
<p>Prints: <b>test two spaces between each word</b></p>
<p>If the variable should not be evaluated by the shell starting GNU <b>parallel</b> but be evaluated by the sub shell started by GNU <b>parallel</b>, then you need to quote it:</p>

<pre>  echo test | parallel VAR=this_is_set_after_starting \; echo {} \$VAR
</pre>
<p>Prints: <b>test this_is_set_after_starting</b></p>
<p>It is a little more tricky if the variable contains space:</p>

<pre>  echo test |\
    parallel VAR='&quot;two  spaces  between  each  word&quot;' echo {} \'&quot;$VAR&quot;\'
</pre>
<p>Prints: <b>test two spaces between each word</b></p>
<p>$$ is the shell variable containing the process id of the shell. This will print the process id of the shell running GNU <b>parallel</b>:</p>

<pre>  seq 10 | parallel echo $$
</pre>
<p>And this will print the process ids of the sub shells started by GNU <b>parallel</b>.</p>

<pre>  seq 10 | parallel echo \$\$
</pre>
<p>If the special characters should not be evaluated by the sub shell then you need to protect it against evaluation from both the shell starting GNU <b>parallel</b> and the sub shell:</p>

<pre>  echo test | parallel echo {} \\\$VAR
</pre>
<p>Prints: <b>test </b><b>$VAR</b></p>
<p>GNU <b>parallel</b> can protect against evaluation by the sub shell by using -q:</p>

<pre>  echo test | parallel -q echo {} \$VAR
</pre>
<p>Prints: <b>test </b><b>$VAR</b></p>
<p>This is particularly useful if you have lots of quoting. If you want to run a perl script like this:</p>

<pre>  perl -ne '/^\S+\s+\S+$/ and print $ARGV,&quot;\n&quot;' file
</pre>
<p>It needs to be quoted like one of these:</p>

<pre>  ls | parallel perl -ne '/^\\S+\\s+\\S+\$/\ and\ print\ \$ARGV,\&quot;\\n\&quot;'
  ls | parallel perl -ne \''/^\S+\s+\S+$/ and print $ARGV,&quot;\n&quot;'\'
</pre>
<p>Notice how spaces, \'s, &quot;'s, and $'s need to be quoted. GNU <b>parallel</b> can do the quoting by using option -q:</p>

<pre>  ls | parallel -q  perl -ne '/^\S+\s+\S+$/ and print $ARGV,&quot;\n&quot;'
</pre>
<p>However, this means you cannot make the sub shell interpret special characters. For example because of <b>-q</b> this WILL NOT WORK:</p>

<pre>  ls *.gz | parallel -q &quot;zcat {} &gt;{.}&quot;
  ls *.gz | parallel -q &quot;zcat {} | bzip2 &gt;{.}.bz2&quot;
</pre>
<p>because &gt; and | need to be interpreted by the sub shell.</p>
<p>If you get errors like:</p>

<pre>  sh: -c: line 0: syntax error near unexpected token
  sh: Syntax error: Unterminated quoted string
  sh: -c: line 0: unexpected EOF while looking for matching `''
  sh: -c: line 1: syntax error: unexpected end of file
  zsh:1: no matches found:
</pre>
<p>then you might try using <b>-q</b>.</p>
<p>If you are using <b>bash</b> process substitution like <b>&lt;(cat foo)</b> then you may try <b>-q</b> and prepending <i>command</i> with <b>bash -c</b>:</p>

<pre>  ls | parallel -q bash -c 'wc -c &lt;(echo {})'
</pre>
<p>Or for substituting output:</p>

<pre>  ls | parallel -q bash -c \
    'tar c {} | tee &gt;(gzip &gt;{}.tar.gz) | bzip2 &gt;{}.tar.bz2'
</pre>
<p><b>Conclusion</b>: If this is confusing consider avoiding having to deal with quoting by writing a small script or a function (remember to <b>export -f</b> the function) and have GNU <b>parallel</b> call that.</p> <h2>LIST RUNNING JOBS</h2>
<p>If you want a list of the jobs currently running you can run:</p>

<pre>  killall -USR1 parallel
</pre>
<p>GNU <b>parallel</b> will then print the currently running jobs on stderr (standard error).</p> <h2>COMPLETE RUNNING JOBS BUT DO NOT START NEW JOBS</h2>
<p>If you regret starting a lot of jobs you can simply break GNU <b>parallel</b>, but if you want to make sure you do not have half-completed jobs you should send the signal <b>SIGHUP</b> to GNU <b>parallel</b>:</p>

<pre>  killall -HUP parallel
</pre>
<p>This will tell GNU <b>parallel</b> to not start any new jobs, but wait until the currently running jobs are finished before exiting.</p> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt>$PARALLEL_HOME</dt> 
<dd>Dir where GNU <b>parallel</b> stores config files, semaphores, and caches information between invocations. If set to a non-existent dir, the dir will be created. <p>Default: $HOME/.parallel.</p> </dd> 
<dt>$PARALLEL_ARGHOSTGROUPS</dt> 
<dd>When using <b>--hostgroups</b> GNU <b>parallel</b> sets this to the hostgroups of the job. <p>Remember to quote the $, so it gets evaluated by the correct shell. Or use <b>--plus</b> and {agrp}.</p> </dd> 
<dt>$PARALLEL_HOSTGROUPS</dt> 
<dd>When using <b>--hostgroups</b> GNU <b>parallel</b> sets this to the hostgroups of the sshlogin that the job is run on. <p>Remember to quote the $, so it gets evaluated by the correct shell. Or use <b>--plus</b> and {hgrp}.</p> </dd> 
<dt>$PARALLEL_JOBSLOT</dt> 
<dd>Set by GNU <b>parallel</b> and can be used in jobs run by GNU <b>parallel</b>. Remember to quote the $, so it gets evaluated by the correct shell. Or use <b>--plus</b> and {slot}. <p>$PARALLEL_JOBSLOT is the jobslot of the job. It is equal to {%} unless the job is being retried. See {%} for details.</p> </dd> 
<dt>$PARALLEL_PID</dt> 
<dd>Set by GNU <b>parallel</b> and can be used in jobs run by GNU <b>parallel</b>. Remember to quote the $, so it gets evaluated by the correct shell. <p>This makes it possible for the jobs to communicate directly to GNU <b>parallel</b>.</p> <p><b>Example:</b> If each of the jobs tests a solution and one of jobs finds the solution the job can tell GNU <b>parallel</b> not to start more jobs by: <b>kill -HUP </b><b>$PARALLEL_PID</b>. This only works on the local computer.</p> </dd> 
<dt>$PARALLEL_RSYNC_OPTS</dt> 
<dd>Options to pass on to <b>rsync</b>. Defaults to: -rlDzR.</dd> 
<dt>$PARALLEL_SHELL</dt> 
<dd>Use this shell for the commands run by GNU <b>parallel</b>:</dd>
</dl> <ul> <li>$PARALLEL_SHELL. If undefined use:</li> <li>The shell that started GNU <b>parallel</b>. If that cannot be determined:</li> <li>$SHELL. If undefined use:</li> <li>/bin/sh</li>
</ul> 
<dl> 
<dt>$PARALLEL_SSH</dt> 
<dd>GNU <b>parallel</b> defaults to using the <b>ssh</b> command for remote access. This can be overridden with $PARALLEL_SSH, which again can be overridden with <b>--ssh</b>. It can also be set on a per server basis (see <b>--sshlogin</b>).</dd> 
<dt>$PARALLEL_SSHHOST</dt> 
<dd>Set by GNU <b>parallel</b> and can be used in jobs run by GNU <b>parallel</b>. Remember to quote the $, so it gets evaluated by the correct shell. Or use <b>--plus</b> and {host}. <p>$PARALLEL_SSHHOST is the host part of an sshlogin line. E.g.</p>  <pre>  4//usr/bin/specialssh user@host
    </pre> <p>becomes:</p>  <pre>  host
    </pre> </dd> 
<dt>$PARALLEL_SSHLOGIN</dt> 
<dd>Set by GNU <b>parallel</b> and can be used in jobs run by GNU <b>parallel</b>. Remember to quote the $, so it gets evaluated by the correct shell. Or use <b>--plus</b> and {sshlogin}. <p>The value is the sshlogin line with number of threads removed. E.g.</p>  <pre>  4//usr/bin/specialssh user@host
    </pre> <p>becomes:</p>  <pre>  /usr/bin/specialssh user@host
    </pre> </dd> 
<dt>$PARALLEL_SEQ</dt> 
<dd>Set by GNU <b>parallel</b> and can be used in jobs run by GNU <b>parallel</b>. Remember to quote the $, so it gets evaluated by the correct shell. <p>$PARALLEL_SEQ is the sequence number of the job running.</p> <p><b>Example:</b></p>  <pre>  seq 10 | parallel -N2 \
    echo seq:'$'PARALLEL_SEQ arg1:{1} arg2:{2}
    </pre> <p>{#} is a shorthand for $PARALLEL_SEQ.</p> </dd> 
<dt>$PARALLEL_TMUX</dt> 
<dd>Path to <b>tmux</b>. If unset the <b>tmux</b> in $PATH is used.</dd> 
<dt>$TMPDIR</dt> 
<dd>Directory for temporary files. <p>See also: <b>--tmpdir</b></p> </dd> 
<dt>$PARALLEL_REMOTE_TMPDIR</dt> 
<dd>Directory for temporary files on remote servers. <p>See also: <b>--tmpdir</b></p> </dd> 
<dt>$PARALLEL</dt> 
<dd>The environment variable $PARALLEL will be used as default options for GNU <b>parallel</b>. If the variable contains special shell characters (e.g. $, *, or space) then these need to be to be escaped with \. <p><b>Example:</b></p>  <pre>  cat list | parallel -j1 -k -v ls
  cat list | parallel -j1 -k -v -S&quot;myssh user@server&quot; ls
    </pre> <p>can be written as:</p>  <pre>  cat list | PARALLEL=&quot;-kvj1&quot; parallel ls
  cat list | PARALLEL='-kvj1 -S myssh\ user@server' \
    parallel echo
    </pre> <p>Notice the \ after 'myssh' is needed because 'myssh' and 'user@server' must be one argument.</p> <p>See also: <b>--profile</b></p> </dd>
</dl> <h2>DEFAULT PROFILE (CONFIG FILE)</h2>
<p>The global configuration file /etc/parallel/config, followed by user configuration file ~/.parallel/config (formerly known as .parallelrc) will be read in turn if they exist. Lines starting with '#' will be ignored. The format can follow that of the environment variable $PARALLEL, but it is often easier to simply put each option on its own line.</p>
<p>Options on the command line take precedence, followed by the environment variable $PARALLEL, user configuration file ~/.parallel/config, and finally the global configuration file /etc/parallel/config.</p>
<p>Note that no file that is read for options, nor the environment variable $PARALLEL, may contain retired options such as <b>--tollef</b>.</p> <h2>PROFILE FILES</h2>
<p>If <b>--profile</b> set, GNU <b>parallel</b> will read the profile from that file rather than the global or user configuration files. You can have multiple <b>--profiles</b>.</p>
<p>Profiles are searched for in <b>~/.parallel</b>. If the name starts with <b>/</b> it is seen as an absolute path. If the name starts with <b>./</b> it is seen as a relative path from current dir.</p>
<p>Example: Profile for running a command on every sshlogin in ~/.ssh/sshlogins and prepend the output with the sshlogin:</p>

<pre>  echo --tag -S .. --nonall &gt; ~/.parallel/nonall_profile
  parallel -J nonall_profile uptime
</pre>
<p>Example: Profile for running every command with <b>-j-1</b> and <b>nice</b></p>

<pre>  echo -j-1 nice &gt; ~/.parallel/nice_profile
  parallel -J nice_profile bzip2 -9 ::: *
</pre>
<p>Example: Profile for running a perl script before every command:</p>

<pre>  echo &quot;perl -e '\$a=\$\$; print \$a,\&quot; \&quot;,'\$PARALLEL_SEQ',\&quot; \&quot;;';&quot; \
    &gt; ~/.parallel/pre_perl
  parallel -J pre_perl echo ::: *
</pre>
<p>Note how the $ and &quot; need to be quoted using \.</p>
<p>Example: Profile for running distributed jobs with <b>nice</b> on the remote computers:</p>

<pre>  echo -S .. nice &gt; ~/.parallel/dist
  parallel -J dist --trc {.}.bz2 bzip2 -9 ::: *
</pre> <h2>EXIT STATUS</h2>
<p>Exit status depends on <b>--halt-on-error</b> if one of these is used: success=X, success=Y%, fail=Y%.</p>
<dl> 
<dt>0</dt> 
<dd>All jobs ran without error. If success=X is used: X jobs ran without error. If success=Y% is used: Y% of the jobs ran without error.</dd> 
<dt>1-100</dt> 
<dd>Some of the jobs failed. The exit status gives the number of failed jobs. If Y% is used the exit status is the percentage of jobs that failed.</dd> 
<dt>101</dt> 
<dd>More than 100 jobs failed.</dd> 
<dt>255</dt> 
<dd>Other error.</dd> 
<dt>-1 (In joblog and SQL table)</dt> 
<dd>Killed by Ctrl-C, timeout, not enough memory or similar.</dd> 
<dt>-2 (In joblog and SQL table)</dt> 
<dd><b>skip()</b> was called in <b>{= =}</b>.</dd> 
<dt>-1000 (In SQL table)</dt> 
<dd>Job is ready to run (set by --sqlmaster).</dd> 
<dt>-1220 (In SQL table)</dt> 
<dd>Job is taken by worker (set by --sqlworker).</dd>
</dl>
<p>If fail=1 is used, the exit status will be the exit status of the failing job.</p> <h2>DIFFERENCES BETWEEN GNU Parallel AND ALTERNATIVES</h2>
<p>See: <b>man parallel_alternatives</b></p> <h2>BUGS</h2> <h3>Quoting of newline</h3>
<p>Because of the way newline is quoted this will not work:</p>

<pre>  echo 1,2,3 | parallel -vkd, &quot;echo 'a{}b'&quot;
</pre>
<p>However, these will all work:</p>

<pre>  echo 1,2,3 | parallel -vkd, echo a{}b
  echo 1,2,3 | parallel -vkd, &quot;echo 'a'{}'b'&quot;
  echo 1,2,3 | parallel -vkd, &quot;echo 'a'&quot;{}&quot;'b'&quot;
</pre> <h3>Speed</h3>
<p><i>Startup</i></p>
<p>GNU <b>parallel</b> is slow at starting up - around 250 ms the first time and 150 ms after that.</p>
<p><i>Job startup</i></p>
<p>Starting a job on the local machine takes around 3-10 ms. This can be a big overhead if the job takes very few ms to run. Often you can group small jobs together using <b>-X</b> which will make the overhead less significant. Or you can run multiple GNU <b>parallel</b>s as described in <b>EXAMPLE: Speeding up fast jobs</b>.</p>
<p><i>SSH</i></p>
<p>When using multiple computers GNU <b>parallel</b> opens <b>ssh</b> connections to them to figure out how many connections can be used reliably simultaneously (Namely SSHD's MaxStartups). This test is done for each host in serial, so if your <b>--sshloginfile</b> contains many hosts it may be slow.</p>
<p>If your jobs are short you may see that there are fewer jobs running on the remote systems than expected. This is due to time spent logging in and out. <b>-M</b> may help here.</p>
<p><i>Disk access</i></p>
<p>A single disk can normally read data faster if it reads one file at a time instead of reading a lot of files in parallel, as this will avoid disk seeks. However, newer disk systems with multiple drives can read faster if reading from multiple files in parallel.</p>
<p>If the jobs are of the form read-all-compute-all-write-all, so everything is read before anything is written, it may be faster to force only one disk access at the time:</p>

<pre>  sem --id diskio cat file | compute | sem --id diskio cat &gt; file
</pre>
<p>If the jobs are of the form read-compute-write, so writing starts before all reading is done, it may be faster to force only one reader and writer at the time:</p>

<pre>  sem --id read cat file | compute | sem --id write cat &gt; file
</pre>
<p>If the jobs are of the form read-compute-read-compute, it may be faster to run more jobs in parallel than the system has CPUs, as some of the jobs will be stuck waiting for disk access.</p> <h3>--nice limits command length</h3>
<p>The current implementation of <b>--nice</b> is too pessimistic in the max allowed command length. It only uses a little more than half of what it could. This affects <b>-X</b> and <b>-m</b>. If this becomes a real problem for you, file a bug-report.</p> <h3>Aliases and functions do not work</h3>
<p>If you get:</p>

<pre>  Can't exec &quot;command&quot;: No such file or directory
</pre>
<p>or:</p>

<pre>  open3: exec of by command failed
</pre>
<p>or:</p>

<pre>  /bin/bash: command: command not found
</pre>
<p>it may be because <i>command</i> is not known, but it could also be because <i>command</i> is an alias or a function. If it is a function you need to <b>export -f</b> the function first or use <b>env_parallel</b>. An alias will only work if you use <b>env_parallel</b>.</p> <h3>Database with MySQL fails randomly</h3>
<p>The <b>--sql*</b> options may fail randomly with MySQL. This problem does not exist with PostgreSQL.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;parallel@gnu.org&gt; or https://savannah.gnu.org/bugs/?func=additem&amp;group=parallel</p>
<p>When you write your report, please keep in mind, that you must give the reader enough information to be able to run exactly what you run. So you need to include all data and programs that you use to show the problem.</p>
<p>See a perfect bug report on https://lists.gnu.org/archive/html/bug-parallel/2015-01/msg00000.html</p>
<p>Your bug report should always include:</p>
<ul> <li>The error message you get (if any). If the error message is not from GNU <b>parallel</b> you need to show why you think GNU <b>parallel</b> caused this.</li> <li>The complete output of <b>parallel --version</b>. If you are not running the latest released version (see https://ftp.gnu.org/gnu/parallel/) you should specify why you believe the problem is not fixed in that version.</li> <li>A minimal, complete, and verifiable example (See description on https://stackoverflow.com/help/mcve). <p>It should be a complete example that others can run which shows the problem including all files needed to run the example. This should preferably be small and simple, so try to remove as many options as possible.</p> <p>A combination of <b>yes</b>, <b>seq</b>, <b>cat</b>, <b>echo</b>, <b>wc</b>, and <b>sleep</b> can reproduce most errors.</p> <p>If your example requires large files, see if you can make them with something like <b>seq 100000000</b> &gt; <b>bigfile</b> or <b>yes | head -n</b> <b>1000000000</b> &gt; <b>file</b>. If you need multiple columns: <b>paste &lt;(seq</b> <b>1000) &lt;(seq 1000 1999)</b></p> <p>If your example requires remote execution, see if you can use <b>localhost</b> - maybe using another login.</p> <p>If you have access to a different system (maybe a VirtualBox on your own machine), test if your MCVE shows the problem on that system. If it does not, read below.</p> </li> <li>The output of your example. If your problem is not easily reproduced by others, the output might help them figure out the problem.</li> <li>Whether you have watched the intro videos (https://www.youtube.com/playlist?list=PL284C9FF2488BC6D1), walked through the tutorial (man parallel_tutorial), and read the examples (man parallel_examples).</li>
</ul> <h3>Bug dependent on environment</h3>
<p>If you suspect the error is dependent on your environment or distribution, please see if you can reproduce the error on one of these VirtualBox images: https://sourceforge.net/projects/virtualboximage/files/ https://www.osboxes.org/virtualbox-images/</p>
<p>Specifying the name of your distribution is not enough as you may have installed software that is not in the VirtualBox images.</p>
<p>If you cannot reproduce the error on any of the VirtualBox images above, see if you can build a VirtualBox image on which you can reproduce the error. If not you should assume the debugging will be done through you. That will put a lot more burden on you and it is extra important you give any information that help. In general the problem will be fixed faster and with much less work for you if you can reproduce the error on a VirtualBox - even if you have to build a VirtualBox image.</p> <h3>In summary</h3>
<p>Your report must include:</p>
<ul> <li><b>parallel --version</b></li> <li>output + error message</li> <li>full example including all files</li> <li>VirtualBox image, if you cannot reproduce it on other systems</li>
</ul> <h2>AUTHOR</h2>
<p>When using GNU <b>parallel</b> for a publication please cite:</p>
<p>O. Tange (2011): GNU Parallel - The Command-Line Power Tool, ;login: The USENIX Magazine, February 2011:42-47.</p>
<p>Copyright (C) 2007-10-18 Ole Tange, http://ole.tange.dk</p>
<p>Copyright (C) 2008-2010 Ole Tange, http://ole.tange.dk</p>
<p>Copyright (C) 2010-2024 Ole Tange, http://ole.tange.dk and Free Software Foundation, Inc.</p>
<p>Parts of the manual concerning <b>xargs</b> compatibility is inspired by the manual of <b>xargs</b> from GNU findutils 4.4.2.</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3 of the License, or at your option any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program. If not, see &lt;https://www.gnu.org/licenses/&gt;.</p> <h3>Documentation license I</h3>
<p>Permission is granted to copy, distribute and/or modify this documentation under the terms of the GNU Free Documentation License, Version 1.3 or any later version published by the Free Software Foundation; with no Invariant Sections, with no Front-Cover Texts, and with no Back-Cover Texts. A copy of the license is included in the file LICENSES/GFDL-1.3-or-later.txt.</p> <h3>Documentation license II</h3>
<p>You are free:</p>
<dl> 
<dt><b>to Share</b></dt> 
<dd>to copy, distribute and transmit the work</dd> 
<dt><b>to Remix</b></dt> 
<dd>to adapt the work</dd>
</dl>
<p>Under the following conditions:</p>
<dl> 
<dt><b>Attribution</b></dt> 
<dd>You must attribute the work in the manner specified by the author or licensor (but not in any way that suggests that they endorse you or your use of the work).</dd> 
<dt><b>Share Alike</b></dt> 
<dd>If you alter, transform, or build upon this work, you may distribute the resulting work only under the same, similar or a compatible license.</dd>
</dl>
<p>With the understanding that:</p>
<dl> 
<dt><b>Waiver</b></dt> 
<dd>Any of the above conditions can be waived if you get permission from the copyright holder.</dd> 
<dt><b>Public Domain</b></dt> 
<dd>Where the work or any of its elements is in the public domain under applicable law, that status is in no way affected by the license.</dd> 
<dt><b>Other Rights</b></dt> 
<dd>In no way are any of the following rights affected by the license:</dd>
</dl> <ul> <li>Your fair dealing or fair use rights, or other applicable copyright exceptions and limitations;</li> <li>The author's moral rights;</li> <li>Rights other persons may have either in the work itself or in how the work is used, such as publicity or privacy rights.</li>
</ul> 
<dl> 
<dt><b>Notice</b></dt> 
<dd>For any reuse or distribution, you must make clear to others the license terms of this work.</dd>
</dl>
<p>A copy of the full license is included in the file as LICENCES/CC-BY-SA-4.0.txt</p> <h2>DEPENDENCIES</h2>
<p>GNU <b>parallel</b> uses Perl, and the Perl modules Getopt::Long, IPC::Open3, Symbol, IO::File, POSIX, and File::Temp.</p>
<p>For <b>--csv</b> it uses the Perl module Text::CSV.</p>
<p>For remote usage it uses <b>rsync</b> with <b>ssh</b>.</p> <h2>SEE ALSO</h2>
<p><b>parallel_tutorial</b>(1), <b>env_parallel</b>(1), <b>parset</b>(1), <b>parsort</b>(1), <b>parallel_alternatives</b>(1), <b>parallel_design</b>(7), <b>niceload</b>(1), <b><a href="/docs/linux/man/1-sql/">sql</a></b>(1), <b><a href="/docs/linux/man/1-ssh/">ssh</a></b>(1), <b><a href="/docs/linux/man/1-ssh-agent/">ssh-agent</a></b>(1), <b><a href="/docs/linux/man/1-sshpass/">sshpass</a></b>(1), <b><a href="/docs/linux/man/1-ssh-copy-id/">ssh-copy-id</a></b>(1), <b><a href="/docs/linux/man/1-rsync/">rsync</a></b>(1)</p>
