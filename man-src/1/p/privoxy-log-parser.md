---
title: "privoxy-log-parser(1)"
name: "privoxy-log-parser"
section: "1"
letter: "p"
url: "/docs/linux/man/1-privoxy-log-parser/"
description: "privoxy-log-parser – A parser and syntax-highlighter for Privoxy log messages"
---

<p>privoxy-log-parser – A parser and syntax-highlighter for Privoxy log messages</p> <h2>SYNOPSIS</h2>
<pre><code>privoxy-log-parser [--detect-inactivity] [--inactivity-threshold msecs] [--html-output] [--no-msecs] [--no-syntax-higlighting] [--statistics] [--shorten-thread-ids] [--show-ineffective-filters] [--url-statistics-threshold] [--version]</code></pre><h2>DESCRIPTION</h2>
<p><b>privoxy-log-parser</b> reads Privoxy log messages and</p>
<p>- syntax-highlights recognized lines,</p>
<p>- reformats some of them for easier comprehension,</p>
<p>- filters out less useful messages, and</p>
<p>- (in some cases) calculates additional information, <br/> like the compression ratio or how a filter affected <br/> the content size.</p>
<p>With <b>privoxy-log-parser</b> you should be able to increase Privoxy's log level without getting confused by the resulting amount of output. For example for &quot;debug 64&quot; <b>privoxy-log-parser</b> will (by default) only show messages that affect the content. If a filter doesn't cause any hits, <b>privoxy-log-parser</b> will hide the &quot;filter foo caused 0 hits&quot; message.</p> <h2>OPTIONS</h2>
<p>[<b>--detect-inactivity</b>] Instead of syntax highlighting, detect periods of log inactivity of more than the amount of milliseconds specified with the <b>--inactivity-threshold</b> option. Mainly useful for debugging.</p>
<p>[<b>--host-statistics-threshold</b>] Only show the request count for a host if it's above or equal to the given threshold. If the threshold is 0, host statistics are disabled.</p>
<p>[<b>--html-output</b>] Use HTML and CSS when syntax highlighting. If this option is omitted, ANSI escape sequences are used unless <b>--no-syntax-highlighting</b> is active. This option is only intended to make embedding log excerpts in web pages easier. It does not escape any input!</p>
<p>[<b>--inactivity-threshold msecs</b>] Specifies the number of milliseconds between log messages to consider inactivity when running in [<b>--detect-inactivity</b>] mode.</p>
<p>[<b>--keep-date</b>] Don't remove the date when printing highlighted log messages. Useful when parsing multiple log files at once.</p>
<p>[<b>--no-msecs</b>] Don't expect millisecond resolution</p>
<p>[<b>--no-syntax-highlighting</b>] Disable syntax-highlighting. Useful when the filtered output is piped into less in which case the ANSI control codes don't work, or if the terminal itself doesn't support the control codes.</p>
<p>[<b>--passed-request-statistics-threshold</b>] Only show the request count for a passed requests if it's above or equal to the given threshold. If the threshold is 0, passed request statistics are disabled.</p>
<p>[<b>--shorten-thread-ids</b>] Shorten the thread ids to a three-digit decimal number. Note that the mapping from thread ids to shortened ids is created at run-time and thus varies with the input.</p>
<p>[<b>--show-ineffective-filters</b>] Don't suppress log lines for filters that didn't modify the content.</p>
<p>[<b>--show-complete-request-distribution</b>] Show the complete client request distribution in the <b>--statistics</b> output. Without this option only the ten most common numbers are shown.</p>
<p>[<b>--statistics</b>] Gather various statistics instead of syntax highlighting log messages. This is an experimental feature, if the results look wrong they very well might be. Also note that the results are pretty much guaranteed to be incorrect if Privoxy and Privoxy-Log-Parser aren't in sync.</p>
<p>[<b>--strict-checks</b>] When generating statistics, look more careful at the input data and abort if it is unexpected, even if it doesn't affect the results. Significantly slows the parsing down and is not expected to catch any problems that matter. When highlighting, print warnings in case of unknown messages which can't be properly highlighted.</p>
<p>[<b>--unbreak-lines-only</b>] Tries to fix lines that got messed up by a broken or interestingly configured mail client and thus are no longer recognized properly. Only fixes some breakage, but may be good enough or at least better than nothing. Doesn't do anything else, so you probably want to pipe the output into <b>privoxy-log-parser</b> again.</p>
<p>[<b>--url-statistics-threshold</b>] Only show the request count for a resource if it's above or equal to the given threshold. If the threshold is 0, URL statistics are disabled.</p>
<p>[<b>--version</b>] Print version and exit.</p> <h2>EXAMPLES</h2>
<p>To monitor a log file:</p>
<p>tail -F /usr/jails/privoxy-jail/var/log/privoxy/privoxy.log | <b>privoxy-log-parser</b></p>
<p>Replace '-F' with '-f' if your tail implementation lacks '-F' support or if the log won't get rotated anyway. The log file location depends on your system (Doh!).</p>
<p>To monitor Privoxy without having it write to a log file:</p>
<p>privoxy --no-daemon /usr/jails/privoxy-jail/usr/local/etc/privoxy/config 2&gt;&amp;1 | <b>privoxy-log-parser</b></p>
<p>Again, the config file location depends on your system. Output redirection depends on your shell, the above works with bourne shells.</p>
<p>To read a processed Privoxy log file from top to bottom, letting the content scroll by slightly faster than you can read:</p>
<p><b>privoxy-log-parser</b> &lt; /usr/jails/privoxy-jail/var/log/privoxy/privoxy.log</p>
<p>This is probably only useful to fill screens in the background of haxor movies.</p> <h2>CAVEATS</h2>
<p>Syntax highlighting with ANSI escape sequences will look strange if your background color isn't black.</p>
<p>Some messages aren't recognized yet and will not be fully highlighted.</p>
<p><b>privoxy-log-parser</b> is developed with Privoxy 3.0.7 or later in mind, using earlier Privoxy versions will probably result in an increased amount of unrecognized log lines.</p>
<p>Privoxy's log files tend to be rather large. If you use HTML highlighting some browsers can't handle them, get confused and will eventually crash because of segmentation faults or unexpected exceptions. This is a problem in the browser and not <b>privoxy-log-parser</b>'s fault.</p> <h2>BUGS</h2>
<p>Many settings can't be controlled through command line options yet.</p> <h2>SEE ALSO</h2>
<p><b>privoxy</b>(8)</p> <h2>AUTHOR</h2>
<p>Fabian Keil &lt;fk@fabiankeil.de&gt;</p>
