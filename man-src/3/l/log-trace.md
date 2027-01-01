---
title: "Log::Trace(3)"
name: "log-trace"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-trace/"
description: "Log::Trace – provides a unified approach to tracing"
---

<p>Log::Trace – provides a unified approach to tracing</p> <h2>SYNOPSIS</h2>
<pre><code>        # The tracing targets
        use Log::Trace; # No output
        use Log::Trace 'print'; # print to STDOUT
        use Log::Trace log =&gt; '/var/log/foo.log'; # Output to log file
        use Log::Trace print =&gt; { Level =&gt; 3 };
        # Switch on/off logging with a constant
        use Log::Trace;
        import Log::Trace ('log' =&gt; LOGFILE) if TRACING;
        # Set up tracing for all packages that advertise TRACE
        use Foo;
        use Bar;
        use Log::Trace warn =&gt; { Deep =&gt; 1 };
        # Sets up tracing in all subpackages excluding Foo
        use Log::Trace warn =&gt; {Deep =&gt; 1, 'Exclude' =&gt; 'Foo'};
        # Exported functions
        TRACE("Record this...");
        TRACE({Level =&gt; 2}, "Only shown if tracing level is 2 or higher");
        TRACEF("A la printf: %d-%.2f", 1, 2.9999);
        TRACE_HERE();           # Record where we are (file, line, sub, args)
        DUMP(\@loh, \%hoh);     # Trace out via Data::Dumper
        DUMP("Title", \@loh);   # Trace out via Data::Dumper
        my $dump = DUMP(@args); # Dump is returned without being traced</code></pre><h2>DESCRIPTION</h2>
<p>A module to provide a unified approach to tracing. A script can &quot;use Log::Trace qw( &lt; mode &gt; )&quot; to set the behaviour of the TRACE function.</p>
<p>By default, the trace functions are exported to the calling package only. You can export the trace functions to other packages with the &quot;Deep&quot; option. See &quot;OPTIONS&quot; for more information.</p>
<p>All exports are in uppercase (to minimise collisions with &quot;real&quot; functions).</p> <h2>FUNCTIONS</h2>
<dl> 
<dt>TRACE(@args)</dt> 
<dd>Output a message. Where the message actually goes depends on how you imported Log::Trace (See &quot;enabling Log::Trace&quot;&quot; in &quot;Importing) <p>The first argument is an optional hashref of options:</p>  <pre>        TRACE('A simple message');
    </pre> <p>vs:</p>  <pre>        TRACE({ Level =&gt; 2.1 }, 'A message at a specified trace level');
    </pre> </dd> 
<dt>TRACEF($format, @args)</dt> 
<dd>&quot;printf()&quot; equivalent of TRACE. Also accepts an optional hashref:  <pre>        TRACEF('%d items', scalar @items);
        TRACEF({ Level =&gt; 5 }, '$%1.2d', $value);
    </pre> </dd> 
<dt>DUMP([$message,] @args)</dt> 
<dd>Serialises each of @args, optionally prepended with $message. If called in a non-void context, DUMP will return the serialised data rather than TRACE it. This is useful if you want to DUMP a datastructure at a specific tracing level.  <pre>        DUMP('colours', [qw(red green blue)]);             # outputs via TRACE
        my $dump = DUMP('colours', [qw(red green blue)]);  # output returned
    </pre> </dd> 
<dt><b>TRACE_HERE()</b></dt> 
<dd>TRACEs the current position on the call stack (file, line number, subroutine name, subroutine args).  <pre>        TRACE_HERE();
        TRACE_HERE({Level =&gt; 99});
    </pre> </dd>
</dl> <h2>Importing/enabling Log::Trace</h2>
<dl> 
<dt>import($target, [$arg], [\%params])</dt> 
<dd>Controls where TRACE messages go. This method is called automatically when you call 'use Log::Trace;', but you may explicitly call this method at runtime. Compare the following:  <pre>        use Log::Trace 'print';
    </pre> <p>which is the same as</p>  <pre>        BEGIN {
                require Log::Trace;
                Log::Trace-&gt;import('print');
        }
    </pre> <p>Valid combinations of $target and &quot;arg&quot; are:</p> </dd>
</dl> <dl> 
<dt>print =&gt; $filehandle</dt> 
<dd>Prints trace messages to the supplied $filehandle. Defaults to &quot;STDOUT&quot; if no file handle is specified.</dd> 
<dt>warn</dt> 
<dd>Prints trace messages via &quot;warn()&quot;s to &quot;STDERR&quot;.</dd> 
<dt>buffer =&gt; \$buffer</dt> 
<dd>Appends trace messages to a string reference.</dd> 
<dt>file =&gt; $filename</dt> 
<dd>Append trace messages to a file. If the file doesn't exist, it will be created.</dd> 
<dt>log =&gt; $filename</dt> 
<dd>This is equivalent to:  <pre>        use Log::Trace file =&gt; $filename, {Verbose =&gt; 2};
    </pre> </dd> 
<dt>syslog =&gt; $priority</dt> 
<dd>Logs trace messages to syslog via &quot;Sys::Syslog&quot;, if available. <p>You should consult your syslog configuration before using this option.</p> <p>The default $priority is '&quot;debug&quot;', and the &quot;ident&quot; is set to &quot;Log::Trace&quot;. You can configure the &quot;priority&quot;, but beyond that, you can implement your own syslogging via the &quot;custom&quot; trace target.</p> </dd> 
<dt>custom =&gt; \&amp;custom_trace_sub</dt> 
<dd>Trace messages are processed by a custom subroutine. E.g.  <pre>        use Log::Trace custom =&gt; \&amp;mylogger;
        sub mylogger {
                my @messages = @_;
                foreach (@messages) {
                        # highly sensitive trace messages!
                        tr/a-zA-Z/n-za-mN-ZA-M/;
                        print;
                }
        }
    </pre> </dd>
</dl> <p>The import &quot;\%params&quot; are optional. These two statements are functionally the same:</p>

<pre>        import Log::Trace print =&gt; {Level =&gt; undef};
        import Log::Trace 'print';
</pre>
<p>See &quot;OPTIONS&quot; for more information.</p>
<p><b>Note:</b> If you use the &quot;custom&quot; tracing option, you should be careful about supplying a subroutine named &quot;TRACE&quot;.</p> <h2>OPTIONS</h2>
<dl> 
<dt>AllSubs =&gt; BOOL</dt> 
<dd>Attaches a &quot;TRACE&quot; statement to all subroutines in the package. This can be used to track the execution path of your code. It is particularly useful when used in conjunction with &quot;Deep&quot; and &quot;Everywhere&quot; options. <p><b>Note:</b> Anonymous subroutines and &quot;AUTOLOAD&quot; are not &quot;TRACE&quot;d.</p> </dd> 
<dt>AutoImport =&gt; BOOL</dt> 
<dd>By default, &quot;Log::Trace&quot; will only set up &quot;TRACE&quot; routines in modules that have already been loaded. This option overrides &quot;require()&quot; so that modules loaded after &quot;Log::Trace&quot; can automatically be set up for tracing. <p><b>Note</b>: This is an experimental feature. See the ENVIRONMENT NOTES for information about behaviour under different versions of perl.</p> <p>This option has no effect on perl &lt; 5.6</p> </dd> 
<dt>Deep =&gt; BOOL</dt> 
<dd>Attaches &quot;Log::Trace&quot; to all packages (that define a TRACE function). Any TRACEF, DUMP and TRACE_HERE routines will also be overridden in these packages.</dd> 
<dt>Dumper =&gt; Data::Serializer backend</dt> 
<dd>Specify a serialiser to be used for DUMPing data structures. <p>This should either be a string naming a Data::Serializer backend (e.g. &quot;YAML&quot;) or a hashref of parameters which will be passed to Data::Serializer, e.g.</p>  <pre>        {
                serializer =&gt; 'XML::Dumper',
                options =&gt; {
                        dtd =&gt; 'path/to/my.dtd'
                }
        }
    </pre> <p>Note that the <b>raw_serialise()</b> method of Data::Serializer is used. See Data::Serializer for more information.</p> <p>If you do not have &quot;Data::Serializer&quot; installed, leave this option undefined to use the &quot;Data::Dumper&quot; natively.</p> <p>Default: undef (use standalone Data::Dumper)</p> </dd> 
<dt>Everywhere =&gt; BOOL</dt> 
<dd>When used in conjunction with the &quot;Deep&quot; option, it will override the standard behaviour of only enabling tracing in packages that define &quot;TRACE&quot; stubs. <p>Default: false</p> </dd> 
<dt>Exclude =&gt; STRING|ARRAY</dt> 
<dd>Exclude a module or list of modules from tracing.</dd> 
<dt>Level =&gt; NUMBER|LIST|CODE</dt> 
<dd>Specifies which trace levels to display. <p>If no &quot;Level&quot; is defined, all TRACE statements will be output.</p> <p>If the value is numeric, only TRACEs that are at the specified level or below will be output.</p> <p>If the value is a list of numbers, only TRACEs that match the specified levels are output.</p> <p>The level may also be a code reference which is passed the package name and the TRACE level. It mst return a true value if the TRACE is to be output.</p> <p>Default: undef</p> </dd> 
<dt>Match =&gt; REGEX</dt> 
<dd>Exports trace functions to packages that match the supplied regular expression. Can be used in conjunction with &quot;Exclude&quot;. You can also use &quot;Match&quot; as an exclusion method if you give it a negative look-ahead. <p>For example:</p>  <pre>        Match =&gt; qr/^(?!Acme::)/  # will exclude every module beginning with Acme::
    </pre> <p>and</p>  <pre>        Match =&gt; qr/^Acme::/      # does the reverse
    </pre> <p>Default: '.' # everything</p> </dd> 
<dt>Verbose =&gt; 0|1|2</dt> 
<dd>You can use this option to prepend extra information to each trace message. The levels represent increasing levels of verbosity:  <pre>        0: the default*, don't add anything
        1: adds subroutine name and line number to the trace output
        2: As [1], plus a filename and timestamp (in ISO 8601 : 2000 format)
    </pre> <p>This setting has no effect on the &quot;custom&quot; or &quot;log&quot; targets.</p> <p>* <i>the log target uses 'Verbose' level 2</i></p> </dd>
</dl> <h2>ENVIRONMENT NOTES</h2>
<p>The AutoImport feature overrides &quot;CORE::require()&quot; which requires perl 5.6, but you may see unexpected errors if you aren't using at least perl 5.8. The AutoImport option has no effect on perl &lt; 5.6.</p>
<p>In mod_perl or other persistent interpreter environments, different applications could trample on each other's &quot;TRACE&quot; routines if they use Deep (or Everywhere) option. For example application A could route all the trace output from Package::Foo into &quot;appA.log&quot; and then application B could import Log::Trace over the top, re-routing all the trace output from Package::Foo to &quot;appB.log&quot; for evermore. One way around this is to ensure you always import Log::Trace on every run in a persistent environment from all your applications that use the Deep option. We may provide some more tools to work around this in a later version of &quot;Log::Trace&quot;.</p>
<p>&quot;Log::Trace&quot; has not been tested in a multi-threaded application.</p> <h2>DEPENDENCIES</h2>
<pre>        Carp
        Time::HiRes      (used if available)
        Data::Dumper     (used if available - necessary for meaningful DUMP output)
        Data::Serializer (optional - to customise DUMP output)
        Sys::Syslog      (loaded on demand)
</pre> <h2>RELATED MODULES</h2>
<dl> 
<dt>Log::TraceMessages</dt> 
<dd>&quot;Log::TraceMessages&quot; is similar in design and purpose to &quot;Log::Trace&quot;. However, it only offers a subset of this module's functionality. Most notably, it doesn't offer a mechanism to control the tracing output of an entire application - tracing must be enabled on a module-by-module basis. &quot;Log::Trace&quot; also offers control over the output with the trace levels and supports more output targets.</dd> 
<dt>Log::Agent</dt> 
<dd>&quot;Log::Agent&quot; offers a procedural interface to logging. It strikes a good balance between configurability and ease of use. It differs to &quot;Log::Trace&quot; in a number of ways. &quot;Log::Agent&quot; has a concept of channels and priorities, while &quot;Log::Trace&quot; only offers levels. &quot;Log::Trace&quot; also supports tracing code execution path and the &quot;Deep&quot; import option. &quot;Log::Trace&quot; trades a certain amount of configurability for increased ease-of use.</dd> 
<dt>Log::Log4Perl</dt> 
<dd>A feature rich perl port of the popular &quot;log4j&quot; library for Java. It is object-oriented and comprised of more than 30 modules. It has an impressive feature set, but some people may be frightened of its complexity. In contrast, to use &quot;Log::Trace&quot; you need only remember up to 4 simple functions and a handful of configuration options.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Log::Trace::Manual - A guide to using Log::Trace</p> <h2>VERSION</h2>
<p>$Revision: 1.70 $ on $Date: 2005/11/01 11:32:59 $ by $Author: colinr $</p> <h2>AUTHOR</h2>
<p>John Alden and Simon Flack with some additions by Piers Kent and Wayne Myers &lt;cpan _at_ bbc _dot_ co _dot_ uk&gt;</p> <h2>COPYRIGHT</h2>
<p>(c) BBC 2005. This program is free software; you can redistribute it and/or modify it under the GNU GPL.</p>
<p>See the file COPYING in this distribution, or http://www.gnu.org/licenses/gpl.txt</p>
