---
title: "Log::Agent::Priorities(3)"
name: "log-agent-priorities"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-agent-priorities/"
description: "Log::Agent::Priorities – conversion between syslog priorities and levels"
---

<p>Log::Agent::Priorities – conversion between syslog priorities and levels</p> <h2>SYNOPSIS</h2>
<pre><code> Not intended to be used directly</code></pre><h2>DESCRIPTION</h2>
<p>This package contains routines to convert between syslog priorities and logging levels: level_from_prio(&quot;crit&quot;) yields 2, and <b>prio_from_level</b>(4) yields &quot;warning&quot;, as does <b>prio_from_level</b>(5).</p>
<p>Here are the known priorities (which may be abbreviated to the first 2 letters, in a case-insensitive manner) and their corresponding logging level:</p>

<pre>      Name    Level   Traditional    Export
    --------- -----  --------------  ------
    none       -1                    NONE    (special, see text)
    emergency   0    (emerg, panic)  EMERG
    alert       1                    ALERT
    critical    2    (crit)          CRIT
    error       3    (err)           ERROR
    warning     4                    WARN
    notice      6                    NOTICE
    info        8                    INFO
    debug       10                   DEBUG
</pre>
<p>The values between parenthesis show the traditional syslog priority tokens. The missing levels (5, 7, 9) are there for possible extension. They currently map to the level immediately below.</p>
<p>The Export column lists the symbolic constants defined by this package. They can be imported selectively, or altogether via the &quot;:LEVELS&quot; tag, as in:</p>

<pre>    use Log::Agent::Priorities qw(:LEVELS);
</pre>
<p>The special token &quot;none&quot; may be used (and spelled out fully) on special occasions: it maps to -1, and is convenient when specifying a logging level, for instance: specifying &quot;none&quot; ensures that <b>no logging</b> will take place, even for emergency situations.</p>
<p>Anywhere where a <i>priority</i> is expected, one may specify a number taken as a logging level or a string taken as a priority. If the default mapping outlined above is not satisfactory, it can be redefined by specifying, for instance &quot;notice:9&quot;. It will be taken as being of level 9, but with a &quot;notice&quot; priority nonetheless, not &quot;info&quot; as it would have been implicitly determined otherwise.</p>
<p>The routine <b>priority_level()</b> decompiles &quot;notice:9&quot; into (&quot;notice&quot;, 9), and otherwise uses <b>prio_from_level()</b> or <b>level_from_prio()</b> to compute the missing informatin. For instance, given &quot;critical&quot;, <b>priority_level()</b> routine will return the tuple (&quot;critical&quot;, 2).</p> <h2>AUTHOR</h2>
<p>Raphael Manfredi <i>&lt;Raphael_Manfredi@pobox.com&gt;</i></p> <h2>SEE ALSO</h2>
<p><b>Log::Agent</b>(3), <b>Log::Agent::Logger</b>(3).</p>
