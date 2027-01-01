---
title: "Tk::send(3)"
name: "tk-send"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk-send/"
description: "Tk::send – Execute a command in a different application"
---

<p>Tk::send – Execute a command in a different application</p> <h2>SYNOPSIS</h2>
<pre><code>$result = $widget-&gt;send(?options,?app=&gt;cmd?arg arg ...?)</code></pre><h2>DESCRIPTION</h2>
<p>This method arranges for <i>cmd</i> (and <i>arg</i>s) to be 'sent' to the application named by <i>app</i>. It returns the result or an error (hence above should probably be 'wrapped' in <b>eval{}</b> and $@ tested). <i>App</i> may be the name of any application whose main window is on the display containing the sender's main window; it need not be within the same process. If no <i>arg</i> arguments are present, then the string to be sent is contained entirely within the <i>cmd</i> argument. If one or more <i>arg</i>s are present, they are concatenated separated by white space to form the string to be sent.</p>
<p>If the initial arguments of the call begin with ``-'' they are treated as options. The following options are currently defined:</p>
<dl> 
<dt><b>-async</b></dt> 
<dd>Requests asynchronous invocation. In this case the <b>send</b> command will complete immediately without waiting for <i>cmd</i> to complete in the target application; no result will be available and errors in the sent command will be ignored. If the target application is in the same process as the sending application then the <b>-async</b> option is ignored.</dd> 
<dt><b>--</b></dt> 
<dd>Serves no purpose except to terminate the list of options. This option is needed only if <i>app</i> could contain a leading ``-'' character.</dd>
</dl> <h2>APPLICATION NAMES</h2>
<p>The name of an application is set initially from the name of the program or script that created the application. You can query and change the name of an application with the <b>appname</b> method.</p> <h2>WHAT IS A SEND</h2>
<p>The <b>send</b> mechanism was designed to allow Tcl/Tk applications to send Tcl Scripts to each other. This does not map very well onto perl/Tk. Perl/Tk &quot;sends&quot; a string to <i>app</i>, what happens as a result of this depends on the receiving application. If the other application is a Tcl/Tk4.* application it will be treated as a Tcl Script. If the &quot;other&quot; application is perl/Tk application (including sends to self) then the string is passed as an argument to a method call of the following form:</p>
<p><i>$mainwindow</i><i></i>-&gt;<b>Receive(</b><i>string</i>);</p>
<p>There is a default (AutoLoaded) <b>Tk::Receive</b> which returns an error to the sending application. A particular application may define its own <b>Receive</b> method in any class in <b>MainWindow</b>'s inheritance tree to do whatever it sees fit. For example it could <b>eval</b> the string, possibly in a <b>Safe</b> &quot;compartment&quot;.</p>
<p>If a Tcl/Tk application &quot;sends&quot; anything to a perl/Tk application then the perl/Tk application would have to attempt to interpret the incoming string as a Tcl Script. Simple cases are should not be too hard to emulate (split on white space and treat first element as &quot;command&quot; and other elements as arguments).</p> <h2>SECURITY</h2>
<p>The <b>send</b> command is potentially a serious security loophole, since any application that can connect to your X server can send scripts to your applications. Hence the default behaviour outlined above. (With the availability of <b>Safe</b> it may make sense to relax default behaviour a little.)</p>
<p>Unmonitored <b>eval</b>'ing of these incoming &quot;scripts&quot; can cause perl to read and write files and invoke subprocesses under your name. Host-based access control such as that provided by <b>xhost</b> is particularly insecure, since it allows anyone with an account on particular hosts to connect to your server, and if disabled it allows anyone anywhere to connect to your server. In order to provide at least a small amount of security, core Tk checks the access control being used by the server and rejects incoming sends unless (a) <b>xhost</b>-style access control is enabled (i.e. only certain hosts can establish connections) and (b) the list of enabled hosts is empty. This means that applications cannot connect to your server unless they use some other form of authorization such as that provide by <b>xauth</b>.</p> <h2>SEE ALSO</h2>
<p>&quot;eval&quot; in perlfunc, Safe, system's administrator/corporate security guidelines etc.</p> <h2>KEYWORDS</h2>
<p>application, name, remote execution, security, send</p>
