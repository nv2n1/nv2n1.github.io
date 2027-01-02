---
title: "paexec(1)"
name: "paexec"
section: "1"
letter: "p"
url: "/docs/linux/man/1-paexec/"
description: "paexec – parallel executor, distribute tasks over network or CPUs"
---

<p>paexec – parallel executor, distribute tasks over network or CPUs</p> <h2>SYNOPSIS</h2>
<p>paexec [options]</p><p>paexec -C [options] command [args...]</p><h2>DESCRIPTION</h2>
<p>Suppose you have a long list of tasks that need to be done, for example, you want to convert thousands of .wav audio files to .ogg format. Also suppose that multiple CPUs are available, e.g. multi-CPU system or a cluster consisting of individual computers connected to the network or internet. <b>paexec</b> can efficiently do this work, that is, <b>paexec</b> efficiently distributes different tasks to different processors (or computers), receives the results of processing from them and sends these results to stdout.</p>
<p>There are several notions that should be defined: <i>task</i>, <i>command</i>, <i>transport</i>, <i>node</i>.</p>
<p><i>Tasks</i> are read by <b>paexec</b> from stdin and are represented as one line of text, i.e. one input line - one task.</p>
<p><i>node</i> identifier - remote computer or CPU identifier, for example CPU ordinal number or computer's DNS name like node12.cluster.company.com.</p>
<p><i>Command</i> - user's program that reads one-line task from stdin and sends multiline result to stdout ending with an end of task (EOT) marker. EOT marker means &quot;Task is done. I am ready for the next one&quot;. After sending EOT to stdout, stdout MUST be flushed. Remember that EOT marker MUST NOT appears in general result. Otherwise, <b>paexec</b> may hang due to deadlock. The default EOT is an empty line. Command may use environment variable PAEXEC_EOT for the end-of-task marker.</p>
<p><i>Transport</i> - special program that helps to run <i>command</i> on <i>node</i>. It takes the <i>node</i> identifier as its first argument and <i>command</i> with its arguments as the rest. Good examples for transport are <i>ssh</i> and <i>rsh</i>. Both <i>transport</i> and <i>command</i> may be specified with their arguments, e.g, '/usr/bin/ssh -x' is allowed as a <i>transport</i> program.</p>
<p>How <b>paexec</b> works. <i>Commands</i> are run on each <i>node</i> with a help of <i>transport</i> program. Then, <i>tasks</i> are read from stdin one-by-one and sent to free <i>node</i> (exactly one task per node at a time). At the same time result lines are read from <i>command's</i> stdout and are output to <b>paexec's</b> stdout. When EOT marker is obtained from the <i>node</i>, it is marked as free and becomes ready for the next task. These steps repeat until the end of stdin is reached and all <i>nodes</i> finish their job.</p>
<p>More formally (to better understand how paexec works):</p>

<pre>   run_command_on_each_node
   mark_all_nodes_as_free
   while not(end_of_stdin) or not(all_nodes_are_free)
      while there_is_free_node/i and not(end_of_stdin)
         task = read_task_from_stdin
         send_task_to_node(task, i)
         mark_node_as_busy(i)
      end
      while result_line_from_node_is_available/i
         result = read_result_line_from_node(i)
         send_line_to_stdout(result)
         if is_EOT(result)
            mark_node_as_free(i)
         end
      end
   end
   close_command_on_each_node
</pre>
<p>Note that <i>command</i>s are run once per node, it is not restarted for every task.</p>
<p>Also note that output contains result lines (obtained from different <i>nodes</i>) in the mixed order. That is, the first line of the output may contain a result line obtain from the first <i>node</i>, the second line of output - from the second <i>node</i>, but the third output line may contain result line from the first <i>node</i> again. It is also not guaranteed that the first line of output will be from the first <i>node</i> or from the first <i>task</i>. All result lines are output as soon as they are read by <b>paexec</b>, i.e as soon as they are ready. <b>paexec</b> works this way for the efficiency reasons. You can play with <i>-l</i>, <i>-r</i> and <i>-p</i> options to see what happens. For reordering output line you can use <b>paexec_reorder</b> utility.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>Display help information.</dd> 
<dt><b>-V</b></dt> 
<dd>Display version information.</dd> 
<dt><b>-c</b> <i>command</i></dt> 
<dd>Command with its arguments.</dd> 
<dt><b>-C</b></dt> 
<dd>Command and its arguments are specified by free arguments.</dd> 
<dt><b>-t</b> <i>transport</i></dt> 
<dd>Transport program.</dd> 
<dt><b>-n</b> <i>+number</i></dt> 
<dd>A number of commands to run in parallel.</dd> 
<dt><b>-n</b> <i>nodes</i></dt> 
<dd>List of nodes separated by space character. The first character must be alphanumeric, `_' or `/'. All other characters are reserved for future extensions.</dd> 
<dt><b>-n</b> <i>:filename</i></dt> 
<dd>Filename containing list of nodes, one per line.</dd> 
<dt><b>-x</b></dt> 
<dd>Run command specificed by <i>-c</i> for each task. Its stdout is sent to <b>paexec</b>. If both &quot;-x&quot; and &quot;-g&quot; are specified, task is considered failed if command's exit status is non-zero.</dd> 
<dt><b>-X</b></dt> 
<dd>Implies <i>-x</i> and ignore command's stdout.</dd> 
<dt><b>-r</b></dt> 
<dd>Include node identifier or node number (0-based) to the output, i.e. id/number of node that produces this particular output line. This identifier or number appears before line number if <i>-l</i> is also applied. Space character is used as a separator.</dd> 
<dt><b>-l</b></dt> 
<dd>Include a 0-based task number (input line number) to the output, i.e. line number from which this particular output line was produced. It appears before pid if <i>-p</i> is also applied. Space character is used as a separator.</dd> 
<dt><b>-p</b></dt> 
<dd>Include pid of paexec's subprocess that communicates with <i>node+command</i> to the output. Pid prepends the actual result line. Space character is used as a separator.</dd> 
<dt><b>-e</b></dt> 
<dd>When end-of-task marker is obtained from node, EOT marker is output to stdout. This option may be useful together with <i>-l</i> and/or <i>-r</i>.</dd> 
<dt><b>-E</b></dt> 
<dd>Imply <b>-e</b> and flushes stdout.</dd> 
<dt><b>-d</b></dt> 
<dd>Turn on a debugging mode (for debugging purposes only)</dd> 
<dt><b>-i</b></dt> 
<dd>Copy input lines (i.e. tasks) to stdout.</dd> 
<dt><b>-I</b></dt> 
<dd>Imply <b>-i</b> and flushes stdout.</dd> 
<dt><b>-s</b>|<b>-g</b></dt> 
<dd>Orgraph of tasks (partially ordered set) is read from stdin. <p>Instead of autonomous tasks, graph of the tasks is read from stdin. In this mode every task can either FAIL or SUCCEED. As always an empty line output by <i>command</i> means <i>end of task</i>. The line before it shows an EXIT STATUS of the task. The word &quot;failure&quot; means failure, &quot;success&quot; - success and &quot;fatal&quot; means that the current task is reassigned to another node (and restarted, of course) (see option -z). See examples/1_div_x/cmd for the sample. An input line (paexec's stdin) should contain either single task without spaces inside or two tasks separated by single space character, e.g. task1&lt;SPC&gt;task2. task1&lt;SPC&gt;task2 line means that task1 must be done before task2 and it is mandatory, that is if task1 <i>fail</i> all dependent tasks (including task2) are also failed recursively. Tasks having dependencies are started only after all dependencies are succeeded. When a task succeeds paexec outputs &quot;success&quot; word just before end_of_task marker (see -e or -E), otherwise &quot;failure&quot; word is output followed by a list of tasks failed because of it.</p>  <pre> Samples:
   tasks (examples/make_package/tasks file)
     textproc/dictem
     devel/autoconf wip/libmaa
     devel/gmake wip/libmaa
     wip/libmaa wip/dict-server
     wip/libmaa wip/dict-client
     devel/m4 wip/dict-server
     devel/byacc wip/dict-server
     devel/byacc wip/dict-client
     devel/flex wip/dict-server
     devel/flex wip/dict-client
     devel/glib2
     devel/libjudy
   command (examples/make_package/cmd__flex)
     #!/usr/bin/awk -f
     {
        print $0
        if ($0 == &quot;devel/flex&quot;)
           print &quot;failure&quot;
        else
           print &quot;success&quot;
        print &quot;&quot;       # end of task marker
        fflush()
     }
   output of &quot;paexec -s -l -c cmd__flex -n +10 \
              &lt; tasks&quot;
     3 devel/autoconf
     3 success
     4 devel/gmake
     4 success
     7 devel/m4
     7 success
     8 devel/byacc
     8 success
     9 devel/flex
     9 failure
     9 devel/flex wip/dict-server wip/dict-client 
     10 devel/glib2
     10 success
     11 devel/libjudy
     11 success
     1 textproc/dictem
     1 success
     2 wip/libmaa
     2 success
    </pre> </dd> 
<dt><b>-z</b></dt> 
<dd>If applied, read/<b><a href="/docs/linux/man/2-write/">write</a></b>(2) operations from/to nodes becomes not critical. In case paexec has lost connection to the node, it will reassign failed task to another node and, if -s applied, will output &quot;fatal&quot; string to stdout (&quot;success&quot; + &quot;failure&quot; + &quot;fatal&quot;). This makes paexec resistant to the I/O errors, as a result you can create paexec clusters even over network consisting of unreliable hosts (Internet?). Failed hosts are marked as such and will not be used during the current run of paexec.</dd> 
<dt><b>-Z</b> <i>timeout</i></dt> 
<dd>When <i>-z</i> applied, if a <i>command</i> fails, appropriate node is marked as broken and is excluded from the following task distribution. But if <b>-Z</b> applied, every <i>timeout</i> seconds an attempt to rerun a command on a failed node is made. <i>-Z</i> implies <i>-z</i>. This option makes possible to organize clusters over unreliable networks/hardware.</dd> 
<dt><b>-w</b></dt> 
<dd>If <i>-Z</i> option were applied, <b>paexec</b> exits with error if <b>ALL</b> nodes failed. With <b>-w</b> it will not exit and will wait for restoring nodes.</dd> 
<dt><b>-m</b> s=<i>success</i></dt> 
<dd>Set an alternative string for 'success' message.</dd> 
<dt><b>-m</b> f=<i>failure</i></dt> 
<dd>Set an alternative string for 'failure' message.</dd> 
<dt><b>-m</b> F=<i>fatal</i></dt> 
<dd>Set an alternative string for 'fatal' message. An empty string for 'fatal' means it will not be output to stdout in case of fatal error.</dd> 
<dt><b>-m</b> t=<i>eot</i></dt> 
<dd>Set an alternative string for EOT message.</dd> 
<dt><b>-m</b> d=<i>delimiter</i></dt> 
<dd>Set an alternative string for tasks delimiter (for <i>-g</i> mode). Delimiter should be at most one character. No delimiter means an entire input line is treated as a task.</dd> 
<dt><b>-m</b> w=<i>weight</i></dt> 
<dd>Set an alternative string for &quot;weight:&quot; message.</dd> 
<dt><b>-W</b> <i>num</i></dt> 
<dd>When multiple machines or CPUs are used for tasks processing, it makes sense to start &quot;heavier&quot; tasks as soon as possible in order to minimize total calculatiion time. If <b>-W</b> is specified, special weight is assigned to each tasks which is used for reordering tasks. If <i>num</i> is 0, weights themselves are used for reordering tasks. The bigger weight is, the more priority of the task is. If <i>num</i> is 1, the total weight of task is a sum of its own weight (specified on input) and weights of all tasks depending on it directly or indirectly. If <i>num</i> is 2, the total weight of task is a maximum value of task's own weight and weights of all tasks depending on it directly or indirectly. Weights are specified with a help of &quot;weight:&quot; keyword (unless <i>-m w=</i> was specified). If weight is not specified, it defaults to 1. The following is the example for input graph of tasks with weights.  <pre>  weight: gtk2 30
  weight: glib2 20
  gtk2 firefox
  weight: firefox 200
  glib2 gtk2
  weight: qt4 200
  weight: kcachegrind 2
  qt4 kcachegrind
  qt4 djview4
  tiff djview4
  png djview4
  weight: twm 1
  weight: gqview 4
    </pre> </dd> 
<dt><b>-y</b></dt> 
<dd>If applied, the magic string is used as an end-of-task marker instead of empty line. It is unlikely that this line appears on <i>command</i>'s output. This option has higher priority than PAEXEC_EOT environment variable.</dd> 
<dt><b>-0</b></dt> 
<dd>Change paexec to expect NUL character as a line separator instead of newline. This is expected to be used in concert with the -print0 function in <b><a href="/docs/linux/man/1-find/">find</a></b>(1).</dd> 
<dt><b>-J</b> <i>replstr</i></dt> 
<dd>Execute <i>command</i> for each <i>task</i>, replacing one or more occurrences of <i>replstr</i> with the entire <i>task</i>. Only 2-character <i>replstr</i> is allowed. Tale a note that such replacement works only if shell variable expansion is allowed in appropriate part of command (if <b>-c</b> is applied) or if free argument is exactly a <i>replstr</i> (if <b>-C</b> is applied). This option implies -x.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>1.</dt> 
<dd> <pre> paexec -t '/usr/bin/ssh -x' -n 'host1 host2 host3' \
        -le -g -c calculate-me &lt; tasks.txt |
 paexec_reorder -Mf -Sl
    </pre> </dd> 
<dt>2.</dt> 
<dd> <pre> ls -1 *.wav | paexec -x -n +4 -c 'oggenc -Q'
    </pre> </dd> 
<dt>3.</dt> 
<dd> <pre> ls -1 *.wav | paexec -xCil -n+4 flac -f --silent
    </pre> </dd> 
<dt>4.</dt> 
<dd> <pre> { uname -s; uname -r; uname -m; } |
 paexec -x -lp -n+2 -c banner |
 paexec_reorder -l
    </pre> </dd> 
<dt>5.</dt> 
<dd> <pre>  find . -name '*.dat' -print0 |
  paexec -0 -n+10 -C -J// scp // remoteserver:/remote/path
    </pre> </dd> 
<dt>6.</dt> 
<dd> <pre>  ls -1 *.txt | paexec -n+10 -J%% -c 'awk &quot;BEGIN {print toupper(\&quot;%%\&quot;)}&quot;'
    </pre> </dd>
</dl>
<p>For more examples see paexec.pdf and examples/ subdirectory in the distribution.</p> <h2>NOTES</h2>
<p><b><a href="/docs/linux/man/2-select/">select</a></b>(2) system call and non-blocking <b><a href="/docs/linux/man/2-read/">read</a></b>(2) are used to read result lines from <i>nodes</i>.</p>
<p>At the moment blocking <b><a href="/docs/linux/man/2-write/">write</a></b>(2) is used to send <i>task</i> to the <i>node</i>. This may slow down an entire processing if <i>tasks</i> are too big. So, it is recommended to use shorter <i>tasks</i>, for example, filename or URI (several tens of bytes in size) instead of multi-megabyte content. Though this may be fixed in the future.</p>
<p>Original paexec tarball contains a number of sample of use in presentation/paexec.pdf file. After installation you can find this file under share/doc/paexec/paexec.pdf or nearby.</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt><i>PAEXEC_BUFSIZE</i></dt> 
<dd>Overrides the compile time <i>initial</i> size for internal buffers used to store tasks and the result lines. Versions of <b>paexec</b> prior to 0.9.0 used this value as a <i>maximum</i> buffer size. Now internal buffers are resized automatically. If unsure, do not set PAEXEC_BUFSIZE variable. See the default value in Makefile.</dd> 
<dt><i>PAEXEC_ENV</i></dt> 
<dd>A list of variables passed to <i>command</i>.</dd> 
<dt><i>PAEXEC_EOT</i></dt> 
<dd>This variable sets the end-of-task marker which is an empty line by default. Also, through this variable an end-of-task marker is passed to all <i>command</i>s.</dd> 
<dt><i>PAEXEC_NODES</i></dt> 
<dd>Unless option <b>-n</b> was applied, this variables specifies the nodes.</dd> 
<dt><i>PAEXEC_TRANSPORT</i></dt> 
<dd>Unless option <b>-t</b> was applied, this variables specifies the transport.</dd>
</dl> <h2>BUGS/FEEDBACK</h2>
<p>Please send any comments, questions, bug reports etc. to me by e-mail or (even better) register them at sourceforge project home. Feature requests are also welcomed.</p> <h2>HOME</h2>
<p>&lt;http://sourceforge.net/projects/paexec&gt;</p> <h2>SEE ALSO <b><a href="/docs/linux/man/1-ssh/">ssh</a></b>(1) <b><a href="/docs/linux/man/1-rsh/">rsh</a></b>(1) <b><a href="/docs/linux/man/2-select/">select</a></b>(2) <b><a href="/docs/linux/man/2-read/">read</a></b>(2) <b><a href="/docs/linux/man/2-write/">write</a></b>(2)</h2>
