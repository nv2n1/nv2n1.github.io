---
title: "swatchdog(1)"
name: "swatchdog"
section: "1"
letter: "s"
url: "/docs/linux/man/1-swatchdog/"
description: "swatchdog – simple watcher"
---

<p>swatchdog – simple watcher</p> <h2>SYNOPSIS</h2>
<pre><code>swatchdog [ --awk-field-syntax ] [ --config-file|-c file ] [ --daemon ] [ --extra-include-dir|-I path ] [ --extra-module|-M module_name ] [ --help|-h ] [ --input-record-separator regex ] [ --old-style-config|-O ] [ --pid-file file ] [ --restart-time|-r time ] [ --script-dir path ] [ --tail-args arguments_for_tail_program ] [ --tail-program-name filename ] [ --version|-V ] [ --use-cpan-file-tail ] [ [ --examine|-f file_to_examine ] | [ --read-pipe|-p program_to_pipe_from ] | [ --tail-file|-t file_to_tail ] ] [ --debug [ level ] ] [ --dump-script filename ]</code></pre><h2>DESCRIPTION</h2>
<p><b>Swatchdog</b> is designed to monitor system activity. In order for <b>Swatchdog</b> to be useful, it requires a configuration file which contains <i>pattern(s)</i> to look for and <i>action(s)</i> to perform when each pattern is found.</p> <h2>COMMAND LINE OPTIONS</h2>
<dl> 
<dt><b>--awk-field-syntax</b></dt> 
<dd>Use this option only if you want to override regular expression backreferencing in favor of <b><a href="/docs/linux/man/1-awk/">awk</a>(1)</b> style field referencing. Included for backward compatibility.</dd> 
<dt><b>--config-file|-c</b> <i>filename</i></dt> 
<dd>Tells <b>swatchdog</b> where to find its configuration file. The default is <i>${HOME}/.swatchdogrc</i>.</dd> 
<dt><b>--daemon</b></dt> 
<dd>This tells <b>swatchdog</b> to run in the background and disassociate itself from any terminal.</dd> 
<dt><b>--extra-include-dir|-I</b> <i>path</i></dt> 
<dd>This tells <b>swatchdog</b> where to look for custom <i>action</i> modules.</dd> 
<dt><b>--extra-module|-M</b> <i>module_name</i></dt> 
<dd>This tells <b>swatchdog</b> what custom <i>action</i> modules to load in.</dd> 
<dt><b>--help|-h</b></dt> 
<dd>Prints usage information and exits.</dd> 
<dt><b>--input-record-separator</b>=<i>regular_expression</i></dt> 
<dd>Tells <b>swatchdog</b> to use <i>regular_expression</i> to delineate the boundary of each input record. The default is a carriage return.</dd> 
<dt><b>--old-style-config|-O</b></dt> 
<dd>This tells <b>swatchdog</b> that your configuration file is written using the syntax that was abandoned back in the 1990's.</dd> 
<dt><b>--pid-file</b> <i>file</i></dt> 
<dd>Writes the process ID to <i>file</i>. Useful when running in daemon mode.</dd> 
<dt><b>--restart-time</b>=<i>[+]hh:mm[am|pm]</i> or <b>-r</b> <i>[+]hh:mm[am|pm]</i></dt> 
<dd>Restart at the specified time where <i>hh</i> is hours and <i>mm</i> is minutes. If the am/pm indicator is omitted, then a 24-hour clock is assumed. If the time is preceded by the &quot;+&quot; character, then the restart time will be set to the current time plus the specified time and the am/pm indicator will be ignored.</dd> 
<dt><b>--script-dir</b>=<i>/path/to/directory</i></dt> 
<dd>This switch causes the temporary watcher script to be written to a file in the specified directory rather than the user's home directory. It is highly advised that you do <b>NOT</b> use directories that are writable by others such as /tmp.</dd> 
<dt><b>--tail-args</b> <i>arguments_for_tail_program</i></dt> 
<dd>Pass specific options to the <b><a href="/docs/linux/man/1-tail/">tail</a>(1)</b> program.</dd> 
<dt><b>--tail-program-name</b> <i>filename</i></dt> 
<dd>Runs an alternate <b><a href="/docs/linux/man/1-tail/">tail</a>(1)</b> like program instead of the system default.</dd> 
<dt><b>--version</b> or <b>-V</b></dt> 
<dd>Prints version information and exits.</dd> 
<dt><b>--use-cpan-file-tail</b></dt> 
<dd>Use CPAN's File::Tail module to read the log file instead of the <b><a href="/docs/linux/man/1-tail/">tail</a></b>(1) command.</dd>
</dl>
<p>You may specify only one of the following options:</p>
<dl> 
<dt><b>--tail-file</b>=<i>filename</i> or <b>-t</b> <i>filename</i></dt> 
<dd>Examine lines of text as they are added to filename.</dd> 
<dt><b>--read-pipe</b>=<i>command</i> or <b>-p</b> <i>command</i></dt> 
<dd>Examine input piped in from the <i>command</i>.</dd> 
<dt><b>--examine</b>=<i>filename</i> or <b>-f</b> <i>filename</i></dt> 
<dd>Use <i>filename</i> as the file to examine. <b>Swatchdog</b> will do a single pass through the named file.</dd>
</dl>
<p>The following options are purely for debugging purposes, but are documented here for completeness:</p>
<dl> 
<dt><b>--debug</b>[=<i>level</i>]</dt> 
<dd>Spew out various levels of debugging for swatchdog developers.</dd> 
<dt><b>--dump-script</b>[=<i>filename</i>]</dt> 
<dd>Instead of running the watcher script after it is generated, it is written to <i>filename</i> or to STDOUT.</dd>
</dl>
<p>If swatchdog is called with no options, it is the same as typing the command line</p>

<pre>        swatchdog --config-file=~/.swatchdogrc --tail-file=/var/log/syslog
</pre>
<p>or if /var/log/messages exists</p>

<pre>        swatchdog --config-file=~/.swatchdogrc --tail-file=/var/log/messages
</pre> <h2>THE CONFIGURATION FILE</h2>
<p>The configuration file is used by the <b>swatchdog(8)</b> program to determine what types of expression patterns to look for and what type of action(s) should be taken when a pattern is matched.</p>
<p>Each line should contain a keyword and a, sometimes optional, value for that keyword. The keyword and value are separated by a space or an equal (=) sign.</p>
<p>watchfor regex</p>
<p>ignore regex</p>
<dl> 
<dt><b>echo [modes]</b></dt> 
<dd>Echo the matched line. The text mode may be <i>normal</i>, <i>clear</i>, <i>reset</i>, <i>bold</i> <i>underline</i>, <i>underscore</i>, <i>blink</i>, <i>reverse</i>, <i>concealed</i>, <i>black</i>, <i>red</i> <i>green</i>, <i>yellow</i>, <i>blue</i>, <i>magenta</i>, <i>on_black</i>, <i>on_red</i>, <i>on_green</i> <i>on_yellow</i>, <i>on_blue</i>, <i>on_magenta</i>, <i>on_cyan</i>, <i>on_white</i>. The &lt;on_&gt; colors specify a highlighting color. Some modes may not work on some terminals. <b>Normal</b> is the default. For <b>modes</b> changes and additions check perl module Term::ANSIColor man page.</dd> 
<dt><b>bell [N]</b></dt> 
<dd>Echo the matched line, and send a bell <i>N</i> times (default = 1).</dd> 
<dt><b>exec command</b></dt> 
<dd>Execute <i>command</i>. The <i>command</i> may contain variables which are substituted with fields from the matched line. If the <b>--awk-field-syntax</b> command-line option has been specified, then each <i>$N</i><i></i> will be replaced by the <i>Nth</i> field in the line. If the option has not been specified, then each <i></i><i>$N</i><i></i> will refer to a backreference in the regular expression used to match the line. <p>A <i>$0</i><i></i> or <i>$*</i> will always be replaced by the entire line, unless they have been escaped, regardless of the <b>--awk-field-syntax</b> option.</p> <p>An escaped <i>$N</i><i></i>, <i></i><i>$0</i><i></i> or <i>$*</i> may have unwanted effects since the value will be determined by the shell used to execute the command.</p> </dd> 
<dt><b>mail [addresses=address:address:...][,subject=your_text_here]</b></dt> 
<dd>Send <i>mail</i> to <i>address(es)</i> containing the matched lines as they appear (default address is the user who is running the program).</dd> 
<dt><b>pipe command[,keep_open]</b></dt> 
<dd>Pipe matched lines into <i>command</i>. Use the <b>keep_open</b> option to force the pipe to stay open until a different pipe action is run or until swatchdog exits.</dd> 
<dt><b>write [user:user:...]</b></dt> 
<dd>Use <b><a href="/docs/linux/man/1-write/">write</a>(1)</b> to send matched lines to <i>user(s)</i>.</dd> 
<dt><b>throttle hours:minutes:seconds,[key=message|regex|&lt;regexE</b>]&gt;</dt> 
<dd>This action has been depreciated. Use <b>threshold</b> instead For example,</dd>
</dl> 
<p>throttle 15:00,key=&quot;foo&quot;</p> <p>would look like this</p>

<p>threshold track_by=&quot;foo&quot;,type=limit,count=1,seconds=900</p> 
<dl> 
<dt><b>threshold track_by=key, type=&lt;limit|threshold|both</b>, count=number, seconds=number&gt;</dt> 
<dd>Thresholding can be done for the complete <b>watchfor</b> block and/or for individual actions. Add &quot;threshold=on&quot; as an option along with the other threshold options when thresholding an individual action.</dd>
</dl> <dl> 
<dt><b>track_by</b></dt> 
<dd>The value of this should be something that is unique to the <b>watchfor</b> regular expression. Tip: enclose unique parts of the regular expression in parentheses, then use the sub matches as part of the value (e.g. track_by=&quot;$2:$4&quot;).</dd> 
<dt><b>type</b></dt> 
<dd>There are three types of thresholding. They are as follows:</dd>
</dl> <dl> 
<dt><b>limit</b></dt> 
<dd>Perform action(s) for the first &quot;<b>count</b>&quot; matches during the time interval specified by &quot;<b>seconds</b>&quot;, then ignore events for the rest of the time interval (kind of like throttle)</dd> 
<dt><b>threshold</b></dt> 
<dd>Perform action(s) on each match for up to <b>count</b> matches during the time interval specified by <b>seconds</b></dd> 
<dt><b>both</b></dt> 
<dd>Perform actions(s) once per time interval after &quot;<b>count</b>&quot; matches occur, then ignore additional matches during the time interval specified by &quot;<b>seconds</b>&quot;</dd>
</dl>  
<dl> 
<dt><b>continue</b></dt> 
<dd>Use this action to cause <b>swatchdog</b> to continue to try to match other pattern/action groups after it is done with the current pattern/action block.</dd> 
<dt><b>quit</b></dt> 
<dd>Use this action to cause <b>swatchdog</b> to clean up and quit immediately.</dd>
</dl> <h2>SPECIAL OPTION</h2>
<p>The following may be used as an option for any of the above actions except for throttle and threshold.</p>
<dl> 
<dt><b>when=</b><i>day_of_week:hour_of_day</i></dt> 
<dd>Use this option to specify windows of time and days when the action can be performed. For example:</dd>
</dl> 
<p>mail=sysad-pager@somehost.somedomain,when=1-6:8-17</p>  <h2>FOR PERL HACKS ONLY</h2>
<dl> 
<dt><b>perlcode</b> [<i>depth</i>] arbitrary_Perl_code</dt> 
<dd>This permits you to easily insert random Perl code into your swatchdogrc file. The optional depth value tells swatchdog how deep into the code to put the perl code. (0=outside the main loop, 1=inside the main loop (default), 2=just inside the conditional used by the current watchfor statement, and 3=inside the throttle block). <p>Its intended use is to permit variable substitution. For example:</p> </dd>
</dl> 
<p>perlcode $syslog=&quot;^\w{3}\s+\d{1,2}\s+\d{2}:\d{2}:\d{2}.*&quot;;</p><p>watchfor /$syslog hostname pppd/&gt;</p> <p>but any valid Perl is permitted. Remember the semicolon, and make judicious use of the <b>--dump-script</b> option if you run into trouble.</p> <h2>CONFIGURATION EXAMPLE</h2>
<p>perlcode my $fsf_regex = '\d{2}:\d{2}:\d{2}\s+(.* file system full)';</p><p>watchfor /$fsf_regex/ <br/> threshold track_by=$1,type=limit,count=1,seconds=60 <br/> echo <br/> bell</p> <p>In this example, a line which contains the string &quot;file system full&quot; will be echoed and the screen bell will sound. Also, <b>threshold</b> will use what is matched within the parentheses as its key rather than trying to use the log message with its time stamp cut out. Multiple instances of the message will not be echoed if they appear within a minute of the first one. Instead the following message will be acted upon after the time interval has expired.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-signal/">signal</a>(3)</b>, <b><a href="/docs/linux/man/1-perl/">perl</a>(1)</b>, <b><a href="/docs/linux/man/1-perlre/">perlre</a>(1)</b></p> <h2>NOTES</h2>
<p>Upon receiving an ALRM or HUP signal swatchdog will re-read the configuration file and restart, except when used with the <i>--daemon</i> command line option where it will simply exit. Swatchdog will terminate gracefully when it receives a QUIT, TERM, or INT signal.</p> <h2>AUTHOR</h2>
<pre>    E. Todd Atkins
    Todd.Atkins@StanfordAlumni.ORG
</pre> <h2>AVAILABILITY</h2>
<p>Swatchdog is a SourceForge project whose project page is at http://sourceforge.net/projects/swatchdog and homepage is at http://swatchdog.sourceforge.net</p>
