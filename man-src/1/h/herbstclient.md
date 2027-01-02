---
title: "herbstclient(1)"
name: "herbstclient"
section: "1"
letter: "h"
url: "/docs/linux/man/1-herbstclient/"
description: "herbstclient – sends commands to a running herbstluftwm instance via X"
---

<p>herbstclient – sends commands to a running herbstluftwm instance via X</p> <h2>SYNOPSIS</h2>
<p>herbstclient [OPTIONS] COMMAND [ARGS ...]</p><p>herbstclient [OPTIONS] [--wait|--idle] [FILTER ...]</p><h2>DESCRIPTION</h2>
<p>Sends a <i>COMMAND</i> with its (optional) arguments <i>ARGS</i> to a running <b>herbstluftwm</b>(1) instance via Xlib. If <i>COMMAND</i> has an output, it is printed by <b>herbstclient</b>. If output does not end with a newline, then a newline is added to improve readability.</p>
<p>See <b>herbstluftwm</b>(1) for a list of available <i>COMMAND</i>s and their <i>ARGS</i>.</p>
<p>If <i>--wait</i> or <i>--idle</i> is passed, then it waits for hooks from <b>herbstluftwm</b>. The hook is printed, if it matches the optional <i>FILTER</i>. <i>FILTER</i>s are regular expressions. For a list of available hooks see <b>herbstluftwm</b>(1).</p> <h2>OPTIONS</h2>
<p><b>-n</b>, <b>--no-newline</b></p>
<p>Do not print a newline if output does not end with a newline.</p>
<p><b>-0</b>, <b>--print0</b></p>
<p>Use the null character as delimiter between the output of hooks.</p>
<p><b>-l</b>, <b>--last-arg</b></p>
<p>When using <b>-i</b> or <b>-w</b>, only print the last argument of the hook.</p>
<p><b>-i</b>, <b>--idle</b></p>
<p>Wait for hooks instead of executing commands.</p>
<p><b>-w</b>, <b>--wait</b></p>
<p>Same as <b>--idle</b> but exit after first <b>--count</b> hooks.</p>
<p><b>-c</b>, <b>--count</b> <i>COUNT</i></p>
<p>Let <b>--wait</b> exit after <i>COUNT</i> hooks were received and printed. The default <i>COUNT</i> is 1.</p>
<p><b>-q</b>, <b>--quiet</b></p>
<p>Do not print error messages if herbstclient cannot connect to the running herbstluftwm instance.</p>
<p><b>-v</b>, <b>--version</b></p>
<p>Print the herbstclient version. To get the herbstluftwm version, use <b>herbstclient version</b>.</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Print the herbstclient usage with its command line options.</p> <h2>ENVIRONMENT VARIABLES</h2>
<p>DISPLAY</p>
<p>Specifies the <i>DISPLAY</i> to use, i.e. where <b>herbstluftwm</b>(1) is running.</p> <h2>EXIT STATUS</h2>
<p>Returns the exit status of the <i>COMMAND</i> execution in <b>herbstluftwm</b>(1) server.</p>
<p><b>0</b></p>
<p>Success.</p>
<p>other</p>
<p>Failure. See <b>herbstluftwm</b>(1) for a list of error codes.</p> <h2>BUGS</h2>
<p>See the <b>herbstluftwm</b> Github issues: https://github.com/herbstluftwm/herbstluftwm/issues</p> <h2>COMMUNITY</h2>
<p>Feel free to join the IRC channel <i>#herbstluftwm</i> on <i>irc.libera.chat</i>.</p> <h2>AUTHOR</h2>
<p><b>herbstclient</b> was written by Thorsten Wißmann. All contributors are listed in the <b>herbstluftwm</b> distribution AUTHORS file.</p> <h2>RESOURCES</h2>
<p>Homepage: http://herbstluftwm.org</p>
<p>Github page: http://github.com/herbstluftwm/herbstluftwm</p>
<p>Patch submission and bug reporting:</p>
 <pre>hlwm@lists.herbstluftwm.org</pre> <h2>COPYING</h2>
<p>Copyright 2011-2020 Thorsten Wißmann. All rights reserved.</p>
<p>This software is licensed under the &quot;Simplified BSD License&quot;. See LICENSE for details.</p>
