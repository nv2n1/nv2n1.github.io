---
title: "rpmlua(1)"
name: "rpmlua"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rpmlua/"
description: "rpmlua – RPM Lua interpreter"
---

<p>rpmlua – RPM Lua interpreter</p> <h2>SYNOPSIS</h2>
<pre><code>rpmlua [options] [LUA_SCRIPT] [-- ARG ...]</code></pre><h2>DESCRIPTION</h2>
<p>Run RPM internal Lua interpreter.</p>
<p>Note: indexes start at 1 in Lua, so the program name is at arg[1] instead of the more customary index zero.</p> <h2>ARGUMENTS</h2>
<p><i>LUA SCRIPT</i></p>
<p>A Lua script.</p>
<p><i>ARG</i></p>
<p>Options and arguments to be passed to <i>SCRIPT_FILE</i>. <b>rpmlua</b> stops processing at <b>--</b>.</p> <h2>OPTIONS</h2>
<p><b>-i</b>, <b>--interactive</b></p>
<p>Run an interactive session after executing optional script or statement.</p>
<p><b>--opts</b>=<i>OPTSTRING</i></p>
<p>Perform <b><a href="/docs/linux/man/3-getopt/">getopt</a></b>(3) option processing on the passed arguments according to <i>OPTSTRING</i>.</p>
<p><b>-e</b> &quot;<i>STATEMENT</i>&quot;, <b>--execute</b> &quot;<i>STATEMENT</i>&quot;</p>
<p>Execute a Lua statement before executing optional script.</p> <h2>EXIT STATUS</h2>
<p>On success, 0 is returned, a nonzero failure code otherwise.</p> <h2>EXAMPLES</h2>
<p><b>rpmlua test.lua</b></p>
<p>Execute test.lua script file.</p>
<p><b>rpmlua --opts=ab:c args.lua -- 1 2 3 -c -b5</b></p>
<p>Execute args.lua script file with option processing.</p>
<p><b>rpmlua -e &quot;print(rpm.ver('1.0') &lt; rpm.ver('2.0'))&quot;</b></p>
<p>Execute single statement to compare rpm versions.</p>
<p><b>rpmlua -i</b></p>
<p>Run an interactive session.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-lua/">lua</a></b>(1), <b><a href="/docs/linux/man/3-popt/">popt</a></b>(3), <b><a href="/docs/linux/man/3-getopt/">getopt</a></b>(3), <b><a href="/docs/linux/man/8-rpm/">rpm</a></b>(8) <b>rpm-lua</b>(7)</p>
<p><b>http://www.rpm.org/</b></p>
