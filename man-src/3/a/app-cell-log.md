---
title: "App::CELL::Log(3)"
name: "app-cell-log"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-cell-log/"
description: "App::CELL::Log – the Logging part of CELL"
---

<p>App::CELL::Log – the Logging part of CELL</p> <h2>SYNOPSIS</h2>
<pre><code>    use App::CELL::Log qw( $log );
    # set up logging for application FooBar -- need only be done once
    $log-&gt;init( ident =&gt; 'FooBar' );  
    # do not suppess 'trace' and 'debug' messages
    $log-&gt;init( debug_mode =&gt; 1 );     
    # do not append filename and line number of caller
    $log-&gt;init( show_caller =&gt; 0 );
    # log messages at different log levels
    my $level = 'warn'  # can be any of the levels provided by Log::Any
    $log-&gt;$level ( "Foobar log message" );
    # the following App::CELL-specific levels are supported as well
    $log-&gt;ok       ( "Info-level message prefixed with 'OK: '");
    $log-&gt;not_ok   ( "Info-level message prefixed with 'NOT_OK: '");
    # by default, the caller's filename and line number are appended
    # to suppress this for an individual log message:
    $log-&gt;debug    ( "Debug-level message", suppress_caller =&gt; 1 );
    # Log a status object (happens automatically when object is
    # constructed)
    $log-&gt;status_obj( $status_obj );
    # Log a message object
    $log-&gt;message_obj( $message_obj );</code></pre><h2>EXPORTS</h2>
<p>This module provides the following exports:</p>
<dl> 
<dt>$log - App::CELL::Log singleton</dt> 

</dl> <h2>PACKAGE VARIABLES</h2>
<dl> 
<dt>$ident - the name of our application</dt> 
 
<dt>$show_caller - boolean value, determines if caller information is displayed in log messages</dt> 
 
<dt>$debug_mode - boolean value, determines if we display debug messages</dt> 
 
<dt>$log - App::CELL::Log singleton object</dt> 
 
<dt>$log_any_obj - Log::Any singleton object</dt> 
 
<dt>@permitted_levels - list of permissible log levels</dt> 

</dl> <h2>DESCRIPTION</h2>
<p>App::CELL's logs using Log::Any. This &quot;App::CELL::Log&quot; module exists to: (1) provide documentation, (2) store the logging category ($ident), (3) store the Log::Any log object, (4) provide convenience functions for logging 'OK' and 'NOT_OK' statuses.</p> <h2>METHODS</h2> <h3>debug_mode</h3>
<p>If argument provided, set the $debug_mode package variable. If no argument, simply return the current debug-mode setting. Examples:</p>

<pre>    $log-&gt;debug_mode(0); # turn debug mode off
    $log-&gt;debug_mode(1); # turn debug mode on
    print &quot;Debug mode is on\n&quot; if $log-&gt;debug_mode;
</pre> <h3>ident</h3>
<p>Set the $ident package variable and the Log::Any category</p> <h3>show_caller</h3>
<p>Set the $show_caller package variable</p> <h3>permitted_levels</h3>
<p>Access the @permitted_levels package variable.</p> <h3>init</h3>
<p>Initializes (or reconfigures) the logger. Although in most cases folks will want to call this in order to set &quot;ident&quot;, it is not required for logging to work. See App::CELL::Guide for instructions on how to log with App::CELL.</p>
<p>Takes PARAMHASH as argument. Recognized parameters:</p>
<dl> 
<dt>&quot;ident&quot; -- (i.e., category) string, e.g. 'FooBar' for the FooBar application, or 'CELLtest' if none given</dt> 
 
<dt>&quot;show_caller&quot; -- sets the $show_caller package variable (see above)</dt> 
 
<dt>&quot;debug_mode&quot; -- sets the $debug_mode package variable (see above)</dt> 

</dl>
<p>Always returns 1.</p> <h3>DESTROY</h3>
<p>For some reason, Perl 5.012 seems to want a DESTROY method</p> <h3>AUTOLOAD</h3>
<p>Call Log::Any methods after some pre-processing</p> <h3>status_obj</h3>
<p>Take a status object and log it.</p>
