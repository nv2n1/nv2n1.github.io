---
title: "zzuf(1)"
name: "zzuf"
section: "1"
letter: "z"
url: "/docs/linux/man/1-zzuf/"
description: "zzuf – multiple purpose fuzzer"
---

<p>zzuf – multiple purpose fuzzer</p> <h2>SYNOPSIS</h2>
<pre><code>zzuf [-AcdimnqSvxX] [-s seed|-s start:stop] [-r ratio|-r min:max] [-f fuzzing] [-D delay] [-j jobs] [-C crashes] [-B bytes] [-t seconds] [-T seconds] [-U seconds] [-M mebibytes] [-b ranges] [-p ports] [-P protect] [-R refuse] [-a list] [-l list] [-I include] [-E exclude] [-O opmode] [PROGRAM [ARGS]...]
zzuf -h | --help
zzuf -V | --version</code></pre><h2>DESCRIPTION</h2>
<p><b>zzuf</b> is a transparent application input fuzzer. It works by intercepting file and network operations and changing random bits in the program's input. <b>zzuf</b>'s behaviour is deterministic, making it easy to reproduce bugs.</p> <h2>USAGE</h2>
<p><b>zzuf</b> will run an application specified on its command line, one or several times, with optional arguments, and will report the application's relevant behaviour on the standard error channel, eg:</p>
<p><b> zzuf cat /dev/zero</b></p>
<p>Flags found after the application name are considered arguments for the application, not for <b>zzuf</b>. For instance, <b>-v</b> below is an argument for <b>cat</b>:</p>
<p><b> zzuf -B 1000 cat -v /dev/zero</b></p>
<p>When no program is specified, <b>zzuf</b> simply fuzzes the standard input, as if the <b>cat</b> utility had been called:</p>
<p><b> zzuf &lt; /dev/zero</b></p> <h2>OPTIONS</h2> <h3>Generic program information</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display a short help message and exit.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Output version information and exit.</dd>
</dl> <h3>Operating mode</h3>
<dl> 
<dt><b>-f</b>, <b>--fuzzing</b>=<i>mode</i></dt> 
<dd>Select how the input is fuzzed. Valid values for <i>mode</i> are:</dd>
</dl> <dl> 
<dt><b>xor</b></dt> 
<dd>randomly set and unset bits</dd> 
<dt><b>set</b></dt> 
<dd>only set bits</dd> 
<dt><b>unset</b></dt> 
<dd>only unset bits</dd>
<dd>The default value for <i>mode</i> is <b>xor</b>.</dd></dl>
<dl> 
<dt><b>-O</b>, <b>--opmode</b>=<i>mode</i></dt> 
<dd>Use operating mode <i>mode</i>. Valid values for <i>mode</i> are:</dd>
</dl> <dl> 
<dt><b>preload</b></dt> 
<dd>override functions by preloading libzzuf into the executable using the system's dynamic linker</dd> 
<dt><b>copy</b></dt> 
<dd>temporarily copy files that need to be fuzzed</dd>
<dd>The default value for <i>mode</i> is <b>preload</b>. <b>copy</b> is useful on platforms that do not support dynamic linker injection, for instance when fuzzing a Cocoa application on Mac OS X.</dd></dl>
<dl> 
<dt><b>-s</b>, <b>--seed</b>=<i>seed</i></dt> 
 
<dt><b>-s</b>, <b>--seed</b>=<i>start:</i></dt> 
 
<dt><b>-s</b>, <b>--seed</b>=<i>start:stop</i></dt> 
<dd>Specify the random seed to use for fuzzing, or a range of random seeds. Running <b>zzuf</b> twice with the same random seed will fuzz the files exactly the same way, even with a different target application. The purpose of this is to use simple utilities such as <b>cat</b> or <b>cp</b> to generate a file that causes the target application to crash. <p>If a range is specified, <b>zzuf</b> will run the application several times, each time with a different seed, and report the behaviour of each run. If no ‘stop’ is specified after ‘:’, <b>zzuf</b> will increment the seed value indefinitely.</p> </dd> 
<dt><b>-r</b>, <b>--ratio</b>=<i>ratio</i></dt> 
 
<dt><b>-r</b>, <b>--ratio</b>=<i>min:max</i></dt> 
<dd>Specify the proportion of bits that will be randomly fuzzed. A value of 0 will not fuzz anything. A value of 0.05 will fuzz 5% of the open files' bits. A value of 1.0 or more will fuzz all the bytes, theoretically making the input files undiscernible from random data. The default fuzzing ratio is 0.004 (fuzz 0.4% of the files' bits). <p>A range can also be specified. When doing so, <b>zzuf</b> will pick ratio values from the interval. The choice is deterministic and only depends on the interval bounds and the current seed.</p> </dd> 
<dt><b>-A</b>, <b>--autoinc</b></dt> 
<dd>Increment random seed each time a new file is opened. This is only required if one instance of the application is expected to open the same file several times and you want to test a different seed each time.</dd>
</dl> <h3>Output</h3>
<dl> 
<dt><b>-d</b>, <b>--debug</b></dt> 
<dd>Activate the display of debug messages. Can be specified multiple times for increased verbosity.</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Hide the output of the fuzzed application. This is useful if the application is very verbose but only its exit code or signaled status is really useful to you.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Print information during the run, such as the current seed, what processes get run, their exit status, etc.</dd> 
<dt><b>-m</b>, <b>--md5</b></dt> 
<dd>Instead of displaying the program's <i>standard output</i>, just print its MD5 digest to <b>zzuf</b>'s standard output. The standard error channel is left untouched. See also the <b>-X</b> flag.</dd> 
<dt><b>-X</b>, <b>--hex</b></dt> 
<dd>Convert the fuzzed program's <i>standard output</i> to hexadecimal. The standard error channel is left untouched. See also the <b>-m</b> flag.</dd>
</dl> <h3>Process control</h3>
<dl> 
<dt><b>-B</b>, <b>--max-bytes</b>=<i>n</i></dt> 
<dd>Automatically stop after <i>n</i> bytes have been output. <p>This either terminates child processes that output more than <i>n</i> bytes on the standard output and standard error channels, or stop reading from standard input if no program is being fuzzed.</p> <p>This is useful to detect infinite loops. See also the <b>-U</b> and <b>-T</b> flags.</p> </dd> 
<dt><b>-C</b>, <b>--max-crashes</b>=<i>n</i></dt> 
<dd>Stop forking when at least <i>n</i> children have crashed. The default value is 1, meaning <b>zzuf</b> will stop as soon as one child has crashed. A value of 0 tells <b>zzuf</b> to never stop. <p>Note that <b>zzuf</b> will not kill any remaining children once <i>n</i> is reached. To ensure that processes do not last forever, see the <b>-U</b> flag.</p> <p>A process is considered to have crashed if any signal (such as, but not limited to, <b>SIGSEGV</b>) caused it to exit. If the <b>-x</b> flag is used, this will also include processes that exit with a non-zero status.</p> <p>This option is only relevant if the <b>-s</b> flag is used with a range argument. See also the <b>-t</b> flag.</p> </dd> 
<dt><b>-D</b>, <b>--delay</b>=<i>delay</i></dt> 
<dd>Do not launch more than one process every <i>delay</i> seconds. This option should be used together with <b>-j</b> to avoid fork bombs.</dd> 
<dt><b>-j</b>, <b>--jobs</b>=<i>jobs</i></dt> 
<dd>Specify the number of simultaneous children that can be run. By default, <b>zzuf</b> only launches one process at a time. <p>This option is only relevant if the <b>-s</b> flag is used with a range argument. See also the <b>-D</b> flag.</p> </dd> 
<dt><b>-M</b>, <b>--max-memory</b>=<i>mebibytes</i></dt> 
<dd>Specify the maximum amount of memory, in mebibytes (1 MiB = 1,048,576 bytes), that children are allowed to allocate. This is useful to detect infinite loops that eat up a lot of memory. <p>The value should be set reasonably high so as not to interfer with normal program operation. By default, it is set to 1024 MiB in order to avoid accidental excessive swapping. To disable the limitation, set the maximum memory usage to -1 instead.</p> <p><b>zzuf</b> uses the <b>setrlimit</b>() call to set memory usage limitations and relies on the operating system's ability to enforce such limitations.</p> </dd> 
<dt><b>-S</b>, <b>--signal</b></dt> 
<dd>Prevent children from installing signal handlers for signals that usually cause coredumps. These signals are <b>SIGABRT</b>, <b>SIGFPE</b>, <b>SIGILL</b>, <b>SIGQUIT</b>, <b>SIGSEGV</b>, <b>SIGTRAP</b> and, if available on the running platform, <b>SIGSYS</b>, <b>SIGEMT</b>, <b>SIGBUS</b>, <b>SIGXCPU</b> and <b>SIGXFSZ</b>. Instead of calling the signal handler, the application will simply crash. If you do not want core dumps, you should set appropriate limits with the <b>limit coredumpsize</b> command. See your shell's documentation on how to set such limits.</dd> 
<dt><b>-t</b>, <b>--max-time</b>=<i>n</i></dt> 
<dd>Stop forking after <i>n</i> seconds. By default, <b>zzuf</b> runs until the end of the seed range is reached. <p>Note that <b>zzuf</b> will not kill any remaining children once <i>n</i> is reached. To ensure that processes do not last forever, see the <b>-U</b> flag.</p> <p>This option is only relevant if the <b>-s</b> flag is used with a range argument. See also the <b>-C</b> flag.</p> </dd> 
<dt><b>-T</b>, <b>--max-cputime</b>=<i>n</i></dt> 
<dd>Automatically terminate child processes that use more than <i>n</i> seconds of CPU time. <p><b>zzuf</b> uses the <b>setrlimit</b>() call to set CPU usage limitations and relies on the operating system's ability to enforce such limitations. If the system sends <b>SIGXCPU</b> signals and the application catches that signal, it will receive a <b>SIGKILL</b> signal after 5 seconds.</p> <p>This is more accurate than <b>-U</b> because the behaviour should be independent from the system load, but it does not detect processes stuck into infinite <b>select</b>() calls because they use very little CPU time. See also the <b>-B</b> and <b>-U</b> flags.</p> </dd> 
<dt><b>-U</b>, <b>--max-usertime</b>=<i>n</i></dt> 
<dd>Automatically terminate child processes that run for more than <i>n</i> seconds. This is useful to detect infinite loops or processes stuck in other situations. See also the <b>-B</b> and <b>-T</b> flags.</dd> 
<dt><b>-x</b>, <b>--check-exit</b></dt> 
<dd>Report processes that exit with a non-zero status. By default only processes that crash due to a signal are reported.</dd>
</dl> <h3>Filtering</h3>
<dl> 
<dt><b>-a</b>, <b>--allow</b>=<i>list</i></dt> 
<dd>Only fuzz network input for IPs in <i>list</i>, a comma-separated list of IP addresses. If the list starts with <b>!</b>, the flag meaning is reversed and all addresses are fuzzed except the ones in the list. <p>As of now, this flag only understands INET (IPv4) addresses.</p> <p>This option requires network fuzzing to be activated using <b>-n</b>.</p> </dd> 
<dt><b>-b</b>, <b>--bytes</b>=<i>ranges</i></dt> 
<dd>Restrict fuzzing to bytes whose offsets in the file are within <i>ranges</i>. <p>Range values start at zero and are inclusive. Use dashes between range values and commas between ranges. If the right-hand part of a range is omitted, it means end of file. For instance, to restrict fuzzing to bytes 0, 3, 4, 5 and all bytes after offset 31, use ‘<b>-b0,3-5,31-</b>’.</p> <p>This option is useful to preserve file headers or corrupt only a specific portion of a file.</p> </dd> 
<dt><b>-c</b>, <b>--cmdline</b></dt> 
<dd>Only fuzz files whose name is specified in the target application's command line. This is mostly a shortcut to avoid specifying the argument twice: <p><b> zzuf -c cat file.txt</b></p> <p>has the same effect as</p> <p><b> zzuf -I '^file\.txt$' cat file.txt</b></p> <p>See the <b>-I</b> flag for more information on restricting fuzzing to specific files.</p> </dd> 
<dt><b>-E</b>, <b>--exclude</b>=<i>regex</i></dt> 
<dd>Do not fuzz files whose name matches the <i>regex</i> regular expression. This option supersedes anything that is specified by the <b>-I</b> flag. Use this for instance if you are unsure of what files your application is going to read and do not want it to fuzz files in the <b>/etc</b> directory. <p>Multiple <b>-E</b> flags can be specified, in which case files matching any one of the regular expressions will be ignored.</p> </dd> 
<dt><b>-i</b>, <b>--stdin</b></dt> 
<dd>Fuzz the application's standard input. By default <b>zzuf</b> only fuzzes files.</dd> 
<dt><b>-I</b>, <b>--include</b>=<i>regex</i></dt> 
<dd>Only fuzz files whose name matches the <i>regex</i> regular expression. Use this for instance if your application reads configuration files at startup and you only want specific files to be fuzzed. <p>Multiple <b>-I</b> flags can be specified, in which case files matching any one of the regular expressions will be fuzzed. See also the <b>-c</b> flag.</p> </dd> 
<dt><b>-l</b>, <b>--list</b>=<i>list</i></dt> 
<dd>Cherry-pick the list of file descriptors that get fuzzed. The Nth descriptor will really be fuzzed only if N is in <i>list</i>. <p>Values start at 1 and ranges are inclusive. Use dashes between values and commas between ranges. If the right-hand part of a range is omitted, it means all subsequent file descriptors. For instance, to restrict fuzzing to the first opened descriptor and all descriptors starting from the 10th, use ‘<b>-l1,10-</b>’.</p> <p>Note that this option only affects file descriptors that would otherwise be fuzzed. Even if 10 write-only descriptors are opened at the beginning of the program, only the next descriptor with a read flag will be the first one considered by the <b>-l</b> flag.</p> </dd> 
<dt><b>-P</b>, <b>--protect</b>=<i>list</i></dt> 
<dd>Protect a list of characters so that if they appear in input data that would normally be fuzzed, they are left unmodified instead. <p>Characters in <i>list</i> can be expressed verbatim or through escape sequences. The sequences interpreted by <b>zzuf</b> are:</p> </dd>
</dl> <dl> 
<dt><b>\n</b></dt> 
<dd>new line</dd> 
<dt><b>\r</b></dt> 
<dd>return</dd> 
<dt><b>\t</b></dt> 
<dd>tabulation</dd> 
<dt><b>\</b><i>NNN</i></dt> 
<dd>the byte whose octal value is <i>NNN</i></dd> 
<dt><b>\x</b><i>NN</i></dt> 
<dd>the byte whose hexadecimal value is <i>NN</i></dd> 
<dt><b>\\</b></dt> 
<dd>backslash (‘\’)</dd>
<dd>You can use ‘<b>-</b>’ to specify ranges. For instance, to protect all bytes from ‘\001’ to ‘/’, use ‘<b>-P '\001-/'</b>’. <p>The statistical outcome of this option should not be overlooked: if characters are protected, the effect of the ‘<b>-r</b>’ flag will vary depending on the data being fuzzed. For instance, asking to fuzz 1% of input bits (<b>-r0.01</b>) and to protect lowercase characters (<b>-P a-z</b>) will result in an actual average fuzzing ratio of 0.9% with truly random data, 0.3% with random ASCII data and 0.2% with standard English text.</p> <p>See also the <b>-R</b> flag.</p> </dd></dl>
<dl> 
<dt><b>-R</b>, <b>--refuse</b>=<i>list</i></dt> 
<dd>Refuse a list of characters by not fuzzing bytes that would otherwise be changed to a character that is in <i>list</i>. This does not prevent characters from appearing in the output if the original byte was already in <i>list</i>. <p>See the <b>-P</b> option for a description of <i>list</i>.</p> </dd>
</dl> <h3>Network</h3>
<dl> 
<dt><b>-n</b>, <b>--network</b></dt> 
<dd>Fuzz the application's network input. By default <b>zzuf</b> only fuzzes files. <p>Only INET (IPv4) and INET6 (IPv6) connections are fuzzed. Other protocol families are not yet supported.</p> </dd> 
<dt><b>-p</b>, <b>--ports</b>=<i>ranges</i></dt> 
<dd>Only fuzz network ports that are in <i>ranges</i>. By default <b>zzuf</b> fuzzes all ports. The port considered is the listening port if the socket is listening and the destination port if the socket is connecting, because most of the time the source port cannot be predicted. <p>Range values start at zero and are inclusive. Use dashes between range values and commas between ranges. If the right-hand part of a range is omitted, it means end of file. For instance, to restrict fuzzing to the HTTP and HTTPS ports and to all unprivileged ports, use ‘<b>-p80,443,1024-</b>’.</p> <p>This option requires network fuzzing to be activated using <b>-n</b>.</p> </dd>
</dl> <h2>DIAGNOSTICS</h2>
<p>Exit status is zero if no child process crashed. If one or several children crashed, <b>zzuf</b> exits with status 1.</p> <h2>EXAMPLES</h2>
<p>Fuzz the input of the <b>cat</b> program using default settings:</p>
<p><b> zzuf cat /etc/motd</b></p>
<p>Fuzz 1% of the input bits of the <b>cat</b> program using seed 94324:</p>
<p><b> zzuf -s94324 -r0.01 cat /etc/motd</b></p>
<p>Fuzz the input of the <b>cat</b> program but do not fuzz newline characters and prevent non-ASCII characters from appearing in the output:</p>
<p><b> zzuf -P '\n' -R '\x00-\x1f\x7f-\xff' cat /etc/motd</b></p>
<p>Fuzz the input of the <b>convert</b> program, using file <b>foo.jpeg</b> as the original input and excluding <b>.xml</b> files from fuzzing (because <b>convert</b> will also open its own XML configuration files and we do not want <b>zzuf</b> to fuzz them):</p>
<p><b> zzuf -E '\.xml$' convert foo.jpeg -format tga /dev/null</b></p>
<p>Fuzz the input of VLC, using file <b>movie.avi</b> as the original input and restricting fuzzing to filenames that appear on the command line (<b>-c</b>), then generate <b>fuzzy-movie.avi</b> which is a file that can be read by VLC to reproduce the same behaviour without using <b>zzuf</b>:</p>
<p><b> zzuf -c -s87423 -r0.01 vlc movie.avi</b> <br/> <b> zzuf -c -s87423 -r0.01 &lt;movie.avi &gt;fuzzy-movie.avi</b> <br/> <b> vlc fuzzy-movie.avi</b></p>
<p>Fuzz between 0.1% and 2% of MPlayer's input bits (<b>-r0.001:0.02</b>) with seeds 0 to 9999 (<b>-s0:10000</b>), preserving the AVI 4-byte header by restricting fuzzing to offsets after 4 (<b>-b4-</b>), disabling its standard output messages (<b>-q</b>), launching up to five simultaneous child processes (<b>-j5</b>) but waiting at least half a second between launches (<b>-D0.5</b>), killing MPlayer if it takes more than one minute to read the file (<b>-T60</b>) and disabling its <b>SIGSEGV</b> signal handler (<b>-S</b>):</p>
<p><b> zzuf -c -r0.001:0.02 -s0:10000 -b4- -q -j5 -D0.5 -T60 -S \</b> <br/> <b> mplayer -benchmark -vo null -fps 1000 movie.avi</b></p>
<p>A more advanced VLC fuzzing example, stopping only at the first crash:</p>
<p><b> zzuf -j4 -vqc -r0.000001:0.01 -s0: vlc -v -I dummy movie.avi \</b> <br/> <b> --sout '#transcode{acodec=s16l,vcodec=I420}:dummy' vlc:quit</b></p>
<p>Create an HTML-like file that loads 200 times the same <b>hello.jpg</b> image and open it in Firefox™ in auto-increment mode (<b>-A</b>):</p>
<p><b> seq -f '&lt;img src=&quot;hello.jpg#%g&quot;&gt;' 1 200 &gt; hello.html</b> <br/> (or: <b>jot -w '&lt;img src=&quot;hello.jpg#%d&quot;&gt;' 200 1 &gt; hello.html</b>) <br/> <b> zzuf -A -I 'hello[.]jpg' -r0.001 firefox hello.html</b></p>
<p>Run a simple HTTP redirector on the local host using <b>socat</b> and corrupt each network connection (<b>-n</b>) in a different way (<b>-A</b>) after one megabyte of data was received on it (<b>-b1000000-</b>):</p>
<p><b> zzuf -n -A -b1000000- \</b> <b> socat TCP4-LISTEN:8080,reuseaddr,fork TCP4:192.168.1.42:80</b></p>
<p>Browse the intarweb (<b>-n</b>) using Firefox™ without fuzzing local files (<b>-E.</b>) or non-HTTP connections (<b>-p80,8010,8080</b>), preserving the beginning of the data sent with each HTTP response (<b>-b4000-</b>) and using another seed on each connection (<b>-A</b>):</p>
<p><b> zzuf -r 0.0001 -n -E. -p80,8010,8080 -b4000- -A firefox</b></p> <h2>RESTRICTIONS</h2>
<p>Due to <b>zzuf</b> using shared object preloading (<b>LD_PRELOAD</b>, <b>_RLD_LIST</b><b>, </b><b>DYLD_INSERT_LIBRARIES</b>, etc.) to run its child processes, it will fail in the presence of any mechanism that disables preloading. For instance setuid root binaries will not be fuzzed when run as an unprivileged user.</p>
<p>For the same reasons, <b>zzuf</b> will also not work with statically linked binaries. Bear this in mind when using <b>zzuf</b> on the OpenBSD platform, where <b>cat</b>, <b>cp</b> and <b>dd</b> are static binaries.</p>
<p>Though best efforts are made, identical behaviour for different versions of <b>zzuf</b> is not guaranteed. The reproducibility for subsequent calls on different operating systems and with different target programs is only guaranteed when the same version of <b>zzuf</b> is being used.</p> <h2>BUGS</h2>
<p><b>zzuf</b> probably does not behave correctly with 64-bit offsets.</p>
<p>It is not yet possible to insert or drop bytes from the input, to fuzz according to the file format, to swap bytes, etc. More advanced fuzzing methods are planned.</p>
<p>As of now, <b>zzuf</b> does not really support multithreaded applications. The behaviour with multithreaded applications where more than one thread does file descriptor operations is undefined.</p> <h2>HISTORY</h2>
<p><b>zzuf</b> started its life in 2002 as the <b>streamfucker</b> tool, a small multimedia stream corrupter used to find bugs in the VLC media player.</p> <h2>SEE ALSO</h2>
<p><b>libzzuf(3)</b>, <b>zzat(1)</b></p> <h2>AUTHOR</h2>
<p>Copyright © 2002-2015 Sam Hocevar &lt;sam@hocevar.net&gt;.</p>
<p><b>zzuf</b> and this manual page are free software. They come without any warranty, to the extent permitted by applicable law. You can redistribute them and/or modify them under the terms of the Do What the Fuck You Want to Public License, Version 2, as published by the WTFPL Task Force. See <b>http://www.wtfpl.net/</b> for more details.</p>
<p><b>zzuf</b>'s webpage can be found at <b>http://caca.zoy.org/wiki/zzuf</b>. An overview of the architecture and inner works is at <b>http://caca.zoy.org/wiki/zzuf/internals</b>.</p>
