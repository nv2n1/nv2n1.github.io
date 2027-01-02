---
title: "Log::Agent(3)"
name: "log-agent"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-agent/"
description: "Log::Agent – logging agent"
---

<p>Log::Agent – logging agent</p> <h2>SYNOPSIS</h2>
<pre><code> use Log::Agent;            # in all reusable components
 logerr "error";
 logtrc "notice:12", "notice that" if ...;
 logdie "log and die";
 use Log::Agent;            # in application's main
 logconfig(-prefix =&gt; $0);  # simplest, uses default driver
 use Log::Agent;                    # another more complex example
 require Log::Agent::Driver::File;  # logging made to file
 logconfig(-driver =&gt;
     Log::Agent::Driver::File-&gt;make(
         -prefix      =&gt; $0,
         -showpid     =&gt; 1,
         -channels    =&gt; {
             'error'  =&gt; "$0.err",
             'output' =&gt; "$0.out",
             'debug'  =&gt; "$0.dbg",
         },
     )
 );</code></pre><h2>DESCRIPTION</h2>
<p>The &quot;Log::Agent&quot; module provides an abstract layer for logging and tracing, which is independent from the actual method used to physically perform those activities. It acts as an agent (hence the name) that collects the requests and delegates processing to a sublayer: the logging driver.</p>
<p>The &quot;Log::Agent&quot; module is meant to be used in all reusable components, since they cannot know in advance how the application which ends up using them will perform its logging activities: either by emitting messages on stdout and errors on stderr, or by directing messages to logfiles, or by using <b><a href="/docs/linux/man/3-syslog/">syslog</a></b>(3).</p>
<p>The logging interface is common for all the logging drivers, and is therefore the result of a compromise between many logging schemes: any information given at this level must be either handled by all drivers, or may be ignored depending on the application's final choice.</p> <h2>PRIORITIES AND LEVEL</h2>
<p>The &quot;Log::Agent&quot; module can use both priorities (as defined by <b><a href="/docs/linux/man/3-syslog/">syslog</a></b>(3)) or logging levels, or either, in which case there is an implicit computation of the missing item (i.e. the level 4, for instance, corresponds to the &quot;warning&quot; priority, and vice-versa). See Log::Agent::Priorities for more details.</p>
<p>A logging level is defined as being a threshold: any level lesser than or equal to that threshold will be logged.</p>
<p>At the &quot;Log::Agent&quot; level, it is possible to define a trace level and a debug level. Only the messages below those levels (inclusive) will be handed out to the underlying driver for logging. They are used by the <b>logtrc()</b> and <b>logdbg()</b> routines, respectively.</p> <h2>CHANNELS</h2>
<p>The &quot;Log::Agent&quot; class defines three logging channels, which are &quot;error&quot;, &quot;output&quot; and &quot;debug&quot;. Depending on the driver used for logging, those channels are ignored (typically with <b>syslog()</b>) or may be implicitly defined (default logging, i.e. the one achieved by the &quot;Log::Agent::Driver::Default&quot; driver, remaps &quot;error&quot; and &quot;debug&quot; to stderr, &quot;output&quot; to stdout).</p> <h2>INTERFACE</h2>
<p>Anywhere a <i>message</i> is expected, it can be a single string, or a <b>printf()</b>-like format string followed by the required arguments. The special macro %m is handled directly by &quot;Log::Agent&quot; and is replaced by the string version of $!, which is the last error message returned by the last failing system call.</p>
<p><b>NOTE</b>: There should not be any trailing &quot;\n&quot; in the <i>message</i> strings, nor any embededed one, although this is not enforced. Remember that the main purpose of &quot;Log::Agent&quot; is to specify logging messages in a standard way! Therefore, most of the time, a &quot;should&quot; should be read as &quot;must&quot; and &quot;should not&quot; as &quot;must not&quot;, which is the strongest interdiction form available in English, as far as I know.</p>
<p>Here are valid <i>message</i> examples:</p>

<pre>    &quot;started since $time&quot;
    &quot;started since %s&quot;, $time
    &quot;fork: %m&quot;
</pre>
<p>The following logging interface is made available to modules:</p>
<dl> 
<dt>logdbg <i>priority</i>, <i>message</i></dt> 
<dd>Debug logging of <i>message</i> to the &quot;debug&quot; channel. <p>You may specify any priority you want, i.e. a &quot;debug&quot; priority is not enforced here. You may even specify &quot;notice:4&quot; if you wish, to have the message logged if the debug level is set to 4 or less. If handed over to <b><a href="/docs/linux/man/3-syslog/">syslog</a></b>(3), the message will nonetheless be logged at the &quot;notice&quot; priority.</p> </dd> 
<dt>logtrc <i>priority</i>, <i>message</i></dt> 
<dd>Trace logging of <i>message</i> to the &quot;output&quot; channel. <p>Like <b>logdbg()</b> above, you are not restricted to the &quot;info&quot; priority. This routine checks the logging level (either explicit as in &quot;info:14&quot; or implicit as in &quot;notice&quot;) against the trace level.</p> </dd> 
<dt>logdebug <i>message</i></dt> 
<dd>Log the message at the &quot;debug&quot; priority to the &quot;output&quot; channel. <p>The difference with <b>logdbg()</b> is twofold: logging is done on the &quot;output&quot; channel, not the &quot;debug&quot; one, and the priority is implicit.</p> </dd> 
<dt>loginfo <i>message</i></dt> 
<dd>Log the message at the &quot;info&quot; priority to the &quot;output&quot; channel.</dd> 
<dt>logsay <i>message</i></dt> 
<dd>Log the message at the &quot;notice&quot; priority to the &quot;output&quot; channel. The logging always takes place under the default &quot;-trace&quot; settings, but only if the routine is called, naturally. This means you can still say:  <pre>    logsay &quot;some trace message&quot; if $verbose;
    </pre> <p>and control whether the message is emitted by using some external configuration for your module (e.g. by adding a -verbose flag to the creation routine of your class).</p> </dd> 
<dt>logwarn <i>message</i></dt> 
<dd>Log a warning message at the &quot;warning&quot; priority to the &quot;error&quot; channel.</dd> 
<dt>logcarp <i>message</i></dt> 
<dd>Same as <b>logwarn()</b>, but issues a <b>Carp::carp</b>(3) call instead, which will warn from the perspective of the routine's caller.</dd> 
<dt>logcluck <i>message</i></dt> 
<dd>Same as <b>logwarn()</b>, but dumps a full stacktrace as well.</dd> 
<dt>logerr <i>message</i></dt> 
<dd>Log an error message at the &quot;error&quot; priority to the &quot;error&quot; channel.</dd> 
<dt>logdie <i>message</i></dt> 
<dd>Log a fatal message at the &quot;critical&quot; priority to the &quot;error&quot; channel, and then dies.</dd> 
<dt>logconfess <i>message</i></dt> 
<dd>Same as <b>logdie()</b>, but issues a <b>Carp::confess</b>(3) call instead. It is possible to configure the &quot;Log::Agent&quot; module via the &quot;-confess&quot; switch to automatically redirect a <b>logdie()</b> to <b>logconfess()</b>, which is invaluable during unit testing.</dd> 
<dt>logcroak <i>message</i></dt> 
<dd>Same as <b>logdie()</b>, but issues a <b>Carp::croak</b>(3) call instead. It is possible to configure the &quot;Log::Agent&quot; module via the &quot;-confess&quot; switch to automatically redirect a <b>logcroak()</b> to <b>logconfess()</b>, which is invaluable during unit testing.</dd> 
<dt>Log::Agent::inited</dt> 
<dd>Returns true when &quot;Log::Agent&quot; was initialized, either explicitly via a <b>logconfig()</b> or implicitly via any <b>logxxx()</b> call.</dd>
</dl>
<p>Modules sometimes wish to report errors from the perspective of their caller's caller, not really their caller. The following interface is therefore provided:</p>
<dl> 
<dt>logxcarp <i>offset</i>, <i>message</i></dt> 
<dd>Same a <b>logcarp()</b>, but with an additional offset to be applied on the stack. To warn one level above your caller, set it to 1.</dd> 
<dt>logxcroak <i>offset</i>, <i>message</i></dt> 
<dd>Same a <b>logcroak()</b>, but with an additional offset to be applied on the stack. To report an error one level above your caller, set it to 1.</dd>
</dl>
<p>For applications that wish to implement a debug layer on top of &quot;Log::Agent&quot;, the following routine is provided. Note that it is not imported by default, i.e. it needs to be explicitly mentioned at &quot;use&quot; time, since it is not meant to be used directly under regular usage.</p>
<dl> 
<dt>logwrite <i>channel</i>, <i>priority</i>, <i>message</i></dt> 
<dd>Unconditionally write the <i>message</i> at the given <i>priority</i> on <i>channel</i>. The channel can be one of &quot;debug&quot;, &quot;error&quot; or &quot;output&quot;.</dd>
</dl>
<p>At the application level, one needs to commit once and for all about the logging scheme to be used. This is done thanks to the <b>logconfig()</b> routine which takes the following switches, in alphabetical order:</p>
<dl> 
<dt>&quot;-caller&quot; =&gt; [ <i>parameters</i> ]</dt> 
<dd>Request that caller information (relative to the <b>logxxx()</b> call) be part of the log message. The given <i>parameters</i> are handed off to the creation routine of &quot;Log::Agent::Tag::Caller&quot; and are documented there. <p>I usually say something like:</p>  <pre> -caller =&gt; [ -display =&gt; '($sub/$line)', -postfix =&gt; 1 ]
    </pre> <p>which I find informative enough. On occasion, I found myself using more complex sequences. See Log::Agent::Tag::Caller.</p> </dd> 
<dt>&quot;-confess&quot; =&gt; <i>flag</i></dt> 
<dd>When true, all <b>logdie()</b> calls will be automatically masqueraded as <b>logconfess()</b>.</dd> 
<dt>&quot;-debug&quot; =&gt; <i>priority or level</i></dt> 
<dd>Sets the priority threshold (can be expressed as a string or a number, the string being mapped to a logging level as described above in <b>PRIORITIES AND LEVEL</b>) for <b>logdbg()</b> calls. <p>Calls tagged with a level less than or equal to the given threshold will pass through, others will return prematurely without logging anything.</p> </dd> 
<dt>&quot;-driver&quot; =&gt; <i>driver_object</i></dt> 
<dd>This switch defines the driver object to be used, which must be an heir of the &quot;Log::Agent::Driver&quot; class. See <b>Log::Agent::Driver</b>(3) for a list of the available drivers.</dd> 
<dt>&quot;-level&quot; =&gt; <i>priority or level</i></dt> 
<dd>Specifies both &quot;-debug&quot; and &quot;-trace&quot; levels at the same time, to a common value.</dd> 
<dt>&quot;-prefix&quot; =&gt; <i>name</i></dt> 
<dd>Defines the application name which will be pre-pended to all messages, followed by &quot;: &quot; (a colon and a space). Using this switch alone will configure the default driver to use that prefix (stripped down to its basename component). <p>When a driver object is used, the &quot;-prefix&quot; switch is kept at the &quot;Log::Agent&quot; level only and is not passed to the driver: it is up to the driver's creation routine to request the &quot;-prefix&quot;. Having this information in Log::Agent enables the module to die on critical errors with that error prefix, since it cannot rely on the logging driver for that, obviously.</p> </dd> 
<dt>&quot;-priority&quot; =&gt; [ <i>parameters</i> ]</dt> 
<dd>Request that message priority information be part of the log message. The given <i>parameters</i> are handed off to the creation routine of &quot;Log::Agent::Tag::Priority&quot; and are documented there. <p>I usually say something like:</p>  <pre>        -priority =&gt; [ -display =&gt; '[$priority]' ]
    </pre> <p>which will display the whole priority name at the beginning of the messages, e.g. &quot;[warning]&quot; for a <b>logwarn()</b> or &quot;[error]&quot; for <b>logerr()</b>. See Log::Agent::Tag::Priority and Log::Agent::Priorities.</p> <p><b>NOTE</b>: Using &quot;-priority&quot; does not prevent the &quot;-duperr&quot; flag of the file driver to also add its own hardwired prefixing in front of duplicated error messages. The two options act at a different level.</p> </dd> 
<dt>&quot;-tags&quot; =&gt; [ <i>list of </i><i>&quot;Log::Agent::Tag&quot;</i><i> objects</i> ]</dt> 
<dd>Specifies user-defined tags to be added to each message. The objects given here must inherit from &quot;Log::Agent::Tag&quot; and conform to its interface. See Log::Agent::Tag for details. <p>At runtime, well after <b>logconfig()</b> was issued, it may be desirable to add (or remove) a user tag. Use the &quot;logtags()&quot; routine for this purpose, and iteract directly with the tag list object.</p> <p>For instance, a web module might wish to tag all the messages with a session ID, information that might not have been available by the time <b>logconfig()</b> was issued.</p> </dd> 
<dt>&quot;-trace&quot; =&gt; <i>priority or level</i></dt> 
<dd>Same a &quot;-debug&quot; but applies to <b>logsay()</b>, <b>logwarn()</b>, <b>logerr()</b> and <b>logtrc()</b>. <p>When unspecified, &quot;Log::Agent&quot; runs at the &quot;notice&quot; level.</p> </dd>
</dl>
<p>Additional routines, not exported by default, are:</p>
<dl> 
<dt>logtags</dt> 
<dd>Returns a &quot;Log::Agent::Tag_List&quot; object, which holds all user-defined tags that are to be added to each log message. <p>The initial list of tags is normally supplied by the application at <b>logconfig()</b> time, via the &quot;-tags&quot; argument. To add or remove tags after configuration time, one needs direct access to the tag list, obtained via this routine. See Log::Agent::Tag_List for the operations that can be performed.</p> </dd>
</dl> <h2>KNOWN LIMITATIONS</h2>
<p>The following limitations exist in this early version. They might be addressed in future versions if they are perceived as annoying limitatons instead of being just documented ones. :-)</p>
<ul> <li>A module which calls <b>logdie()</b> may have its die trapped if called from within an <b>eval()</b>, but unfortunately, the value of $@ is unpredictable: it may be prefixed or not depending on the driver used. This is harder to fix as one might think of at first glance.</li> <li>Some drivers lack customization and hardwire a few things that come from my personal taste, like the prefixing done when <i>duperr</i> is set in Log::Agent::Driver::File, or the fact that the &quot;debug&quot; and &quot;stderr&quot; channels are merged as one in the Log::Agent::Driver::Default driver.</li> <li>When using <b>logcroak()</b> or <b>logconfess()</b>, the place where the call was made can still be visible when -caller is used, since the addition of the caller information to the message is done before calling the logging driver. Is this a problem?</li>
</ul> <h2>AUTHOR</h2>
<p>Log::Agent was originally authored by Raphael Manfredi <i>&lt;Raphael_Manfredi@pobox.com&gt;</i> and is currently maintained by Mark Rogaski <i>&lt;mrogaski@cpan.org&gt;</i>.</p> <h2>LICENSE</h2>
<p>Copyright (c) 1999-2000 Raphael Manfredi.</p>
<p>Copyright (c) 2002-2003, 2005, 2013 Mark Rogaski; all rights reserved.</p>
<p>This module is free software. You can redistribute it and/or modify it under the terms of the Artistic License 2.0.</p>
<p>This program is distributed in the hope that it will be useful, but without any warranty; without even the implied warranty of merchantability or fitness for a particular purpose.</p> <h2>SEE ALSO</h2>
<p><b>Log::Agent::Driver</b>(3), <b><a href="/docs/linux/man/3-carp/">Carp</a></b>(3).</p>
