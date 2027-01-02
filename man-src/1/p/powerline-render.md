---
title: "powerline-render(1)"
name: "powerline-render"
section: "1"
letter: "p"
url: "/docs/linux/man/1-powerline-render/"
description: "powerline – Powerline prompt and statusline script."
---

<p>powerline – Powerline prompt and statusline script.</p> <h2>SYNOPSIS</h2>
<pre><code>powerline EXT [SIDE] [-rMODULE] [-wWIDTH] [--last-exit-code=INT]
          [--last-pipe-status=LIST] [--jobnum=INT]
          [-cKEY.KEY=VALUE]… [-tTHEME.KEY.KEY=VALUE]… [-RKEY=VAL]…
          [-pPATH]… [--socket=ADDRESS]</code></pre><h2>DESCRIPTION</h2> <dl> 
<dt><b><i>EXT</i></b></dt> 
<dd>Extension: application for which powerline command is launched (usually <b>shell</b> or <b>tmux</b>). Also supports <b>wm.</b> extensions: <b>wm.awesome</b>.</dd> 
<dt><b><i>SIDE</i></b></dt> 
<dd>Side: <b>left</b> and <b>right</b> represent left and right side respectively, <b>above</b> emits lines that are supposed to be printed just above the prompt and <b>aboveleft</b> is like concatenating <b>above</b> with <b>left</b> with the exception that only one Python instance is used in this case. May be omitted for <b>wm.*</b> extensions.</dd> 
<dt><b>-r</b>, <b>--renderer-module</b> <i>MODULE</i></dt> 
<dd>Renderer module. Usually something like <b>.bash</b> or <b>.zsh</b> (with leading dot) which is <b>powerline.renderers.{ext}{MODULE}</b>, may also be full module name (must contain at least one dot or end with a dot in case it is top-level module) or <b>powerline.renderers</b> submodule (in case there are no dots).</dd> 
<dt><b>-w</b>, <b>--width</b> <i>WIDTH</i></dt> 
<dd>Maximum prompt with. Triggers truncation of some segments.</dd> 
<dt><b>--last-exit-code</b> <i>INT</i></dt> 
<dd>Last exit code.</dd> 
<dt><b>--last-pipe-status</b> <i>LIST</i></dt> 
<dd>Like above, but is supposed to contain space-separated array of statuses, representing exit statuses of commands in one pipe.</dd> 
<dt><b>--jobnum</b> <i>INT</i></dt> 
<dd>Number of jobs.</dd> 
<dt><b>-c</b>, <b>--config-override</b> <i>KEY.KEY=VALUE</i></dt> 
<dd>Configuration overrides for <b>config.json</b>. Is translated to a dictionary and merged with the dictionary obtained from actual JSON configuration: KEY.KEY=VALUE is translated to <b>{&quot;KEY&quot;: {&quot;KEY&quot;: VALUE}}</b> and then merged recursively. VALUE may be any JSON value, values that are not <b>null</b>, <b>true</b>, <b>false</b>, start with digit, <b>{</b>, <b>[</b> are treated like strings. If VALUE is omitted then corresponding key is removed.</dd> 
<dt><b>-t</b>, <b>--theme-override</b> <i>THEME.KEY.KEY=VALUE</i></dt> 
<dd>Like above, but theme-specific. THEME should point to an existing and used theme to have any effect, but it is fine to use any theme here.</dd> 
<dt><b>-R</b>, <b>--renderer-arg</b> <i>KEY=VAL</i></dt> 
<dd>Like above, but provides argument for renderer. Is supposed to be used only by shell bindings to provide various data like last-exit-code or last-pipe-status (they are not using <b>--renderer-arg</b> for historical reasons: <b>--renderer-arg</b> was added later).</dd> 
<dt><b>-p</b>, <b>--config-path</b> <i>PATH</i></dt> 
<dd>Path to configuration directory. If it is present then configuration files will only be sought in the provided path. May be provided multiple times to search in a list of directories.</dd> 
<dt><b>--socket</b> <i>ADDRESS</i></dt> 
<dd>Socket address to use in daemon clients. Is always UNIX domain socket on linux and file socket on Mac OS X. Not used here, present only for compatibility with other powerline clients. This argument must always be the first one and be in a form <b>--socket ADDRESS</b>: no <b>=</b> or short form allowed (in other powerline clients, not here).</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display help and exit.</dd>
</dl><h2>AUTHOR</h2>
<p>Written by Kim Silkebækken, Nikolay Pavlov, Kovid Goyal and contributors. The glyphs in the font patcher are created by Fabrizio Schiavi.</p> <h2>REPORTING BUGS</h2>
<p>Report powerline bugs to &lt;https://github.com/powerline/powerline/issues&gt;.</p> <h2>SEE ALSO</h2>
<p><b>powerline-daemon(1)</b>, <b>powerline-config(1)</b></p>
