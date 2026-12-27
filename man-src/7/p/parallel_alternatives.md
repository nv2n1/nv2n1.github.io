---
title: "parallel_alternatives(7)"
name: "parallel_alternatives"
section: "7"
letter: "p"
url: "/docs/linux/man/7-parallel_alternatives/"
description: "parallel_alternatives – Alternatives to GNU parallel"
---

<p>parallel_alternatives – Alternatives to GNU parallel</p> <h2>DIFFERENCES BETWEEN GNU Parallel AND ALTERNATIVES</h2>
<p>There are a lot programs that share functionality with GNU <b>parallel</b>. Some of these are specialized tools, and while GNU <b>parallel</b> can emulate many of them, a specialized tool can be better at a given task. GNU <b>parallel</b> strives to include the best of the general functionality without sacrificing ease of use.</p>
<p><b>parallel</b> has existed since 2002-01-06 and as GNU <b>parallel</b> since 2010. A lot of the alternatives have not had the vitality to survive that long, but have come and gone during that time.</p>
<p>GNU <b>parallel</b> is actively maintained with a new release every month since 2010. Most other alternatives are fleeting interests of the developers with irregular releases and only maintained for a few years.</p> <h3>SUMMARY LEGEND</h3>
<p>The following features are in some of the comparable tools:</p>
<p><i>Inputs</i></p>
<dl> 
<dt>I1. Arguments can be read from stdin</dt> 
 
<dt>I2. Arguments can be read from a file</dt> 
 
<dt>I3. Arguments can be read from multiple files</dt> 
 
<dt>I4. Arguments can be read from command line</dt> 
 
<dt>I5. Arguments can be read from a table</dt> 
 
<dt>I6. Arguments can be read from the same file using #! (shebang)</dt> 
 
<dt>I7. Line oriented input as default (Quoting of special chars not needed)</dt> 

</dl>
<p><i>Manipulation of input</i></p>
<dl> 
<dt>M1. Composed command</dt> 
 
<dt>M2. Multiple arguments can fill up an execution line</dt> 
 
<dt>M3. Arguments can be put anywhere in the execution line</dt> 
 
<dt>M4. Multiple arguments can be put anywhere in the execution line</dt> 
 
<dt>M5. Arguments can be replaced with context</dt> 
 
<dt>M6. Input can be treated as the complete command line</dt> 

</dl>
<p><i>Outputs</i></p>
<dl> 
<dt>O1. Grouping output so output from different jobs do not mix</dt> 
 
<dt>O2. Send stderr (standard error) to stderr (standard error)</dt> 
 
<dt>O3. Send stdout (standard output) to stdout (standard output)</dt> 
 
<dt>O4. Order of output can be same as order of input</dt> 
 
<dt>O5. Stdout only contains stdout (standard output) from the command</dt> 
 
<dt>O6. Stderr only contains stderr (standard error) from the command</dt> 
 
<dt>O7. Buffering on disk</dt> 
 
<dt>O8. No temporary files left if killed</dt> 
 
<dt>O9. Test if disk runs full during run</dt> 
 
<dt>O10. Output of a line bigger than 4 GB</dt> 

</dl>
<p><i>Execution</i></p>
<dl> 
<dt>E1. Run jobs in parallel</dt> 
 
<dt>E2. List running jobs</dt> 
 
<dt>E3. Finish running jobs, but do not start new jobs</dt> 
 
<dt>E4. Number of running jobs can depend on number of cpus</dt> 
 
<dt>E5. Finish running jobs, but do not start new jobs after first failure</dt> 
 
<dt>E6. Number of running jobs can be adjusted while running</dt> 
 
<dt>E7. Only spawn new jobs if load is less than a limit</dt> 

</dl>
<p><i>Remote execution</i></p>
<dl> 
<dt>R1. Jobs can be run on remote computers</dt> 
 
<dt>R2. Basefiles can be transferred</dt> 
 
<dt>R3. Argument files can be transferred</dt> 
 
<dt>R4. Result files can be transferred</dt> 
 
<dt>R5. Cleanup of transferred files</dt> 
 
<dt>R6. No config files needed</dt> 
 
<dt>R7. Do not run more than SSHD's MaxStartups can handle</dt> 
 
<dt>R8. Configurable SSH command</dt> 
 
<dt>R9. Retry if connection breaks occasionally</dt> 

</dl>
<p><i>Semaphore</i></p>
<dl> 
<dt>S1. Possibility to work as a mutex</dt> 
 
<dt>S2. Possibility to work as a counting semaphore</dt> 

</dl>
<p><i>Legend</i></p>
<dl> 
<dt>- = no</dt> 
 
<dt>x = not applicable</dt> 
 
<dt>ID = yes</dt> 

</dl>
<p>As every new version of the programs are not tested the table may be outdated. Please file a bug report if you find errors (See REPORTING BUGS).</p>
<p>parallel:</p>
<dl> 
<dt>I1 I2 I3 I4 I5 I6 I7</dt> 
 
<dt>M1 M2 M3 M4 M5 M6</dt> 
 
<dt>O1 O2 O3 O4 O5 O6 O7 O8 O9 O10</dt> 
 
<dt>E1 E2 E3 E4 E5 E6 E7</dt> 
 
<dt>R1 R2 R3 R4 R5 R6 R7 R8 R9</dt> 
 
<dt>S1 S2</dt> 

</dl> <h3>DIFFERENCES BETWEEN xargs AND GNU Parallel</h3>
<p>Summary (see legend above):</p>
<dl> 
<dt>I1 I2 - - - - -</dt> 
 
<dt>- M2 M3 - - -</dt> 
 
<dt>- O2 O3 - O5 O6</dt> 
 
<dt>E1 - - - - - -</dt> 
 
<dt>- - - - - x - - -</dt> 
 
<dt>- -</dt> 

</dl>
<p><b>xargs</b> offers some of the same possibilities as GNU <b>parallel</b>.</p>
<p><b>xargs</b> deals badly with special characters (such as space, \, ' and &quot;). To see the problem try this:</p>

<pre>  touch important_file
  touch 'not important_file'
  ls not* | xargs rm
  mkdir -p &quot;My brother's 12\&quot; records&quot;
  ls | xargs rmdir
  touch 'c:\windows\system32\clfs.sys'
  echo 'c:\windows\system32\clfs.sys' | xargs ls -l
</pre>
<p>You can specify <b>-0</b>, but many input generators are not optimized for using <b>NUL</b> as separator but are optimized for <b>newline</b> as separator. E.g. <b>awk</b>, <b>ls</b>, <b>echo</b>, <b>tar -v</b>, <b>head</b> (requires using <b>-z</b>), <b>tail</b> (requires using <b>-z</b>), <b>sed</b> (requires using <b>-z</b>), <b>perl</b> (<b>-0</b> and \0 instead of \n), <b>locate</b> (requires using <b>-0</b>), <b>find</b> (requires using <b>-print0</b>), <b>grep</b> (requires using <b>-z</b> or <b>-Z</b>), <b>sort</b> (requires using <b>-z</b>).</p>
<p>GNU <b>parallel</b>'s newline separation can be emulated with:</p>

<pre>  cat | xargs -d &quot;\n&quot; -n1 command
</pre>
<p><b>xargs</b> can run a given number of jobs in parallel, but has no support for running number-of-cpu-cores jobs in parallel.</p>
<p><b>xargs</b> has no support for grouping the output, therefore output may run together, e.g. the first half of a line is from one process and the last half of the line is from another process. The example <b>Parallel grep</b> cannot be done reliably with <b>xargs</b> because of this. To see this in action try:</p>

<pre>  parallel perl -e &quot;'&quot;'$a=&quot;1&quot;.&quot;{}&quot;x10000000;print $a,&quot;\n&quot;'&quot;'&quot; \
    '&gt;' {} ::: a b c d e f g h
  # Serial = no mixing = the wanted result
  # 'tr -s a-z' squeezes repeating letters into a single letter
  echo a b c d e f g h | xargs -P1 -n1 grep 1 | tr -s a-z
  # Compare to 8 jobs in parallel
  parallel -kP8 -n1 grep 1 ::: a b c d e f g h | tr -s a-z
  echo a b c d e f g h | xargs -P8 -n1 grep 1 | tr -s a-z
  echo a b c d e f g h | xargs -P8 -n1 grep --line-buffered 1 | \
    tr -s a-z
</pre>
<p>Or try this:</p>

<pre>  slow_seq() {
    echo Count to &quot;$@&quot;
    seq &quot;$@&quot; |
      perl -ne '$|=1; for(split//){ print; select($a,$a,$a,0.100);}'
  }
  export -f slow_seq
  # Serial = no mixing = the wanted result
  seq 8 | xargs -n1 -P1 -I {} bash -c 'slow_seq {}'
  # Compare to 8 jobs in parallel
  seq 8 | parallel -P8 slow_seq {}
  seq 8 | xargs -n1 -P8 -I {} bash -c 'slow_seq {}'
</pre>
<p><b>xargs</b> has no support for keeping the order of the output, therefore if running jobs in parallel using <b>xargs</b> the output of the second job cannot be postponed till the first job is done.</p>
<p><b>xargs</b> has no support for running jobs on remote computers.</p>
<p><b>xargs</b> has no support for context replace, so you will have to create the arguments.</p>
<p>If you use a replace string in <b>xargs</b> (<b>-I</b>) you can not force <b>xargs</b> to use more than one argument.</p>
<p>Quoting in <b>xargs</b> works like <b>-q</b> in GNU <b>parallel</b>. This means composed commands and redirection require using <b>bash -c</b>.</p>

<pre>  ls | parallel &quot;wc {} &gt;{}.wc&quot;
  ls | parallel &quot;echo {}; ls {}|wc&quot;
</pre>
<p>becomes (assuming you have 8 cores and that none of the filenames contain space, &quot; or ').</p>

<pre>  ls | xargs -d &quot;\n&quot; -P8 -I {} bash -c &quot;wc {} &gt;{}.wc&quot;
  ls | xargs -d &quot;\n&quot; -P8 -I {} bash -c &quot;echo {}; ls {}|wc&quot;
</pre>
<p>A more extreme example can be found on: https://unix.stackexchange.com/q/405552/</p>
<p>https://www.gnu.org/software/findutils/</p> <h3>DIFFERENCES BETWEEN find -exec AND GNU Parallel</h3>
<p>Summary (see legend above):</p>
<dl> 
<dt>- - - x - x -</dt> 
 
<dt>- M2 M3 - - - -</dt> 
 
<dt>- O2 O3 O4 O5 O6</dt> 
 
<dt>- - - - - - -</dt> 
 
<dt>- - - - - - - - -</dt> 
 
<dt>x x</dt> 

</dl>
<p><b>find -exec</b> offers some of the same possibilities as GNU <b>parallel</b>.</p>
<p><b>find -exec</b> only works on files. Processing other input (such as hosts or URLs) will require creating these inputs as files. <b>find</b> <b>-exec</b> has no support for running commands in parallel.</p>
<p>https://www.gnu.org/software/findutils/ (Last checked: 2019-01)</p> <h3>DIFFERENCES BETWEEN make -j AND GNU Parallel</h3>
<p>Summary (see legend above):</p>
<dl> 
<dt>- - - - - - -</dt> 
 
<dt>- - - - - -</dt> 
 
<dt>O1 O2 O3 - x O6</dt> 
 
<dt>E1 - - - E5 -</dt> 
 
<dt>- - - - - - - - -</dt> 
 
<dt>- -</dt> 

</dl>
<p><b>make -j</b> can run jobs in parallel, but requires a crafted Makefile to do this. That results in extra quoting to get filenames containing newlines to work correctly.</p>
<p><b>make -j</b> computes a dependency graph before running jobs. Jobs run by GNU <b>parallel</b> does not depend on each other.</p>
<p>(Very early versions of GNU <b>parallel</b> were coincidentally implemented using <b>make -j</b>).</p>
<p>https://www.gnu.org/software/make/ (Last checked: 2019-01)</p> <h3>DIFFERENCES BETWEEN ppss AND GNU Parallel</h3>
<p>Summary (see legend above):</p>
<dl> 
<dt>I1 I2 - - - - I7</dt> 
 
<dt>M1 - M3 - - M6</dt> 
 
<dt>O1 - - x - -</dt> 
 
<dt>E1 E2 ?E3 E4 - - -</dt> 
 
<dt>R1 R2 R3 R4 - - ?R7 ? ?</dt> 
 
<dt>- -</dt> 

</dl>
<p><b>ppss</b> is also a tool for running jobs in parallel.</p>
<p>The output of <b>ppss</b> is status information and thus not useful for using as input for another command. The output from the jobs are put into files.</p>
<p>The argument replace string ($ITEM) cannot be changed. Arguments must be quoted - thus arguments containing special characters (space '&quot;&amp;!*) may cause problems. More than one argument is not supported. Filenames containing newlines are not processed correctly. When reading input from a file null cannot be used as a terminator. <b>ppss</b> needs to read the whole input file before starting any jobs.</p>
<p>Output and status information is stored in ppss_dir and thus requires cleanup when completed. If the dir is not removed before running <b>ppss</b> again it may cause nothing to happen as <b>ppss</b> thinks the task is already done. GNU <b>parallel</b> will normally not need cleaning up if running locally and will only need cleaning up if stopped abnormally and running remote (<b>--cleanup</b> may not complete if stopped abnormally). The example <b>Parallel grep</b> would require extra postprocessing if written using <b>ppss</b>.</p>
<p>For remote systems PPSS requires 3 steps: config, deploy, and start. GNU <b>parallel</b> only requires one step.</p>
<p><i>EXAMPLES FROM ppss MANUAL</i></p>
<p>Here are the examples from <b>ppss</b>'s manual page with the equivalent using GNU <b>parallel</b>:</p>

<pre>  1$ ./ppss.sh standalone -d /path/to/files -c 'gzip '
  1$ find /path/to/files -type f | parallel gzip
  2$ ./ppss.sh standalone -d /path/to/files \
       -c 'cp &quot;$ITEM&quot; /destination/dir '
  2$ find /path/to/files -type f | parallel cp {} /destination/dir
  3$ ./ppss.sh standalone -f list-of-urls.txt -c 'wget -q '
  3$ parallel -a list-of-urls.txt wget -q
  4$ ./ppss.sh standalone -f list-of-urls.txt -c 'wget -q &quot;$ITEM&quot;'
  4$ parallel -a list-of-urls.txt wget -q {}
  5$ ./ppss config -C config.cfg -c 'encode.sh ' -d /source/dir \
       -m 192.168.1.100 -u ppss -k ppss-key.key -S ./encode.sh \
       -n nodes.txt -o /some/output/dir --upload --download;
     ./ppss deploy -C config.cfg
     ./ppss start -C config
  5$ # parallel does not use configs. If you want
     # a different username put it in nodes.txt: user@hostname
     find source/dir -type f |
       parallel --sshloginfile nodes.txt --trc {.}.mp3 \
         lame -a {} -o {.}.mp3 --preset standard --quiet
  6$ ./ppss stop -C config.cfg
  6$ killall -TERM parallel
  7$ ./ppss pause -C config.cfg
  7$ Press: CTRL-Z or killall -SIGTSTP parallel
  8$ ./ppss continue -C config.cfg
  8$ Enter: fg or killall -SIGCONT parallel
  9$ ./ppss.sh status -C config.cfg
  9$ killall -SIGUSR2 parallel
</pre>
<p>https://github.com/louwrentius/PPSS (Last checked: 2010-12)</p> <h3>DIFFERENCES BETWEEN pexec AND GNU Parallel</h3>
<p>Summary (see legend above):</p>
<dl> 
<dt>I1 I2 - I4 I5 - -</dt> 
 
<dt>M1 - M3 - - M6</dt> 
 
<dt>O1 O2 O3 - O5 O6</dt> 
 
<dt>E1 - - E4 - E6 -</dt> 
 
<dt>R1 - - - - R6 - - -</dt> 
 
<dt>S1 -</dt> 

</dl>
<p><b>pexec</b> is also a tool for running jobs in parallel.</p>
<p><i>EXAMPLES FROM pexec MANUAL</i></p>
<p>Here are the examples from <b>pexec</b>'s info page with the equivalent using GNU <b>parallel</b>:</p>

<pre>  1$ pexec -o sqrt-%s.dat -p &quot;$(seq 10)&quot; -e NUM -n 4 -c -- \
       'echo &quot;scale=10000;sqrt($NUM)&quot; | bc'
  1$ seq 10 | parallel -j4 'echo &quot;scale=10000;sqrt({})&quot; | \
       bc &gt; sqrt-{}.dat'
  2$ pexec -p &quot;$(ls myfiles*.ext)&quot; -i %s -o %s.sort -- sort
  2$ ls myfiles*.ext | parallel sort {} &quot;&gt;{}.sort&quot;
  3$ pexec -f image.list -n auto -e B -u star.log -c -- \
       'fistar $B.fits -f 100 -F id,x,y,flux -o $B.star'
  3$ parallel -a image.list \
       'fistar {}.fits -f 100 -F id,x,y,flux -o {}.star' 2&gt;star.log
  4$ pexec -r *.png -e IMG -c -o - -- \
       'convert $IMG ${IMG%.png}.jpeg ; &quot;echo $IMG: done&quot;'
  4$ ls *.png | parallel 'convert {} {.}.jpeg; echo {}: done'
  5$ pexec -r *.png -i %s -o %s.jpg -c 'pngtopnm | pnmtojpeg'
  5$ ls *.png | parallel 'pngtopnm &lt; {} | pnmtojpeg &gt; {}.jpg'
  6$ for p in *.png ; do echo ${p%.png} ; done | \
       pexec -f - -i %s.png -o %s.jpg -c 'pngtopnm | pnmtojpeg'
  6$ ls *.png | parallel 'pngtopnm &lt; {} | pnmtojpeg &gt; {.}.jpg'
  7$ LIST=$(for p in *.png ; do echo ${p%.png} ; done)
     pexec -r $LIST -i %s.png -o %s.jpg -c 'pngtopnm | pnmtojpeg'
  7$ ls *.png | parallel 'pngtopnm &lt; {} | pnmtojpeg &gt; {.}.jpg'
  8$ pexec -n 8 -r *.jpg -y unix -e IMG -c \
       'pexec -j -m blockread -d $IMG | \
        jpegtopnm | pnmscale 0.5 | pnmtojpeg | \
        pexec -j -m blockwrite -s th_$IMG'
  8$ # Combining GNU B&lt;parallel&gt; and GNU B&lt;sem&gt;.
     ls *jpg | parallel -j8 'sem --id blockread cat {} | jpegtopnm |' \
       'pnmscale 0.5 | pnmtojpeg | sem --id blockwrite cat &gt; th_{}'
     # If reading and writing is done to the same disk, this may be
     # faster as only one process will be either reading or writing:
     ls *jpg | parallel -j8 'sem --id diskio cat {} | jpegtopnm |' \
       'pnmscale 0.5 | pnmtojpeg | sem --id diskio cat &gt; th_{}'
</pre>
<p>https://www.gnu.org/software/pexec/ (Last checked: 2010-12)</p> <h3>DIFFERENCES BETWEEN xjobs AND GNU Parallel</h3>
<p><b>xjobs</b> is also a tool for running jobs in parallel. It only supports running jobs on your local computer.</p>
<p><b>xjobs</b> deals badly with special characters just like <b>xargs</b>. See the section <b>DIFFERENCES BETWEEN xargs AND GNU Parallel</b>.</p>
<p><i>EXAMPLES FROM xjobs MANUAL</i></p>
<p>Here are the examples from <b>xjobs</b>'s man page with the equivalent using GNU <b>parallel</b>:</p>

<pre>  1$ ls -1 *.zip | xjobs unzip
  1$ ls *.zip | parallel unzip
  2$ ls -1 *.zip | xjobs -n unzip
  2$ ls *.zip | parallel unzip &gt;/dev/null
  3$ find . -name '*.bak' | xjobs gzip
  3$ find . -name '*.bak' | parallel gzip
  4$ ls -1 *.jar | sed 's/\(.*\)/\1 &gt; \1.idx/' | xjobs jar tf
  4$ ls *.jar | parallel jar tf {} '&gt;' {}.idx
  5$ xjobs -s script
  5$ cat script | parallel
  6$ mkfifo /var/run/my_named_pipe;
     xjobs -s /var/run/my_named_pipe &amp;
     echo unzip 1.zip &gt;&gt; /var/run/my_named_pipe;
     echo tar cf /backup/myhome.tar /home/me &gt;&gt; /var/run/my_named_pipe
  6$ mkfifo /var/run/my_named_pipe;
     cat /var/run/my_named_pipe | parallel &amp;
     echo unzip 1.zip &gt;&gt; /var/run/my_named_pipe;
     echo tar cf /backup/myhome.tar /home/me &gt;&gt; /var/run/my_named_pipe
</pre>
<p>https://www.maier-komor.de/xjobs.html (Last checked: 2019-01)</p> <h3>DIFFERENCES BETWEEN prll AND GNU Parallel</h3>
<p><b>prll</b> is also a tool for running jobs in parallel. It does not support running jobs on remote computers.</p>
<p><b>prll</b> encourages using BASH aliases and BASH functions instead of scripts. GNU <b>parallel</b> supports scripts directly, functions if they are exported using <b>export -f</b>, and aliases if using <b>env_parallel</b>.</p>
<p><b>prll</b> generates a lot of status information on stderr (standard error) which makes it harder to use the stderr (standard error) output of the job directly as input for another program.</p>
<p><i>EXAMPLES FROM prll's MANUAL</i></p>
<p>Here is the example from <b>prll</b>'s man page with the equivalent using GNU <b>parallel</b>:</p>

<pre>  1$ prll -s 'mogrify -flip $1' *.jpg
  1$ parallel mogrify -flip ::: *.jpg
</pre>
<p>https://github.com/exzombie/prll (Last checked: 2019-01)</p> <h3>DIFFERENCES BETWEEN dxargs AND GNU Parallel</h3>
<p><b>dxargs</b> is also a tool for running jobs in parallel.</p>
<p><b>dxargs</b> does not deal well with more simultaneous jobs than SSHD's MaxStartups. <b>dxargs</b> is only built for remote run jobs, but does not support transferring of files.</p>
<p>https://web.archive.org/web/20120518070250/http://www. semicomplete.com/blog/geekery/distributed-xargs.html (Last checked: 2019-01)</p> <h3>DIFFERENCES BETWEEN mdm/middleman AND GNU Parallel</h3>
<p>middleman(mdm) is also a tool for running jobs in parallel.</p>
<p><i>EXAMPLES FROM middleman's WEBSITE</i></p>
<p>Here are the shellscripts of https://web.archive.org/web/20110728064735/http://mdm. berlios.de/usage.html ported to GNU <b>parallel</b>:</p>

<pre>  1$ seq 19 | parallel buffon -o - | sort -n &gt; result
     cat files | parallel cmd
     find dir -execdir sem cmd {} \;
</pre>
<p>https://github.com/cklin/mdm (Last checked: 2019-01)</p> <h3>DIFFERENCES BETWEEN xapply AND GNU Parallel</h3>
<p><b>xapply</b> can run jobs in parallel on the local computer.</p>
<p><i>EXAMPLES FROM xapply's MANUAL</i></p>
<p>Here are the examples from <b>xapply</b>'s man page with the equivalent using GNU <b>parallel</b>:</p>

<pre>  1$ xapply '(cd %1 &amp;&amp; make all)' */
  1$ parallel 'cd {} &amp;&amp; make all' ::: */
  2$ xapply -f 'diff %1 ../version5/%1' manifest | more
  2$ parallel diff {} ../version5/{} &lt; manifest | more
  3$ xapply -p/dev/null -f 'diff %1 %2' manifest1 checklist1
  3$ parallel --link diff {1} {2} :::: manifest1 checklist1
  4$ xapply 'indent' *.c
  4$ parallel indent ::: *.c
  5$ find ~ksb/bin -type f ! -perm -111 -print | \
       xapply -f -v 'chmod a+x' -
  5$ find ~ksb/bin -type f ! -perm -111 -print | \
       parallel -v chmod a+x
  6$ find */ -... | fmt 960 1024 | xapply -f -i /dev/tty 'vi' -
  6$ sh &lt;(find */ -... | parallel -s 1024 echo vi)
  6$ find */ -... | parallel -s 1024 -Xuj1 vi
  7$ find ... | xapply -f -5 -i /dev/tty 'vi' - - - - -
  7$ sh &lt;(find ... | parallel -n5 echo vi)
  7$ find ... | parallel -n5 -uj1 vi
  8$ xapply -fn &quot;&quot; /etc/passwd
  8$ parallel -k echo &lt; /etc/passwd
  9$ tr ':' '\012' &lt; /etc/passwd | \
       xapply -7 -nf 'chown %1 %6' - - - - - - -
  9$ tr ':' '\012' &lt; /etc/passwd | parallel -N7 chown {1} {6}
  10$ xapply '[ -d %1/RCS ] || echo %1' */
  10$ parallel '[ -d {}/RCS ] || echo {}' ::: */
  11$ xapply -f '[ -f %1 ] &amp;&amp; echo %1' List | ...
  11$ parallel '[ -f {} ] &amp;&amp; echo {}' &lt; List | ...
</pre>
<p>https://www.databits.net/~ksb/msrc/local/bin/xapply/xapply.html (Last checked: 2010-12)</p> <h3>DIFFERENCES BETWEEN AIX apply AND GNU Parallel</h3>
<p><b>apply</b> can build command lines based on a template and arguments - very much like GNU <b>parallel</b>. <b>apply</b> does not run jobs in parallel. <b>apply</b> does not use an argument separator (like <b>:::</b>); instead the template must be the first argument.</p>
<p><i>EXAMPLES FROM IBM's KNOWLEDGE CENTER</i></p>
<p>Here are the examples from IBM's Knowledge Center and the corresponding command using GNU <b>parallel</b>:</p>
<p>To obtain results similar to those of the <b>ls</b> command, enter:</p>

<pre>  1$ apply echo *
  1$ parallel echo ::: *
</pre>
<p>To compare the file named a1 to the file named b1, and the file named a2 to the file named b2, enter:</p>

<pre>  2$ apply -2 cmp a1 b1 a2 b2
  2$ parallel -N2 cmp ::: a1 b1 a2 b2
</pre>
<p>To run the <b>who</b> command five times, enter:</p>

<pre>  3$ apply -0 who 1 2 3 4 5
  3$ parallel -N0 who ::: 1 2 3 4 5
</pre>
<p>To link all files in the current directory to the directory /usr/joe, enter:</p>

<pre>  4$ apply 'ln %1 /usr/joe' *
  4$ parallel ln {} /usr/joe ::: *
</pre>
<p>https://www-01.ibm.com/support/knowledgecenter/ ssw_aix_71/com.ibm.aix.cmds1/apply.htm (Last checked: 2019-01)</p> <h3>DIFFERENCES BETWEEN paexec AND GNU Parallel</h3>
<p><b>paexec</b> can run jobs in parallel on both the local and remote computers.</p>
<p><b>paexec</b> requires commands to print a blank line as the last output. This means you will have to write a wrapper for most programs.</p>
<p><b>paexec</b> has a job dependency facility so a job can depend on another job to be executed successfully. Sort of a poor-man's <b>make</b>.</p>
<p><i>EXAMPLES FROM paexec's EXAMPLE CATALOG</i></p>
<p>Here are the examples from <b>paexec</b>'s example catalog with the equivalent using GNU <b>parallel</b>:</p>
<p>1_div_X_run</p>

<pre>  1$ ../../paexec -s -l -c &quot;`pwd`/1_div_X_cmd&quot; -n +1 &lt;&lt;EOF [...]
  1$ parallel echo {} '|' `pwd`/1_div_X_cmd &lt;&lt;EOF [...]
</pre>
<p>all_substr_run</p>

<pre>  2$ ../../paexec -lp -c &quot;`pwd`/all_substr_cmd&quot; -n +3 &lt;&lt;EOF [...]
  2$ parallel echo {} '|' `pwd`/all_substr_cmd &lt;&lt;EOF [...]
</pre>
<p>cc_wrapper_run</p>

<pre>  3$ ../../paexec -c &quot;env CC=gcc CFLAGS=-O2 `pwd`/cc_wrapper_cmd&quot; \
             -n 'host1 host2' \
             -t '/usr/bin/ssh -x' &lt;&lt;EOF [...]
  3$ parallel echo {} '|' &quot;env CC=gcc CFLAGS=-O2 `pwd`/cc_wrapper_cmd&quot; \
             -S host1,host2 &lt;&lt;EOF [...]
     # This is not exactly the same, but avoids the wrapper
     parallel gcc -O2 -c -o {.}.o {} \
             -S host1,host2 &lt;&lt;EOF [...]
</pre>
<p>toupper_run</p>

<pre>  4$ ../../paexec -lp -c &quot;`pwd`/toupper_cmd&quot; -n +10 &lt;&lt;EOF [...]
  4$ parallel echo {} '|' ./toupper_cmd &lt;&lt;EOF [...]
     # Without the wrapper:
     parallel echo {} '| awk {print\ toupper\(\$0\)}' &lt;&lt;EOF [...]
</pre>
<p>https://github.com/cheusov/paexec (Last checked: 2010-12)</p> <h3>DIFFERENCES BETWEEN map(sitaramc) AND GNU Parallel</h3>
<p>Summary (see legend above):</p>
<dl> 
<dt>I1 - - I4 - - (I7)</dt> 
 
<dt>M1 (M2) M3 (M4) M5 M6</dt> 
 
<dt>- O2 O3 - O5 - - x x O10</dt> 
 
<dt>E1 - - - - - -</dt> 
 
<dt>- - - - - - - - -</dt> 
 
<dt>- -</dt> 

</dl>
<p>(I7): Only under special circumstances. See below.</p>
<p>(M2+M4): Only if there is a single replacement string.</p>
<p><b>map</b> rejects input with special characters:</p>

<pre>  echo &quot;The Cure&quot; &gt; My\ brother\'s\ 12\&quot;\ records
  ls | map 'echo %; wc %'
</pre>
<p>It works with GNU <b>parallel</b>:</p>

<pre>  ls | parallel 'echo {}; wc {}'
</pre>
<p>Under some circumstances it also works with <b>map</b>:</p>

<pre>  ls | map 'echo % works %'
</pre>
<p>But tiny changes make it reject the input with special characters:</p>

<pre>  ls | map 'echo % does not work &quot;%&quot;'
</pre>
<p>This means that many UTF-8 characters will be rejected. This is by design. From the web page: &quot;As such, programs that <i>quietly handle</i> <i>them, with no warnings at all,</i> are doing their users a disservice.&quot;</p>
<p><b>map</b> delays each job by 0.01 s. This can be emulated by using <b>parallel --delay 0.01</b>.</p>
<p><b>map</b> prints '+' on stderr when a job starts, and '-' when a job finishes. This cannot be disabled. <b>parallel</b> has <b>--bar</b> if you need to see progress.</p>
<p><b>map</b>'s replacement strings (% %D %B %E) can be simulated in GNU <b>parallel</b> by putting this in <b>~/.parallel/config</b>:</p>

<pre>  --rpl '%'
  --rpl '%D $_=Q(::dirname($_));'
  --rpl '%B s:.*/::;s:\.[^/.]+$::;'
  --rpl '%E s:.*\.::'
</pre>
<p><b>map</b> does not have an argument separator on the command line, but uses the first argument as command. This makes quoting harder which again may affect readability. Compare:</p>

<pre>  map -p 2 'perl -ne '&quot;'&quot;'/^\S+\s+\S+$/ and print $ARGV,&quot;\n&quot;'&quot;'&quot; *
  parallel -q perl -ne '/^\S+\s+\S+$/ and print $ARGV,&quot;\n&quot;' ::: *
</pre>
<p><b>map</b> can do multiple arguments with context replace, but not without context replace:</p>

<pre>  parallel --xargs echo 'BEGIN{'{}'}END' ::: 1 2 3
  map &quot;echo 'BEGIN{'%'}END'&quot; 1 2 3
</pre>
<p><b>map</b> has no support for grouping. So this gives the wrong results:</p>

<pre>  parallel perl -e '\$a=\&quot;1{}\&quot;x10000000\;print\ \$a,\&quot;\\n\&quot;' '&gt;' {} \
    ::: a b c d e f
  ls -l a b c d e f
  parallel -kP4 -n1 grep 1 ::: a b c d e f &gt; out.par
  map -n1 -p 4 'grep 1' a b c d e f &gt; out.map-unbuf
  map -n1 -p 4 'grep --line-buffered 1' a b c d e f &gt; out.map-linebuf
  map -n1 -p 1 'grep --line-buffered 1' a b c d e f &gt; out.map-serial
  ls -l out*
  md5sum out*
</pre>
<p><i>EXAMPLES FROM map's WEBSITE</i></p>
<p>Here are the examples from <b>map</b>'s web page with the equivalent using GNU <b>parallel</b>:</p>

<pre>  1$ ls *.gif | map convert % %B.png         # default max-args: 1
  1$ ls *.gif | parallel convert {} {.}.png
  2$ map &quot;mkdir %B; tar -C %B -xf %&quot; *.tgz   # default max-args: 1
  2$ parallel 'mkdir {.}; tar -C {.} -xf {}' :::  *.tgz
  3$ ls *.gif | map cp % /tmp                # default max-args: 100
  3$ ls *.gif | parallel -X cp {} /tmp
  4$ ls *.tar | map -n 1 tar -xf %
  4$ ls *.tar | parallel tar -xf
  5$ map &quot;cp % /tmp&quot; *.tgz
  5$ parallel cp {} /tmp ::: *.tgz
  6$ map &quot;du -sm /home/%/mail&quot; alice bob carol
  6$ parallel &quot;du -sm /home/{}/mail&quot; ::: alice bob carol
  or if you prefer running a single job with multiple args:
  6$ parallel -Xj1 &quot;du -sm /home/{}/mail&quot; ::: alice bob carol
  7$ cat /etc/passwd | map -d: 'echo user %1 has shell %7'
  7$ cat /etc/passwd | parallel --colsep : 'echo user {1} has shell {7}'
  8$ export MAP_MAX_PROCS=$(( `nproc` / 2 ))
  8$ export PARALLEL=-j50%
</pre>
<p>https://github.com/sitaramc/map (Last checked: 2020-05)</p> <h3>DIFFERENCES BETWEEN ladon AND GNU Parallel</h3>
<p><b>ladon</b> can run multiple jobs on files in parallel.</p>
<p><b>ladon</b> only works on files and the only way to specify files is using a quoted glob string (such as \*.jpg). It is not possible to list the files manually.</p>
<p>As replacement strings it uses FULLPATH DIRNAME BASENAME EXT RELDIR RELPATH</p>
<p>These can be simulated using GNU <b>parallel</b> by putting this in <b>~/.parallel/config</b>:</p>

<pre>  --rpl 'FULLPATH $_=Q($_);chomp($_=qx{readlink -f $_});'
  --rpl 'DIRNAME $_=Q(::dirname($_));chomp($_=qx{readlink -f $_});'
  --rpl 'BASENAME s:.*/::;s:\.[^/.]+$::;'
  --rpl 'EXT s:.*\.::'
  --rpl 'RELDIR $_=Q($_);chomp(($_,$c)=qx{readlink -f $_;pwd});
         s:\Q$c/\E::;$_=::dirname($_);'
  --rpl 'RELPATH $_=Q($_);chomp(($_,$c)=qx{readlink -f $_;pwd});
         s:\Q$c/\E::;'
</pre>
<p><b>ladon</b> deals badly with filenames containing &quot; and newline, and it fails for output larger than 200k:</p>

<pre>  ladon '*' -- seq 36000 | wc
</pre>
<p><i>EXAMPLES FROM ladon MANUAL</i></p>
<p>It is assumed that the '--rpl's above are put in <b>~/.parallel/config</b> and that it is run under a shell that supports '**' globbing (such as <b>zsh</b>):</p>

<pre>  1$ ladon &quot;**/*.txt&quot; -- echo RELPATH
  1$ parallel echo RELPATH ::: **/*.txt
  2$ ladon &quot;~/Documents/**/*.pdf&quot; -- shasum FULLPATH &gt;hashes.txt
  2$ parallel shasum FULLPATH ::: ~/Documents/**/*.pdf &gt;hashes.txt
  3$ ladon -m thumbs/RELDIR &quot;**/*.jpg&quot; -- convert FULLPATH \
       -thumbnail 100x100^ -gravity center -extent 100x100 \
       thumbs/RELPATH
  3$ parallel mkdir -p thumbs/RELDIR\; convert FULLPATH
       -thumbnail 100x100^ -gravity center -extent 100x100 \
       thumbs/RELPATH ::: **/*.jpg
  4$ ladon &quot;~/Music/*.wav&quot; -- lame -V 2 FULLPATH DIRNAME/BASENAME.mp3
  4$ parallel lame -V 2 FULLPATH DIRNAME/BASENAME.mp3 ::: ~/Music/*.wav
</pre>
<p>https://github.com/danielgtaylor/ladon (Last checked: 2019-01)</p> <h3>DIFFERENCES BETWEEN jobflow AND GNU Parallel</h3>
<p>Summary (see legend above):</p>
<dl> 
<dt>I1 - - - - - I7</dt> 
 
<dt>- - M3 - - (M6)</dt> 
 
<dt>O1 O2 O3 - O5 O6 (O7) - - O10</dt> 
 
<dt>E1 - - - - E6 -</dt> 
 
<dt>- - - - - - - - -</dt> 
 
<dt>- -</dt> 

</dl>
<p><b>jobflow</b> can run multiple jobs in parallel.</p>
<p>Just like <b>xargs</b> output from <b>jobflow</b> jobs running in parallel mix together by default. <b>jobflow</b> can buffer into files with <b>-buffered</b> (placed in /run/shm), but these are not cleaned up if <b>jobflow</b> dies unexpectedly (e.g. by Ctrl-C). If the total output is big (in the order of RAM+swap) it can cause the system to slow to a crawl and eventually run out of memory.</p>
<p>Just like <b>xargs</b> redirection and composed commands require wrapping with <b>bash -c</b>.</p>
<p>Input lines can at most be 4096 bytes.</p>
<p><b>jobflow</b> is faster than GNU <b>parallel</b> but around 6 times slower than <b>parallel-bash</b>.</p>
<p><b>jobflow</b> has no equivalent for <b>--pipe</b>, or <b>--sshlogin</b>.</p>
<p><b>jobflow</b> makes it possible to set resource limits on the running jobs. This can be emulated by GNU <b>parallel</b> using <b>bash</b>'s <b>ulimit</b>:</p>

<pre>  jobflow -limits=mem=100M,cpu=3,fsize=20M,nofiles=300 myjob
  parallel 'ulimit -v 102400 -t 3 -f 204800 -n 300 myjob'
</pre>
<p><i>EXAMPLES FROM jobflow README</i></p>

<pre>  1$ cat things.list | jobflow -threads=8 -exec ./mytask {}
  1$ cat things.list | parallel -j8 ./mytask {}
  2$ seq 100 | jobflow -threads=100 -exec echo {}
  2$ seq 100 | parallel -j100 echo {}
  3$ cat urls.txt | jobflow -threads=32 -exec wget {}
  3$ cat urls.txt | parallel -j32 wget {}
  4$ find . -name '*.bmp' | \
       jobflow -threads=8 -exec bmp2jpeg {.}.bmp {.}.jpg
  4$ find . -name '*.bmp' | \
       parallel -j8 bmp2jpeg {.}.bmp {.}.jpg
  5$ seq 100 | jobflow -skip 10 -count 10
  5$ seq 100 | parallel --filter '{1} &gt; 10 and {1} &lt;= 20' echo
  5$ seq 100 | parallel echo '{= $_&gt;10 and $_&lt;=20 or skip() =}'
</pre>
<p>https://github.com/rofl0r/jobflow (Last checked: 2022-05)</p> <h3>DIFFERENCES BETWEEN gargs AND GNU Parallel</h3>
<p><b>gargs</b> can run multiple jobs in parallel.</p>
<p>Older versions cache output in memory. This causes it to be extremely slow when the output is larger than the physical RAM, and can cause the system to run out of memory.</p>
<p>See more details on this in <b>man parallel_design</b>.</p>
<p>Newer versions cache output in files, but leave files in $TMPDIR if it is killed.</p>
<p>Output to stderr (standard error) is changed if the command fails.</p>
<p><i>EXAMPLES FROM gargs WEBSITE</i></p>

<pre>  1$ seq 12 -1 1 | gargs -p 4 -n 3 &quot;sleep {0}; echo {1} {2}&quot;
  1$ seq 12 -1 1 | parallel -P 4 -n 3 &quot;sleep {1}; echo {2} {3}&quot;
  2$ cat t.txt | gargs --sep &quot;\s+&quot; \
       -p 2 &quot;echo '{0}:{1}-{2}' full-line: \'{}\'&quot;
  2$ cat t.txt | parallel --colsep &quot;\\s+&quot; \
       -P 2 &quot;echo '{1}:{2}-{3}' full-line: \'{}\'&quot;
</pre>
<p>https://github.com/brentp/gargs (Last checked: 2016-08)</p> <h3>DIFFERENCES BETWEEN orgalorg AND GNU Parallel</h3>
<p><b>orgalorg</b> can run the same job on multiple machines. This is related to <b>--onall</b> and <b>--nonall</b>.</p>
<p><b>orgalorg</b> supports entering the SSH password - provided it is the same for all servers. GNU <b>parallel</b> advocates using <b>ssh-agent</b> instead, but it is possible to emulate <b>orgalorg</b>'s behavior by setting SSHPASS and by using <b>--ssh &quot;sshpass ssh&quot;</b>.</p>
<p>To make the emulation easier, make a simple alias:</p>

<pre>  alias par_emul=&quot;parallel -j0 --ssh 'sshpass ssh' --nonall --tag --lb&quot;
</pre>
<p>If you want to supply a password run:</p>

<pre>  SSHPASS=`ssh-askpass`
</pre>
<p>or set the password directly:</p>

<pre>  SSHPASS=P4$$w0rd!
</pre>
<p>If the above is set up you can then do:</p>

<pre>  orgalorg -o frontend1 -o frontend2 -p -C uptime
  par_emul -S frontend1 -S frontend2 uptime
  orgalorg -o frontend1 -o frontend2 -p -C top -bid 1
  par_emul -S frontend1 -S frontend2 top -bid 1
  orgalorg -o frontend1 -o frontend2 -p -er /tmp -n \
    'md5sum /tmp/bigfile' -S bigfile
  par_emul -S frontend1 -S frontend2 --basefile bigfile \
    --workdir /tmp md5sum /tmp/bigfile
</pre>
<p><b>orgalorg</b> has a progress indicator for the transferring of a file. GNU <b>parallel</b> does not.</p>
<p>https://github.com/reconquest/orgalorg (Last checked: 2016-08)</p> <h3>DIFFERENCES BETWEEN Rust parallel(mmstick) AND GNU Parallel</h3>
<p>Rust parallel focuses on speed. It is almost as fast as <b>xargs</b>, but not as fast as <b>parallel-bash</b>. It implements a few features from GNU <b>parallel</b>, but lacks many functions. All these fail:</p>

<pre>  # Read arguments from file
  parallel -a file echo
  # Changing the delimiter
  parallel -d _ echo ::: a_b_c_
</pre>
<p>These do something different from GNU <b>parallel</b></p>

<pre>  # -q to protect quoted $ and space
  parallel -q perl -e '$a=shift; print &quot;$a&quot;x10000000' ::: a b c
  # Generation of combination of inputs
  parallel echo {1} {2} ::: red green blue ::: S M L XL XXL
  # {= perl expression =} replacement string
  parallel echo '{= s/new/old/ =}' ::: my.new your.new
  # --pipe
  seq 100000 | parallel --pipe wc
  # linked arguments
  parallel echo ::: S M L :::+ sml med lrg ::: R G B :::+ red grn blu
  # Run different shell dialects
  zsh -c 'parallel echo \={} ::: zsh &amp;&amp; true'
  csh -c 'parallel echo \$\{\} ::: shell &amp;&amp; true'
  bash -c 'parallel echo \$\({}\) ::: pwd &amp;&amp; true'
  # Rust parallel does not start before the last argument is read
  (seq 10; sleep 5; echo 2) | time parallel -j2 'sleep 2; echo'
  tail -f /var/log/syslog | parallel echo
</pre>
<p>Most of the examples from the book GNU Parallel 2018 do not work, thus Rust parallel is not close to being a compatible replacement.</p>
<p>Rust parallel has no remote facilities.</p>
<p>It uses /tmp/parallel for tmp files and does not clean up if terminated abruptly. If another user on the system uses Rust parallel, then /tmp/parallel will have the wrong permissions and Rust parallel will fail. A malicious user can setup the right permissions and symlink the output file to one of the user's files and next time the user uses Rust parallel it will overwrite this file.</p>

<pre>  attacker$ mkdir /tmp/parallel
  attacker$ chmod a+rwX /tmp/parallel
  # Symlink to the file the attacker wants to zero out
  attacker$ ln -s ~victim/.important-file /tmp/parallel/stderr_1
  victim$ seq 1000 | parallel echo
  # This file is now overwritten with stderr from 'echo'
  victim$ cat ~victim/.important-file
</pre>
<p>If /tmp/parallel runs full during the run, Rust parallel does not report this, but finishes with success - thereby risking data loss.</p>
<p>https://github.com/mmstick/parallel (Last checked: 2016-08)</p> <h3>DIFFERENCES BETWEEN Rush AND GNU Parallel</h3>
<p><b>rush</b> (https://github.com/shenwei356/rush) is written in Go and based on <b>gargs</b>.</p>
<p>Just like GNU <b>parallel</b> <b>rush</b> buffers in temporary files. But opposite GNU <b>parallel</b> <b>rush</b> does not clean up, if the process dies abnormally.</p>
<p><b>rush</b> has some string manipulations that can be emulated by putting this into ~/.parallel/config (/ is used instead of %, and % is used instead of ^ as that is closer to bash's ${var%postfix}):</p>

<pre>  --rpl '{:} s:(\.[^/]+)*$::'
  --rpl '{:%([^}]+?)} s:$$1(\.[^/]+)*$::'
  --rpl '{/:%([^}]*?)} s:.*/(.*)$$1(\.[^/]+)*$:$1:'
  --rpl '{/:} s:(.*/)?([^/.]+)(\.[^/]+)*$:$2:'
  --rpl '{@(.*?)} /$$1/ and $_=$1;'
</pre>
<p><i>EXAMPLES FROM rush's WEBSITE</i></p>
<p>Here are the examples from <b>rush</b>'s website with the equivalent command in GNU <b>parallel</b>.</p>
<p><b>1. Simple run, quoting is not necessary</b></p>

<pre>  1$ seq 1 3 | rush echo {}
  1$ seq 1 3 | parallel echo {}
</pre>
<p><b>2. Read data from file (`-i`)</b></p>

<pre>  2$ rush echo {} -i data1.txt -i data2.txt
  2$ cat data1.txt data2.txt | parallel echo {}
</pre>
<p><b>3. Keep output order (`-k`)</b></p>

<pre>  3$ seq 1 3 | rush 'echo {}' -k
  3$ seq 1 3 | parallel -k echo {}
</pre>
<p><b>4. Timeout (`-t`)</b></p>

<pre>  4$ time seq 1 | rush 'sleep 2; echo {}' -t 1
  4$ time seq 1 | parallel --timeout 1 'sleep 2; echo {}'
</pre>
<p><b>5. Retry (`-r`)</b></p>

<pre>  5$ seq 1 | rush 'python unexisted_script.py' -r 1
  5$ seq 1 | parallel --retries 2 'python unexisted_script.py'
</pre>
<p>Use <b>-u</b> to see it is really run twice:</p>

<pre>  5$ seq 1 | parallel -u --retries 2 'python unexisted_script.py'
</pre>
<p><b>6. Dirname (`{/}`) and basename (`{%}`) and remove custom</b> <b>suffix (`{^suffix}`)</b></p>

<pre>  6$ echo dir/file_1.txt.gz | rush 'echo {/} {%} {^_1.txt.gz}'
  6$ echo dir/file_1.txt.gz |
       parallel --plus echo {//} {/} {%_1.txt.gz}
</pre>
<p><b>7. Get basename, and remove last (`{.}`) or any (`{:}`) extension</b></p>

<pre>  7$ echo dir.d/file.txt.gz | rush 'echo {.} {:} {%.} {%:}'
  7$ echo dir.d/file.txt.gz | parallel 'echo {.} {:} {/.} {/:}'
</pre>
<p><b>8. Job ID, combine fields index and other replacement strings</b></p>

<pre>  8$ echo 12 file.txt dir/s_1.fq.gz |
       rush 'echo job {#}: {2} {2.} {3%:^_1}'
  8$ echo 12 file.txt dir/s_1.fq.gz |
       parallel --colsep ' ' 'echo job {#}: {2} {2.} {3/:%_1}'
</pre>
<p><b>9. Capture submatch using regular expression (`{@regexp}`)</b></p>

<pre>  9$ echo read_1.fq.gz | rush 'echo {@(.+)_\d}'
  9$ echo read_1.fq.gz | parallel 'echo {@(.+)_\d}'
</pre>
<p><b>10. Custom field delimiter (`-d`)</b></p>

<pre>  10$ echo a=b=c | rush 'echo {1} {2} {3}' -d =
  10$ echo a=b=c | parallel -d = echo {1} {2} {3}
</pre>
<p><b>11. Send multi-lines to every command (`-n`)</b></p>

<pre>  11$ seq 5 | rush -n 2 -k 'echo &quot;{}&quot;; echo'
  11$ seq 5 |
        parallel -n 2 -k \
          'echo {=-1 $_=join&quot;\n&quot;,@arg[1..$#arg] =}; echo'
  11$ seq 5 | rush -n 2 -k 'echo &quot;{}&quot;; echo' -J ' '
  11$ seq 5 | parallel -n 2 -k 'echo {}; echo'
</pre>
<p><b>12. Custom record delimiter (`-D`), note that empty records are not used.</b></p>

<pre>  12$ echo a b c d | rush -D &quot; &quot; -k 'echo {}'
  12$ echo a b c d | parallel -d &quot; &quot; -k 'echo {}'
  12$ echo abcd | rush -D &quot;&quot; -k 'echo {}'
  Cannot be done by GNU Parallel
  12$ cat fasta.fa
  &gt;seq1
  tag
  &gt;seq2
  cat
  gat
  &gt;seq3
  attac
  a
  cat
  12$ cat fasta.fa | rush -D &quot;&gt;&quot; \
        'echo FASTA record {#}: name: {1} sequence: {2}' -k -d &quot;\n&quot;
      # rush fails to join the multiline sequences
  12$ cat fasta.fa | (read -n1 ignore_first_char;
        parallel -d '&gt;' --colsep '\n' echo FASTA record {#}: \
          name: {1} sequence: '{=2 $_=join&quot;&quot;,@arg[2..$#arg]=}'
      )
</pre>
<p><b>13. Assign value to variable, like `awk -v` (`-v`)</b></p>

<pre>  13$ seq 1 |
        rush 'echo Hello, {fname} {lname}!' -v fname=Wei -v lname=Shen
  13$ seq 1 |
        parallel -N0 \
          'fname=Wei; lname=Shen; echo Hello, ${fname} ${lname}!'
  13$ for var in a b; do \
  13$   seq 1 3 | rush -k -v var=$var 'echo var: {var}, data: {}'; \
  13$ done
</pre>
<p>In GNU <b>parallel</b> you would typically do:</p>

<pre>  13$ seq 1 3 | parallel -k echo var: {1}, data: {2} ::: a b :::: -
</pre>
<p>If you <i>really</i> want the var:</p>

<pre>  13$ seq 1 3 |
        parallel -k var={1} ';echo var: $var, data: {}' ::: a b :::: -
</pre>
<p>If you <i>really</i> want the <b>for</b>-loop:</p>

<pre>  13$ for var in a b; do
        export var;
        seq 1 3 | parallel -k 'echo var: $var, data: {}';
      done
</pre>
<p>Contrary to <b>rush</b> this also works if the value is complex like:</p>

<pre>  My brother's 12&quot; records
</pre>
<p><b>14. Preset variable (`-v`), avoid repeatedly writing verbose replacement strings</b></p>

<pre>  14$ # naive way
      echo read_1.fq.gz | rush 'echo {:^_1} {:^_1}_2.fq.gz'
  14$ echo read_1.fq.gz | parallel 'echo {:%_1} {:%_1}_2.fq.gz'
  14$ # macro + removing suffix
      echo read_1.fq.gz |
        rush -v p='{:^_1}' 'echo {p} {p}_2.fq.gz'
  14$ echo read_1.fq.gz |
        parallel 'p={:%_1}; echo $p ${p}_2.fq.gz'
  14$ # macro + regular expression
      echo read_1.fq.gz | rush -v p='{@(.+?)_\d}' 'echo {p} {p}_2.fq.gz'
  14$ echo read_1.fq.gz | parallel 'p={@(.+?)_\d}; echo $p ${p}_2.fq.gz'
</pre>
<p>Contrary to <b>rush</b> GNU <b>parallel</b> works with complex values:</p>

<pre>  14$ echo &quot;My brother's 12\&quot;read_1.fq.gz&quot; |
        parallel 'p={@(.+?)_\d}; echo $p ${p}_2.fq.gz'
</pre>
<p><b>15. Interrupt jobs by `Ctrl-C`, rush will stop unfinished commands and exit.</b></p>

<pre>  15$ seq 1 20 | rush 'sleep 1; echo {}'
      ^C
  15$ seq 1 20 | parallel 'sleep 1; echo {}'
      ^C
</pre>
<p><b>16. Continue/resume jobs (`-c`). When some jobs failed (by</b> <b>execution failure, timeout, or canceling by user with `Ctrl + C`),</b> <b>please switch flag `-c/--continue` on and run again, so that `rush`</b> <b>can save successful commands and ignore them in </b><b><i>NEXT</i></b><b> run.</b></p>

<pre>  16$ seq 1 3 | rush 'sleep {}; echo {}' -t 3 -c
      cat successful_cmds.rush
      seq 1 3 | rush 'sleep {}; echo {}' -t 3 -c
  16$ seq 1 3 | parallel --joblog mylog --timeout 2 \
        'sleep {}; echo {}'
      cat mylog
      seq 1 3 | parallel --joblog mylog --retry-failed \
        'sleep {}; echo {}'
</pre>
<p>Multi-line jobs:</p>

<pre>  16$ seq 1 3 | rush 'sleep {}; echo {}; \
        echo finish {}' -t 3 -c -C finished.rush
      cat finished.rush
      seq 1 3 | rush 'sleep {}; echo {}; \
        echo finish {}' -t 3 -c -C finished.rush
  16$ seq 1 3 |
        parallel --joblog mylog --timeout 2 'sleep {}; echo {}; \
          echo finish {}'
      cat mylog
      seq 1 3 |
        parallel --joblog mylog --retry-failed 'sleep {}; echo {}; \
          echo finish {}'
</pre>
<p><b>17. A comprehensive example: downloading 1K+ pages given by</b> <b>three URL list files using `phantomjs save_page.js` (some page</b> <b>contents are dynamically generated by Javascript, so `wget` does not</b> <b>work). Here I set max jobs number (`-j`) as `20`, each job has a max</b> <b>running time (`-t`) of `60` seconds and `3` retry changes</b> <b>(`-r`). Continue flag `-c` is also switched on, so we can continue</b> <b>unfinished jobs. Luckily, it's accomplished in one run :)</b></p>

<pre>  17$ for f in $(seq 2014 2016); do \
        /bin/rm -rf $f; mkdir -p $f; \
        cat $f.html.txt | rush -v d=$f -d = \
          'phantomjs save_page.js &quot;{}&quot; &gt; {d}/{3}.html' \
          -j 20 -t 60 -r 3 -c; \
      done
</pre>
<p>GNU <b>parallel</b> can append to an existing joblog with '+':</p>

<pre>  17$ rm mylog
      for f in $(seq 2014 2016); do
        /bin/rm -rf $f; mkdir -p $f;
        cat $f.html.txt |
          parallel -j20 --timeout 60 --retries 4 --joblog +mylog \
            --colsep = \
            phantomjs save_page.js {1}={2}={3} '&gt;' $f/{3}.html
      done
</pre>
<p><b>18. A bioinformatics example: mapping with `bwa`, and</b> <b>processing result with `samtools`:</b></p>

<pre>  18$ ref=ref/xxx.fa
      threads=25
      ls -d raw.cluster.clean.mapping/* \
        | rush -v ref=$ref -v j=$threads -v p='{}/{%}' \
        'bwa mem -t {j} -M -a {ref} {p}_1.fq.gz {p}_2.fq.gz &gt;{p}.sam;\
        samtools view -bS {p}.sam &gt; {p}.bam; \
        samtools sort -T {p}.tmp -@ {j} {p}.bam -o {p}.sorted.bam; \
        samtools index {p}.sorted.bam; \
        samtools flagstat {p}.sorted.bam &gt; {p}.sorted.bam.flagstat; \
        /bin/rm {p}.bam {p}.sam;' \
        -j 2 --verbose -c -C mapping.rush
</pre>
<p>GNU <b>parallel</b> would use a function:</p>

<pre>  18$ ref=ref/xxx.fa
      export ref
      thr=25
      export thr
      bwa_sam() {
        p=&quot;$1&quot;
        bam=&quot;$p&quot;.bam
        sam=&quot;$p&quot;.sam
        sortbam=&quot;$p&quot;.sorted.bam
        bwa mem -t $thr -M -a $ref ${p}_1.fq.gz ${p}_2.fq.gz &gt; &quot;$sam&quot;
        samtools view -bS &quot;$sam&quot; &gt; &quot;$bam&quot;
        samtools sort -T ${p}.tmp -@ $thr &quot;$bam&quot; -o &quot;$sortbam&quot;
        samtools index &quot;$sortbam&quot;
        samtools flagstat &quot;$sortbam&quot; &gt; &quot;$sortbam&quot;.flagstat
        /bin/rm &quot;$bam&quot; &quot;$sam&quot;
      }
      export -f bwa_sam
      ls -d raw.cluster.clean.mapping/* |
        parallel -j 2 --verbose --joblog mylog bwa_sam
</pre>
<p><i>Other </i><b><i>rush</i></b><i> features</i></p>
<p><b>rush</b> has:</p>
<ul> <li><b>awk -v</b> like custom defined variables (<b>-v</b>) <p>With GNU <b>parallel</b> you would simply set a shell variable:</p>  <pre>   parallel 'v={}; echo &quot;$v&quot;' ::: foo
   echo foo | rush -v v={} 'echo {v}'
    </pre> <p>Also <b>rush</b> does not like special chars. So these <b>do not work</b>:</p>  <pre>   echo does not work | rush -v v=\&quot; 'echo {v}'
   echo &quot;My  brother's  12\&quot;  records&quot; | rush -v v={} 'echo {v}'
    </pre> <p>Whereas the corresponding GNU <b>parallel</b> version works:</p>  <pre>   parallel 'v=\&quot;; echo &quot;$v&quot;' ::: works
   parallel 'v={}; echo &quot;$v&quot;' ::: &quot;My  brother's  12\&quot;  records&quot;
    </pre> </li> <li>Exit on first error(s) (-e) <p>This is called <b>--halt now,fail=1</b> (or shorter: <b>--halt 2</b>) when used with GNU <b>parallel</b>.</p> </li> <li>Settable records sending to every command (<b>-n</b>, default 1) <p>This is also called <b>-n</b> in GNU <b>parallel</b>.</p> </li> <li>Practical replacement strings</li>
</ul> <dl> 
<dt>{:} remove any extension</dt> 
<dd>With GNU <b>parallel</b> this can be emulated by:  <pre>  parallel --plus echo '{/\..*/}' ::: foo.ext.bar.gz
    </pre> </dd> 
<dt>{^suffix}, remove suffix</dt> 
<dd>With GNU <b>parallel</b> this can be emulated by:  <pre>  parallel --plus echo '{%.bar.gz}' ::: foo.ext.bar.gz
    </pre> </dd> 
<dt>{@regexp}, capture submatch using regular expression</dt> 
<dd>With GNU <b>parallel</b> this can be emulated by:  <pre>  parallel --rpl '{@(.*?)} /$$1/ and $_=$1;' \
    echo '{@\d_(.*).gz}' ::: 1_foo.gz
    </pre> </dd> 
<dt>{%.}, {%:}, basename without extension</dt> 
<dd>With GNU <b>parallel</b> this can be emulated by:  <pre>  parallel echo '{= s:.*/::;s/\..*// =}' ::: dir/foo.bar.gz
    </pre> <p>And if you need it often, you define a <b>--rpl</b> in <b>$HOME</b><b>/.parallel/config</b>:</p>  <pre>  --rpl '{%.} s:.*/::;s/\..*//'
  --rpl '{%:} s:.*/::;s/\..*//'
    </pre> <p>Then you can use them as:</p>  <pre>  parallel echo {%.} {%:} ::: dir/foo.bar.gz
    </pre> </dd>
</dl> 
<ul> <li>Preset variable (macro) <p>E.g.</p>  <pre>  echo foosuffix | rush -v p={^suffix} 'echo {p}_new_suffix'
    </pre> <p>With GNU <b>parallel</b> this can be emulated by:</p>  <pre>  echo foosuffix |
    parallel --plus 'p={%suffix}; echo ${p}_new_suffix'
    </pre> <p>Opposite <b>rush</b> GNU <b>parallel</b> works fine if the input contains double space, ' and &quot;:</p>  <pre>  echo &quot;1'6\&quot;  foosuffix&quot; |
    parallel --plus 'p={%suffix}; echo &quot;${p}&quot;_new_suffix'
    </pre> </li> <li>Commands of multi-lines <p>While you <i>can</i> use multi-lined commands in GNU <b>parallel</b>, to improve readability GNU <b>parallel</b> discourages the use of multi-line commands. In most cases it can be written as a function:</p>  <pre>  seq 1 3 |
    parallel --timeout 2 --joblog my.log 'sleep {}; echo {}; \
      echo finish {}'
    </pre> <p>Could be written as:</p>  <pre>  doit() {
    sleep &quot;$1&quot;
    echo &quot;$1&quot;
    echo finish &quot;$1&quot;
  }
  export -f doit
  seq 1 3 | parallel --timeout 2 --joblog my.log doit
    </pre> <p>The failed commands can be resumed with:</p>  <pre>  seq 1 3 |
    parallel --resume-failed --joblog my.log 'sleep {}; echo {};\
      echo finish {}'
    </pre> </li>
</ul>
<p>https://github.com/shenwei356/rush (Last checked: 2017-05)</p> <h3>DIFFERENCES BETWEEN ClusterSSH AND GNU Parallel</h3>
<p>ClusterSSH solves a different problem than GNU <b>parallel</b>.</p>
<p>ClusterSSH opens a terminal window for each computer and using a master window you can run the same command on all the computers. This is typically used for administrating several computers that are almost identical.</p>
<p>GNU <b>parallel</b> runs the same (or different) commands with different arguments in parallel possibly using remote computers to help computing. If more than one computer is listed in <b>-S</b> GNU <b>parallel</b> may only use one of these (e.g. if there are 8 jobs to be run and one computer has 8 cores).</p>
<p>GNU <b>parallel</b> can be used as a poor-man's version of ClusterSSH:</p>
<p><b>parallel --nonall -S server-a,server-b do_stuff foo bar</b></p>
<p>https://github.com/duncs/clusterssh (Last checked: 2010-12)</p> <h3>DIFFERENCES BETWEEN coshell AND GNU Parallel</h3>
<p><b>coshell</b> only accepts full commands on standard input. Any quoting needs to be done by the user.</p>
<p>Commands are run in <b>sh</b> so any <b>bash</b>/<b>tcsh</b>/<b>zsh</b> specific syntax will not work.</p>
<p>Output can be buffered by using <b>-d</b>. Output is buffered in memory, so big output can cause swapping and therefore be terrible slow or even cause out of memory.</p>
<p>https://github.com/gdm85/coshell (Last checked: 2019-01)</p> <h3>DIFFERENCES BETWEEN spread AND GNU Parallel</h3>
<p><b>spread</b> runs commands on all directories.</p>
<p>It can be emulated with GNU <b>parallel</b> using this Bash function:</p>

<pre>  spread() {
    _cmds() {
      perl -e '$&quot;=&quot; &amp;&amp; &quot;;print &quot;@ARGV&quot;' &quot;cd {}&quot; &quot;$@&quot;
    }
    parallel $(_cmds &quot;$@&quot;)'|| echo exit status $?' ::: */
  }
</pre>
<p>This works except for the <b>--exclude</b> option.</p>
<p>(Last checked: 2017-11)</p> <h3>DIFFERENCES BETWEEN pyargs AND GNU Parallel</h3>
<p><b>pyargs</b> deals badly with input containing spaces. It buffers stdout, but not stderr. It buffers in RAM. {} does not work as replacement string. It does not support running functions.</p>
<p><b>pyargs</b> does not support composed commands if run with <b>--lines</b>, and fails on <b>pyargs traceroute gnu.org fsf.org</b>.</p>
<p><i>Examples</i></p>

<pre>  seq 5 | pyargs -P50 -L seq
  seq 5 | parallel -P50 --lb seq
  seq 5 | pyargs -P50 --mark -L seq
  seq 5 | parallel -P50 --lb \
    --tagstring OUTPUT'[{= $_=$job-&gt;replaced() =}]' seq
  # Similar, but not precisely the same
  seq 5 | parallel -P50 --lb --tag seq
  seq 5 | pyargs -P50  --mark command
  # Somewhat longer with GNU Parallel due to the special
  #   --mark formatting
  cmd=&quot;$(echo &quot;command&quot; | parallel --shellquote)&quot;
  wrap_cmd() {
     echo &quot;MARK $cmd $@================================&quot; &gt;&amp;3
     echo &quot;OUTPUT START[$cmd $@]:&quot;
     eval $cmd &quot;$@&quot;
     echo &quot;OUTPUT END[$cmd $@]&quot;
  }
  (seq 5 | env_parallel -P2 wrap_cmd) 3&gt;&amp;1
  # Similar, but not exactly the same
  seq 5 | parallel -t --tag command
  (echo '1  2  3';echo 4 5 6) | pyargs  --stream seq
  (echo '1  2  3';echo 4 5 6) | perl -pe 's/\n/ /' |
    parallel -r -d' ' seq
  # Similar, but not exactly the same
  parallel seq ::: 1 2 3 4 5 6
</pre>
<p>https://github.com/robertblackwell/pyargs (Last checked: 2019-01)</p> <h3>DIFFERENCES BETWEEN concurrently AND GNU Parallel</h3>
<p><b>concurrently</b> runs jobs in parallel.</p>
<p>The output is prepended with the job number, and may be incomplete:</p>

<pre>  $ concurrently 'seq 100000' | (sleep 3;wc -l)
  7165
</pre>
<p>When pretty printing it caches output in memory. Output mixes by using test MIX below whether or not output is cached.</p>
<p>There seems to be no way of making a template command and have <b>concurrently</b> fill that with different args. The full commands must be given on the command line.</p>
<p>There is also no way of controlling how many jobs should be run in parallel at a time - i.e. &quot;number of jobslots&quot;. Instead all jobs are simply started in parallel.</p>
<p>https://github.com/kimmobrunfeldt/concurrently (Last checked: 2019-01)</p> <h3>DIFFERENCES BETWEEN map(soveran) AND GNU Parallel</h3>
<p><b>map</b> does not run jobs in parallel by default. The README suggests using:</p>

<pre>  ... | map t 'sleep $t &amp;&amp; say done &amp;'
</pre>
<p>But this fails if more jobs are run in parallel than the number of available processes. Since there is no support for parallelization in <b>map</b> itself, the output also mixes:</p>

<pre>  seq 10 | map i 'echo start-$i &amp;&amp; sleep 0.$i &amp;&amp; echo end-$i &amp;'
</pre>
<p>The major difference is that GNU <b>parallel</b> is built for parallelization and <b>map</b> is not. So GNU <b>parallel</b> has lots of ways of dealing with the issues that parallelization raises:</p>
<ul> <li>Keep the number of processes manageable</li> <li>Make sure output does not mix</li> <li>Make Ctrl-C kill all running processes</li>
</ul>
<p><i>EXAMPLES FROM maps WEBSITE</i></p>
<p>Here are the 5 examples converted to GNU Parallel:</p>

<pre>  1$ ls *.c | map f 'foo $f'
  1$ ls *.c | parallel foo
  2$ ls *.c | map f 'foo $f; bar $f'
  2$ ls *.c | parallel 'foo {}; bar {}'
  3$ cat urls | map u 'curl -O $u'
  3$ cat urls | parallel curl -O
  4$ printf &quot;1\n1\n1\n&quot; | map t 'sleep $t &amp;&amp; say done'
  4$ printf &quot;1\n1\n1\n&quot; | parallel 'sleep {} &amp;&amp; say done'
  4$ parallel 'sleep {} &amp;&amp; say done' ::: 1 1 1
  5$ printf &quot;1\n1\n1\n&quot; | map t 'sleep $t &amp;&amp; say done &amp;'
  5$ printf &quot;1\n1\n1\n&quot; | parallel -j0 'sleep {} &amp;&amp; say done'
  5$ parallel -j0 'sleep {} &amp;&amp; say done' ::: 1 1 1
</pre>
<p>https://github.com/soveran/map (Last checked: 2019-01)</p> <h3>DIFFERENCES BETWEEN loop AND GNU Parallel</h3>
<p><b>loop</b> mixes stdout and stderr:</p>

<pre>    loop 'ls /no-such-file' &gt;/dev/null
</pre>
<p><b>loop</b>'s replacement string <b>$ITEM</b><b></b> does not quote strings:</p>

<pre>    echo 'two  spaces' | loop 'echo $ITEM'
</pre>
<p><b>loop</b> cannot run functions:</p>

<pre>    myfunc() { echo joe; }
    export -f myfunc
    loop 'myfunc this fails'
</pre>
<p><i>EXAMPLES FROM loop's WEBSITE</i></p>
<p>Some of the examples from https://github.com/Miserlou/Loop/ can be emulated with GNU <b>parallel</b>:</p>

<pre>    # A couple of functions will make the code easier to read
    $ loopy() {
        yes | parallel -uN0 -j1 &quot;$@&quot;
      }
    $ export -f loopy
    $ time_out() {
        parallel -uN0 -q --timeout &quot;$@&quot; ::: 1
      }
    $ match() {
        perl -0777 -ne 'grep /'&quot;$1&quot;'/,$_ and print or exit 1'
      }
    $ export -f match
    $ loop 'ls' --every 10s
    $ loopy --delay 10s ls
    $ loop 'touch $COUNT.txt' --count-by 5
    $ loopy touch '{= $_=seq()*5 =}'.txt
    $ loop --until-contains 200 -- \
        ./get_response_code.sh --site mysite.biz`
    $ loopy --halt now,success=1 \
        './get_response_code.sh --site mysite.biz | match 200'
    $ loop './poke_server' --for-duration 8h
    $ time_out 8h loopy ./poke_server
    $ loop './poke_server' --until-success
    $ loopy --halt now,success=1 ./poke_server
    $ cat files_to_create.txt | loop 'touch $ITEM'
    $ cat files_to_create.txt | parallel touch {}
    $ loop 'ls' --for-duration 10min --summary
    # --joblog is somewhat more verbose than --summary
    $ time_out 10m loopy --joblog my.log ./poke_server; cat my.log
    $ loop 'echo hello'
    $ loopy echo hello
    $ loop 'echo $COUNT'
    # GNU Parallel counts from 1
    $ loopy echo {#}
    # Counting from 0 can be forced
    $ loopy echo '{= $_=seq()-1 =}'
    $ loop 'echo $COUNT' --count-by 2
    $ loopy echo '{= $_=2*(seq()-1) =}'
    $ loop 'echo $COUNT' --count-by 2 --offset 10
    $ loopy echo '{= $_=10+2*(seq()-1) =}'
    $ loop 'echo $COUNT' --count-by 1.1
    # GNU Parallel rounds 3.3000000000000003 to 3.3
    $ loopy echo '{= $_=1.1*(seq()-1) =}'
    $ loop 'echo $COUNT $ACTUALCOUNT' --count-by 2
    $ loopy echo '{= $_=2*(seq()-1) =} {#}'
    $ loop 'echo $COUNT' --num 3 --summary
    # --joblog is somewhat more verbose than --summary
    $ seq 3 | parallel --joblog my.log echo; cat my.log
    $ loop 'ls -foobarbatz' --num 3 --summary
    # --joblog is somewhat more verbose than --summary
    $ seq 3 | parallel --joblog my.log -N0 ls -foobarbatz; cat my.log
    $ loop 'echo $COUNT' --count-by 2 --num 50 --only-last
    # Can be emulated by running 2 jobs
    $ seq 49 | parallel echo '{= $_=2*(seq()-1) =}' &gt;/dev/null
    $ echo 50| parallel echo '{= $_=2*(seq()-1) =}'
    $ loop 'date' --every 5s
    $ loopy --delay 5s date
    $ loop 'date' --for-duration 8s --every 2s
    $ time_out 8s loopy --delay 2s date
    $ loop 'date -u' --until-time '2018-05-25 20:50:00' --every 5s
    $ seconds=$((`date -d 2019-05-25T20:50:00 +%s` - `date  +%s`))s
    $ time_out $seconds loopy --delay 5s date -u
    $ loop 'echo $RANDOM' --until-contains &quot;666&quot;
    $ loopy --halt now,success=1 'echo $RANDOM | match 666'
    $ loop 'if (( RANDOM % 2 )); then
              (echo &quot;TRUE&quot;; true);
            else
              (echo &quot;FALSE&quot;; false);
            fi' --until-success
    $ loopy --halt now,success=1 'if (( $RANDOM % 2 )); then
                                    (echo &quot;TRUE&quot;; true);
                                  else
                                    (echo &quot;FALSE&quot;; false);
                                  fi'
    $ loop 'if (( RANDOM % 2 )); then
        (echo &quot;TRUE&quot;; true);
      else
        (echo &quot;FALSE&quot;; false);
      fi' --until-error
    $ loopy --halt now,fail=1 'if (( $RANDOM % 2 )); then
                                 (echo &quot;TRUE&quot;; true);
                               else
                                 (echo &quot;FALSE&quot;; false);
                               fi'
    $ loop 'date' --until-match &quot;(\d{4})&quot;
    $ loopy --halt now,success=1 'date | match [0-9][0-9][0-9][0-9]'
    $ loop 'echo $ITEM' --for red,green,blue
    $ parallel echo ::: red green blue
    $ cat /tmp/my-list-of-files-to-create.txt | loop 'touch $ITEM'
    $ cat /tmp/my-list-of-files-to-create.txt | parallel touch
    $ ls | loop 'cp $ITEM $ITEM.bak'; ls
    $ ls | parallel cp {} {}.bak; ls
    $ loop 'echo $ITEM | tr a-z A-Z' -i
    $ parallel 'echo {} | tr a-z A-Z'
    # Or more efficiently:
    $ parallel --pipe tr a-z A-Z
    $ loop 'echo $ITEM' --for &quot;`ls`&quot;
    $ parallel echo {} ::: &quot;`ls`&quot;
    $ ls | loop './my_program $ITEM' --until-success;
    $ ls | parallel --halt now,success=1 ./my_program {}
    $ ls | loop './my_program $ITEM' --until-fail;
    $ ls | parallel --halt now,fail=1 ./my_program {}
    $ ./deploy.sh;
      loop 'curl -sw &quot;%{http_code}&quot; http://coolwebsite.biz' \
        --every 5s --until-contains 200;
      ./announce_to_slack.sh
    $ ./deploy.sh;
      loopy --delay 5s --halt now,success=1 \
      'curl -sw &quot;%{http_code}&quot; http://coolwebsite.biz | match 200';
      ./announce_to_slack.sh
    $ loop &quot;ping -c 1 mysite.com&quot; --until-success; ./do_next_thing
    $ loopy --halt now,success=1 ping -c 1 mysite.com; ./do_next_thing
    $ ./create_big_file -o my_big_file.bin;
      loop 'ls' --until-contains 'my_big_file.bin';
      ./upload_big_file my_big_file.bin
    # inotifywait is a better tool to detect file system changes.
    # It can even make sure the file is complete
    # so you are not uploading an incomplete file
    $ inotifywait -qmre MOVED_TO -e CLOSE_WRITE --format %w%f . |
        grep my_big_file.bin
    $ ls | loop 'cp $ITEM $ITEM.bak'
    $ ls | parallel cp {} {}.bak
    $ loop './do_thing.sh' --every 15s --until-success --num 5
    $ parallel --retries 5 --delay 15s ::: ./do_thing.sh
</pre>
<p>https://github.com/Miserlou/Loop/ (Last checked: 2018-10)</p> <h3>DIFFERENCES BETWEEN lorikeet AND GNU Parallel</h3>
<p><b>lorikeet</b> can run jobs in parallel. It does this based on a dependency graph described in a file, so this is similar to <b>make</b>.</p>
<p>https://github.com/cetra3/lorikeet (Last checked: 2018-10)</p> <h3>DIFFERENCES BETWEEN spp AND GNU Parallel</h3>
<p><b>spp</b> can run jobs in parallel. <b>spp</b> does not use a command template to generate the jobs, but requires jobs to be in a file. Output from the jobs mix.</p>
<p>https://github.com/john01dav/spp (Last checked: 2019-01)</p> <h3>DIFFERENCES BETWEEN paral AND GNU Parallel</h3>
<p><b>paral</b> prints a lot of status information and stores the output from the commands run into files. This means it cannot be used the middle of a pipe like this</p>

<pre>  paral &quot;echo this&quot; &quot;echo does not&quot; &quot;echo work&quot; | wc
</pre>
<p>Instead it puts the output into files named like <b>out_#_</b><b><i>command</i></b><b>.out.log</b>. To get a very similar behaviour with GNU <b>parallel</b> use <b>--results</b> <b>'out_{#}_{=s/[^\sa-z_0-9]//g;s/\s+/_/g=}.log' --eta</b></p>
<p><b>paral</b> only takes arguments on the command line and each argument should be a full command. Thus it does not use command templates.</p>
<p>This limits how many jobs it can run in total, because they all need to fit on a single command line.</p>
<p><b>paral</b> has no support for running jobs remotely.</p>
<p><i>EXAMPLES FROM README.markdown</i></p>
<p>The examples from <b>README.markdown</b> and the corresponding command run with GNU <b>parallel</b> (<b>--results</b> <b>'out_{#}_{=s/[^\sa-z_0-9]//g;s/\s+/_/g=}.log' --eta</b> is omitted from the GNU <b>parallel</b> command):</p>

<pre>  1$ paral &quot;command 1&quot; &quot;command 2 --flag&quot; &quot;command arg1 arg2&quot;
  1$ parallel ::: &quot;command 1&quot; &quot;command 2 --flag&quot; &quot;command arg1 arg2&quot;
  2$ paral &quot;sleep 1 &amp;&amp; echo c1&quot; &quot;sleep 2 &amp;&amp; echo c2&quot; \
       &quot;sleep 3 &amp;&amp; echo c3&quot; &quot;sleep 4 &amp;&amp; echo c4&quot;  &quot;sleep 5 &amp;&amp; echo c5&quot;
  2$ parallel ::: &quot;sleep 1 &amp;&amp; echo c1&quot; &quot;sleep 2 &amp;&amp; echo c2&quot; \
       &quot;sleep 3 &amp;&amp; echo c3&quot; &quot;sleep 4 &amp;&amp; echo c4&quot;  &quot;sleep 5 &amp;&amp; echo c5&quot;
     # Or shorter:
     parallel &quot;sleep {} &amp;&amp; echo c{}&quot; ::: {1..5}
  3$ paral -n=0 &quot;sleep 5 &amp;&amp; echo c5&quot; &quot;sleep 4 &amp;&amp; echo c4&quot; \
       &quot;sleep 3 &amp;&amp; echo c3&quot; &quot;sleep 2 &amp;&amp; echo c2&quot; &quot;sleep 1 &amp;&amp; echo c1&quot;
  3$ parallel ::: &quot;sleep 5 &amp;&amp; echo c5&quot; &quot;sleep 4 &amp;&amp; echo c4&quot; \
       &quot;sleep 3 &amp;&amp; echo c3&quot; &quot;sleep 2 &amp;&amp; echo c2&quot; &quot;sleep 1 &amp;&amp; echo c1&quot;
     # Or shorter:
     parallel -j0 &quot;sleep {} &amp;&amp; echo c{}&quot; ::: 5 4 3 2 1
  4$ paral -n=1 &quot;sleep 5 &amp;&amp; echo c5&quot; &quot;sleep 4 &amp;&amp; echo c4&quot; \
       &quot;sleep 3 &amp;&amp; echo c3&quot; &quot;sleep 2 &amp;&amp; echo c2&quot; &quot;sleep 1 &amp;&amp; echo c1&quot;
  4$ parallel -j1 &quot;sleep {} &amp;&amp; echo c{}&quot; ::: 5 4 3 2 1
  5$ paral -n=2 &quot;sleep 5 &amp;&amp; echo c5&quot; &quot;sleep 4 &amp;&amp; echo c4&quot; \
       &quot;sleep 3 &amp;&amp; echo c3&quot; &quot;sleep 2 &amp;&amp; echo c2&quot; &quot;sleep 1 &amp;&amp; echo c1&quot;
  5$ parallel -j2 &quot;sleep {} &amp;&amp; echo c{}&quot; ::: 5 4 3 2 1
  6$ paral -n=5 &quot;sleep 5 &amp;&amp; echo c5&quot; &quot;sleep 4 &amp;&amp; echo c4&quot; \
       &quot;sleep 3 &amp;&amp; echo c3&quot; &quot;sleep 2 &amp;&amp; echo c2&quot; &quot;sleep 1 &amp;&amp; echo c1&quot;
  6$ parallel -j5 &quot;sleep {} &amp;&amp; echo c{}&quot; ::: 5 4 3 2 1
  7$ paral -n=1 &quot;echo a &amp;&amp; sleep 0.5 &amp;&amp; echo b &amp;&amp; sleep 0.5 &amp;&amp; \
       echo c &amp;&amp; sleep 0.5 &amp;&amp; echo d &amp;&amp; sleep 0.5 &amp;&amp; \
       echo e &amp;&amp; sleep 0.5 &amp;&amp; echo f &amp;&amp; sleep 0.5 &amp;&amp; \
       echo g &amp;&amp; sleep 0.5 &amp;&amp; echo h&quot;
  7$ parallel ::: &quot;echo a &amp;&amp; sleep 0.5 &amp;&amp; echo b &amp;&amp; sleep 0.5 &amp;&amp; \
       echo c &amp;&amp; sleep 0.5 &amp;&amp; echo d &amp;&amp; sleep 0.5 &amp;&amp; \
       echo e &amp;&amp; sleep 0.5 &amp;&amp; echo f &amp;&amp; sleep 0.5 &amp;&amp; \
       echo g &amp;&amp; sleep 0.5 &amp;&amp; echo h&quot;
</pre>
<p>https://github.com/amattn/paral (Last checked: 2019-01)</p> <h3>DIFFERENCES BETWEEN concurr AND GNU Parallel</h3>
<p><b>concurr</b> is built to run jobs in parallel using a client/server model.</p>
<p><i>EXAMPLES FROM README.md</i></p>
<p>The examples from <b>README.md</b>:</p>

<pre>  1$ concurr 'echo job {#} on slot {%}: {}' : arg1 arg2 arg3 arg4
  1$ parallel 'echo job {#} on slot {%}: {}' ::: arg1 arg2 arg3 arg4
  2$ concurr 'echo job {#} on slot {%}: {}' :: file1 file2 file3
  2$ parallel 'echo job {#} on slot {%}: {}' :::: file1 file2 file3
  3$ concurr 'echo {}' &lt; input_file
  3$ parallel 'echo {}' &lt; input_file
  4$ cat file | concurr 'echo {}'
  4$ cat file | parallel 'echo {}'
</pre>
<p><b>concurr</b> deals badly empty input files and with output larger than 64 KB.</p>
<p>https://github.com/mmstick/concurr (Last checked: 2019-01)</p> <h3>DIFFERENCES BETWEEN lesser-parallel AND GNU Parallel</h3>
<p><b>lesser-parallel</b> is the inspiration for <b>parallel --embed</b>. Both <b>lesser-parallel</b> and <b>parallel --embed</b> define bash functions that can be included as part of a bash script to run jobs in parallel.</p>
<p><b>lesser-parallel</b> implements a few of the replacement strings, but hardly any options, whereas <b>parallel --embed</b> gives you the full GNU <b>parallel</b> experience.</p>
<p>https://github.com/kou1okada/lesser-parallel (Last checked: 2019-01)</p> <h3>DIFFERENCES BETWEEN npm-parallel AND GNU Parallel</h3>
<p><b>npm-parallel</b> can run npm tasks in parallel.</p>
<p>There are no examples and very little documentation, so it is hard to compare to GNU <b>parallel</b>.</p>
<p>https://github.com/spion/npm-parallel (Last checked: 2019-01)</p> <h3>DIFFERENCES BETWEEN machma AND GNU Parallel</h3>
<p><b>machma</b> runs tasks in parallel. It gives time stamped output. It buffers in RAM.</p>
<p><i>EXAMPLES FROM README.md</i></p>
<p>The examples from README.md:</p>

<pre>  1$ # Put shorthand for timestamp in config for the examples
     echo '--rpl '\
       \''{time} $_=::strftime(&quot;%Y-%m-%d %H:%M:%S&quot;,localtime())'\' \
       &gt; ~/.parallel/machma
     echo '--line-buffer --tagstring &quot;{#} {time} {}&quot;' \
       &gt;&gt; ~/.parallel/machma
  2$ find . -iname '*.jpg' |
       machma --  mogrify -resize 1200x1200 -filter Lanczos {}
     find . -iname '*.jpg' |
       parallel --bar -Jmachma mogrify -resize 1200x1200 \
         -filter Lanczos {}
  3$ cat /tmp/ips | machma -p 2 -- ping -c 2 -q {}
  3$ cat /tmp/ips | parallel -j2 -Jmachma ping -c 2 -q {}
  4$ cat /tmp/ips |
       machma -- sh -c 'ping -c 2 -q $0 &gt; /dev/null &amp;&amp; echo alive' {}
  4$ cat /tmp/ips |
       parallel -Jmachma 'ping -c 2 -q {} &gt; /dev/null &amp;&amp; echo alive'
  5$ find . -iname '*.jpg' |
       machma --timeout 5s -- mogrify -resize 1200x1200 \
         -filter Lanczos {}
  5$ find . -iname '*.jpg' |
       parallel --timeout 5s --bar mogrify -resize 1200x1200 \
         -filter Lanczos {}
  6$ find . -iname '*.jpg' -print0 |
       machma --null --  mogrify -resize 1200x1200 -filter Lanczos {}
  6$ find . -iname '*.jpg' -print0 |
       parallel --null --bar mogrify -resize 1200x1200 \
         -filter Lanczos {}
</pre>
<p>https://github.com/fd0/machma (Last checked: 2019-06)</p> <h3>DIFFERENCES BETWEEN interlace AND GNU Parallel</h3>
<p>Summary (see legend above):</p>
<dl> 
<dt>- I2 I3 I4 - - -</dt> 
 
<dt>M1 - M3 - - M6</dt> 
 
<dt>- O2 O3 - - - - x x</dt> 
 
<dt>E1 E2 - - - - -</dt> 
 
<dt>- - - - - - - - -</dt> 
 
<dt>- -</dt> 

</dl>
<p><b>interlace</b> is built for network analysis to run network tools in parallel.</p>
<p><b>interface</b> does not buffer output, so output from different jobs mixes.</p>
<p>The overhead for each target is O(n*n), so with 1000 targets it becomes very slow with an overhead in the order of 500ms/target.</p>
<p><i>EXAMPLES FROM interlace's WEBSITE</i></p>
<p>Using <b>prips</b> most of the examples from https://github.com/codingo/Interlace can be run with GNU <b>parallel</b>:</p>
<p>Blocker</p>

<pre>  commands.txt:
    mkdir -p _output_/_target_/scans/
    _blocker_
    nmap _target_ -oA _output_/_target_/scans/_target_-nmap
  interlace -tL ./targets.txt -cL commands.txt -o $output
  parallel -a targets.txt \
    mkdir -p $output/{}/scans/\; nmap {} -oA $output/{}/scans/{}-nmap
</pre>
<p>Blocks</p>

<pre>  commands.txt:
    _block:nmap_
    mkdir -p _target_/output/scans/
    nmap _target_ -oN _target_/output/scans/_target_-nmap
    _block:nmap_
    nikto --host _target_
  interlace -tL ./targets.txt -cL commands.txt
  _nmap() {
    mkdir -p $1/output/scans/
    nmap $1 -oN $1/output/scans/$1-nmap
  }
  export -f _nmap
  parallel ::: _nmap &quot;nikto --host&quot; :::: targets.txt
</pre>
<p>Run Nikto Over Multiple Sites</p>

<pre>  interlace -tL ./targets.txt -threads 5 \
    -c &quot;nikto --host _target_ &gt; ./_target_-nikto.txt&quot; -v
  parallel -a targets.txt -P5 nikto --host {} \&gt; ./{}_-nikto.txt
</pre>
<p>Run Nikto Over Multiple Sites and Ports</p>

<pre>  interlace -tL ./targets.txt -threads 5 -c \
    &quot;nikto --host _target_:_port_ &gt; ./_target_-_port_-nikto.txt&quot; \
    -p 80,443 -v
  parallel -P5 nikto --host {1}:{2} \&gt; ./{1}-{2}-nikto.txt \
    :::: targets.txt ::: 80 443
</pre>
<p>Run a List of Commands against Target Hosts</p>

<pre>  commands.txt:
    nikto --host _target_:_port_ &gt; _output_/_target_-nikto.txt
    sslscan _target_:_port_ &gt;  _output_/_target_-sslscan.txt
    testssl.sh _target_:_port_ &gt; _output_/_target_-testssl.txt
  interlace -t example.com -o ~/Engagements/example/ \
    -cL ./commands.txt -p 80,443
  parallel --results ~/Engagements/example/{2}:{3}{1} {1} {2}:{3} \
    ::: &quot;nikto --host&quot; sslscan testssl.sh ::: example.com ::: 80 443
</pre>
<p>CIDR notation with an application that doesn't support it</p>

<pre>  interlace -t 192.168.12.0/24 -c &quot;vhostscan _target_ \
    -oN _output_/_target_-vhosts.txt&quot; -o ~/scans/ -threads 50
  prips 192.168.12.0/24 |
    parallel -P50 vhostscan {} -oN ~/scans/{}-vhosts.txt
</pre>
<p>Glob notation with an application that doesn't support it</p>

<pre>  interlace -t 192.168.12.* -c &quot;vhostscan _target_ \
    -oN _output_/_target_-vhosts.txt&quot; -o ~/scans/ -threads 50
  # Glob is not supported in prips
  prips 192.168.12.0/24 |
    parallel -P50 vhostscan {} -oN ~/scans/{}-vhosts.txt
</pre>
<p>Dash (-) notation with an application that doesn't support it</p>

<pre>  interlace -t 192.168.12.1-15 -c \
    &quot;vhostscan _target_ -oN _output_/_target_-vhosts.txt&quot; \
    -o ~/scans/ -threads 50
  # Dash notation is not supported in prips
  prips 192.168.12.1 192.168.12.15 |
    parallel -P50 vhostscan {} -oN ~/scans/{}-vhosts.txt
</pre>
<p>Threading Support for an application that doesn't support it</p>

<pre>  interlace -tL ./target-list.txt -c \
    &quot;vhostscan -t _target_ -oN _output_/_target_-vhosts.txt&quot; \
    -o ~/scans/ -threads 50
  cat ./target-list.txt |
    parallel -P50 vhostscan -t {} -oN ~/scans/{}-vhosts.txt
</pre>
<p>alternatively</p>

<pre>  ./vhosts-commands.txt:
    vhostscan -t $target -oN _output_/_target_-vhosts.txt
  interlace -cL ./vhosts-commands.txt -tL ./target-list.txt \
    -threads 50 -o ~/scans
  ./vhosts-commands.txt:
    vhostscan -t &quot;$1&quot; -oN &quot;$2&quot;
  parallel -P50 ./vhosts-commands.txt {} ~/scans/{}-vhosts.txt \
    :::: ./target-list.txt
</pre>
<p>Exclusions</p>

<pre>  interlace -t 192.168.12.0/24 -e 192.168.12.0/26 -c \
    &quot;vhostscan _target_ -oN _output_/_target_-vhosts.txt&quot; \
    -o ~/scans/ -threads 50
  prips 192.168.12.0/24 | grep -xv -Ff &lt;(prips 192.168.12.0/26) |
    parallel -P50 vhostscan {} -oN ~/scans/{}-vhosts.txt
</pre>
<p>Run Nikto Using Multiple Proxies</p>

<pre>   interlace -tL ./targets.txt -pL ./proxies.txt -threads 5 -c \
     &quot;nikto --host _target_:_port_ -useproxy _proxy_ &gt; \
      ./_target_-_port_-nikto.txt&quot; -p 80,443 -v
   parallel -j5 \
     &quot;nikto --host {1}:{2} -useproxy {3} &gt; ./{1}-{2}-nikto.txt&quot; \
     :::: ./targets.txt ::: 80 443 :::: ./proxies.txt
</pre>
<p>https://github.com/codingo/Interlace (Last checked: 2019-09)</p> <h3>DIFFERENCES BETWEEN otonvm Parallel AND GNU Parallel</h3>
<p>I have been unable to get the code to run at all. It seems unfinished.</p>
<p>https://github.com/otonvm/Parallel (Last checked: 2019-02)</p> <h3>DIFFERENCES BETWEEN k-bx par AND GNU Parallel</h3>
<p><b>par</b> requires Haskell to work. This limits the number of platforms this can work on.</p>
<p><b>par</b> does line buffering in memory. The memory usage is 3x the longest line (compared to 1x for <b>parallel --lb</b>). Commands must be given as arguments. There is no template.</p>
<p>These are the examples from https://github.com/k-bx/par with the corresponding GNU <b>parallel</b> command.</p>

<pre>  par &quot;echo foo; sleep 1; echo foo; sleep 1; echo foo&quot; \
      &quot;echo bar; sleep 1; echo bar; sleep 1; echo bar&quot; &amp;&amp; echo &quot;success&quot;
  parallel --lb ::: &quot;echo foo; sleep 1; echo foo; sleep 1; echo foo&quot; \
      &quot;echo bar; sleep 1; echo bar; sleep 1; echo bar&quot; &amp;&amp; echo &quot;success&quot;
  par &quot;echo foo; sleep 1; foofoo&quot; \
      &quot;echo bar; sleep 1; echo bar; sleep 1; echo bar&quot; &amp;&amp; echo &quot;success&quot;
  parallel --lb --halt 1 ::: &quot;echo foo; sleep 1; foofoo&quot; \
      &quot;echo bar; sleep 1; echo bar; sleep 1; echo bar&quot; &amp;&amp; echo &quot;success&quot;
  par &quot;PARPREFIX=[fooechoer] echo foo&quot; &quot;PARPREFIX=[bar] echo bar&quot;
  parallel --lb --colsep , --tagstring {1} {2} \
    ::: &quot;[fooechoer],echo foo&quot; &quot;[bar],echo bar&quot;
  par --succeed &quot;foo&quot; &quot;bar&quot; &amp;&amp; echo 'wow'
  parallel &quot;foo&quot; &quot;bar&quot;; true &amp;&amp; echo 'wow'
</pre>
<p>https://github.com/k-bx/par (Last checked: 2019-02)</p> <h3>DIFFERENCES BETWEEN parallelshell AND GNU Parallel</h3>
<p><b>parallelshell</b> does not allow for composed commands:</p>

<pre>  # This does not work
  parallelshell 'echo foo;echo bar' 'echo baz;echo quuz'
</pre>
<p>Instead you have to wrap that in a shell:</p>

<pre>  parallelshell 'sh -c &quot;echo foo;echo bar&quot;' 'sh -c &quot;echo baz;echo quuz&quot;'
</pre>
<p>It buffers output in RAM. All commands must be given on the command line and all commands are started in parallel at the same time. This will cause the system to freeze if there are so many jobs that there is not enough memory to run them all at the same time.</p>
<p>https://github.com/keithamus/parallelshell (Last checked: 2019-02)</p>
<p>https://github.com/darkguy2008/parallelshell (Last checked: 2019-03)</p> <h3>DIFFERENCES BETWEEN shell-executor AND GNU Parallel</h3>
<p><b>shell-executor</b> does not allow for composed commands:</p>

<pre>  # This does not work
  sx 'echo foo;echo bar' 'echo baz;echo quuz'
</pre>
<p>Instead you have to wrap that in a shell:</p>

<pre>  sx 'sh -c &quot;echo foo;echo bar&quot;' 'sh -c &quot;echo baz;echo quuz&quot;'
</pre>
<p>It buffers output in RAM. All commands must be given on the command line and all commands are started in parallel at the same time. This will cause the system to freeze if there are so many jobs that there is not enough memory to run them all at the same time.</p>
<p>https://github.com/royriojas/shell-executor (Last checked: 2019-02)</p> <h3>DIFFERENCES BETWEEN non-GNU par AND GNU Parallel</h3>
<p><b>par</b> buffers in memory to avoid mixing of jobs. It takes 1s per 1 million output lines.</p>
<p><b>par</b> needs to have all commands before starting the first job. The jobs are read from stdin (standard input) so any quoting will have to be done by the user.</p>
<p>Stdout (standard output) is prepended with o:. Stderr (standard error) is sendt to stdout (standard output) and prepended with e:.</p>
<p>For short jobs with little output <b>par</b> is 20% faster than GNU <b>parallel</b> and 60% slower than <b>xargs</b>.</p>
<p>https://github.com/UnixJunkie/PAR</p>
<p>https://savannah.nongnu.org/projects/par (Last checked: 2019-02)</p> <h3>DIFFERENCES BETWEEN fd AND GNU Parallel</h3>
<p><b>fd</b> does not support composed commands, so commands must be wrapped in <b>sh -c</b>.</p>
<p>It buffers output in RAM.</p>
<p>It only takes file names from the filesystem as input (similar to <b>find</b>).</p>
<p>https://github.com/sharkdp/fd (Last checked: 2019-02)</p> <h3>DIFFERENCES BETWEEN lateral AND GNU Parallel</h3>
<p><b>lateral</b> is very similar to <b>sem</b>: It takes a single command and runs it in the background. The design means that output from parallel running jobs may mix. If it dies unexpectly it leaves a socket in ~/.lateral/socket.PID.</p>
<p><b>lateral</b> deals badly with too long command lines. This makes the <b>lateral</b> server crash:</p>

<pre>  lateral run echo `seq 100000| head -c 1000k`
</pre>
<p>Any options will be read by <b>lateral</b> so this does not work (<b>lateral</b> interprets the <b>-l</b>):</p>

<pre>  lateral run ls -l
</pre>
<p>Composed commands do not work:</p>

<pre>  lateral run pwd ';' ls
</pre>
<p>Functions do not work:</p>

<pre>  myfunc() { echo a; }
  export -f myfunc
  lateral run myfunc
</pre>
<p>Running <b>emacs</b> in the terminal causes the parent shell to die:</p>

<pre>  echo '#!/bin/bash' &gt; mycmd
  echo emacs -nw &gt;&gt; mycmd
  chmod +x mycmd
  lateral start
  lateral run ./mycmd
</pre>
<p>Here are the examples from https://github.com/akramer/lateral with the corresponding GNU <b>sem</b> and GNU <b>parallel</b> commands:</p>

<pre>  1$ lateral start
     for i in $(cat /tmp/names); do
       lateral run -- some_command $i
     done
     lateral wait
  
  1$ for i in $(cat /tmp/names); do
       sem some_command $i
     done
     sem --wait
  
  1$ parallel some_command :::: /tmp/names
  2$ lateral start
     for i in $(seq 1 100); do
       lateral run -- my_slow_command &lt; workfile$i &gt; /tmp/logfile$i
     done
     lateral wait
    
  2$ for i in $(seq 1 100); do
       sem my_slow_command &lt; workfile$i &gt; /tmp/logfile$i
     done
     sem --wait
    
  2$ parallel 'my_slow_command &lt; workfile{} &gt; /tmp/logfile{}' \
       ::: {1..100}
  3$ lateral start -p 0 # yup, it will just queue tasks
     for i in $(seq 1 100); do
       lateral run -- command_still_outputs_but_wont_spam inputfile$i
     done
     # command output spam can commence
     lateral config -p 10; lateral wait
    
  3$ for i in $(seq 1 100); do
       echo &quot;command inputfile$i&quot; &gt;&gt; joblist
     done
     parallel -j 10 :::: joblist
  
  3$ echo 1 &gt; /tmp/njobs
     parallel -j /tmp/njobs command inputfile{} \
       ::: {1..100} &amp;
     echo 10 &gt;/tmp/njobs
     wait
</pre>
<p>https://github.com/akramer/lateral (Last checked: 2019-03)</p> <h3>DIFFERENCES BETWEEN with-this AND GNU Parallel</h3>
<p>The examples from https://github.com/amritb/with-this.git and the corresponding GNU <b>parallel</b> command:</p>

<pre>  with -v &quot;$(cat myurls.txt)&quot; &quot;curl -L this&quot;
  parallel curl -L ::: myurls.txt
  with -v &quot;$(cat myregions.txt)&quot; \
    &quot;aws --region=this ec2 describe-instance-status&quot;
  parallel aws --region={} ec2 describe-instance-status \
    :::: myregions.txt
  with -v &quot;$(ls)&quot; &quot;kubectl --kubeconfig=this get pods&quot;
  ls | parallel kubectl --kubeconfig={} get pods
  with -v &quot;$(ls | grep config)&quot; &quot;kubectl --kubeconfig=this get pods&quot;
  ls | grep config | parallel kubectl --kubeconfig={} get pods
  with -v &quot;$(echo {1..10})&quot; &quot;echo 123&quot;
  parallel -N0 echo 123 ::: {1..10}
</pre>
<p>Stderr is merged with stdout. <b>with-this</b> buffers in RAM. It uses 3x the output size, so you cannot have output larger than 1/3rd the amount of RAM. The input values cannot contain spaces. Composed commands do not work.</p>
<p><b>with-this</b> gives some additional information, so the output has to be cleaned before piping it to the next command.</p>
<p>https://github.com/amritb/with-this.git (Last checked: 2019-03)</p> <h3>DIFFERENCES BETWEEN Tollef's parallel (moreutils) AND GNU Parallel</h3>
<p>Summary (see legend above):</p>
<dl> 
<dt>- - - I4 - - I7</dt> 
 
<dt>- - M3 - - M6</dt> 
 
<dt>- O2 O3 - O5 O6 - x x</dt> 
 
<dt>E1 - - - - - E7</dt> 
 
<dt>- x x x x x x x x</dt> 
 
<dt>- -</dt> 

</dl>
<p><i>EXAMPLES FROM Tollef's parallel MANUAL</i></p>
<p><b>Tollef</b> parallel sh -c &quot;echo hi; sleep 2; echo bye&quot; -- 1 2 3</p>
<p><b>GNU</b> parallel &quot;echo hi; sleep 2; echo bye&quot; ::: 1 2 3</p>
<p><b>Tollef</b> parallel -j 3 ufraw -o processed -- *.NEF</p>
<p><b>GNU</b> parallel -j 3 ufraw -o processed ::: *.NEF</p>
<p><b>Tollef</b> parallel -j 3 -- ls df &quot;echo hi&quot;</p>
<p><b>GNU</b> parallel -j 3 ::: ls df &quot;echo hi&quot;</p>
<p>(Last checked: 2019-08)</p> <h3>DIFFERENCES BETWEEN rargs AND GNU Parallel</h3>
<p>Summary (see legend above):</p>
<dl> 
<dt>I1 - - - - - I7</dt> 
 
<dt>- - M3 M4 - -</dt> 
 
<dt>- O2 O3 - O5 O6 - O8 -</dt> 
 
<dt>E1 - - E4 - - -</dt> 
 
<dt>- - - - - - - - -</dt> 
 
<dt>- -</dt> 

</dl>
<p><b>rargs</b> has elegant ways of doing named regexp capture and field ranges.</p>
<p>With GNU <b>parallel</b> you can use <b>--rpl</b> to get a similar functionality as regexp capture gives, and use <b>join</b> and <b>@arg</b><b></b> to get the field ranges. But the syntax is longer. This:</p>

<pre>  --rpl '{r(\d+)\.\.(\d+)} $_=join&quot;$opt::colsep&quot;,@arg[$$1..$$2]'
</pre>
<p>would make it possible to use:</p>

<pre>  {1r3..6}
</pre>
<p>for field 3..6.</p>
<p>For full support of {n..m:s} including negative numbers use a dynamic replacement string like this:</p>

<pre>  PARALLEL=--rpl\ \''{r((-?\d+)?)\.\.((-?\d+)?)((:([^}]*))?)}
          $a = defined $$2 ? $$2 &lt; 0 ? 1+$#arg+$$2 : $$2 : 1;
          $b = defined $$4 ? $$4 &lt; 0 ? 1+$#arg+$$4 : $$4 : $#arg+1;
          $s = defined $$6 ? $$7 : &quot; &quot;;
          $_ = join $s,@arg[$a..$b]'\'
  export PARALLEL
</pre>
<p>You can then do:</p>

<pre>  head /etc/passwd | parallel --colsep : echo ..={1r..} ..3={1r..3} \
    4..={1r4..} 2..4={1r2..4} 3..3={1r3..3} ..3:-={1r..3:-} \
    ..3:/={1r..3:/} -1={-1} -5={-5} -6={-6} -3..={1r-3..}
</pre>
<p><i>EXAMPLES FROM rargs MANUAL</i></p>

<pre>  1$ ls *.bak | rargs -p '(.*)\.bak' mv {0} {1}
  1$ ls *.bak | parallel mv {} {.}
  2$ cat download-list.csv |
       rargs -p '(?P&lt;url&gt;.*),(?P&lt;filename&gt;.*)' wget {url} -O {filename}
  2$ cat download-list.csv |
       parallel --csv wget {1} -O {2}
  # or use regexps:
  2$ cat download-list.csv |
       parallel --rpl '{url} s/,.*//' --rpl '{filename} s/.*?,//' \
         wget {url} -O {filename}
  3$ cat /etc/passwd |
       rargs -d: echo -e 'id: &quot;{1}&quot;\t name: &quot;{5}&quot;\t rest: &quot;{6..::}&quot;'
  3$ cat /etc/passwd |
       parallel -q --colsep : \
         echo -e 'id: &quot;{1}&quot;\t name: &quot;{5}&quot;\t rest: &quot;{=6 $_=join&quot;:&quot;,@arg[6..$#arg]=}&quot;'
</pre>
<p>https://github.com/lotabout/rargs (Last checked: 2020-01)</p> <h3>DIFFERENCES BETWEEN threader AND GNU Parallel</h3>
<p>Summary (see legend above):</p>
<dl> 
<dt>I1 - - - - - -</dt> 
 
<dt>M1 - M3 - - M6</dt> 
 
<dt>O1 - O3 - O5 - - x x</dt> 
 
<dt>E1 - - E4 - - -</dt> 
 
<dt>- - - - - - - - -</dt> 
 
<dt>- -</dt> 

</dl>
<p>Newline separates arguments, but newline at the end of file is treated as an empty argument. So this runs 2 jobs:</p>

<pre>  echo two_jobs | threader -run 'echo &quot;$THREADID&quot;'
</pre>
<p><b>threader</b> ignores stderr, so any output to stderr is lost. <b>threader</b> buffers in RAM, so output bigger than the machine's virtual memory will cause the machine to crash.</p>
<p>https://github.com/voodooEntity/threader (Last checked: 2020-04)</p> <h3>DIFFERENCES BETWEEN runp AND GNU Parallel</h3>
<p>Summary (see legend above):</p>
<dl> 
<dt>I1 I2 - - - - -</dt> 
 
<dt>M1 - (M3) - - M6</dt> 
 
<dt>O1 O2 O3 - O5 O6 - x x -</dt> 
 
<dt>E1 - - - - - -</dt> 
 
<dt>- - - - - - - - -</dt> 
 
<dt>- -</dt> 

</dl>
<p>(M3): You can add a prefix and a postfix to the input, so it means you can only insert the argument on the command line once.</p>
<p><b>runp</b> runs 10 jobs in parallel by default. <b>runp</b> blocks if output of a command is &gt; 64 Kbytes. Quoting of input is needed. It adds output to stderr (this can be prevented with -q)</p>
<p><i>Examples as GNU Parallel</i></p>

<pre>  base='https://images-api.nasa.gov/search'
  query='jupiter'
  desc='planet'
  type='image'
  url=&quot;$base?q=$query&amp;description=$desc&amp;media_type=$type&quot;
  
  # Download the images in parallel using runp
  curl -s $url | jq -r .collection.items[].href | \
    runp -p 'curl -s' | jq -r .[] | grep large | \
    runp -p 'curl -s -L -O'
  time curl -s $url | jq -r .collection.items[].href | \
    runp -g 1 -q -p 'curl -s' | jq -r .[] | grep large | \
    runp -g 1 -q -p 'curl -s -L -O'
  # Download the images in parallel
  curl -s $url | jq -r .collection.items[].href | \
    parallel curl -s | jq -r .[] | grep large | \
    parallel curl -s -L -O
  
  time curl -s $url | jq -r .collection.items[].href | \
    parallel -j 1 curl -s | jq -r .[] | grep large | \
    parallel -j 1 curl -s -L -O
</pre>
<p>Run some test commands (read from file)</p>

<pre>  # Create a file containing commands to run in parallel.
  cat &lt;&lt; EOF &gt; /tmp/test-commands.txt
  sleep 5
  sleep 3
  blah     # this will fail
  ls $PWD  # PWD shell variable is used here
  EOF
  
  # Run commands from the file.
  runp /tmp/test-commands.txt &gt; /dev/null
  
  parallel -a /tmp/test-commands.txt &gt; /dev/null
</pre>
<p>Ping several hosts and see packet loss (read from stdin)</p>

<pre>  # First copy this line and press Enter
  runp -p 'ping -c 5 -W 2' -s '| grep loss'
  localhost
  1.1.1.1
  8.8.8.8
  # Press Enter and Ctrl-D when done entering the hosts
  # First copy this line and press Enter
  parallel ping -c 5 -W 2 {} '| grep loss'
  localhost
  1.1.1.1
  8.8.8.8
  # Press Enter and Ctrl-D when done entering the hosts
</pre>
<p>Get directories' sizes (read from stdin)</p>

<pre>  echo -e &quot;$HOME\n/etc\n/tmp&quot; | runp -q -p 'sudo du -sh'
  echo -e &quot;$HOME\n/etc\n/tmp&quot; | parallel sudo du -sh
  # or:
  parallel sudo du -sh ::: &quot;$HOME&quot; /etc /tmp
</pre>
<p>Compress files</p>

<pre>  find . -iname '*.txt' | runp -p 'gzip --best'
  find . -iname '*.txt' | parallel gzip --best
</pre>
<p>Measure HTTP request + response time</p>

<pre>  export CURL=&quot;curl -w 'time_total:  %{time_total}\n'&quot;
  CURL=&quot;$CURL -o /dev/null -s https://golang.org/&quot;
  perl -wE 'for (1..10) { say $ENV{CURL} }' |
     runp -q  # Make 10 requests
  perl -wE 'for (1..10) { say $ENV{CURL} }' | parallel
  # or:
  parallel -N0 &quot;$CURL&quot; ::: {1..10}
</pre>
<p>Find open TCP ports</p>

<pre>  cat &lt;&lt; EOF &gt; /tmp/host-port.txt
  localhost 22
  localhost 80
  localhost 81
  127.0.0.1 443
  127.0.0.1 444
  scanme.nmap.org 22
  scanme.nmap.org 23
  scanme.nmap.org 443
  EOF
  
  1$ cat /tmp/host-port.txt |
       runp -q -p 'netcat -v -w2 -z' 2&gt;&amp;1 | egrep '(succeeded!|open)$'
  
  # --colsep is needed to split the line
  1$ cat /tmp/host-port.txt |
       parallel --colsep ' ' netcat -v -w2 -z 2&gt;&amp;1 |
       egrep '(succeeded!|open)$'
  # or use uq for unquoted:
  1$ cat /tmp/host-port.txt |
       parallel netcat -v -w2 -z {=uq=} 2&gt;&amp;1 |
       egrep '(succeeded!|open)$'
</pre>
<p>https://github.com/jreisinger/runp (Last checked: 2020-04)</p> <h3>DIFFERENCES BETWEEN papply AND GNU Parallel</h3>
<p>Summary (see legend above):</p>
<dl> 
<dt>- - - I4 - - -</dt> 
 
<dt>M1 - M3 - - M6</dt> 
 
<dt>- - O3 - O5 - - x x O10</dt> 
 
<dt>E1 - - E4 - - -</dt> 
 
<dt>- - - - - - - - -</dt> 
 
<dt>- -</dt> 

</dl>
<p><b>papply</b> does not print the output if the command fails:</p>

<pre>  $ papply 'echo %F; false' foo
  &quot;echo foo; false&quot; did not succeed
</pre>
<p><b>papply</b>'s replacement strings (%F %d %f %n %e %z) can be simulated in GNU <b>parallel</b> by putting this in <b>~/.parallel/config</b>:</p>

<pre>  --rpl '%F'
  --rpl '%d $_=Q(::dirname($_));'
  --rpl '%f s:.*/::;'
  --rpl '%n s:.*/::;s:\.[^/.]+$::;'
  --rpl '%e s:.*\.:.:'
  --rpl '%z $_=&quot;&quot;'
</pre>
<p><b>papply</b> buffers in RAM, and uses twice the amount of output. So output of 5 GB takes 10 GB RAM.</p>
<p>The buffering is very CPU intensive: Buffering a line of 5 GB takes 40 seconds (compared to 10 seconds with GNU <b>parallel</b>).</p>
<p><i>Examples as GNU Parallel</i></p>

<pre>  1$ papply gzip *.txt
  
  1$ parallel gzip ::: *.txt
  
  2$ papply &quot;convert %F %n.jpg&quot; *.png
  
  2$ parallel convert {} {.}.jpg ::: *.png
</pre>
<p>https://pypi.org/project/papply/ (Last checked: 2020-04)</p> <h3>DIFFERENCES BETWEEN async AND GNU Parallel</h3>
<p>Summary (see legend above):</p>
<dl> 
<dt>- - - I4 - - I7</dt> 
 
<dt>- - - - - M6</dt> 
 
<dt>- O2 O3 - O5 O6 - x x O10</dt> 
 
<dt>E1 - - E4 - E6 -</dt> 
 
<dt>- - - - - - - - -</dt> 
 
<dt>S1 S2</dt> 

</dl>
<p><b>async</b> is very similary to GNU <b>parallel</b>'s <b>--semaphore</b> mode (aka <b>sem</b>). <b>async</b> requires the user to start a server process.</p>
<p>The input is quoted like <b>-q</b> so you need <b>bash -c &quot;...;...&quot;</b> to run composed commands.</p>
<p><i>Examples as GNU Parallel</i></p>

<pre>  1$ S=&quot;/tmp/example_socket&quot;
  
  1$ ID=myid
  
  2$ async -s=&quot;$S&quot; server --start
  
  2$ # GNU Parallel does not need a server to run
  
  3$ for i in {1..20}; do
         # prints command output to stdout
         async -s=&quot;$S&quot; cmd -- bash -c &quot;sleep 1 &amp;&amp; echo test $i&quot;
     done
  
  3$ for i in {1..20}; do
         # prints command output to stdout
         sem --id &quot;$ID&quot; -j100% &quot;sleep 1 &amp;&amp; echo test $i&quot;
         # GNU Parallel will only print job when it is done
         # If you need output from different jobs to mix
         # use -u or --line-buffer
         sem --id &quot;$ID&quot; -j100% --line-buffer &quot;sleep 1 &amp;&amp; echo test $i&quot;
     done
  
  4$ # wait until all commands are finished
     async -s=&quot;$S&quot; wait
  
  4$ sem --id &quot;$ID&quot; --wait
  
  5$ # configure the server to run four commands in parallel
     async -s=&quot;$S&quot; server -j4
  
  5$ export PARALLEL=-j4
  
  6$ mkdir &quot;/tmp/ex_dir&quot;
     for i in {21..40}; do
       # redirects command output to /tmp/ex_dir/file*
       async -s=&quot;$S&quot; cmd -o &quot;/tmp/ex_dir/file$i&quot; -- \
         bash -c &quot;sleep 1 &amp;&amp; echo test $i&quot;
     done
  
  6$ mkdir &quot;/tmp/ex_dir&quot;
     for i in {21..40}; do
       # redirects command output to /tmp/ex_dir/file*
       sem --id &quot;$ID&quot; --result '/tmp/my-ex/file-{=$_=&quot;&quot;=}'&quot;$i&quot; \
         &quot;sleep 1 &amp;&amp; echo test $i&quot;
     done
  
  7$ sem --id &quot;$ID&quot; --wait
  
  7$ async -s=&quot;$S&quot; wait
  
  8$ # stops server
     async -s=&quot;$S&quot; server --stop
  
  8$ # GNU Parallel does not need to stop a server
</pre>
<p>https://github.com/ctbur/async/ (Last checked: 2023-01)</p> <h3>DIFFERENCES BETWEEN pardi AND GNU Parallel</h3>
<p>Summary (see legend above):</p>
<dl> 
<dt>I1 I2 - - - - I7</dt> 
 
<dt>M1 - - - - M6</dt> 
 
<dt>O1 O2 O3 O4 O5 - O7 - - O10</dt> 
 
<dt>E1 - - E4 - - -</dt> 
 
<dt>- - - - - - - - -</dt> 
 
<dt>- -</dt> 

</dl>
<p><b>pardi</b> is very similar to <b>parallel --pipe --cat</b>: It reads blocks of data and not arguments. So it cannot insert an argument in the command line. It puts the block into a temporary file, and this file name (%IN) can be put in the command line. You can only use %IN once.</p>
<p>It can also run full command lines in parallel (like: <b>cat file |</b> <b>parallel</b>).</p>
<p><i>EXAMPLES FROM pardi test.sh</i></p>

<pre>  1$ time pardi -v -c 100 -i data/decoys.smi -ie .smi -oe .smi \
       -o data/decoys_std_pardi.smi \
          -w '(standardiser -i %IN -o %OUT 2&gt;&amp;1) &gt; /dev/null'
  
  1$ cat data/decoys.smi |
       time parallel -N 100 --pipe --cat \
         '(standardiser -i {} -o {#} 2&gt;&amp;1) &gt; /dev/null; cat {#}; rm {#}' \
         &gt; data/decoys_std_pardi.smi
  
  2$ pardi -n 1 -i data/test_in.types -o data/test_out.types \
             -d 'r:^#atoms:' -w 'cat %IN &gt; %OUT'
  
  2$ cat data/test_in.types |
       parallel -n 1 -k --pipe --cat --regexp --recstart '^#atoms' \
         'cat {}' &gt; data/test_out.types
  
  3$ pardi -c 6 -i data/test_in.types -o data/test_out.types \
             -d 'r:^#atoms:' -w 'cat %IN &gt; %OUT'
  
  3$ cat data/test_in.types |
       parallel -n 6 -k --pipe --cat --regexp --recstart '^#atoms' \
         'cat {}' &gt; data/test_out.types
  
  4$ pardi -i data/decoys.mol2 -o data/still_decoys.mol2 \
             -d 's:@&lt;TRIPOS&gt;MOLECULE' -w 'cp %IN %OUT'
  
  4$ cat data/decoys.mol2 |
       parallel -n 1 --pipe --cat --recstart '@&lt;TRIPOS&gt;MOLECULE' \
         'cp {} {#}; cat {#}; rm {#}' &gt; data/still_decoys.mol2
  
  5$ pardi -i data/decoys.mol2 -o data/decoys2.mol2 \
             -d b:10000 -w 'cp %IN %OUT' --preserve
  
  5$ cat data/decoys.mol2 |
       parallel -k --pipe --block 10k --recend '' --cat \
         'cat {} &gt; {#}; cat {#}; rm {#}' &gt; data/decoys2.mol2
</pre>
<p>https://github.com/UnixJunkie/pardi (Last checked: 2021-01)</p> <h3>DIFFERENCES BETWEEN bthread AND GNU Parallel</h3>
<p>Summary (see legend above):</p>
<dl> 
<dt>- - - I4 - - -</dt> 
 
<dt>- - - - - M6</dt> 
 
<dt>O1 - O3 - - - O7 O8 - -</dt> 
 
<dt>E1 - - - - - -</dt> 
 
<dt>- - - - - - - - -</dt> 
 
<dt>- -</dt> 

</dl>
<p><b>bthread</b> takes around 1 sec per MB of output. The maximal output line length is 1073741759.</p>
<p>You cannot quote space in the command, so you cannot run composed commands like <b>sh -c &quot;echo a; echo b&quot;</b>.</p>
<p>https://gitlab.com/netikras/bthread (Last checked: 2021-01)</p> <h3>DIFFERENCES BETWEEN simple_gpu_scheduler AND GNU Parallel</h3>
<p>Summary (see legend above):</p>
<dl> 
<dt>I1 - - - - - I7</dt> 
 
<dt>M1 - - - - M6</dt> 
 
<dt>- O2 O3 - - O6 - x x O10</dt> 
 
<dt>E1 - - - - - -</dt> 
 
<dt>- - - - - - - - -</dt> 
 
<dt>- -</dt> 

</dl>
<p><i>EXAMPLES FROM simple_gpu_scheduler MANUAL</i></p>

<pre>  1$ simple_gpu_scheduler --gpus 0 1 2 &lt; gpu_commands.txt
  1$ parallel -j3 --shuf \
     CUDA_VISIBLE_DEVICES='{=1 $_=slot()-1 =} {=uq;=}' \
       &lt; gpu_commands.txt
  2$ simple_hypersearch \
       &quot;python3 train_dnn.py --lr {lr} --batch_size {bs}&quot; \
       -p lr 0.001 0.0005 0.0001 -p bs 32 64 128 |
       simple_gpu_scheduler --gpus 0,1,2
  2$ parallel --header : --shuf -j3 -v \
       CUDA_VISIBLE_DEVICES='{=1 $_=slot()-1 =}' \
       python3 train_dnn.py --lr {lr} --batch_size {bs} \
       ::: lr 0.001 0.0005 0.0001 ::: bs 32 64 128
  3$ simple_hypersearch \
       &quot;python3 train_dnn.py --lr {lr} --batch_size {bs}&quot; \
       --n-samples 5 -p lr 0.001 0.0005 0.0001 -p bs 32 64 128 |
       simple_gpu_scheduler --gpus 0,1,2
  3$ parallel --header : --shuf \
       CUDA_VISIBLE_DEVICES='{=1 $_=slot()-1; seq()&gt;5 and skip() =}' \
       python3 train_dnn.py --lr {lr} --batch_size {bs} \
       ::: lr 0.001 0.0005 0.0001 ::: bs 32 64 128
  4$ touch gpu.queue
     tail -f -n 0 gpu.queue | simple_gpu_scheduler --gpus 0,1,2 &amp;
     echo &quot;my_command_with | and stuff &gt; logfile&quot; &gt;&gt; gpu.queue
  4$ touch gpu.queue
     tail -f -n 0 gpu.queue |
       parallel -j3 CUDA_VISIBLE_DEVICES='{=1 $_=slot()-1 =} {=uq;=}' &amp;
     # Needed to fill job slots once
     seq 3 | parallel echo true &gt;&gt; gpu.queue
     # Add jobs
     echo &quot;my_command_with | and stuff &gt; logfile&quot; &gt;&gt; gpu.queue
     # Needed to flush output from completed jobs
     seq 3 | parallel echo true &gt;&gt; gpu.queue
</pre>
<p>https://github.com/ExpectationMax/simple_gpu_scheduler (Last checked: 2021-01)</p> <h3>DIFFERENCES BETWEEN parasweep AND GNU Parallel</h3>
<p><b>parasweep</b> is a Python module for facilitating parallel parameter sweeps.</p>
<p>A <b>parasweep</b> job will normally take a text file as input. The text file contains arguments for the job. Some of these arguments will be fixed and some of them will be changed by <b>parasweep</b>.</p>
<p>It does this by having a template file such as template.txt:</p>

<pre>  Xval: {x}
  Yval: {y}
  FixedValue: 9
  # x with 2 decimals
  DecimalX: {x:.2f}
  TenX: ${x*10}
  RandomVal: {r}
</pre>
<p>and from this template it generates the file to be used by the job by replacing the replacement strings.</p>
<p>Being a Python module <b>parasweep</b> integrates tighter with Python than GNU <b>parallel</b>. You get the parameters directly in a Python data structure. With GNU <b>parallel</b> you can use the JSON or CSV output format to get something similar, but you would have to read the output.</p>
<p><b>parasweep</b> has a filtering method to ignore parameter combinations you do not need.</p>
<p>Instead of calling the jobs directly, <b>parasweep</b> can use Python's Distributed Resource Management Application API to make jobs run with different cluster software.</p>
<p>GNU <b>parallel</b> <b>--tmpl</b> supports templates with replacement strings. Such as:</p>

<pre>  Xval: {x}
  Yval: {y}
  FixedValue: 9
  # x with 2 decimals
  DecimalX: {=x $_=sprintf(&quot;%.2f&quot;,$_) =}
  TenX: {=x $_=$_*10 =}
  RandomVal: {=1 $_=rand() =}
</pre>
<p>that can be used like:</p>

<pre>  parallel --header : --tmpl my.tmpl={#}.t myprog {#}.t \
    ::: x 1 2 3 ::: y 1 2 3
</pre>
<p>Filtering is supported as:</p>

<pre>  parallel --filter '{1} &gt; {2}' echo ::: 1 2 3 ::: 1 2 3
</pre>
<p>https://github.com/eviatarbach/parasweep (Last checked: 2021-01)</p> <h3>DIFFERENCES BETWEEN parallel-bash AND GNU Parallel</h3>
<p>Summary (see legend above):</p>
<dl> 
<dt>I1 I2 - - - - -</dt> 
 
<dt>- - M3 - - M6</dt> 
 
<dt>- O2 O3 - O5 O6 - O8 x O10</dt> 
 
<dt>E1 - - - - - -</dt> 
 
<dt>- - - - - - - - -</dt> 
 
<dt>- -</dt> 

</dl>
<p><b>parallel-bash</b> is written in pure bash. It is really fast (overhead of ~0.05 ms/job compared to GNU <b>parallel</b>'s 3-10 ms/job). So if your jobs are extremely short lived, and you can live with the quite limited command, this may be useful.</p>
<p>It works by making a queue for each process. Then the jobs are distributed to the queues in a round robin fashion. Finally the queues are started in parallel. This works fine, if you are lucky, but if not, all the long jobs may end up in the same queue, so you may see:</p>

<pre>  $ printf &quot;%b\n&quot; 1 1 1 4 1 1 1 4 1 1 1 4 |
      time parallel -P4 sleep {}
  (7 seconds)
  $ printf &quot;%b\n&quot; 1 1 1 4 1 1 1 4 1 1 1 4 |
      time ./parallel-bash.bash -p 4 -c sleep {}
  (12 seconds)
</pre>
<p>Because it uses bash lists, the total number of jobs is limited to 167000..265000 depending on your environment. You get a segmentation fault, when you reach the limit.</p>
<p>Ctrl-C does not stop spawning new jobs. Ctrl-Z does not suspend running jobs.</p>
<p><i>EXAMPLES FROM parallel-bash</i></p>

<pre>  1$ some_input | parallel-bash -p 5 -c echo
  1$ some_input | parallel -j 5 echo
  2$ parallel-bash -p 5 -c echo &lt; some_file
  2$ parallel -j 5 echo &lt; some_file
  3$ parallel-bash -p 5 -c echo &lt;&lt;&lt; 'some string'
  3$ parallel -j 5 -c echo &lt;&lt;&lt; 'some string'
  4$ something | parallel-bash -p 5 -c echo {} {}
  4$ something | parallel -j 5 echo {} {}
</pre>
<p>https://reposhub.com/python/command-line-tools/Akianonymus-parallel-bash.html (Last checked: 2021-06)</p> <h3>DIFFERENCES BETWEEN bash-concurrent AND GNU Parallel</h3>
<p><b>bash-concurrent</b> is more an alternative to <b>make</b> than to GNU <b>parallel</b>. Its input is very similar to a Makefile, where jobs depend on other jobs.</p>
<p>It has a nice progress indicator where you can see which jobs completed successfully, which jobs are currently running, which jobs failed, and which jobs were skipped due to a depending job failed. The indicator does not deal well with resizing the window.</p>
<p>Output is cached in tempfiles on disk, but is only shown if there is an error, so it is not meant to be part of a UNIX pipeline. If <b>bash-concurrent</b> crashes these tempfiles are not removed.</p>
<p>It uses an O(n*n) algorithm, so if you have 1000 independent jobs it takes 22 seconds to start it.</p>
<p>https://github.com/themattrix/bash-concurrent (Last checked: 2021-02)</p> <h3>DIFFERENCES BETWEEN spawntool AND GNU Parallel</h3>
<p>Summary (see legend above):</p>
<dl> 
<dt>I1 - - - - - -</dt> 
 
<dt>M1 - - - - M6</dt> 
 
<dt>- O2 O3 - O5 O6 - x x O10</dt> 
 
<dt>E1 - - - - - -</dt> 
 
<dt>- - - - - - - - -</dt> 
 
<dt>- -</dt> 

</dl>
<p><b>spawn</b> reads a full command line from stdin which it executes in parallel.</p>
<p>http://code.google.com/p/spawntool/ (Last checked: 2021-07)</p> <h3>DIFFERENCES BETWEEN go-pssh AND GNU Parallel</h3>
<p>Summary (see legend above):</p>
<dl> 
<dt>- - - - - - -</dt> 
 
<dt>M1 - - - - -</dt> 
 
<dt>O1 - - - - - - x x O10</dt> 
 
<dt>E1 - - - - - -</dt> 
 
<dt>R1 R2 - - - R6 - - -</dt> 
 
<dt>- -</dt> 

</dl>
<p><b>go-pssh</b> does <b>ssh</b> in parallel to multiple machines. It runs the same command on multiple machines similar to <b>--nonall</b>.</p>
<p>The hostnames must be given as IP-addresses (not as hostnames).</p>
<p>Output is sent to stdout (standard output) if command is successful, and to stderr (standard error) if the command fails.</p>
<p><i>EXAMPLES FROM go-pssh</i></p>

<pre>  1$ go-pssh -l &lt;ip&gt;,&lt;ip&gt; -u &lt;user&gt; -p &lt;port&gt; -P &lt;passwd&gt; -c &quot;&lt;command&gt;&quot;
  1$ parallel -S 'sshpass -p &lt;passwd&gt; ssh -p &lt;port&gt; &lt;user&gt;@&lt;ip&gt;' \
       --nonall &quot;&lt;command&gt;&quot;
  2$ go-pssh scp -f host.txt -u &lt;user&gt; -p &lt;port&gt; -P &lt;password&gt; \
       -s /local/file_or_directory -d /remote/directory
  2$ parallel --nonall --slf host.txt \
       --basefile /local/file_or_directory/./ --wd /remote/directory
       --ssh 'sshpass -p &lt;password&gt; ssh -p &lt;port&gt; -l &lt;user&gt;' true
  3$ go-pssh scp -l &lt;ip&gt;,&lt;ip&gt; -u &lt;user&gt; -p &lt;port&gt; -P &lt;password&gt; \
       -s /local/file_or_directory -d /remote/directory
  3$ parallel --nonall -S &lt;ip&gt;,&lt;ip&gt; \
       --basefile /local/file_or_directory/./ --wd /remote/directory
       --ssh 'sshpass -p &lt;password&gt; ssh -p &lt;port&gt; -l &lt;user&gt;' true
</pre>
<p>https://github.com/xuchenCN/go-pssh (Last checked: 2021-07)</p> <h3>DIFFERENCES BETWEEN go-parallel AND GNU Parallel</h3>
<p>Summary (see legend above):</p>
<dl> 
<dt>I1 I2 - - - - I7</dt> 
 
<dt>- - M3 - - M6</dt> 
 
<dt>- O2 O3 - O5 - - x x - O10</dt> 
 
<dt>E1 - - E4 - - -</dt> 
 
<dt>- - - - - - - - -</dt> 
 
<dt>- -</dt> 

</dl>
<p><b>go-parallel</b> uses Go templates for replacement strings. Quite similar to the <i>{= perl expr =}</i> replacement string.</p>
<p><i>EXAMPLES FROM go-parallel</i></p>

<pre>  1$ go-parallel -a ./files.txt -t 'cp {{.Input}} {{.Input | dirname | dirname}}'
  1$ parallel -a ./files.txt cp {} '{= $_=::dirname(::dirname($_)) =}'
  2$ go-parallel -a ./files.txt -t 'mkdir -p {{.Input}} {{noExt .Input}}'
  2$ parallel -a ./files.txt echo mkdir -p {} {.}
  3$ go-parallel -a ./files.txt -t 'mkdir -p {{.Input}} {{.Input | basename | noExt}}'
  3$ parallel -a ./files.txt echo mkdir -p {} {/.}
</pre>
<p>https://github.com/mylanconnolly/parallel (Last checked: 2021-07)</p> <h3>DIFFERENCES BETWEEN p AND GNU Parallel</h3>
<p>Summary (see legend above):</p>
<dl> 
<dt>- - - I4 - - x</dt> 
 
<dt>- - - - - M6</dt> 
 
<dt>- O2 O3 - O5 O6 - x x - O10</dt> 
 
<dt>E1 - - - - - -</dt> 
 
<dt>- - - - - - - - -</dt> 
 
<dt>- -</dt> 

</dl>
<p><b>p</b> is a tiny shell script. It can color output with some predefined colors, but is otherwise quite limited.</p>
<p>It maxes out at around 116000 jobs (probably due to limitations in Bash).</p>
<p><i>EXAMPLES FROM p</i></p>
<p>Some of the examples from <b>p</b> cannot be implemented 100% by GNU <b>parallel</b>: The coloring is a bit different, and GNU <b>parallel</b> cannot have <b>--tag</b> for some inputs and not for others.</p>
<p>The coloring done by GNU <b>parallel</b> is not exactly the same as <b>p</b>.</p>

<pre>  1$ p -bc blue &quot;ping 127.0.0.1&quot; -uc red &quot;ping 192.168.0.1&quot; \
     -rc yellow &quot;ping 192.168.1.1&quot; -t example &quot;ping example.com&quot;
  1$ parallel --lb -j0 --color --tag ping \
     ::: 127.0.0.1 192.168.0.1 192.168.1.1 example.com
  2$ p &quot;tail -f /var/log/httpd/access_log&quot; \
     -bc red &quot;tail -f /var/log/httpd/error_log&quot;
  2$ cd /var/log/httpd;
     parallel --lb --color --tag tail -f ::: access_log error_log
  3$ p tail -f &quot;some file&quot; \&amp; p tail -f &quot;other file with space.txt&quot;
  3$ parallel --lb tail -f ::: 'some file' &quot;other file with space.txt&quot;
  4$ p -t project1 &quot;hg pull project1&quot; -t project2 \
     &quot;hg pull project2&quot; -t project3 &quot;hg pull project3&quot;
  4$ parallel --lb hg pull ::: project{1..3}
</pre>
<p>https://github.com/rudymatela/evenmoreutils/blob/master/man/p.1.adoc (Last checked: 2022-04)</p> <h3>DIFFERENCES BETWEEN senechal AND GNU Parallel</h3>
<p>Summary (see legend above):</p>
<dl> 
<dt>I1 - - - - - -</dt> 
 
<dt>M1 - M3 - - M6</dt> 
 
<dt>O1 - O3 O4 - - - x x -</dt> 
 
<dt>E1 - - - - - -</dt> 
 
<dt>- - - - - - - - -</dt> 
 
<dt>- -</dt> 

</dl>
<p><b>seneschal</b> only starts the first job after reading the last job, and output from the first job is only printed after the last job finishes.</p>
<p>1 byte of output requites 3.5 bytes of RAM.</p>
<p>This makes it impossible to have a total output bigger than the virtual memory.</p>
<p>Even though output is kept in RAM outputing is quite slow: 30 MB/s.</p>
<p>Output larger than 4 GB causes random problems - it looks like a race condition.</p>
<p>This:</p>

<pre>  echo 1 | seneschal  --prefix='yes `seq 1000`|head -c 1G' &gt;/dev/null
</pre>
<p>takes 4100(!) CPU seconds to run on a 64C64T server, but only 140 CPU seconds on a 4C8T laptop. So it looks like <b>seneschal</b> wastes a lot of CPU time coordinating the CPUs.</p>
<p>Compare this to:</p>

<pre>  echo 1 | time -v parallel -N0 'yes `seq 1000`|head -c 1G' &gt;/dev/null
</pre>
<p>which takes 3-8 CPU seconds.</p>
<p><i>EXAMPLES FROM seneschal README.md</i></p>

<pre>  1$ echo $REPOS | seneschal --prefix=&quot;cd {} &amp;&amp; git pull&quot;
  # If $REPOS is newline separated
  1$ echo &quot;$REPOS&quot; | parallel -k &quot;cd {} &amp;&amp; git pull&quot;
  # If $REPOS is space separated
  1$ echo -n &quot;$REPOS&quot; | parallel -d' ' -k &quot;cd {} &amp;&amp; git pull&quot;
  COMMANDS=&quot;pwd
  sleep 5 &amp;&amp; echo boom
  echo Howdy
  whoami&quot;
  
  2$ echo &quot;$COMMANDS&quot; | seneschal --debug
  
  2$ echo &quot;$COMMANDS&quot; | parallel -k -v
  
  3$ ls -1 | seneschal --prefix=&quot;pushd {}; git pull; popd;&quot;
  
  3$ ls -1 | parallel -k &quot;pushd {}; git pull; popd;&quot;
  # Or if current dir also contains files:
  3$ parallel -k &quot;pushd {}; git pull; popd;&quot; ::: */
</pre>
<p>https://github.com/TheWizardTower/seneschal (Last checked: 2022-06)</p> <h3>DIFFERENCES BETWEEN async AND GNU Parallel</h3>
<p>Summary (see legend above):</p>
<dl> 
<dt>x x x x x x x</dt> 
 
<dt>- x x x x x</dt> 
 
<dt>x O2 O3 O4 O5 O6 - x x O10</dt> 
 
<dt>E1 - - E4 - - -</dt> 
 
<dt>- - - - - - - - -</dt> 
 
<dt>S1 S2</dt> 

</dl>
<p><b>async</b> works like <b>sem</b>.</p>
<p><i>EXAMPLES FROM async</i></p>

<pre>  1$ S=&quot;/tmp/example_socket&quot;
     async -s=&quot;$S&quot; server --start
     for i in {1..20}; do
         # prints command output to stdout
         async -s=&quot;$S&quot; cmd -- bash -c &quot;sleep 1 &amp;&amp; echo test $i&quot;
     done
     
     # wait until all commands are finished
     async -s=&quot;$S&quot; wait
     
  1$ S=&quot;example_id&quot;
     # server not needed
     for i in {1..20}; do
         # prints command output to stdout
         sem --bg --id &quot;$S&quot; -j100% &quot;sleep 1 &amp;&amp; echo test $i&quot;
     done
     
     # wait until all commands are finished
     sem --fg --id &quot;$S&quot; --wait
     
  2$ # configure the server to run four commands in parallel
     async -s=&quot;$S&quot; server -j4
     
     mkdir &quot;/tmp/ex_dir&quot;
     for i in {21..40}; do
         # redirects command output to /tmp/ex_dir/file*
         async -s=&quot;$S&quot; cmd -o &quot;/tmp/ex_dir/file$i&quot; -- \
           bash -c &quot;sleep 1 &amp;&amp; echo test $i&quot;
     done
     
     async -s=&quot;$S&quot; wait
     
     # stops server
     async -s=&quot;$S&quot; server --stop
  2$ # starting server not needed
     mkdir &quot;/tmp/ex_dir&quot;
     for i in {21..40}; do
         # redirects command output to /tmp/ex_dir/file*
         sem --bg --id &quot;$S&quot; --results &quot;/tmp/ex_dir/file$i{}&quot; \
           &quot;sleep 1 &amp;&amp; echo test $i&quot;
     done
     sem --fg --id &quot;$S&quot; --wait
     # there is no server to stop
</pre>
<p>https://github.com/ctbur/async (Last checked: 2023-01)</p> <h3>DIFFERENCES BETWEEN tandem AND GNU Parallel</h3>
<p>Summary (see legend above):</p>
<dl> 
<dt>- - - I4 - - x</dt> 
 
<dt>M1 - - - - M6</dt> 
 
<dt>- - O3 - - - - x - -</dt> 
 
<dt>E1 - E3 - E5 - -</dt> 
 
<dt>- - - - - - - - -</dt> 
 
<dt>- -</dt> 

</dl>
<p><b>tandem</b> runs full commands in parallel. It is made for starting a &quot;server&quot;, running a job against the server, and when the job is done, the server is killed.</p>
<p>More generally: it kills all jobs when the first job completes - similar to '--halt now,done=1'.</p>
<p><b>tandem</b> silently discards some output. It is unclear exactly when this happens. It looks like a race condition, because it varies for each run.</p>

<pre>  $ tandem &quot;seq 10000&quot; | wc -l
  6731 &lt;- This should always be 10002
</pre>
<p><i>EXAMPLES FROM Demo</i></p>

<pre>  tandem \
    'php -S localhost:8000' \
    'esbuild src/*.ts --bundle --outdir=dist --watch' \
    'tailwind -i src/index.css -o dist/index.css --watch'
  # Emulate tandem's behaviour
  PARALLEL='--color --lb  --halt now,done=1 --tagstring '
  PARALLEL=&quot;$PARALLEL'&quot;'{=s/ .*//; $_.=&quot;.&quot;.$app{$_}++;=}'&quot;'&quot;
  export PARALLEL
  parallel ::: \
    'php -S localhost:8000' \
    'esbuild src/*.ts --bundle --outdir=dist --watch' \
    'tailwind -i src/index.css -o dist/index.css --watch'
</pre>
<p><i>EXAMPLES FROM tandem -h</i></p>

<pre>  # Emulate tandem's behaviour
  PARALLEL='--color --lb  --halt now,done=1 --tagstring '
  PARALLEL=&quot;$PARALLEL'&quot;'{=s/ .*//; $_.=&quot;.&quot;.$app{$_}++;=}'&quot;'&quot;
  export PARALLEL
  1$ tandem 'sleep 5 &amp;&amp; echo &quot;hello&quot;' 'sleep 2 &amp;&amp; echo &quot;world&quot;'
  1$ parallel ::: 'sleep 5 &amp;&amp; echo &quot;hello&quot;' 'sleep 2 &amp;&amp; echo &quot;world&quot;'
  # '-t 0' fails. But '--timeout 0 works'
  2$ tandem --timeout 0 'sleep 5 &amp;&amp; echo &quot;hello&quot;' \
       'sleep 2 &amp;&amp; echo &quot;world&quot;'
  2$ parallel --timeout 0 ::: 'sleep 5 &amp;&amp; echo &quot;hello&quot;' \
       'sleep 2 &amp;&amp; echo &quot;world&quot;'
</pre>
<p><i>EXAMPLES FROM tandem's readme.md</i></p>

<pre>  # Emulate tandem's behaviour
  PARALLEL='--color --lb  --halt now,done=1 --tagstring '
  PARALLEL=&quot;$PARALLEL'&quot;'{=s/ .*//; $_.=&quot;.&quot;.$app{$_}++;=}'&quot;'&quot;
  export PARALLEL
  1$ tandem 'next dev' 'nodemon --quiet ./server.js'
  1$ parallel ::: 'next dev' 'nodemon --quiet ./server.js'
  2$ cat package.json
     {
       &quot;scripts&quot;: {
         &quot;dev:php&quot;: &quot;...&quot;,
         &quot;dev:js&quot;: &quot;...&quot;,
         &quot;dev:css&quot;: &quot;...&quot;
       }
     }
     tandem 'npm:dev:php' 'npm:dev:js' 'npm:dev:css'
  # GNU Parallel uses bash functions instead
  2$ cat package.sh
     dev:php() { ... ; }
     dev:js() { ... ; }
     dev:css() { ... ; }
     export -f dev:php dev:js dev:css
     . package.sh
     parallel ::: dev:php dev:js dev:css
  3$ tandem 'npm:dev:*'
  3$ compgen -A function | grep ^dev: | parallel
</pre>
<p>For usage in Makefiles, include a copy of GNU Parallel with your source using `parallel --embed`. This has the added benefit of also working if access to the internet is down or restricted.</p>
<p>https://github.com/rosszurowski/tandem (Last checked: 2023-01)</p> <h3>DIFFERENCES BETWEEN rust-parallel(aaronriekenberg) AND GNU Parallel</h3>
<p>Summary (see legend above):</p>
<dl> 
<dt>I1 I2 I3 - - - -</dt> 
 
<dt>- - - - - M6</dt> 
 
<dt>O1 O2 O3 - O5 O6 - x - O10</dt> 
 
<dt>E1 - - E4 - - -</dt> 
 
<dt>- - - - - - - - -</dt> 
 
<dt>- -</dt> 

</dl>
<p><b>rust-parallel</b> has a goal of only using Rust. It seems it is impossible to call bash functions from the command line. You would need to put these in a script.</p>
<p>Calling a script that misses the shebang line (#! as first line) fails.</p>
<p><i>EXAMPLES FROM rust-parallel's README.md</i></p>

<pre>  $ cat &gt;./test &lt;&lt;EOL
  echo hi
  echo there
  echo how
  echo are
  echo you
  EOL
  
  1$ cat test | rust-parallel -j5
  
  1$ cat test | parallel -j5
  
  2$ cat test | rust-parallel -j1
  
  2$ cat test | parallel -j1
  
  3$ head -100 /usr/share/dict/words | rust-parallel md5 -s
  
  3$ head -100 /usr/share/dict/words | parallel md5 -s
  
  4$ find . -type f -print0 | rust-parallel -0 gzip -f -k
  
  4$ find . -type f -print0 | parallel -0 gzip -f -k
  
  5$ head -100 /usr/share/dict/words |
       awk '{printf &quot;md5 -s %s\n&quot;, $1}' | rust-parallel
  
  5$ head -100 /usr/share/dict/words |
       awk '{printf &quot;md5 -s %s\n&quot;, $1}' | parallel
  
  6$ head -100 /usr/share/dict/words | rust-parallel md5 -s |
       grep -i abba
  
  6$ head -100 /usr/share/dict/words | parallel md5 -s |
       grep -i abba
</pre>
<p>https://github.com/aaronriekenberg/rust-parallel (Last checked: 2023-01)</p> <h3>DIFFERENCES BETWEEN parallelium AND GNU Parallel</h3>
<p>Summary (see legend above):</p>
<dl> 
<dt>- I2 - - - - -</dt> 
 
<dt>M1 - - - - M6</dt> 
 
<dt>O1 - O3 - - - - x - -</dt> 
 
<dt>E1 - - E4 - - -</dt> 
 
<dt>- - - - - - - - -</dt> 
 
<dt>- -</dt> 

</dl>
<p><b>parallelium</b> merges standard output (stdout) and standard error (stderr). The maximal output of a command is 8192 bytes. Bigger output makes <b>parallelium</b> go into an infinite loop.</p>
<p>In the input file for <b>parallelium</b> you can define a tag, so that you can select to run only these commands. A bit like a target in a Makefile.</p>
<p>Progress is printed on standard output (stdout) prepended with '#' with similar information as GNU <b>parallel</b>'s <b>--bar</b>.</p>
<p><i>EXAMPLES</i></p>

<pre>    $ cat testjobs.txt
    #tag common sleeps classA
    (sleep 4.495;echo &quot;job 000&quot;)
    :
    (sleep 2.587;echo &quot;job 016&quot;)
    
    #tag common sleeps classB
    (sleep 0.218;echo &quot;job 017&quot;)
    :
    (sleep 2.269;echo &quot;job 040&quot;)
    
    #tag common sleeps classC
    (sleep 2.586;echo &quot;job 041&quot;)
    :
    (sleep 1.626;echo &quot;job 099&quot;)
    
    #tag lasthalf, sleeps, classB
    (sleep 1.540;echo &quot;job 100&quot;)
    :
    (sleep 2.001;echo &quot;job 199&quot;)
    1$ parallelium -f testjobs.txt -l logdir -t classB,classC
    1$ cat testjobs.txt |
         parallel --plus --results logdir/testjobs.txt_{0#}.output \
           '{= if(/^#tag /) { @tag = split/,|\s+/ }
               (grep /^(classB|classC)$/, @tag) or skip =}'
</pre>
<p>https://github.com/beomagi/parallelium (Last checked: 2023-01)</p> <h3>DIFFERENCES BETWEEN forkrun AND GNU Parallel</h3>
<p>Summary (see legend above):</p>
<dl> 
<dt>I1 - - - - - I7</dt> 
 
<dt>- - - - - -</dt> 
 
<dt>- O2 O3 - O5 - - - - O10</dt> 
 
<dt>E1 - - E4 - - -</dt> 
 
<dt>- - - - - - - - -</dt> 
 
<dt>- -</dt> 

</dl>
<p><b>forkrun</b> blocks if it receives fewer jobs than slots:</p>

<pre>  echo | forkrun -p 2 echo
</pre>
<p>or when it gets some specific commands e.g.:</p>

<pre>  f() { seq &quot;$@&quot; | pv -qL 3; }
  seq 10 | forkrun f
</pre>
<p>It is not clear why.</p>
<p>It is faster than GNU <b>parallel</b> (overhead: 1.2 ms/job vs 3 ms/job), but way slower than <b>parallel-bash</b> (0.059 ms/job).</p>
<p>Running jobs cannot be stopped by pressing CTRL-C.</p>
<p><b>-k</b> is supposed to keep the order but fails on the MIX testing example below. If used with <b>-k</b> it caches output in RAM.</p>
<p>If <b>forkrun</b> is killed, it leaves temporary files in <b>/tmp/.forkrun.*</b> that has to be cleaned up manually.</p>
<p><i>EXAMPLES</i></p>

<pre>  1$ time find ./ -type f |
       forkrun -l512 -- sha256sum 2&gt;/dev/null | wc -l
  1$ time find ./ -type f |
       parallel -j28 -m -- sha256sum 2&gt;/dev/null | wc -l
  2$ time find ./ -type f |
       forkrun -l512 -k -- sha256sum 2&gt;/dev/null | wc -l
  2$ time find ./ -type f |
       parallel -j28 -k -m -- sha256sum 2&gt;/dev/null | wc -l
</pre>
<p>https://github.com/jkool702/forkrun (Last checked: 2023-02)</p> <h3>DIFFERENCES BETWEEN parallel-sh AND GNU Parallel</h3>
<p>Summary (see legend above):</p>
<dl> 
<dt>I1 I2 - I4 - - -</dt> 
 
<dt>M1 - - - - M6</dt> 
 
<dt>O1 O2 O3 - O5 O6 - - - O10</dt> 
 
<dt>E1 - - E4 - - -</dt> 
 
<dt>- - - - - - - - -</dt> 
 
<dt>- -</dt> 

</dl>
<p><b>parallel-sh</b> buffers in RAM. The buffering data takes O(n^1.5) time:</p>
<p>2MB=0.107s 4MB=0.175s 8MB=0.342s 16MB=0.766s 32MB=2.2s 64MB=6.7s 128MB=20s 256MB=64s 512MB=248s 1024MB=998s 2048MB=3756s</p>
<p>It limits the practical usability to jobs outputting &lt; 256 MB. GNU <b>parallel</b> buffers on disk, yet is faster for jobs with outputs &gt; 16 MB and is only limited by the free space in $TMPDIR.</p>
<p><b>parallel-sh</b> can kill running jobs if a job fails (Similar to <b>--halt now,fail=1</b>).</p>
<p><i>EXAMPLES</i></p>

<pre>  1$ parallel-sh &quot;sleep 2 &amp;&amp; echo first&quot; &quot;sleep 1 &amp;&amp; echo second&quot;
  1$ parallel ::: &quot;sleep 2 &amp;&amp; echo first&quot; &quot;sleep 1 &amp;&amp; echo second&quot;
  2$ cat /tmp/commands
     sleep 2 &amp;&amp; echo first
     sleep 1 &amp;&amp; echo second
  2$ parallel-sh -f /tmp/commands
  2$ parallel -a /tmp/commands
  3$ echo -e 'sleep 2 &amp;&amp; echo first\nsleep 1 &amp;&amp; echo second' |
       parallel-sh
  3$ echo -e 'sleep 2 &amp;&amp; echo first\nsleep 1 &amp;&amp; echo second' |
       parallel
</pre>
<p>https://github.com/thyrc/parallel-sh (Last checked: 2023-04)</p> <h3>DIFFERENCES BETWEEN bash-parallel AND GNU Parallel</h3>
<p>Summary (see legend above):</p>
<dl> 
<dt>- I2 - - - - I7</dt> 
 
<dt>M1 - M3 - M5 M6</dt> 
 
<dt>- O2 O3 - - O6 - O8 - O10</dt> 
 
<dt>E1 - - - - - -</dt> 
 
<dt>- - - - - - - - -</dt> 
 
<dt>- -</dt> 

</dl>
<p><b>bash-parallel</b> is not as much a command as it is a shell script that you have to alter. It requires you to change the shell function process_job that runs the job, and set $MAX_POOL_SIZE to the number of jobs to run in parallel.</p>
<p>It is half as fast as GNU <b>parallel</b> for short jobs.</p>
<p>https://github.com/thilinaba/bash-parallel (Last checked: 2023-05)</p> <h3>DIFFERENCES BETWEEN PaSH AND GNU Parallel</h3>
<p>Summary (see legend above): N/A</p>
<p><b>pash</b> is quite different from GNU <b>parallel</b>. It is not a general parallelizer. It takes a shell script and analyses it and parallelizes parts of it by replacing the parts with commands that will give the same result.</p>
<p>This will replace <b>sort</b> with a command that does pretty much the same as <b>parsort --parallel=8</b> (except somewhat slower):</p>

<pre>  pa.sh --width 8 -c 'cat bigfile | sort'
</pre>
<p>However, even a simple change will confuse <b>pash</b> and you will get no parallelization:</p>

<pre>  pa.sh --width 8 -c 'mysort() { sort; }; cat bigfile | mysort'
  pa.sh --width 8 -c 'cat bigfile | sort | md5sum'
</pre>
<p>From the source it seems <b>pash</b> only looks at: awk cat col comm cut diff grep head mkfifo mv rm sed seq sort tail tee tr uniq wc xargs</p>
<p>For pipelines where these commands are bottlenecks, it might be worth testing if <b>pash</b> is faster than GNU <b>parallel</b>.</p>
<p><b>pash</b> does not respect $TMPDIR but always uses /tmp. If <b>pash</b> dies unexpectantly it does not clean up.</p>
<p>https://github.com/binpash/pash (Last checked: 2023-05)</p> <h3>DIFFERENCES BETWEEN korovkin-parallel AND GNU Parallel</h3>
<p>Summary (see legend above):</p>
<dl> 
<dt>I1 - - - - - -</dt> 
 
<dt>M1 - - - - M6</dt> 
 
<dt>- - O3 - - - - x x -</dt> 
 
<dt>E1 - - - - - -</dt> 
 
<dt>R1 - - - - R6 x x -</dt> 
 
<dt>- -</dt> 

</dl>
<p><b>korovkin-parallel</b> prepends all lines with some info.</p>
<p>The output is colored with 6 color combinations, so job 1 and 7 will get the same color.</p>
<p>You can get similar output with:</p>

<pre>  (echo ...) |
    parallel --color -j 10 --lb --tagstring \
      '[l:{#}:{=$_=sprintf(&quot;%7.03f&quot;,::now()-$^T)=} {=$_=hh_mm_ss($^T)=} {%}]'
</pre>
<p>Lines longer than 8192 chars are broken into lines shorter than 8192. <b>korovkin-parallel</b> loses the last char for lines exactly 8193 chars long.</p>
<p>Short lines from different jobs do not mix, but long lines do:</p>

<pre>  fun() {
    perl -e '$a=&quot;'$1'&quot;x1000000; for(1..'$2') { print $a };';
    echo;
  }
  export -f fun
  (echo fun a 100;echo fun b 100) | korovkin-parallel | tr -s abcdef
  # Compare to:
  (echo fun a 100;echo fun b 100) | parallel | tr -s abcdef
</pre>
<p>There should be only one line of a's and one line of b's.</p>
<p>Just like GNU <b>parallel</b> <b>korovkin-parallel</b> offers a master/slave model, so workers on other servers can do some of the tasks. But contrary to GNU <b>parallel</b> you must manually start workers on these servers. The communication is neither authenticated nor encrypted.</p>
<p>It caches output in RAM: a 1GB line uses ~2.5GB RAM</p>
<p>https://github.com/korovkin/parallel (Last checked: 2023-07)</p> <h3>DIFFERENCES BETWEEN xe AND GNU Parallel</h3>
<p>Summary (see legend above):</p>
<dl> 
<dt>I1 I2 - I4 - - I7</dt> 
 
<dt>M1 - M3 M4 - M6</dt> 
 
<dt>- O2 O3 - O5 O6 - O8 - O10</dt> 
 
<dt>E1 - - E4 - - -</dt> 
 
<dt>- - - - - - - - -</dt> 
 
<dt>- -</dt> 

</dl>
<p><b>xe</b> has a peculiar limitation:</p>

<pre>  echo /bin/echo | xe {} OK
  echo echo | xe /bin/{} fails
</pre>
<p><i>EXAMPLES</i></p>
<p>Compress all .c files in the current directory, using all CPU cores:</p>

<pre>  1$ xe -a -j0 gzip -- *.c
  1$ parallel gzip ::: *.c
</pre>
<p>Remove all empty files, using <b>lr</b>(1):</p>

<pre>  2$ lr -U -t 'size == 0' | xe -N0 rm
  2$ lr -U -t 'size == 0' | parallel -X rm
</pre>
<p>Convert .mp3 to .ogg, using all CPU cores:</p>

<pre>  3$ xe -a -j0 -s 'ffmpeg -i &quot;${1}&quot; &quot;${1%.mp3}.ogg&quot;' -- *.mp3
  3$ parallel ffmpeg -i {} {.}.ogg ::: *.mp3
</pre>
<p>Same, using percent rules:</p>

<pre>  4$ xe -a -j0 -p %.mp3 ffmpeg -i %.mp3 %.ogg -- *.mp3
  4$ parallel --rpl '% s/\.mp3// or skip' ffmpeg -i %.mp3 %.ogg ::: *.mp3
</pre>
<p>Similar, but hiding output of ffmpeg, instead showing spawned jobs:</p>

<pre>  5$ xe -ap -j0 -vvq '%.{m4a,ogg,opus}' ffmpeg -y -i {} out/%.mp3 -- *
  5$ parallel -v --rpl '% s/\.(m4a|ogg|opus)// or skip' \
       ffmpeg -y -i {} out/%.mp3 '2&gt;/dev/null' ::: *
  5$ parallel -v ffmpeg -y -i {} out/{.}.mp3 '2&gt;/dev/null' ::: *
</pre>
<p>https://github.com/leahneukirchen/xe (Last checked: 2023-08)</p> <h3>DIFFERENCES BETWEEN sp AND GNU Parallel</h3>
<p>Summary (see legend above):</p>
<dl> 
<dt>- - - I4 - - -</dt> 
 
<dt>M1 - M3 - - M6</dt> 
 
<dt>- O2 O3 - O5 (O6) - x x O10</dt> 
 
<dt>E1 - - - - - -</dt> 
 
<dt>- - - - - - - - -</dt> 
 
<dt>- -</dt> 

</dl>
<p><b>sp</b> has very few options.</p>
<p>It can either be used like:</p>

<pre>  sp command {} option :: arg1 arg2 arg3
</pre>
<p>which is similar to:</p>

<pre>  parallel command {} option ::: arg1 arg2 arg3
</pre>
<p>Or:</p>

<pre>  sp command1 :: &quot;command2 -option&quot; :: &quot;command3 foo bar&quot;
</pre>
<p>which is similar to:</p>

<pre>  parallel ::: command1 &quot;command2 -option&quot; &quot;command3 foo bar&quot;
</pre>
<p><b>sp</b> deals badly with too many commands: This causes <b>sp</b> to run out of file handles and gives data loss.</p>
<p>For each command that fails, <b>sp</b> will print an error message on stderr (standard error).</p>
<p>You cannot used exported shell functions as commands.</p>
<p><i>EXAMPLES</i></p>

<pre>  1$ sp echo {} :: 1 2 3
  1$ parallel echo {} ::: 1 2 3
  2$ sp echo {} {} :: 1 2 3
  2$ parallel echo {} {} :: 1 2 3
  3$ sp echo 1 :: echo 2 :: echo 3
  3$ parallel ::: 'echo 1' 'echo 2' 'echo 3'
  4$ sp a foo bar :: &quot;b 'baz  bar'&quot; :: c
  4$ parallel ::: 'a foo bar' &quot;b 'baz  bar'&quot; :: c
</pre>
<p>https://github.com/SergioBenitez/sp (Last checked: 2023-10)</p> <h3>DIFFERENCES BETWEEN repeater AND GNU Parallel</h3>
<p>Summary (see legend above):</p>
<dl> 
<dt>- - - - - - -</dt> 
 
<dt>- - - - - -</dt> 
 
<dt>- O2 O3 N/A - O6 - x x ?O10</dt> 
 
<dt>E1 - - - E5 - -</dt> 
 
<dt>- - - - - - - - -</dt> 
 
<dt>- -</dt> 

</dl>
<p><b>repeater</b> runs the same job repeatedly. In other words: It does not read arguments, thus is it an alternative for GNU <b>parallel</b> for only quite limited applications.</p>
<p><b>repeater</b> has an overhead of around 0.23 ms/job. Compared to GNU <b>parallel</b>'s 2-3 ms this is fast. Compared to <b>bash-parallel</b>'s 0.05 ms/job it is slow.</p>
<p><i>Memory use and run time for large output</i></p>
<p>Output takes O(n^2) time for output of size n. 10 MB takes ~1 second, 30 MB takes ~7 seconds, 100 MB takes ~60 seconds, 300 MB takes ~480 seconds, 1000 GB takes</p>
<p>100 MB of output takes around 1 GB of RAM.</p>

<pre>    # Run time = 15 sec
    # Memory use = 20 MB
    # Output = 1 GB per job
    \time -v parallel -j1 seq ::: 120000000 120000000 &gt;/dev/null
    # Run time = 4.7 sec
    # Memory use = 95 MB
    # Output = 8 MB per job
    \time -v repeater -w 1 -n 2 -reportFile ./run_output seq 1200000 &gt;/dev/null
    # Run time = 42 sec
    # Memory use = 277 MB
    # Output = 27 MB per job
    \time -v repeater -w 1 -n 2 -reportFile ./run_output seq 3600000 &gt;/dev/null
    # Run time = 530 sec
    # Memory use = 1000 MB
    # Output = 97 MB per job
    \time -v repeater -w 1 -n 2 -reportFile ./run_output seq 12000000 &gt;/dev/null
    # Run time = 2h41m
    # Memory use = 8.6 GB
    # Output = 1 GB per job
    \time -v repeater -w 1 -n 2 -reportFile ./run_output seq 120000000 &gt;/dev/null
</pre>
<p>For even just moderate sized outputs GNU <b>parallel</b> will be faster and use less memory.</p>
<p><i>EXAMPLES</i></p>

<pre>  1$ repeater -n 100 -w 10 -reportFile ./run_output
       -output REPORT_FILE -progress BOTH curl example.com
  1$ seq 100 | parallel --joblog run.log --eta curl example.com &gt; output
  2$ repeater -n 100 -increment -progress HIDDEN -reportFile foo
       echo &quot;this is increment: &quot; INC
  2$ seq 100 | parallel echo {}
  2$ seq 100 | parallel echo '{= $_ = ++$myvar =}'
</pre>
<p>https://github.com/baalimago/repeater (Last checked: 2023-12)</p> <h3>Todo</h3>
<p>https://github.com/justanhduc/task-spooler</p>
<p>https://manpages.ubuntu.com/manpages/xenial/man1/tsp.1.html</p>
<p>https://www.npmjs.com/package/concurrently</p>
<p>http://code.google.com/p/push/ (cannot compile)</p>
<p>https://github.com/krashanoff/parallel</p>
<p>https://github.com/Nukesor/pueue</p>
<p>https://arxiv.org/pdf/2012.15443.pdf KumQuat</p>
<p>https://github.com/JeiKeiLim/simple_distribute_job</p>
<p>https://github.com/reggi/pkgrun - not obvious how to use</p>
<p>https://github.com/benoror/better-npm-run - not obvious how to use</p>
<p>https://github.com/bahmutov/with-package</p>
<p>https://github.com/flesler/parallel</p>
<p>https://github.com/Julian/Verge</p>
<p>https://vicerveza.homeunix.net/~viric/soft/ts/</p>
<p>https://github.com/chapmanjacobd/que</p> <h2>TESTING OTHER TOOLS</h2>
<p>There are certain issues that are very common on parallelizing tools. Here are a few stress tests. Be warned: If the tool is badly coded it may overload your machine.</p> <h3>MIX: Output mixes</h3>
<p>Output from 2 jobs should not mix. If the output is not used, this does not matter; but if the output <i>is</i> used then it is important that you do not get half a line from one job followed by half a line from another job.</p>
<p>If the tool does not buffer, output will most likely mix now and then.</p>
<p>This test stresses whether output mixes.</p>

<pre>  #!/bin/bash
  paralleltool=&quot;parallel -j 30&quot;
  cat &lt;&lt;-EOF &gt; mycommand
  #!/bin/bash
  # If a, b, c, d, e, and f mix: Very bad
  perl -e 'print STDOUT &quot;a&quot;x3000_000,&quot; &quot;'
  perl -e 'print STDERR &quot;b&quot;x3000_000,&quot; &quot;'
  perl -e 'print STDOUT &quot;c&quot;x3000_000,&quot; &quot;'
  perl -e 'print STDERR &quot;d&quot;x3000_000,&quot; &quot;'
  perl -e 'print STDOUT &quot;e&quot;x3000_000,&quot; &quot;'
  perl -e 'print STDERR &quot;f&quot;x3000_000,&quot; &quot;'
  echo
  echo &gt;&amp;2
  EOF
  chmod +x mycommand
  # Run 30 jobs in parallel
  seq 30 |
    $paralleltool ./mycommand &gt; &gt;(tr -s abcdef) 2&gt; &gt;(tr -s abcdef &gt;&amp;2)
  # 'a c e' and 'b d f' should always stay together
  # and there should only be a single line per job
</pre> <h3>STDERRMERGE: Stderr is merged with stdout</h3>
<p>Output from stdout and stderr should not be merged, but kept separated.</p>
<p>This test shows whether stdout is mixed with stderr.</p>

<pre>  #!/bin/bash
  paralleltool=&quot;parallel -j0&quot;
  cat &lt;&lt;-EOF &gt; mycommand
  #!/bin/bash
  echo stdout
  echo stderr &gt;&amp;2
  echo stdout
  echo stderr &gt;&amp;2
  EOF
  chmod +x mycommand
  # Run one job
  echo |
    $paralleltool ./mycommand &gt; stdout 2&gt; stderr
  cat stdout
  cat stderr
</pre> <h3>RAM: Output limited by RAM</h3>
<p>Some tools cache output in RAM. This makes them extremely slow if the output is bigger than physical memory and crash if the output is bigger than the virtual memory.</p>

<pre>  #!/bin/bash
  paralleltool=&quot;parallel -j0&quot;
  cat &lt;&lt;'EOF' &gt; mycommand
  #!/bin/bash
  # Generate 1 GB output
  yes &quot;`perl -e 'print \&quot;c\&quot;x30_000'`&quot; | head -c 1G
  EOF
  chmod +x mycommand
  # Run 20 jobs in parallel
  # Adjust 20 to be &gt; physical RAM and &lt; free space on /tmp
  seq 20 | time $paralleltool ./mycommand | wc -c
</pre> <h3>DISKFULL: Incomplete data if /tmp runs full</h3>
<p>If caching is done on disk, the disk can run full during the run. Not all programs discover this. GNU Parallel discovers it, if it stays full for at least 2 seconds.</p>

<pre>  #!/bin/bash
  paralleltool=&quot;parallel -j0&quot;
  # This should be a dir with less than 100 GB free space
  smalldisk=/tmp/shm/parallel
  
  TMPDIR=&quot;$smalldisk&quot;
  export TMPDIR
  
  max_output() {
      # Force worst case scenario:
      # Make GNU Parallel only check once per second
      sleep 10
      # Generate 100 GB to fill $TMPDIR
      # Adjust if /tmp is bigger than 100 GB
      yes | head -c 100G &gt;$TMPDIR/$$
      # Generate 10 MB output that will not be buffered
      # due to full disk
      perl -e 'print &quot;X&quot;x10_000_000' | head -c 10M
      echo This part is missing from incomplete output
      sleep 2
      rm $TMPDIR/$$
      echo Final output
  }
  
  export -f max_output
  seq 10 | $paralleltool max_output | tr -s X
</pre> <h3>CLEANUP: Leaving tmp files at unexpected death</h3>
<p>Some tools do not clean up tmp files if they are killed. If the tool buffers on disk, they may not clean up, if they are killed.</p>

<pre>  #!/bin/bash
  paralleltool=parallel
  ls /tmp &gt;/tmp/before
  seq 10 | $paralleltool sleep &amp;
  pid=$!
  # Give the tool time to start up
  sleep 1
  # Kill it without giving it a chance to cleanup
  kill -9 $!
  # Should be empty: No files should be left behind
  diff &lt;(ls /tmp) /tmp/before
</pre> <h3>SPCCHAR: Dealing badly with special file names.</h3>
<p>It is not uncommon for users to create files like:</p>

<pre>  My brother's 12&quot; *** record  (costs $$$).jpg
</pre>
<p>Some tools break on this.</p>

<pre>  #!/bin/bash
  paralleltool=parallel
  touch &quot;My brother's 12\&quot; *** record  (costs \$\$\$).jpg&quot;
  ls My*jpg | $paralleltool ls -l
</pre> <h3>COMPOSED: Composed commands do not work</h3>
<p>Some tools require you to wrap composed commands into <b>bash -c</b>.</p>

<pre>  echo bar | $paralleltool echo foo';' echo {}
</pre> <h3>ONEREP: Only one replacement string allowed</h3>
<p>Some tools can only insert the argument once.</p>

<pre>  echo bar | $paralleltool echo {} foo {}
</pre> <h3>INPUTSIZE: Length of input should not be limited</h3>
<p>Some tools limit the length of the input lines artificially with no good reason. GNU <b>parallel</b> does not:</p>

<pre>  perl -e 'print &quot;foo.&quot;.&quot;x&quot;x100_000_000' | parallel echo {.}
</pre>
<p>GNU <b>parallel</b> limits the command to run to 128 KB due to <b>execve</b>(1):</p>

<pre>  perl -e 'print &quot;x&quot;x131_000' | parallel echo {} | wc
</pre> <h3>NUMWORDS: Speed depends on number of words</h3>
<p>Some tools become very slow if output lines have many words.</p>

<pre>  #!/bin/bash
  paralleltool=parallel
  cat &lt;&lt;-EOF &gt; mycommand
  #!/bin/bash
  # 10 MB of lines with 1000 words
  yes &quot;`seq 1000`&quot; | head -c 10M
  EOF
  chmod +x mycommand
  # Run 30 jobs in parallel
  seq 30 | time $paralleltool -j0 ./mycommand &gt; /dev/null
</pre> <h3>4GB: Output with a line &gt; 4GB should be OK</h3>
<pre>  #!/bin/bash
  
  paralleltool=&quot;parallel -j0&quot;
  
  cat &lt;&lt;-EOF &gt; mycommand
  #!/bin/bash
  
  perl -e '\$a=&quot;a&quot;x1000_000; for(1..5000) { print \$a }'
  EOF
  chmod +x mycommand
  
  # Run 1 job
  seq 1 | $paralleltool ./mycommand | LC_ALL=C wc
</pre> <h2>AUTHOR</h2>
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
<p>GNU <b>parallel</b> uses Perl, and the Perl modules Getopt::Long, IPC::Open3, Symbol, IO::File, POSIX, and File::Temp. For remote usage it also uses rsync with ssh.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-find/">find</a></b>(1), <b><a href="/docs/linux/man/1-xargs/">xargs</a></b>(1), <b><a href="/docs/linux/man/1-make/">make</a></b>(1), <b>pexec</b>(1), <b>ppss</b>(1), <b>xjobs</b>(1), <b>prll</b>(1), <b>dxargs</b>(1), <b><a href="/docs/linux/man/1-mdm/">mdm</a></b>(1)</p>
