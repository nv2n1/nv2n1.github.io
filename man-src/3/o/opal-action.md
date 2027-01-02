---
title: "OpaL::action(3)"
name: "opal-action"
section: "3"
letter: "o"
url: "/docs/linux/man/3-opal-action/"
description: "OpaL::action – Perl extension for easier handling of what information that should be presented when a action is made."
---

<p>OpaL::action – Perl extension for easier handling of what information that should be presented when a action is made.</p> <h2>SYNOPSIS</h2>
<pre><code>  use OpaL::action qw(functionnames);</code></pre><p>No functions or variables are exported automaticly so you have to specify them here.</p><h2>DESCRIPTION</h2>
<p>OpaL::action is a module to allow some better bugtracking and information to be sent to the user/developer.</p>
<p>All functions are autoloaded so they will not be loaded into memory if you have not used them before.</p>
<p>There are 5 different levels of the information/action.</p>
<dl> 
<dt>1.</dt> 
<dd>critical</dd> 
<dt>2.</dt> 
<dd>error</dd> 
<dt>3.</dt> 
<dd>warning</dd> 
<dt>4.</dt> 
<dd>message</dd> 
<dt>5.</dt> 
<dd>debug</dd>
</dl> <h2>FUNCTIONS</h2>
<dl> 
<dt><b>setQuitLevel</b></dt> 
<dd>You can set on what errorlevel the program should exit if an error occur. The default level is 2 and you canges it like this: <p>USAGE: <br/> &quot;setQuitLevel&quot;(level);</p> </dd> 
<dt><b>setErrorHandler</b></dt> 
<dd>You can set an alternative error handler function (no arguments). The default one is exit. <p>USAGE: <br/> &quot;setErrorHandler&quot;(\funcname);</p> </dd> 
<dt><b>setDebugLevel</b></dt> 
<dd>You can set on what errorlevel the program should output messages if an error occur. The debug level indicates what type of information that should be presented to the user. <p>USAGE: <br/> &quot;setDebugLevel&quot;(level);</p> </dd> 
<dt><b>getQuitLevel</b></dt> 
<dd>You can set on what errorlevel the program should exit if an error occur. <p>USAGE: <br/> $foo = &quot;getQuitLevel&quot;;</p> </dd> 
<dt><b>getDebugLevel</b></dt> 
<dd>You can get the debuglevel on which the program should output messages, if an error occurs. <p>USAGE: <br/> $foo = &quot;getDebugLevel&quot;;</p> </dd> 
<dt><b>pdebug</b></dt> 
<dd>You can set on what errorlevel the program should exit if an error occur. With the pdebug method you can present information and mark it with a debuglevel using: <p>USAGE: <br/> &quot;pdebug&quot;(level, &quot;A sample informational text.&quot; [,funcref]);</p> </dd> 
<dt><b>action</b></dt> 
<dd>With this function you can handle and print a message if a function does not work correctly. <p>It will exit the program and print a message with the error level before if the action returns true and if the action_critic is lower or equal to the set error level.</p> <p>If the debug level is high enough it will present the message but without the trailing error message.</p> <p>USAGE: <br/> &quot;action&quot;(some_action, <br/> &quot;A sample informational text about the action.&quot;, <br/> how_critical [,funcref]);</p> <p>The last parameter (how_critical) is optional.</p> </dd> 
<dt><b>cmdaction</b></dt> 
<dd>Actually the same as <b>action</b> with the difference that it executes a external command instead. <p>It is almost identical to action(system&quot;a command to execute&quot;, ...);</p> <p>USAGE: <br/> &quot;cmdaction&quot;(&quot;a command to execute.&quot;, <br/> &quot;A sample informational text about the action.&quot;, <br/> how_critical, 	 how_quiet [,funcref]);</p> <p>The two last parameter (how_critical) is optional. The last parameter tells how quiet the executing command should be: <br/> 0 - extremely quiet (ie: &gt;&amp; /dev/null) <br/> 1 - quiet (ie: &gt;&amp; /dev/null) <br/> 2 - everything sent to stdout. =back</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>Ola Lundqvist &lt;ola@inguza.com&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1).</p> <h2>POD ERRORS</h2>
<p>Hey! <b>The above document had some coding errors, which are explained below:</b></p>
<dl> 
<dt>Around line 415:</dt> 
<dd>You forgot a '=back' before '=head1'</dd>
</dl>
