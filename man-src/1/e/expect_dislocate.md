---

title: "expect_dislocate(1)"
name: "expect_dislocate"
section: "1"
letter: "e"
url: "/docs/linux/man/1-expect_dislocate/"
description: "Dislocate – disconnect and reconnect processes"
---

<p>Dislocate – disconnect and reconnect processes</p> <h2>SYNOPSIS</h2>
<pre><code>dislocate [ program args... ]</code></pre><h2>INTRODUCTION</h2>
<p><b>Dislocate</b> allows processes to be disconnected and reconnected to the terminal. Possible uses:</p> <dl> 
<dt>•</dt> 
<dd>You can disconnect a process from a terminal at work and reconnect from home, to continue working.</dd> 
<dt>•</dt> 
<dd>After having your line be dropped due to noise, you can get back to your process without having to restart it from scratch.</dd> 
<dt>•</dt> 
<dd>If you have a problem that you would like to show someone, you can set up the scenario at your own terminal, disconnect, walk down the hall, and reconnect on another terminal.</dd> 
<dt>•</dt> 
<dd>If you are in the middle of a great game (or whatever) that does not allow you to save, and someone else kicks you off the terminal, you can disconnect, and reconnect later.</dd>
</dl> <h2>USAGE</h2>
<p>When run with no arguments, <b>Dislocate</b> tells you about your disconnected processes and lets you reconnect to one. Otherwise, <b>Dislocate</b> runs the named program along with any arguments.</p>
<p>By default, ^] is an escape that lets you talk to <b>Dislocate</b> itself. At that point, you can disconnect (by pressing ^D) or suspend <b>Dislocate</b> (by pressing ^Z).</p>
<p>Any Tcl or Expect command is also acceptable at this point. For example, to insert the contents of a the file /etc/motd as if you had typed it, say:</p>
<pre>     send -i $out [exec cat /etc/motd]
</pre>
<p>To send the numbers 1 to 100 in response to the prompt &quot;next #&quot;, say:</p>
<pre>     for {set i 0} {$i&lt;100} {incr i} {
         expect -i $in &quot;next #&quot;
         send -i $out &quot;$i\r&quot;
     }</pre>
<p>Scripts can also be prepared and sourced in so that you don't have to type them on the spot.</p>
<p><b>Dislocate</b> is actually just a simple <b>Expect</b> script. Feel free to make it do what you want it to do or just use <b>Expect</b> directly, without going through <b>Dislocate</b>. <b>Dislocate</b> understands a few special arguments. These should appear before any program name. Each should be separated by whitespace. If the arguments themselves takes arguments, these should also be separated by whitespace.</p>
<p>The <b>-escape</b> flag sets the escape to whatever follows. The default escape is ^].</p> <h2>CAVEATS</h2>
<p>This program was written by the author as an exercise to show that communicating with disconnected processes is easy. There are many features that could be added, but that is not the intent of this program.</p>
 <h2>SEE ALSO</h2>
<p><b>Tcl</b>(3), <b><a href="/docs/linux/man/3-libexpect/">libexpect</a></b>(3) <br/> <i>&quot;Exploring Expect: A Tcl-Based Toolkit for Automating Interactive Programs&quot;</i> by Don Libes, O'Reilly and Associates, January 1995.</p> <h2>AUTHOR</h2>
<p>Don Libes, National Institute of Standards and Technology</p>
