---

title: "expect_kibitz(1)"
name: "expect_kibitz"
section: "1"
letter: "e"
url: "/docs/linux/man/1-expect_kibitz/"
description: "kibitz – allow two people to interact with one shell"
---

<p>kibitz – allow two people to interact with one shell</p> <h2>SYNOPSIS</h2>
<pre><code>kibitz [ kibitz-args ] user [ program
    program-args... ]
  
  kibitz [ kibitz-args ] user@host [ program
    program-args... ]</code></pre><h2>INTRODUCTION</h2>
<p><b>kibitz</b> allows two (or more) people to interact with one shell (or any arbitrary program). Uses include:</p> <dl> 
<dt>•</dt> 
<dd>A novice user can ask an expert user for help. Using <b>kibitz</b>, the expert can see what the user is doing, and offer advice or show how to do it right.</dd> 
<dt>•</dt> 
<dd>By running <b>kibitz</b> and then starting a full-screen editor, people may carry out a conversation, retaining the ability to scroll backwards, save the entire conversation, or even edit it while in progress.</dd> 
<dt>•</dt> 
<dd>People can team up on games, document editing, or other cooperative tasks where each person has strengths and weaknesses that complement one another.</dd>
</dl> <h2>USAGE</h2>
<p>To start <b>kibitz</b>, user1 runs kibitz with the argument of the user to kibitz. For example:</p>
<p>	kibitz user2</p>
<p><b>kibitz</b> starts a new shell (or another program, if given on the command line), while prompting user2 to run <b>kibitz</b>. If user2 runs <b>kibitz</b> as directed, the keystrokes of both users become the input of the shell. Similarly, both users receive the output from the shell.</p>
<p>To terminate <b>kibitz</b> it suffices to terminate the shell itself. For example, if either user types ^D (and the shell accepts this to be EOF), the shell terminates followed by <b>kibitz</b>.</p>
<p>Normally, all characters are passed uninterpreted. However, if the escape character (described when <b>kibitz</b> starts) is issued, the user may talk directly to the <b>kibitz</b> interpreter. Any <b><a href="/docs/linux/man/1-expect/">Expect</a></b>(1) or <b>Tcl</b>(3) commands may be given. Also, job control may be used while in the interpreter, to, for example, suspend or restart <b>kibitz</b>.</p>
<p>Various processes can provide various effects. For example, you can emulate a two-way <b><a href="/docs/linux/man/1-write/">write</a></b>(1) session with the command:</p>
<p>	kibitz user2 sleep 1000000</p> <h2>ARGUMENTS</h2>
<p><b>kibitz</b> takes arguments, these should also be separated by whitespace.</p>
<p>The <b>-noproc</b> flag runs <b>kibitz</b> with no process underneath. Characters are passed to the other <b>kibitz</b>. This is particularly useful for connecting multiple interactive processes together. In this mode, characters are not echoed back to the typist.</p>
<p><b>-noescape</b> disables the escape character.</p>
<p><b>-escape</b><i> char</i> sets the escape character. The default escape character is ^].</p>
<p><b>-silent</b> turns off informational messages describing what kibitz is doing to initiate a connection.</p>
<p><b>-tty</b><i> ttyname</i> defines the tty to which the invitation should be sent.</p>
<p>If you start <b>kibitz</b> to user2 on a remote computer, <b>kibitz</b> performs a <b>rlogin</b> to the remote computer with your current username. The flag <b>-proxy</b><i> username</i> causes <b>rlogin</b> to use <i>username</i> for the remote login (e.g. if your account on the remote computer has a different username). If the <b>-proxy</b> flag is not given, <b>kibitz</b> tries to determine your current username by (in that order) inspecting the environment variables USER and LOGNAME, then by using the commands <b>whoami</b> and <b>logname</b>.</p>
<p>The arguments <b>-noescape</b> and <b>-escape</b> can also be given by user2 when prompted to run <b>kibitz</b>.</p>
 <h2>MORE THAN TWO USERS</h2>
<p>The current implementation of kibitz explicitly understands only two users, however, it is nonetheless possible to have a three (or more) -way kibitz, by kibitzing another <b>kibitz</b>. For example, the following command runs <b>kibitz</b> with the current user, user2, and user3:</p>
<p>	% kibitz user2 kibitz user3</p>
<p>Additional users may be added by simply appending more &quot;kibitz user&quot; commands.</p>
<p>The <b>xkibitz</b> script is similar to <b>kibitz</b> but supports the ability to add additional users (and drop them) dynamically.</p> <h2>CAVEATS</h2>
<p><b>kibitz</b> assumes the 2nd user has the same terminal type and size as the 1st user. If this assumption is incorrect, graphical programs may display oddly.</p>
<p><b>kibitz</b> handles character graphics, but cannot handle bitmapped graphics. Thus,</p>
<pre>	% xterm -e kibitz    will work
	% kibitz xterm       will not work
</pre><p>However, you can get the effect of the latter command by using <b>xkibitz</b> (see SEE ALSO below). <b>kibitz</b> uses the same permissions as used by rlogin, rsh, etc. Thus, you can only <b>kibitz</b> to users at hosts for which you can rlogin. Similarly, <b>kibitz</b> will prompt for a password on the remote host if rlogin would.</p><p>If you <b>kibitz</b> to users at remote hosts, <b>kibitz</b> needs to distinguish your prompt from other things that may precede it during login. (Ideally, the end of it is preferred but any part should suffice.) If you have an unusual prompt, set the environment variable EXPECT_PROMPT to an <b><a href="/docs/linux/man/1-egrep/">egrep</a></b>(1)-style regular expression. Brackets should be preceded with one backslash in ranges, and three backslashes for literal brackets. The default prompt r.e. is &quot;($|%|#) &quot;.</p>
<p><b>kibitz</b> requires the <b>kibitz</b> program on both hosts. <b>kibitz</b> requires <b><a href="/docs/linux/man/1-expect/">expect</a></b>(1).</p>
<p>By comparison, the <b>xkibitz</b> script uses the X authorization mechanism for inter-host communication so it does not need to login, recognize your prompt, or require kibitz on the remote host. It does however need permission to access the other X servers.</p> <h2>BUGS</h2>
<p>An early version of Sun's tmpfs had a bug in it that causes <b>kibitz</b> to blow up. If <b>kibitz</b> reports &quot;error flushing ...: Is a directory&quot; ask Sun for patch #100174.</p>
<p>If your Expect is not compiled with multiple-process support (i.e., you do not have a working select or poll), you will not be able to run kibitz.</p> <h2>ENVIRONMENT</h2>
<p>The environment variable SHELL is used to determine the shell to start, if no other program is given on the command line.</p>
<p>If the environment variable EXPECT_PROMPT exists, it is taken as a regular expression which matches the end of your login prompt (but does not otherwise occur while logging in). See also CAVEATS above.</p>
<p>If the environment variables USER or LOGNAME are defined, they are used to determine the current user name for a <b>kibitz</b> to a remote computer. See description of the <b>-proxy</b> option in ARGUMENTS above.</p> <h2>SEE ALSO</h2>
<p><b>Tcl</b>(3), <b><a href="/docs/linux/man/3-libexpect/">libexpect</a></b>(3), <b><a href="/docs/linux/man/1-xkibitz/">xkibitz</a></b>(1) <br/> <i>&quot;Exploring Expect: A Tcl-Based Toolkit for Automating Interactive Programs&quot;</i> by Don Libes, O'Reilly and Associates, January 1995. <br/> <i>&quot;Kibitz - Connecting Multiple Interactive Programs Together&quot;, by Don Libes,</i> Software - Practice &amp; Experience, John Wiley &amp; Sons, West Sussex, England, Vol. 23, No. 5, May, 1993.</p> <h2>AUTHOR</h2>
<p>Don Libes, National Institute of Standards and Technology</p>
<p><b>kibitz</b> is in the public domain. NIST and I would appreciate credit if this program or parts of it are used.</p>
