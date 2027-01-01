---
title: "CPANPLUS::Error(3)"
name: "cpanplus-error"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cpanplus-error/"
description: "CPANPLUS::Error – error handling for CPANPLUS"
---

<p>CPANPLUS::Error – error handling for CPANPLUS</p> <h2>SYNOPSIS</h2>
<pre><code>    use CPANPLUS::Error qw[cp_msg cp_error];</code></pre><h2>DESCRIPTION</h2>
<p>This module provides the error handling code for the CPANPLUS libraries, and is mainly intended for internal use.</p> <h2>FUNCTIONS</h2> <h3>cp_msg(&quot;message string&quot; [,VERBOSE])</h3>
<p>Records a message on the stack, and prints it to &quot;STDOUT&quot; (or actually $MSG_FH, see the &quot;GLOBAL VARIABLES&quot; section below), if the &quot;VERBOSE&quot; option is true. The &quot;VERBOSE&quot; option defaults to false.</p> <h3><b>msg()</b></h3>
<p>An alias for &quot;cp_msg&quot;.</p> <h3>cp_error(&quot;error string&quot; [,VERBOSE])</h3>
<p>Records an error on the stack, and prints it to &quot;STDERR&quot; (or actually $ERROR_FH, see the &quot;GLOBAL VARIABLES&quot; sections below), if the &quot;VERBOSE&quot; option is true. The &quot;VERBOSE&quot; options defaults to true.</p> <h3><b>error()</b></h3>
<p>An alias for &quot;cp_error&quot;.</p> <h2>CLASS METHODS</h2> <h3>CPANPLUS::Error-&gt;<b>stack()</b></h3>
<p>Retrieves all the items on the stack. Since &quot;CPANPLUS::Error&quot; is implemented using &quot;Log::Message&quot;, consult its manpage for the function &quot;retrieve&quot; to see what is returned and how to use the items.</p> <h3>CPANPLUS::Error-&gt;stack_as_string([TRACE])</h3>
<p>Returns the whole stack as a printable string. If the &quot;TRACE&quot; option is true all items are returned with &quot;Carp::longmess&quot; output, rather than just the message. &quot;TRACE&quot; defaults to false.</p> <h3>CPANPLUS::Error-&gt;<b>flush()</b></h3>
<p>Removes all the items from the stack and returns them. Since &quot;CPANPLUS::Error&quot; is implemented using &quot;Log::Message&quot;, consult its manpage for the function &quot;retrieve&quot; to see what is returned and how to use the items.</p> <h2>GLOBAL VARIABLES</h2>
<dl> 
<dt>$ERROR_FH</dt> 
<dd>This is the filehandle all the messages sent to error() are being printed. This defaults to *STDERR.</dd> 
<dt>$MSG_FH</dt> 
<dd>This is the filehandle all the messages sent to msg() are being printed. This default to *STDOUT.</dd>
</dl>
