---
title: "parallel_book(7)"
name: "parallel_book"
section: "7"
letter: "p"
url: "/docs/linux/man/7-parallel_book/"
description: "parallel_book"
---

<h2>Why should you read this book?</h2>
<p>If you write shell scripts to do the same processing for different input, then GNU <b>parallel</b> will make your life easier and make your scripts run faster.</p>
<p>The book is written so you get the juicy parts first: The goal is that you read just enough to get you going. GNU <b>parallel</b> has an overwhelming amount of special features to help in different situations, and to avoid overloading you with information, the most used features are presented first.</p>
<p>All the examples are tested in Bash, and most will work in other shells, too, but there are a few exceptions. So you are recommended to use Bash while testing out the examples.</p> <h2>Learn GNU Parallel in 5 minutes</h2>
<p>You just need to run commands in parallel. You do not care about fine tuning.</p>
<p>To get going please run this to make some example files:</p>

<pre>  # If your system does not have 'seq', replace 'seq' with 'jot'
  seq 5 | parallel seq {} '&gt;' example.{}
</pre> <h3>Input sources</h3>
<p>GNU <b>parallel</b> reads values from input sources. One input source is the command line. The values are put after <b>:::</b> :</p>

<pre>  parallel echo ::: 1 2 3 4 5
</pre>
<p>This makes it easy to run the same program on some files:</p>

<pre>  parallel wc ::: example.*
</pre>
<p>If you give multiple <b>:::</b>s, GNU <b>parallel</b> will generate all combinations:</p>

<pre>  parallel wc ::: -l -c ::: example.*
</pre>
<p>GNU <b>parallel</b> can also read the values from stdin (standard input):</p>

<pre>  seq 5 | parallel echo
</pre> <h3>Building the command line</h3>
<p>The command line is put before the <b>:::</b>. It can contain contain a command and options for the command:</p>

<pre>  parallel wc -l ::: example.*
</pre>
<p>The command can contain multiple programs. Just remember to quote characters that are interpreted by the shell (such as <b>;</b>):</p>

<pre>  parallel echo counting lines';' wc -l ::: example.*
</pre>
<p>The value will normally be appended to the command, but can be placed anywhere by using the replacement string <b>{}</b>:</p>

<pre>  parallel echo counting {}';' wc -l {} ::: example.*
</pre>
<p>When using multiple input sources you use the positional replacement strings <b>{1}</b> and <b>{2}</b>:</p>

<pre>  parallel echo count {1} in {2}';' wc {1} {2} ::: -l -c ::: example.*
</pre>
<p>You can check what will be run with <b>--dry-run</b>:</p>

<pre>  parallel --dry-run echo count {1} in {2}';' wc {1} {2} ::: -l -c ::: example.*
</pre>
<p>This is a good idea to do for every command until you are comfortable with GNU <b>parallel</b>.</p> <h3>Controlling the output</h3>
<p>The output will be printed as soon as the command completes. This means the output may come in a different order than the input:</p>

<pre>  parallel sleep {}';' echo {} done ::: 5 4 3 2 1
</pre>
<p>You can force GNU <b>parallel</b> to print in the order of the values with <b>--keep-order</b>/<b>-k</b>. This will still run the commands in parallel. The output of the later jobs will be delayed, until the earlier jobs are printed:</p>

<pre>  parallel -k sleep {}';' echo {} done ::: 5 4 3 2 1
</pre> <h3>Controlling the execution</h3>
<p>If your jobs are compute intensive, you will most likely run one job for each core in the system. This is the default for GNU <b>parallel</b>.</p>
<p>But sometimes you want more jobs running. You control the number of job slots with <b>-j</b>. Give <b>-j</b> the number of jobs to run in parallel:</p>

<pre>  parallel -j50 \
    wget https://ftpmirror.gnu.org/parallel/parallel-{1}{2}22.tar.bz2 \
    ::: 2012 2013 2014 2015 2016 \
    ::: 01 02 03 04 05 06 07 08 09 10 11 12
</pre> <h3>Pipe mode</h3>
<p>GNU <b>parallel</b> can also pass blocks of data to commands on stdin (standard input):</p>

<pre>  seq 1000000 | parallel --pipe wc
</pre>
<p>This can be used to process big text files. By default GNU <b>parallel</b> splits on \n (newline) and passes a block of around 1 MB to each job.</p> <h3>That's it</h3>
<p>You have now learned the basic use of GNU <b>parallel</b>. This will probably cover most cases of your use of GNU <b>parallel</b>.</p>
<p>The rest of this document will go into more details on each of the sections and cover special use cases.</p> <h2>Learn GNU Parallel in an hour</h2>
<p>In this part we will dive deeper into what you learned in the first 5 minutes.</p>
<p>To get going please run this to make some example files:</p>

<pre>  seq 6 &gt; seq6
  seq 6 -1 1 &gt; seq-6
</pre> <h3>Input sources</h3>
<p>On top of the command line, input sources can also be stdin (standard input or '-'), files and fifos and they can be mixed. Files are given after <b>-a</b> or <b>::::</b>. So these all do the same:</p>

<pre>  parallel echo Dice1={1} Dice2={2} ::: 1 2 3 4 5 6 ::: 6 5 4 3 2 1
  parallel echo Dice1={1} Dice2={2} :::: &lt;(seq 6) :::: &lt;(seq 6 -1 1)
  parallel echo Dice1={1} Dice2={2} :::: seq6 seq-6
  parallel echo Dice1={1} Dice2={2} :::: seq6 :::: seq-6
  parallel -a seq6 -a seq-6 echo Dice1={1} Dice2={2}
  parallel -a seq6 echo Dice1={1} Dice2={2} :::: seq-6
  parallel echo Dice1={1} Dice2={2} ::: 1 2 3 4 5 6 :::: seq-6
  cat seq-6 | parallel echo Dice1={1} Dice2={2} :::: seq6 -
</pre>
<p>If stdin (standard input) is the only input source, you do not need the '-':</p>

<pre>  cat seq6 | parallel echo Dice1={1}
</pre>
<p><i>Linking input sources</i></p>
<p>You can link multiple input sources with <b>:::+</b> and <b>::::+</b>:</p>

<pre>  parallel echo {1}={2} ::: I II III IV V VI :::+ 1 2 3 4 5 6
  parallel echo {1}={2} ::: I II III IV V VI ::::+ seq6
</pre>
<p>The <b>:::+</b> (and <b>::::+</b>) will link each value to the corresponding value in the previous input source, so value number 3 from the first input source will be linked to value number 3 from the second input source.</p>
<p>You can combine <b>:::+</b> and <b>:::</b>, so you link 2 input sources, but generate all combinations with other input sources:</p>

<pre>  parallel echo Dice1={1}={2} Dice2={3}={4} ::: I II III IV V VI ::::+ seq6 \
    ::: VI V IV III II I ::::+ seq-6
</pre> <h3>Building the command line</h3>
<p><i>The command</i></p>
<p>The command can be a script, a binary or a Bash function if the function is exported using <b>export -f</b>:</p>

<pre>  # Works only in Bash
  my_func() {
    echo in my_func &quot;$1&quot;
  }
  export -f my_func
  parallel my_func ::: 1 2 3
</pre>
<p>If the command is complex, it often improves readability to make it into a function.</p>
<p><i>The replacement strings</i></p>
<p>GNU <b>parallel</b> has some replacement strings to make it easier to refer to the input read from the input sources.</p>
<p>If the input is <b>mydir/mysubdir/myfile.myext</b> then:</p>

<pre>  {} = mydir/mysubdir/myfile.myext
  {.} = mydir/mysubdir/myfile
  {/} = myfile.myext
  {//} = mydir/mysubdir
  {/.} = myfile
  {#} = the sequence number of the job
  {%} = the job slot number
</pre>
<p>When a job is started it gets a sequence number that starts at 1 and increases by 1 for each new job. The job also gets assigned a slot number. This number is from 1 to the number of jobs running in parallel. It is unique between the running jobs, but is re-used as soon as a job finishes.</p>
<p>The positional replacement strings</p>
<p>The replacement strings have corresponding positional replacement strings. If the value from the 3rd input source is <b>mydir/mysubdir/myfile.myext</b>:</p>

<pre>  {3} = mydir/mysubdir/myfile.myext
  {3.} = mydir/mysubdir/myfile
  {3/} = myfile.myext
  {3//} = mydir/mysubdir
  {3/.} = myfile
</pre>
<p>So the number of the input source is simply prepended inside the {}'s.</p> <h2>Replacement strings</h2>
<p>--plus replacement strings</p>
<p>change the replacement string (-I --extensionreplace --basenamereplace --basenamereplace --dirnamereplace --basenameextensionreplace --seqreplace --slotreplace</p>
<p>--header with named replacement string</p>
<p>{= =}</p>
<p>Dynamic replacement strings</p> <h3>Defining replacement strings</h3> <h3>Copying environment</h3>
<p>env_parallel</p> <h3>Controlling the output</h3>
<p><i>parset</i></p>
<p><b>parset</b> is a shell function to get the output from GNU <b>parallel</b> into shell variables.</p>
<p><b>parset</b> is fully supported for <b>Bash/Zsh/Ksh</b> and partially supported for <b>ash/dash</b>. I will assume you run <b>Bash</b>.</p>
<p>To activate <b>parset</b> you have to run:</p>

<pre>  . `which env_parallel.bash`
</pre>
<p>(replace <b>bash</b> with your shell's name).</p>
<p>Then you can run:</p>

<pre>  parset a,b,c seq ::: 4 5 6
  echo &quot;$c&quot;
</pre>
<p>or:</p>

<pre>  parset 'a b c' seq ::: 4 5 6
  echo &quot;$c&quot;
</pre>
<p>If you give a single variable, this will become an array:</p>

<pre>  parset arr seq ::: 4 5 6
  echo &quot;${arr[1]}&quot;
</pre>
<p><b>parset</b> has one limitation: If it reads from a pipe, the output will be lost.</p>

<pre>  echo This will not work | parset myarr echo
  echo Nothing: &quot;${myarr[*]}&quot;
</pre>
<p>Instead you can do this:</p>

<pre>  echo This will work &gt; tempfile
  parset myarr echo &lt; tempfile
  echo ${myarr[*]}
</pre>
<p>sql cvs</p> <h3>Controlling the execution</h3>
<p>--dryrun -v</p> <h3>Remote execution</h3>
<p>For this section you must have <b>ssh</b> access with no password to 2 servers: <b>$server1</b><b></b> and <b></b><b>$server2</b><b></b>.</p>

<pre>  server1=server.example.com
  server2=server2.example.net
</pre>
<p>So you must be able to do this:</p>

<pre>  ssh $server1 echo works
  ssh $server2 echo works
</pre>
<p>It can be setup by running 'ssh-keygen -t dsa; ssh-copy-id $server1' and using an empty passphrase. Or you can use <b>ssh-agent</b>.</p>
<p><i>Workers</i></p>
<p><i>--transferfile</i></p>
<p><b>--transferfile</b> <i>filename</i> will transfer <i>filename</i> to the worker. <i>filename</i> can contain a replacement string:</p>

<pre>  parallel -S $server1,$server2 --transferfile {} wc ::: example.*
  parallel -S $server1,$server2 --transferfile {2} \
     echo count {1} in {2}';' wc {1} {2} ::: -l -c ::: example.*
</pre>
<p>A shorthand for <b>--transferfile {}</b> is <b>--transfer</b>.</p>
<p><i>--return</i></p>
<p><i>--cleanup</i></p>
<p>A shorthand for <b>--transfer --return {} --cleanup</b> is <b>--trc {}</b>.</p> <h3>Pipe mode</h3>
<p>--pipepart</p> <h3>That's it</h3> <h2>Advanced usage</h2>
<p>parset fifo, cmd substitution, arrayelements, array with var names and cmds, env_parset</p>
<p>env_parallel</p>
<p>Interfacing with R.</p>
<p>Interfacing with JSON/jq</p>
<p>4dl() { <br/> board=&quot;$(printf -- '%s' &quot;${1}&quot; | cut -d '/' -f4)&quot; <br/> thread=&quot;$(printf -- '%s' &quot;${1}&quot; | cut -d '/' -f6)&quot; <br/> wget -qO- &quot;https://a.4cdn.org/${board}/thread/${thread}.json&quot; | <br/> jq -r ' <br/> .posts <br/> | map(select(.tim != null)) <br/> | map((.tim | tostring) + .ext) <br/> | map(&quot;https://i.4cdn.org/'&quot;${board}&quot;'/&quot;+.)[] <br/> ' | <br/> parallel --gnu -j 0 wget -nv }</p>
<p>Interfacing with XML/?</p>
<p>Interfacing with HTML/?</p> <h3>Controlling the execution</h3>
<p>--termseq</p> <h3>Remote execution</h3>
<p>seq 10 | parallel --sshlogin 'ssh -i &quot;key.pem&quot; a@b.com' echo</p>
<p>seq 10 | PARALLEL_SSH='ssh -i &quot;key.pem&quot;' parallel --sshlogin a@b.com echo</p>
<p>seq 10 | parallel --ssh 'ssh -i &quot;key.pem&quot;' --sshlogin a@b.com echo</p>
<p>ssh-agent</p>
<p>The sshlogin file format</p>
<p>Check if servers are up</p>
