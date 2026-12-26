---
title: "xcompose(3)"
name: "xcompose"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xcompose/"
description: "Compose – X client mappings for multi-key input sequences"
---

<p>Compose – X client mappings for multi-key input sequences</p> <h2>DESCRIPTION</h2>
<p>The X library, libX11, provides a simple input method for characters beyond those represented on typical keyboards using sequences of key strokes that are combined to enter a single character.</p>
<p>The compose file is searched for in the following order:</p>
<dl> 
<dt>-</dt> 
<dd>If the environment variable <b>$XCOMPOSEFILE</b> is set, its value is used as the name of the Compose file.</dd> 
<dt>-</dt> 
<dd>If the user's home directory has a file named <i>.XCompose</i>, it is used as the Compose file.</dd> 
<dt>-</dt> 
<dd>The system provided compose file is used by mapping the locale to a compose file from the list in <i>/usr/share/X11/locale/compose.dir</i>.</dd>
</dl>
<p>Compose files can use an &quot;<b>include</b>&quot; instruction. This allows local modifications to be made to existing compose files without including all of the content directly. For example, the system's iso8859-1 compose file can be included with a line like this:</p>
<p><b>include &quot;</b><i>%S/iso8859-1/Compose</i><b>&quot;</b></p>
<p>There are several substitutions that can be made in the file name of the include instruction:</p>
<dl> 
<dt><i>%H</i></dt> 
<dd>expands to the user's home directory (the <b>$HOME</b> environment variable)</dd> 
<dt><i>%L</i></dt> 
<dd>expands to the name of the locale specific Compose file (i.e., &quot;<i>/usr/share/X11/locale/&lt;localename&gt;/Compose</i>&quot;)</dd> 
<dt><i>%S</i></dt> 
<dd>expands to the name of the system directory for Compose files (i.e., &quot;<i>/usr/share/X11/locale</i>&quot;)</dd>
</dl>
<p>For example, you can include in your compose file the default Compose file by using:</p>
<p><b>include &quot;%L&quot;</b></p><p>and then rewrite only the few rules that you need to change. New compose rules can be added, and previous ones replaced.</p><h2>FILE FORMAT</h2>
<p>Compose files are plain text files, with a separate line for each compose sequence. Comments begin with <b>#</b> characters. Each compose sequence specifies one or more events and a resulting input sequence, with an optional comment at the end of the line:</p>
<p><i>EVENT</i> [<i>EVENT</i>...] <b>:</b> <i>RESULT</i> [<b>#</b> <i>COMMENT</i>]</p>
<p>Each event consists of a specified input keysym, and optional modifier states:</p>
<p>[([<b>!</b>] ([<b>~</b>] <i>MODIFIER</i>)...) | <b>None</b>] <b>&lt;</b><i>keysym</i><b>&gt;</b></p>
<p>If the modifier list is preceded by &quot;<b>!</b>&quot; it must match exactly. MODIFIER may be one of Ctrl, Lock, Caps, Shift, Alt or Meta. Each modifier may be preceded by a &quot;<b>~</b>&quot; character to indicate that the modifier must not be present. If &quot;<b>None</b>&quot; is specified, no modifier may be present.</p>
<p>The result specifies a string, keysym, or both, that the X client receives as input when the sequence of events is input:</p>
<p><b>&quot;</b><i>STRING</i><b>&quot;</b> | <i>keysym</i> | <b>&quot;</b><i>STRING</i><b>&quot;</b> <i>keysym</i></p>
<p>Keysyms are specified without the <b>XK_</b> prefix.</p>
<p>Strings may be direct text encoded in the locale for which the compose file is to be used, or an escaped octal or hexadecimal character code. Octal codes are specified as <b>&quot;\123&quot;</b> and hexadecimal codes as <b>&quot;\x3a&quot;</b>. It is not necessary to specify in the right part of a rule a locale encoded string in addition to the keysym name. If the string is omitted, Xlib figures it out from the keysym according to the current locale. I.e., if a rule looks like:</p>
<p><b>&lt;dead_grave&gt; &lt;A&gt; : &quot;\300&quot; Agrave</b></p><p>the result of the composition is always the letter with the &quot;\300&quot; code. But if the rule is:</p><p><b>&lt;dead_grave&gt; &lt;A&gt; : Agrave</b></p><p>the result depends on how Agrave is mapped in the current locale.</p><h2>ENVIRONMENT</h2>
<dl> 
<dt><b>XCOMPOSEFILE</b></dt> 
<dd>File to use for compose sequences.</dd> 
<dt><b>XCOMPOSECACHE</b></dt> 
<dd>Directory to use for caching compiled compose files.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>$HOME/.XCompose</i></dt> 
<dd>User default compose file if XCOMPOSEFILE is not set.</dd> 
<dt><i>/usr/share/X11/locale/compose.dir</i></dt> 
<dd>File listing the compose file path to use for each locale.</dd> 
<dt><i>/usr/share/X11/locale/&lt;localemapping&gt;/Compose</i></dt> 
<dd>System default compose file for the locale, mapped via compose.dir.</dd> 
<dt><i>/var/cache/libx11/compose/</i></dt> 
<dd>System-wide cache directory for compiled compose files.</dd> 
<dt><i>$HOME/.compose-cache/</i></dt> 
<dd>Per-user cache directory for compiled compose files.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xlookupstring/">XLookupString</a></b>(3), <b><a href="/docs/linux/man/3-xmblookupstring/">XmbLookupString</a></b>(3), <b><a href="/docs/linux/man/3-xwclookupstring/">XwcLookupString</a></b>(3), <b><a href="/docs/linux/man/3-xutf8lookupstring/">Xutf8LookupString</a></b>(3), <b>mkcomposecache</b>(1), <b><a href="/docs/linux/man/7-locale/">locale</a></b>(7). <br/> <i>Xlib - C Language X Interface</i></p>
