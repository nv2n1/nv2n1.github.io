---
title: "Analizo(3)"
name: "analizo"
section: "3"
letter: "a"
url: "/docs/linux/man/3-analizo/"
description: "analizo – multi-language source code analysis toolkit"
---

<p>analizo – multi-language source code analysis toolkit</p> <h2>USAGE</h2>
<pre>  analizo &lt;tool&gt; [tool-options] &lt;toolargs&gt; [&lt;tool-args&gt; ...]
  analizo &lt;option&gt;
</pre> <h2>DESCRIPTION</h2>
<p>analizo is a suite of source code analysis tools, aimed at being language-independent and extensible. The 'analizo' program is a wrapper for the analizo tools, which do the real work, so most of the time you'll be using one specific tool among the available ones. See TOOLS below for more information.</p> <h2>TOOLS</h2>
<p>analizo has several individual tools that share a core infrastructure, but do different analysis and produce different output. They are normally invoked like this:</p>

<pre>  analizo &lt;tool&gt; [tool-options] &lt;tool-args&gt; [&lt;tool-args&gt; ...]
</pre>
<p>Although you can invoke analizo tools against one or few files inside a project, normally it only makes sense to run it against the entire source tree (e.g. passing &quot;.&quot; or &quot;./src&quot; as input directories).</p>
<p>The options and output are specific to each tool, so make sure to read the corresponding manual for the tool(s) you want.</p>
<p>Run <b>analizo</b> without any command line arguments to see the list of available tools.</p> <h2>OPTIONS</h2>
<p>The following are the options for the wrapper analizo script. The options for each tools are documented in the respective tool's manual page.</p>
<dl> 
<dt>--version, -v</dt> 
<dd>Displays version information and exits.</dd> 
<dt>--help, -h</dt> 
<dd>Displays the manpage for the 'analizo' script or any analizo 'tool'.</dd> 
<dt>--usage</dt> 
<dd>Displays the only usage of the named tool, instead of display its manpage.</dd>
</dl> <h2>CONFIGURATION FILE</h2>
<p>Analizo can be configured in a per-project way by means of a file called <i>.analizo</i> in the current directory. The syntax for this file is: one line per tool, each line has the tool name, a colon and one or more command line options:</p>

<pre>  &lt;tool-name&gt;: OPTIONS
</pre>
<p>When you run an analizo tool from inside that directory, it will load <i>.analizo</i> and act as if the options specified there were actually passed to it in the command line. Note that options in the command line will override any options in configuration files, though.</p>
<p>Example:</p>

<pre>  metrics: --language cpp
  graph: --modules
</pre>
<p>You can store a file like that in the root directory of your project. Every time you run <b>analizo metrics</b> from that directory, it will only consider C++ code. When you run <b>analizo graph</b> from that directory it will use the <i>--modules</i> option.</p> <h2>HISTORY</h2>
<p>Analizo started as a modified version of egypt, by Andreas Gustafsson (available at http://www.gson.org/egypt/ as of the time this is being written). But since then so many features were added (and removed) that at some point during October 2009 it felt like it wasn't egypt anymore, and a new name was needed. The project was then renamed to Analizo, which means &quot;analysis&quot; in Esperanto.</p>
<p>It was also relicensed under the GPL version 3. This relicensing was possible because the license of the original egypt allows that: &quot;the same terms as Perl itself&quot; mean either Artistic License or GPL version 1 or later.</p> <h2>COPYRIGHT</h2>
<dl> 
<dt>Copyright (c) 1994-2006 Andreas Gustafsson</dt> 
 
<dt>Copyright (c) 2008-2010 Antonio Terceiro</dt> 
 
<dt>Copyright (c) 2014-2021 Joenio Marques da Costa</dt> 

</dl>
<p>This program is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p> <h2>AUTHORS</h2>
<p>Andreas Gustafsson wrote the original version of analizo. Since them several people contributed to analizo's development. See the AUTHORS file for a complete list.</p>
