---
title: "watchman-make(1)"
name: "watchman-make"
section: "1"
letter: "w"
url: "/docs/linux/man/1-watchman-make/"
description: "watchman-make – automatically invoke a build tool or script in response to files changing."
---

<p>watchman-make – automatically invoke a build tool or script in response to files changing.</p>
 <h2>SYNOPSIS</h2>
<pre><code>watchman-make [ -h ] [ -t TARGET [TARGET ...]] [-s SETTLE] [--make MAKE]
[ -p PATTERN [PATTERN ...]] [--root ROOT] [-r RUN]</code></pre><h2>DESCRIPTION</h2>
<p><b>watchman-make</b> waits for changes to files and then invokes a build tool (by default, `make`) or provided script to process those changes. It uses the watchman service to efficiently watch the appropriate files.</p>
<p>Events are consolidated and settled before they are dispatched to your build tool, so that it won't start executing until after the files have stopped changing.</p>
<p>You can tell watchman-make about one or more build targets and dependencies for those targets or provide a script to run. watchman-make will then trigger the build for the given targets or run the provided script as changes are detected.</p>
 <h2>USAGE</h2>
<p><b>OPTIONAL ARGUMENTS</b></p>
<p><b>-h, --help</b></p>
<dl> 
 
<dd>Show this help</dd>
</dl>
<p><b>-h, --help</b></p>
<dl> 
 
<dd>show this help message and exit</dd>
</dl>
<p><b>-t TARGET [TARGET ...], --target TARGET [TARGET ...]</b></p>
<dl> 
 
<dd>Specify a list of target(s) to pass to the make tool. The --make and --pattern options that precede --target are used to define the trigger condition.</dd>
</dl>
<p><b>-s SETTLE, --settle SETTLE</b></p>
<dl> 
 
<dd>How long to wait to allow changes to settle before invoking targets</dd>
</dl>
<p><b>--make MAKE</b></p>
<dl> 
 
<dd>The name of the make tool to use for the next --target. The default is `make`. You may include additional arguments; you are not limited to just the path to a tool or script.</dd>
</dl>
<p><b>-p PATTERN [PATTERN ...], --pattern PATTERN [PATTERN ...]</b></p>
<dl> 
 
<dd>Define filename matching patterns that will be used to trigger the next --target definition. The pattern syntax is wildmatch style; globbing with recursive matching via '**'. --pattern is reset to empty after each --target argument.</dd>
</dl>
<p><b>--root ROOT</b></p>
<dl> 
 
<dd>Define the root of the project. The default is to use the PWD. All patterns are considered to be relative to this root, and the build tool is executed with this location set as its PWD.</dd>
</dl>
<p><b>-r RUN, --run</b></p>
<dl> 
 
<dd>RUN The script that should be run when changes are detected</dd>
</dl> <h2>SEE ALSO</h2>
<p>watchman(1), watchman-wait(1)</p>
<p>For more information, please refer <a href="http://facebook.github.io/watchman/docs/cli-options.html">the online documentation</a></p>
