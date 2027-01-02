---
title: "cleo(1)"
name: "cleo"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cleo/"
description: "cleo – Play back shell commands for live demonstrations"
---

<p>cleo – Play back shell commands for live demonstrations</p> <h2>SYNOPSIS</h2>
<pre><code>    cleo COMMAND_FILE</code></pre><h2>DESCRIPTION</h2>
<p>&quot;cleo&quot; is a utility for playing back pre-recorded shell commands in a live demonstration. &quot;cleo&quot; displays the commands as if you had actually typed them and then executes them interactively.</p>
<p>There is probably an easy way to do this with &quot;expect&quot; or a similar tool. But I couldn't figure it out, so I built this. Your mileage may vary.</p> <h2>PLAYBACK</h2>
<p>&quot;cleo&quot; always pauses and waits for a keypress before displaying a command and before executing it. Pressing any key besides those listed below will advance the playback:</p>

<pre>  Key                       Action
  ------------------------------------------------------------------
  s                         skip the current command
  r                         redo the current command
  p                         redo the previous command
  q                         quit playback
</pre> <h2>COMMANDS</h2>
<p>&quot;cleo&quot; reads commands from a file. Each line is treated as one command. Blank lines and those starting with &quot;#&quot; will be ignored. The commands themselves can be anything that you would type into an interactive shell. You can also add a few special tokens that &quot;cleo&quot; recognizes:</p>
<dl> 
<dt>&quot;!!!&quot;</dt> 
<dd>Commands starting with &quot;!!!&quot; (three exclamation points) are not displayed and will be executed immediately. This is useful for running setup commands at the beginning of your demonstration.</dd> 
<dt>&quot;%%%&quot;</dt> 
<dd>Within a command, &quot;%%%&quot; (three percent signs) will cause &quot;cleo&quot; to pause and wait for a keypress before displaying the rest of the command. This is useful if you want to stop in the middle of a command to give some explanation.</dd>
</dl>
<p>Otherwise, &quot;cleo&quot; displays and executes the commands verbatim. Note that some interactive commands like &quot;vim&quot; are picky about STDOUT and STDIN. To make them work properly with &quot;cleo&quot;, you may need to force them to attach to the terminal like this:</p>

<pre>    (exec &lt; /dev/tty vim)
</pre> <h2>EXAMPLE</h2>
<p>I use this for giving demonstrations of pinto, such as the one seen at &lt;https://www.youtube.com/watch?v=H-JkFXm8Xgk&gt; (the live demonstration part starts around 10:47).</p>
<p>The command file that I use for that presentation is included inside this distribution at <i>examples/pinto.demo</i>. This file is for illustration only, so don't expect it to actually work for you.</p> <h2>LIMITATIONS</h2>
<p>&quot;cleo&quot; only works on Unix-like platforms. It may work on Windows if you use Cygwin. Personally, I have only used &quot;cleo&quot; on Mac OS X.</p> <h2>TODO</h2>
<dl> 
<dt>Jump to arbitrary command number</dt> 
 
<dt>Support backspacing in recorded command</dt> 
 
<dt>Support multi-line recorded commands</dt> 
 
<dt>Write unit tests</dt> 

</dl> <h2>AUTHOR</h2>
<p>Jeffrey Ryan Thalhammer &lt;thaljef@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2014, Imaginative Software Systems</p>
