---
title: "Log::Agent::Channel(3)"
name: "log-agent-channel"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-agent-channel/"
description: "Log::Agent::Channel – ancestor class for all Log::Agent channels"
---

<p>Log::Agent::Channel – ancestor class for all Log::Agent channels</p> <h2>SYNOPSIS</h2>
<pre><code> @Log::Agent::Channel::XXX::ISA = qw(Log::Agent::Channel);</code></pre><h2>DESCRIPTION</h2>
<p>The &quot;Log::Agent::Channel&quot; class is the root class from which all &quot;Log::Agent&quot; channels inherit. It is a <i>deferred</i> class, meaning that it cannot be instantiated directly. All the deferred routines need to be implemented by its heirs to form a valid driver.</p>
<p>Internally, the various &quot;Log::Agent::Driver&quot; objects create &quot;Log::Agent::Channel&quot; instances for each logging channel defined at driver creation time. The channels are therefore architecturally hidden within &quot;Log::Agent&quot;, since this module only provides redefined mappings for the various <b>logxxx()</b> routines (<b>logerr()</b>, <b>logwarn()</b>, <b>logdie()</b>, etc...).</p>
<p>However, this does not mean that channel classes cannot be used externally: the &quot;Log::Agent::Logger&quot; extension makes &quot;Log::Agent::Channel&quot; objects architecturally visible, thereby offering an application-level logging API that can be redirected to various places transparently for the application.</p> <h2>CHANNEL LIST</h2>
<p>The following channels are currently made available by &quot;Log::Agent&quot;. More channels can be defined by the &quot;Log::Agent::Logger&quot; extension:</p>
<dl> 
<dt>Log::Agent::Channel::File</dt> 
<dd>This channel writes logs to files, defined by their path or via a magical opening sequence such as &quot;|cmd&quot;. See Log::Agent::Channel::File.</dd> 
<dt>Log::Agent::Channel::Handle</dt> 
<dd>This channel writes logs to an already opened descriptor, as specified by its file handle: an IO::Handle object, or a GLOB reference such as \*FILE. See Log::Agent::Channel::Handle.</dd> 
<dt>Log::Agent::Channel::Syslog</dt> 
<dd>This channel redirects logs to the <b>syslogd</b>(8) daemon, which will then handle the dispatching to various logfiles, based on its own configuration. See Log::Agent::Channel::Syslog.</dd>
</dl> <h2>INTERFACE</h2>
<p>You need not read this section if you're only <b>using</b> &quot;Log::Agent&quot;. However, if you wish to <b>implement</b> another channel, then this section might be of interest.</p>
<p>The following routines are <b>deferred</b> and therefore need to be defined by the heir:</p>
<dl> 
<dt>write($priority, $logstring)</dt> 
<dd>Emit the log entry held in $logstring, at priority $priority. A trailing &quot;\n&quot; is added to the $logstring, if needed (i.e. if the physical entity does not do it already, like syslog does). <p>The $priority argument must be a valid syslog priority, i.e. one of the following strings: &quot;emerg&quot;, &quot;alert&quot;, &quot;crit&quot;, &quot;err&quot;, &quot;warning&quot;, &quot;notice&quot;, &quot;info&quot;, &quot;debug&quot;.</p> <p>The $logstring may not really be a plain string. It can actually be a Log::Agent::Message object with an overloaded stringification routine, so the illusion should be complete.</p> </dd> 
<dt>close</dt> 
<dd>Close the channel.</dd> 
<dt>make</dt> 
<dd>This is the creation routine. Its signature varies for each channel, naturally.</dd>
</dl> <h2>AUTHOR</h2>
<p>Raphael Manfredi <i>&lt;Raphael_Manfredi@pobox.com&gt;</i></p> <h2>SEE ALSO</h2>
<p><b>Log::Agent::Channel::File</b>(3), <b>Log::Agent::Channel::Handle</b>(3), <b>Log::Agent::Channel::Syslog</b>(3), <b>Log::Agent::Logger</b>(3).</p>
