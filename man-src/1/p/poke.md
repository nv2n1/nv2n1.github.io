---
title: "poke(1)"
name: "poke"
section: "1"
letter: "p"
url: "/docs/linux/man/1-poke/"
description: "poke – The GNU extensible binary editor"
---

<p>poke – The GNU extensible binary editor</p> <h2>SYNOPSIS</h2>
<pre><code>poke [OPTION]... [FILE]</code></pre><h2>DESCRIPTION</h2>
<p>Interactive editor for binary files.</p>
<dl> 
<dt><b>-l</b>, <b>--load</b>=<i>FILE</i></dt> 
<dd>load the given pickle at startup</dd> 
<dt><b>-L</b> FILE</dt> 
<dd>load the given pickle and exit</dd>
</dl> <h3>Commanding poke from the command line:</h3>
<dl> 
<dt><b>-c</b>, <b>--command</b>=<i>CMD</i></dt> 
<dd>execute the given command</dd> 
<dt><b>-s</b>, <b>--source</b>=<i>FILE</i></dt> 
<dd>execute commands from FILE</dd>
</dl> <h3>Styling text output:</h3>
<p><b>--color=</b>(yes|no|auto|html|test) emit styled output</p>
<dl> 
<dt><b>--style</b>=<i>STYLE_FILE</i></dt> 
<dd>style file to use when styling</dd> 
<dt><b>--style-dark</b></dt> 
<dd>use default style for dark backgrounds</dd> 
<dt><b>--style-bright</b></dt> 
<dd>use default style for bright backgrounds</dd> 
<dt><b>-q</b>, <b>--no-init-file</b></dt> 
<dd>do not load an init file</dd> 
<dt><b>--no-auto-map</b></dt> 
<dd>disable auto-map</dd> 
<dt><b>--no-hserver</b></dt> 
<dd>do not run the hyperlinks server</dd> 
<dt><b>--no-stdtypes</b></dt> 
<dd>do not define standard types</dd> 
<dt><b>--quiet</b></dt> 
<dd>be as terse as possible</dd> 
<dt><b>--help</b></dt> 
<dd>print a help message and exit</dd> 
<dt><b>--version</b></dt> 
<dd>show version and exit</dd>
</dl>
<p>The following environment variables, if set, are used by poke:</p>
<dl> 
<dt>POKE_LOAD_PATH</dt> 
<dd>List of file paths separated by colon characters (:) which is prepended to the load_path when poke starts</dd>
</dl> <h2>REPORTING BUGS</h2>
<p>Report bugs in the bug tracker at</p>
<dl> 
 
<dd>&lt;https://sourceware.org/bugzilla/describecomponents.cgi?product=poke&gt; or by email to &lt;poke-devel@gnu.org&gt;.</dd>
</dl>
<p>GNU poke home page: &lt;http://www.jemarch.net/poke.html&gt; <br/> General help using GNU software: &lt;http://www.gnu.org/gethelp/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2024 The poke authors. License GPLv3+: GNU GPL version 3 or later. <br/> This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p>
<p>Powered by Jitter 0.7.312. Perpetrated by Jose E. Marchesi.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>poke</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>poke</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info poke</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
