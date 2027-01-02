---
title: "notionflux(1)"
name: "notionflux"
section: "1"
letter: "n"
url: "/docs/linux/man/1-notionflux/"
description: "notionflux – Lua remote control for notion"
---

<p><code>notionflux</code> – Lua remote control for notion</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>notionflux [<code>-R</code> | <code>-e</code> <var>lua-code</var> | file]</code></td> <td></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>notionflux</code> is a tool to send scripts to the Lua scripting engine inside the notion(1) window manager. The script can thus access notion's internal Lua API.</p>
<p>There are two modes of operation, interactive and batch. Interactive mode is enabled by running <code>notionflux</code> with its standard input connected to a terminal and without passing any commandline flags.</p>
<p>Otherwise, batch mode is enabled:</p>
<dl> 
<dt><code>-R</code></dt> 
<dd>Force batch-mode even if stdin is connected to a terminal. Lua code is read from stdin until the end-of-file is reached, is sent to notion for processing, and the result is read back and displayed.</dd> 
<dt><code>-e</code> <var>code</var></dt> 
<dd>Almost the same as above, except instead of reading from stdin, the command line parameter <var>code</var> is submitted for processing.</dd> 
<dt>file</dt> 
<dd>The content of the file is evaluated.</dd>
</dl> <h2>INTERACTIVE MODE</h2>
<p>This mode is similar to running an interactive <a href="/docs/linux/man/1-lua/">lua</a>(1) shell. Tab completion for notion's Lua API is available, as well as line-editing.</p>
<p>Code that has been entered is evaluated by notion as soon as it is a complete Lua statement. The result is displayed after which the next statement can be entered.</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt><code>DISPLAY</code></dt> 
<dd>The <code>DISPLAY</code> environment variable must be set to an X server running notion in order for <code>notionflux</code> to obtain the socket path.</dd>
</dl> <h2>SECURITY</h2>
<p><code>notionflux</code> connects to notion(1) through a Unix domain socket. This socket is created with read/write permissions only for the user who started notion. The socket path can be queried with the following command:</p> <pre>$ xprop -root _NOTION_MOD_NOTIONFLUX_SOCKET
_NOTION_MOD_NOTIONFLUX_SOCKET(STRING) = &quot;/tmp/fileuj6onu&quot;</pre> <h2>EXAMPLES</h2>
<p>The command</p> <pre>$ notionflux -e &quot;return notioncore.current():name()&quot;
&quot;emacs: notionflux.1&quot;</pre> <p>will display the title of the currently focused window, while</p> <pre>$ notionflux -e &quot;print(notioncore.current():name())&quot;
&quot;emacs: notionflux.1&quot;
nil</pre> <p>will collect the messages and print them before returning. In order to write to notion's standard output (usually ~/.xsession-errors), like print used to in previous versions of <code>notionflux</code>, please use</p> <pre>$ notionflux -e 'io.stdout:write(&quot;hello .xsession-errors!\n&quot;)'
nil</pre> <p>Using input redirection:</p> <pre>$ echo &quot;return notioncore.current()&quot; | notionflux
WClientWin: 0x9bb6b8</pre> <p>Using interactive mode:</p> <pre>$ notionflux
lua&gt; notioncore.current():rootwin_of()
WRootWin: 0x8c9688
lua&gt; do
...&gt;   local x = 42 -- Lua defaults to global scope, don't litter
...&gt;   return x
...&gt; end
42
lua&gt; ^D</pre> <p>In any response from mod_notionflux, strings are quoted in a way that can be directly pasted back into a Lua interpreter to yield the same string, while other types are turned into their string representation using <code>tostring</code>(). This is why there are quotation marks around the response in the first example where nil (which is the return value of a block which has no return statement) does not have them.</p> <h2>SEE ALSO</h2>
<p><a href="https://notionwm.net/">The notion homepage</a></p>
<p><a href="https://raboof.github.io/notion-doc/notionconf/">Configuring and extending Notion with Lua</a></p>
<p><a href="https://www.lua.org/manual/5.3/manual.html">The Lua 5.3 reference manual</a></p>
<p>/usr/share/doc/notion/</p>
<p>notion(1), <a href="/docs/linux/man/7-x/">X</a>(7), <a href="/docs/linux/man/1-lua/">lua</a>(1), <a href="/docs/linux/man/3-readline/">readline</a>(3)</p> <h2>HISTORY</h2>
<p>An ionflux command appeared in ion3 around 2004. It was adapted to notion by the notion development team when notion was forked from ion3 in 2010.</p> <h2>AUTHORS</h2>
<p><code>notionflux</code> was rewritten in 2019 by The Notion development team under the GNU GPL in order to add the interactive mode.</p> <h2>BUGS</h2>
<p>Currently, the script must be 4095 bytes or shorter. If you need more, consider passing a filename, which is passed to notion for evaluation and therefore circumvents this limit.</p>
