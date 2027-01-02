---
title: "timew(1)"
name: "timew"
section: "1"
letter: "t"
url: "/docs/linux/man/1-timew/"
description: "timew – a command line time tracker"
---

<p>timew – a command line time tracker</p> <h2>SYNOPSIS</h2>
<pre><code>timew [--version|--help]
timew [&lt;command&gt; [&lt;arg&gt;...]]</code></pre><h2>DESCRIPTION</h2>
<p>Timewarrior is a command line time tracker. It allows you to easily track your time and generate summary reports.</p>
<p>This is a reference, not a tutorial. If you are looking for a tutorial, check the online documentation here:</p>
 <pre>https://timewarrior.net/docs/</pre> <p>When run without arguments or options, the default command is run, which indicates whether there is any active tracking, and if so, shows a summary and exits with code 0. If there is no active time tracking, exit code is 1.</p> <h2>OPTIONS</h2>
<p><b>--version</b></p>
<p>Display Timewarrior version information</p>
<p><b>--help</b></p>
<p>Display Timewarrior usage information</p> <h2>TIMEWARRIOR COMMANDS</h2>
<p>Timewarrior supports many commands. Alphabetically:</p>
<p><b>timew-annotate</b>(1)</p>
<p>Add annotation to intervals</p>
<p><b>timew-cancel</b>(1)</p>
<p>Cancel time tracking</p>
<p><b>timew-config</b>(1)</p>
<p>Get and set Timewarrior configuration</p>
<p><b>timew-continue</b>(1)</p>
<p>Resume tracking of existing interval</p>
<p><b>timew-day</b>(1)</p>
<p>Display day chart</p>
<p><b>timew-delete</b>(1)</p>
<p>Delete intervals</p>
<p><b>timew-diagnostics</b>(1)</p>
<p>Show diagnostic information</p>
<p><b>timew-export</b>(1)</p>
<p>Export tracked time in JSON</p>
<p><b>timew-extensions</b>(1)</p>
<p>List available extensions</p>
<p><b>timew-get</b>(1)</p>
<p>Display DOM values</p>
<p><b>timew-help</b>(1)</p>
<p>Display help</p>
<p><b>timew-join</b>(1)</p>
<p>Join intervals</p>
<p><b>timew-lengthen</b>(1)</p>
<p>Lengthen intervals</p>
<p><b>timew-modify</b>(1)</p>
<p>Change start or end time of an interval</p>
<p><b>timew-month</b>(1)</p>
<p>Display month chart</p>
<p><b>timew-move</b>(1)</p>
<p>Change interval start-time</p>
<p><b>timew-report</b>(1)</p>
<p>Run an extension report</p>
<p><b>timew-resize</b>(1)</p>
<p>Set interval duration</p>
<p><b>timew-retag</b>(1)</p>
<p>Replace tags in intervals</p>
<p><b>timew-shorten</b>(1)</p>
<p>Shorten intervals</p>
<p><b>timew-show</b>(1)</p>
<p>Display configuration</p>
<p><b>timew-split</b>(1)</p>
<p>Split intervals</p>
<p><b>timew-start</b>(1)</p>
<p>Start time tracking</p>
<p><b>timew-stop</b>(1)</p>
<p>Stop time tracking</p>
<p><b>timew-summary</b>(1)</p>
<p>Display a time-tracking summary</p>
<p><b>timew-tag</b>(1)</p>
<p>Add tags to intervals</p>
<p><b>timew-tags</b>(1)</p>
<p>Display a list of tags</p>
<p><b>timew-track</b>(1)</p>
<p>Add intervals to the database</p>
<p><b>timew-undo</b>(1)</p>
<p>Undo Timewarrior commands</p>
<p><b>timew-untag</b>(1)</p>
<p>Remove tags from intervals</p>
<p><b>timew-week</b>(1)</p>
<p>Display week chart</p> <h2>MORE EXAMPLES</h2>
<p>For examples please see the online documentation at:</p>
<p><i></i> &lt;https://timewarrior.net/docs/&gt;</p>
<p>Note that the online documentation is often more detailed and more current than this man page.</p> <h2>FILES</h2> <h3>Non-Unix systems</h3>
<p>~/.timewarrior/timewarrior.cfg</p>
<p>User configuration file.</p>
<p>~/.timewarrior/data/YYYY-MM.data</p>
<p>Time tracking data files.</p> <h3>Unix systems</h3>
<p>${XDG_CONFIG_HOME:-$HOME/.config}/timewarrior/timewarrior.cfg</p>
<p>User configuration file if legacy <i>~/.timewarrior</i> directory doesn’t exist.</p>
<p>${XDG_DATA_HOME:-$HOME/.local/share}/timewarrior/data/YYYY-MM.data</p>
<p>Time tracking data files if legacy <i>~/.timewarrior</i> directory doesn’t exist.</p> <h2>CREDITS &amp; COPYRIGHT</h2>
<p>Copyright © 2015 - 2025 Gothenburg Bit Factory. <br/> Timewarrior is distributed under the MIT license. See <i></i> &lt;https://opensource.org/license/mit&gt; for more information.</p> <h2>FURTHER DOCUMENTATION</h2>
<p>For more information regarding Timewarrior, see the following:</p>
<p>The official site at <i></i> &lt;https://timewarrior.net&gt;</p>
<p>The official code repository at <i></i> &lt;https://github.com/GothenburgBitFactory/timewarrior&gt;</p>
<p>You can contact the project by emailing <i></i> &lt;support@gothenburgbitfactory.org&gt;</p> <h2>REPORTING BUGS</h2>
<p>Bugs in Timewarrior may be reported to the issue-tracker at <i></i> &lt;https://github.com/GothenburgBitFactory/timewarrior/issues&gt;</p> <h2>SEE ALSO</h2>
<p><b>timew-config</b>(7), <b>timew-dates</b>(7), <b>timew-dom</b>(7), <b>timew-durations</b>(7), <b>timew-hints</b>(7), <b>timew-ranges</b>(7)</p>
