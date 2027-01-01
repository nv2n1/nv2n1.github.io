---
title: "Log::Message::Simple(3)"
name: "log-message-simple"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-message-simple/"
description: "Log::Message::Simple – Simplified interface to Log::Message"
---

<p>Log::Message::Simple – Simplified interface to Log::Message</p> <h2>SYNOPSIS</h2>
<pre><code>    use Log::Message::Simple qw[msg error debug
                                carp croak cluck confess];
    use Log::Message::Simple qw[:STD :CARP];
    ### standard reporting functionality
    msg(    "Connecting to database",           $verbose );
    error(  "Database connection failed: $@",   $verbose );
    debug(  "Connection arguments were: $args", $debug );
    ### standard carp functionality
    carp(   "Wrong arguments passed: @_" );
    croak(  "Fatal: wrong arguments passed: @_" );
    cluck(  "Wrong arguments passed -- including stacktrace: @_" );
    confess("Fatal: wrong arguments passed -- including stacktrace: @_" );
    ### retrieve individual message
    my @stack = Log::Message::Simple-&gt;stack;
    my @stack = Log::Message::Simple-&gt;flush;
    ### retrieve the entire stack in printable form
    my $msgs  = Log::Message::Simple-&gt;stack_as_string;
    my $trace = Log::Message::Simple-&gt;stack_as_string(1);
    ### redirect output
    local $Log::Message::Simple::MSG_FH     = \*STDERR;
    local $Log::Message::Simple::ERROR_FH   = \*STDERR;
    local $Log::Message::Simple::DEBUG_FH   = \*STDERR;
    ### force a stacktrace on error
    local $Log::Message::Simple::STACKTRACE_ON_ERROR = 1</code></pre><h2>DESCRIPTION</h2>
<p>This module provides standardized logging facilities using the &quot;Log::Message&quot; module.</p> <h2>FUNCTIONS</h2> <h3>msg(&quot;message string&quot; [,VERBOSE])</h3>
<p>Records a message on the stack, and prints it to &quot;STDOUT&quot; (or actually $MSG_FH, see the &quot;GLOBAL VARIABLES&quot; section below), if the &quot;VERBOSE&quot; option is true. The &quot;VERBOSE&quot; option defaults to false.</p>
<p>Exported by default, or using the &quot;:STD&quot; tag.</p> <h3>debug(&quot;message string&quot; [,VERBOSE])</h3>
<p>Records a debug message on the stack, and prints it to &quot;STDOUT&quot; (or actually $DEBUG_FH, see the &quot;GLOBAL VARIABLES&quot; section below), if the &quot;VERBOSE&quot; option is true. The &quot;VERBOSE&quot; option defaults to false.</p>
<p>Exported by default, or using the &quot;:STD&quot; tag.</p> <h3>error(&quot;error string&quot; [,VERBOSE])</h3>
<p>Records an error on the stack, and prints it to &quot;STDERR&quot; (or actually $ERROR_FH, see the &quot;GLOBAL VARIABLES&quot; sections below), if the &quot;VERBOSE&quot; option is true. The &quot;VERBOSE&quot; options defaults to true.</p>
<p>Exported by default, or using the &quot;:STD&quot; tag.</p> <h3><b>carp()</b>;</h3>
<p>Provides functionality equal to Carp::carp() while still logging to the stack.</p>
<p>Exported by using the &quot;:CARP&quot; tag.</p> <h3><b>croak()</b>;</h3>
<p>Provides functionality equal to Carp::croak() while still logging to the stack.</p>
<p>Exported by using the &quot;:CARP&quot; tag.</p> <h3><b>confess()</b>;</h3>
<p>Provides functionality equal to Carp::confess() while still logging to the stack.</p>
<p>Exported by using the &quot;:CARP&quot; tag.</p> <h3><b>cluck()</b>;</h3>
<p>Provides functionality equal to Carp::cluck() while still logging to the stack.</p>
<p>Exported by using the &quot;:CARP&quot; tag.</p> <h2>CLASS METHODS</h2> <h3>Log::Message::Simple-&gt;<b>stack()</b></h3>
<p>Retrieves all the items on the stack. Since &quot;Log::Message::Simple&quot; is implemented using &quot;Log::Message&quot;, consult its manpage for the function &quot;retrieve&quot; to see what is returned and how to use the items.</p> <h3>Log::Message::Simple-&gt;stack_as_string([TRACE])</h3>
<p>Returns the whole stack as a printable string. If the &quot;TRACE&quot; option is true all items are returned with &quot;Carp::longmess&quot; output, rather than just the message. &quot;TRACE&quot; defaults to false.</p> <h3>Log::Message::Simple-&gt;<b>flush()</b></h3>
<p>Removes all the items from the stack and returns them. Since &quot;Log::Message::Simple&quot; is implemented using &quot;Log::Message&quot;, consult its manpage for the function &quot;retrieve&quot; to see what is returned and how to use the items.</p> <h2>GLOBAL VARIABLES</h2>
<dl> 
<dt>$ERROR_FH</dt> 
<dd>This is the filehandle all the messages sent to error() are being printed. This defaults to *STDERR.</dd> 
<dt>$MSG_FH</dt> 
<dd>This is the filehandle all the messages sent to msg() are being printed. This default to *STDOUT.</dd> 
<dt>$DEBUG_FH</dt> 
<dd>This is the filehandle all the messages sent to debug() are being printed. This default to *STDOUT.</dd> 
<dt>$STACKTRACE_ON_ERROR</dt> 
<dd>If this option is set to &quot;true&quot;, every call to error() will generate a stacktrace using Carp::shortmess(). Defaults to &quot;false&quot;</dd>
</dl>
