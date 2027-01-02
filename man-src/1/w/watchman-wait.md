---
title: "watchman-wait(1)"
name: "watchman-wait"
section: "1"
letter: "w"
url: "/docs/linux/man/1-watchman-wait/"
description: "watchman-wait – waits for changes to files."
---

<p>watchman-wait – waits for changes to files.</p>
 <h2>SYNOPSIS</h2>
<pre><code>watchman [-h] [--relative RELATIVE] [--fields FIELDS]
[-s SEPARATOR] [-m MAX_EVENTS] [-p PATTERN [PATTERN ...]]
[-t TIMEOUT]
path [path ...]</code></pre><h2>DESCRIPTION</h2>
<p><b>watchman-wait</b> uses the watchman service to efficiently and recursively watch your specified list of paths.</p>
<p>It is suitable for waiting for changes to files from shell scripts.</p>
<p>It can stop after a configurable number of events are observed. The default is a single event. You may also remove the limit and allow it to execute continuously.</p>
<p>watchman-wait will print one event per line. The event information includes your specified list of fields, with each field separated by a space (or your choice of --separator).</p>
<p>Events are consolidated and settled by the watchman server before they are dispatched to watchman-wait.</p>
 <h2>USAGE</h2>
<p><b>OPTIONAL ARGUMENTS</b></p>
<p><b>-h, --help</b></p>
<dl> 
 
<dd>show this help message and exit</dd>
</dl>
<p><b>--relative RELATIVE</b></p>
<dl> 
 
<dd>print paths relative to this dir (default=PWD)</dd>
</dl>
<p><b>--fields FIELDS</b></p>
<dl> 
 
<dd>Comma separated list of file information fields to return. The default is just the name. For a list of possible fields, see: https://facebook.github.io/watch man/docs/cmd/query.html#available-fields</dd>
</dl>
<p><b>-s SEPARATOR, --separator SEPARATOR</b></p>
<dl> 
 
<dd>String to use as field separator for event output.</dd>
</dl>
<p><b>-m MAX_EVENTS, --max-events MAX_EVENTS</b></p>
<dl> 
 
<dd>Set the maximum number of events that will be processed. When the limit is reached, watchman-wait will exit. The default is 1. Setting the limit to 0 removes the limit, causing watchman-wait to execute indefinitely.</dd>
</dl>
<p><b>-p PATTERN [PATTERN ...], --pattern PATTERN [PATTERN ...]</b></p>
<dl> 
 
<dd>Only emit paths that match this list of patterns. Patterns are applied by the watchman server and are matched against the root-relative paths. You will almost certainly want to use quotes around your pattern list so that your shell doesn't interpret the pattern. The pattern syntax is wildmatch style; globbing with recursive matching via '**'.</dd>
</dl>
<p><b>-t TIMEOUT, --timeout TIMEOUT</b></p>
<dl> 
 
<dd>Exit if no events trigger within the specified timeout. If timeout is zero (the default) then keep running indefinitely. </dd>
</dl>
<p><b>POSITIONAL ARGUMENTS</b></p>
<p><b>path</b></p>
<dl> 
 
<dd>path(s) to watch</dd>
</dl>
<p><b>EXIT STATUS</b></p>
<p><b>0</b></p>
<dl> 
 
<dd>After successfully waiting for event(s)</dd>
</dl>
<p><b>1</b></p>
<dl> 
 
<dd>In case of a runtime error of some kind</dd>
</dl>
<p><b>2</b></p>
<dl> 
 
<dd>The -t/--timeout option was used and that amount of time passed before an event was received</dd>
</dl>
<p><b>3</b></p>
<dl> 
 
<dd>Execution was interrupted (Ctrl-C)</dd>
</dl>

 <h2>SEE ALSO</h2>
<p>watchman(1), watchman-make(1)</p>
<p>For more information, please refer <a href="http://facebook.github.io/watchman/docs/cli-options.html">the online documentation</a></p>
