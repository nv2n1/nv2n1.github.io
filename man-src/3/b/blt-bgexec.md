---
title: "blt::bgexec(3)"
name: "blt-bgexec"
section: "3"
letter: "b"
url: "/docs/linux/man/3-blt-bgexec/"
description: "bgexec – Run programs in the background while handling Tk events. kill – Terminate program or send signal."
---

<p>bgexec – Run programs in the background while handling Tk events. kill - Terminate program or send signal.</p> <h2>SYNOPSIS</h2>
<p>blt::bgexec varName ?switches? program ?arg?... blt::kill processid ?signal?</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>The <b>kill</b> command terminates a <i>processid</i> or under unix sends a signal.</p>
<p>The <b>bgexec</b> command executes a <i>program</i> pipleline using the <b>Tcl</b> event-loop allowing other events to continue to be serviced. Upon completion it sets the global variable <i>varName</i> with a list of 4 status values: a text token, the process-id, the exit code, and a text message. <b>Bgexec</b> provides capabilities similar to the <b>exec</b> command, but with added support for callbacks, output to variables and termination.</p>
<p>When used with no options, the returned value from <b>bgexec</b> is the output from the <i>program</i>. But when the last <i>arg</i> is an ampersand (&amp;) the <i>program</i> runs detached, and <b>bgexec</b> immediately returns with a list of the process ids created in the command pipeline. Detached processes can be interrupted and terminated simply by setting <i>varName</i>.</p>
<p>The valid <i>switches</i> are as follows:</p>
<dl> 
<dt><b>-check </b><i>num</i></dt> 
<dd>Interval in ms to poll for the exiting processes. The default is 1000.</dd> 
<dt><b>-closeonkill </b><i>millisecs</i></dt> 
<dd>Force close of stdin/stdout on kill after the given interval. This lets kill finalize processes, even uninterruptably sleeping ones unable to receive signals. The default is <b>0</b> for do not force close.</dd> 
<dt><b>-command </b><i>script</i></dt> 
<dd>Specifies a command to call upon command completion/termination. Two extra arguments are appended before the call. The data output from the command, and the status info as set into <i>varName</i>.</dd> 
<dt><b>-decodeerror </b><i>encodingName</i></dt> 
<dd>Specifies the encoding of the stderr channel. This affects only data returned to the Tcl interpreter. No translation is done on file redirection. For example if data is to be converted from Unicode for use in Tcl, you would use the &quot;unicode&quot; encoding. The default is that no tranlation is performed.</dd> 
<dt><b>-decodeoutput </b><i>encodingName</i></dt> 
<dd>Specifies the encoding of the stdout channels. This affects only data returned to the Tcl interpreter. No translation is done on file redirection. For example if data is to be converted from Unicode for use in Tcl, you would use the &quot;unicode&quot; encoding. The default is that no tranlation is performed.</dd> 
<dt><b>-echo </b><i>boolean</i></dt> 
<dd>Indicates if the pipeline's stderr stream should be echoed. <i>Note: this option is deprecated.</i></dd> 
<dt><b>-error </b><i>varName</i></dt> 
<dd>Specifies that a global variable <i>varName</i> is to be set with the contents of stderr after the program has completed.</dd> 
<dt><b>-keepnewline </b><i>boolean</i></dt> 
<dd>Specifies that a trailing newline should be retained in the output. If <i>boolean</i> is true, the trailing newline is truncated from the output of the <b>-onoutput</b> and <b>-output</b> variables. The default value is <b>true</b>.</dd> 
<dt><b>-killsignal </b><i>signal</i></dt> 
<dd>Specifies the signal to be sent to the program when terminating. This option is available only on Unix. <i>Signal</i> can either be a number (typically 1-32) or a mnemonic (such as SIGINT). If <i>signal</i> is the empty string, then no signal is sent. The default signal is <b>9</b> (SIGKILL).</dd> 
<dt><b>-lasterror </b><i>varName</i></dt> 
<dd>Specifies a variable <i>varName</i> that is updated whenever data becomes available from standard error of the program. <i>VarName</i> is a global variable. Unlike the <b>-error</b> option, data is available as soon as it arrives.</dd> 
<dt><b>-lastoutput </b><i>varName</i></dt> 
<dd>Specifies a variable <i>varName</i> that is updated whenever data becomes available from standard output of the program. <i>VarName</i> is a global variable. Unlike the <b>-output</b> option, data is available as soon as it arrives.</dd> 
<dt><b>-limit </b><i>numBytes</i></dt> 
<dd>Limit the size of the returned data to <i>numBytes</i>, terminating the program if exceeded. The limit applies to both stdout and stderr.</dd> 
<dt><b>-linebuffered </b><i>boolean</i></dt> 
<dd>Specifies that updates should be made on a line-by-line basis. Normally when new data is available <b>bgexec</b> will set the variable (<b>-lastoutput</b> and <b>-lasterror</b> options) or invoke the command (<b>-onoutput</b> and <b>-onerror</b> options) delivering all the new data currently available. If <i>boolean</i> is true, only one line at a time will be delivered. This can be useful when you want to process the output on a line-by-line basis. The default value is <b>false</b>.</dd> 
<dt><b>-local </b><i>boolean</i></dt> 
<dd>When <i>boolean</i> is true, any unqualified variables or command options are treated as local to the current namespace. This is mostly useful for non-detaching (no ampersand) commands. Note that using this flag with a detached command will use variables from the current namespace, not from the current proc stack-frame.</dd> 
<dt><b>-onerror </b><i>command</i></dt> 
<dd>Specifies the start of a Tcl command that will be executed whenever new data is available from standard error. The data is appended to the command as an extra argument before it is executed.</dd> 
<dt><b>-onoutput </b><i>command</i></dt> 
<dd>Specifies the start of a Tcl command that will be executed whenever new data is available from standard output. The data is appended to the command as an extra argument before it is executed.</dd> 
<dt><b>-output </b><i>varName</i></dt> 
<dd>Specifies a global variable <i>varName</i> to be set with the output of the program, upon completion.</dd> 
<dt><b>-raise </b><i>boolean</i></dt> 
<dd>When <i>boolean</i> is <b>true</b>, a non-zero return code from a non-detached command will raise an error (.ie emulates <b>exec</b>). The default is <b>false</b> an error is generated only if one of the following occurs: invalid options are given, a redirection error, or process creation failure (eg. executable program not found). Detached commands, of course, never raise an error on a non-zero return code.</dd> 
<dt><b>--</b></dt> 
<dd>This marks the end of the options. The following argument will be considered the name of a program even if it starts with a dash (<b>-</b>).</dd>
</dl> <h2>USAGE</h2>
<p>Invoking <b>bgexec</b> without a trailing ampersand will block and wait for result. However, other Tcl events continue to be serviced. This prevents Tcl from hanging, eg:</p>
 <pre>
pack [text .t]
set val [blt::bgexec myStatus du -s]</pre> 
<p>Note that text widget .t continues to respond to events.</p> <h2>CALLBACKS</h2>
<p>Here is an example that invokes the Unix <b>du</b> program with a <b>-command</b> callback.</p>
 <pre>
proc Done {data status} {  puts &quot;Done($status)\n$data&quot; }
blt::bgexec myStatus  -command Done   du -s $dir &amp;</pre> 
<p>When <b>du</b> has completed, the handler <b>Done</b> is called with data and status. Also, the global variable <i>myStatus</i> is set to contain the program's exit status, eg:</p>
 <pre>
EXITED 26811 0 {child completed normally}</pre> 
<p>If <i>myStatus</i> is set before <b>du</b> has completed, the process will be killed. Under Unix, this sends a signal (SIGKILL by default). Under Win32, <b>TerminateProcess</b> is called.</p> <h2>VARIABLE</h2>
<p>Here is another example, this time using the <b>-output</b> option to direct output to a variable.</p>
 <pre>
global myStatus myOutput
blt::bgexec myStatus -output myOutput du -s $dir
puts &quot;Disk usage for $dir is $myOutput&quot;</pre> 
<p>Upon completion, <b>MyOutput</b> will contain the output of the program.</p> <h2>STDERR</h2>
<p>Various <b>bgexec</b> options can be used to capture <b>stderr</b> separately from <b>stdout</b>.</p>
 <pre>
global myStatus myOutput myErrs
blt::bgexec myStatus -output myOutput -error myErrs du -s $dir</pre> 
<p>The <b>-error</b> option is similar to <b>-output</b> in that it sets a variable when the program completes with data written to stderr.</p> <h2>LOCAL</h2>
<p>By default, <b>bgexec</b> treats variable or command options as being in the global namespace. The <b>-local</b> option can change this to use the current namespace. Thus data can be collected to namespace-local variables even those inside of procs, eg.</p> <pre>
proc Work {} {
  blt::bgexec myStatus -local 1 -output val -error err du -s
  puts &quot;VAL=$val&quot;
  puts &quot;ERR=$err&quot;
}</pre> <p>which collects data to local variables.</p>
<p>For detached processes, <b>-local</b> will cause data to aggregate to namespace variables, ie. outside the proc, eg.</p> <pre>
namespace eval ::Ns {
  set pval {}
  set perr {}
  proc Work {} {
    blt::bgexec myStatus -local 1 -output pval -error perr du -s &amp;
  }
}</pre> <p>This collects data to <b>::Ns::pval</b> and stderr to <b>::Ns::perr</b>. Similarly, proc names (eg <b>-onoutput</b>) will be relative to the current namespace.</p> <h2>PROGRESS</h2>
<p>The <b>-output</b> and <b>-error</b> variables are set only after the program completes. But if a program runs for a long time, you can gather data as it becomes available using the <b>-onoutput</b> option. As new data becomes available, this command is executed, with data appended as an argument.</p>
 <pre>
proc GetInfo { data } { puts $data }
blt::bgexec myStatus -onoutput GetInfo du -s $dir</pre> 
<p>The <b>-onerror</b> option performs a similar function for the stderr data stream.</p> <h2>ERROR HANDLING</h2>
<p>Like <b>exec</b>, <b>bgexec</b> returns an error if the exit code of the program is non-zero. To handle this invoke <b>bgexec</b> from within a <b>catch</b>.</p>
 <pre>
catch { blt::bgexec myStatus -output myOutput du -s $dir }</pre> 
<p>Detached jobs will generate an error only if the program startup failed. Otherwise the only indication is the status code set in <i>myStatus</i>.</p> <h2>TKWAIT</h2>
<p>By default, <b>bgexec</b> waits for a program to finish and returns the resulting output. To detach a program simply append an ampersand (&amp;) as the last argument on the command line, eg.</p>
 <pre>
global myStatus myOutput
blt::bgexec myStatus -output myOutput du -s $dir &amp;</pre> 
<p><b>Bgexec</b> will then return immediately with the spawned process ids as the result. If needed <b>tkwait</b> can be used to wait for the program to finish:</p>
 <pre>
global myStatus myOutput
blt::bgexec myStatus -output myOutput du -s $dir &amp;
      ...
tkwait variable myStatus</pre> 
<p>Note however that using <b>tkwait</b> can be dangerous. Multiple <b>tkwait</b>/<b>vwait</b> calls must complete in the reverse order called. The BLT <b>busy</b> command can be used to try and enforce this, but a better alternative is to just use <b>-command</b> instead.</p> <h2>DIFFERENCES WITH EXEC</h2>
<p>Using <b>bgexec</b> without an ampersand will not hang Tcl: events continue to be serviced by the event handler while the call blocks. Also unlike <b>exec</b>, an error will not be generated if output is appears on <b>stderr</b>. And output from <b>stderr</b> can be separately managed and collected (without having to redirect to files). Finally, <b>bgexec</b> ensures that invoked processes get properly cleaned up at termination.</p> <h2>DIFFERENCES WITH FILEEVENT</h2>
<p>Since Tk 4.0, a subset of <b>bgexec</b> can be achieved using the <b>fileevent</b> command. The steps for running a program in the background are:</p>
<p>Execute the program with the <b>open</b> command (using the &quot;|&quot; syntax) and save the file handle.</p> <pre>
  global fileId 
  set fileId [open &quot;|du -s $dir&quot; r]</pre> <p>Next register a Tcl code snippet with <b>fileevent</b> to be run whenever output is available on the file handle. The code snippet will read from the file handle and save the output in a variable.</p> <pre>
fileevent fileId readable { 
  if { [gets $fileId line] &lt; 0 } {
      close $fileId
      set output $temp
      unset fileId temp
  } else {
      append temp $line
  }
}</pre> 
<p>However, <b>Bgexec</b> is simpler and less error prone than using <b>open</b> + <b>fileevent</b>. You don't have to worry about non-blocking I/O. Everything is handled for you automatically.</p>
<p>Moreover, <b>bgexec</b> can run programs that <b>fileevent</b> can not. <b>Fileevent</b> assumes that the when stdout is closed the program has completed. But some programs, like the Unix <b>compress</b> program, reopen stdout, fooling <b>fileevent</b> into thinking the program has terminated. In the example above, we assume that the program will write and flush its output line-by-line. However when running another program, your application can block in the <b>gets</b> command reading a partial line.</p>
<p><b>Bgexec</b> gives you get back the exit status of the program. It also lets you reliably kill detached processes and allows you to collect data from both stdout and stderr individually. Finally, since data collection is handled in C code, <b>bgexec</b> is faster and more efficient.</p> <h2>SEE ALSO</h2>
<p>busy, exec, tkwait, vwait</p> <h2>KEYWORDS</h2>
<p>exec, background, busy</p>
