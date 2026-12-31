---

title: "runscript(1)"
name: "runscript"
section: "1"
letter: "r"
url: "/docs/linux/man/1-runscript/"
description: "runscript – script interpreter for minicom"
---

<p>runscript – script interpreter for minicom</p> <h2>SYNOPSIS</h2>
<pre><code>runscript scriptname [logfile [homedir]]</code></pre><h2>DESCRIPTION</h2>
<p><b>runscript</b> is a simple script interpreter that can be called from within the minicom communications program to automate tasks like logging in to a Unix system or your favorite BBS.</p> <h2>INVOCATION</h2>
<p>The program expects a script name and optionally a filename and the user's home directory as arguments, and it expects that it's input and output are connected to the &quot;remote end&quot;, the system you are connecting to. All messages from <b>runscript</b> meant for the local screen are directed to the <b>stderr</b> output. All this is automatically taken care of if you run it from <b>minicom</b>. The logfile and home directory parameters are only used to tell the log command the name of the logfile and where to write it. If the homedir is omitted, runscript uses the directory found in the $HOME environment variable. If also the logfile name is omitted, the log commands are ignored.</p> <h2>KEYWORDS</h2>
<dl> 
<dt>Runscript recognizes the following commands:</dt> 
<dd></dd>
</dl> <pre>expect   send     goto     gosub    return   !&lt;   !
exit     print    set      inc      dec      if   timeout
verbose  sleep    break    call     log
</pre> <h2>OVERVIEW OF KEYWORDS</h2>
<dl> 
<dt><b>send &lt;string&gt;</b></dt> 
<dd>&lt;string&gt; is sent to the modem. It is followed by a '\r'. &lt;string&gt; can be: <br/> - regular text, e.g. 'send hello' <br/> - text enclosed in quotes, e.g. 'send &quot;hello world&quot;'</dd> 
<dt> <br/> Within &lt;string&gt; the following sequences are recognized:</dt> 
<dd>\n - newline <br/> \r - carriage return <br/> \a - bell <br/> \b - backspace <br/> \c - don't send the default '\r'. <br/> \f - formfeed <br/> \^ - the ^ character <br/> \o - send character <b>o</b> (<b>o</b> is an octal number) <p>Control characters can be used in the string with the ^ prefix (^A to ^Z, ^[, ^ ^], ^^ and ^_). If you need to send the ^ character, you must prefix it with the \ escape character. <br/> Octal characters are either four-digit or delimited by a non-digit character, e.g. the null character may be sent with \0000 and 'send 1234' is equivalent to 'send \0061234'. <br/> Also $(environment_variable) can be used, for example $(TERM). Minicom passes three special environment variables: $(LOGIN), which is the username, $(PASS), which is the password, as defined in the proper entry of the dialing directory, and $(TERMLIN) which is the number of actual terminal lines on your screen (that is, the statusline excluded).</p> </dd> 
<dt><b>print &lt;string&gt;</b></dt> 
<dd>Prints &lt;string&gt; to the local screen. Default followed by '\r\n'. See the description of 'send' above.</dd> 
<dt><b>label:</b></dt> 
<dd>Declares a label (with the name 'label') to use with goto or gosub.</dd> 
<dt><b>goto &lt;label&gt;</b></dt> 
<dd>Jump to another place in the program.</dd> 
<dt><b>gosub &lt;label&gt;</b></dt> 
<dd>Jumps to another place in the program. When the statement 'return' is encountered, control returns to the statement after the gosub. Gosub's can be nested.</dd> 
<dt><b>return</b></dt> 
<dd>Return from a gosub.</dd> 
<dt><b>! &lt;command&gt;</b></dt> 
<dd>Runs a shell for you in which 'command' is executed. On return, the variable '$?' is set to the exit status of this command, so you can subsequently test it using 'if'.</dd> 
<dt><b>!&lt; &lt;command&gt;</b></dt> 
<dd>Runs a shell for you in which 'command' is executed. The stdout output of the command execution will be sent to the modem. On return, the variable '$?' is set to the exit status of this command, so you can subsequently test it using 'if'.</dd> 
<dt><b>exit [value]</b></dt> 
<dd>Exit from &quot;runscript&quot; with an optional exit status. (default 1)</dd> 
<dt><b>set &lt;variable&gt; &lt;value&gt;</b></dt> 
<dd>Sets the value of &lt;variable&gt; (which is a single letter a-z) to the value &lt;value&gt;. If &lt;variable&gt; does not exist, it will be created. &lt;value&gt; can be a integer value or another variable.</dd> 
<dt><b>inc &lt;variable&gt;</b></dt> 
<dd>Increments the value of &lt;variable&gt; by one.</dd> 
<dt><b>dec &lt;variable&gt;</b></dt> 
<dd>Decrements the value of &lt;variable&gt; by one.</dd> 
<dt><b>if &lt;value&gt; &lt;operator&gt; &lt;value&gt; &lt;statement&gt;</b></dt> 
<dd>Conditional execution of &lt;statement&gt;. &lt;operator&gt; can be &lt;, &gt;, != or =. Eg, 'if a &gt; 3 goto exitlabel'.</dd> 
<dt><b>timeout &lt;value&gt;</b></dt> 
<dd>Sets the global timeout. By default, 'runscript' will exit after 120 seconds. This can be changed with this command. Warning: this command acts differently within an 'expect' statement, but more about that later.</dd> 
<dt><b>verbose &lt;on|off&gt;</b></dt> 
<dd>By default, this is 'on'. That means that anything that is being read from the modem by 'runscript', gets echoed to the screen. This is so that you can see what 'runscript' is doing.</dd> 
<dt><b>sleep &lt;value&gt;</b></dt> 
<dd>Suspend execution for &lt;value&gt; seconds.</dd> 
<dt><b>expect</b></dt> 
<dd> <pre>  expect {
    pattern  [statement]
    pattern  [statement]
    [timeout &lt;value&gt; [statement] ]
    ....
  }</pre> The most important command of all. Expect keeps reading from the input until it reads a pattern that matches one of the specified ones. If expect encounters an optional statement after that pattern, it will execute it. Otherwise the default is to just break out of the expect. 'pattern' is a string, just as in 'send' (see above). Normally, expect will timeout in 60 seconds and just exit, but this can be changed with the timeout command.</dd> 
<dt><b>break</b></dt> 
<dd>Break out of an 'expect' statement. This is normally only useful as argument to 'timeout' within an expect, because the default action of timeout is to exit immediately.</dd> 
<dt><b>call &lt;scriptname&gt;</b></dt> 
<dd>Transfers control to another script file. When that script file finishes without errors, the original script will continue.</dd> 
<dt><b>log &lt;text&gt;</b></dt> 
<dd>Write text to the logfile.</dd>
</dl> <h2>NOTES</h2>
<p>If you want to make your script to exit minicom (for example when you use minicom to dial up your ISP, and then start a PPP or SLIP session from a script), try the command &quot;! killall -9 minicom&quot; as the last script command. The -9 option should prevent minicom from hanging up the line and resetting the modem before exiting. <br/> Well, I don't think this is enough information to make you an experienced 'programmer' in 'runscript', but together with the examples it shouldn't be too hard to write some useful script files. Things will be easier if you have experience with BASIC. The <b>minicom</b> source code comes together with two example scripts, <b>scriptdemo</b> and <b>unixlogin</b>. Especially the last one is a good base to build on for your own scripts.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-minicom/">minicom</a></b>(1)</p> <h2>BUGS</h2>
<p>Runscript should be built in to minicom.</p> <h2>AUTHOR</h2>
<p>Miquel van Smoorenburg, &lt;miquels@drinkel.ow.org&gt; Jukka Lahtinen, &lt;walker@netsonic.fi&gt;</p>
