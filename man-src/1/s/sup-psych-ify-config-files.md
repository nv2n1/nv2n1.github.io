---
title: "sup-psych-ify-config-files(1)"
name: "sup-psych-ify-config-files"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sup-psych-ify-config-files/"
description: "sup-psych-ify-config-files – migrate Sup configuration"
---

<p>sup-psych-ify-config-files – migrate Sup configuration</p> <h2>SYNOPSIS</h2>
<pre><code>sup-psych-ify-config-files</code></pre><h2>DESCRIPTION</h2>
<p><b>YAML migration is deprecated by Ruby 2.1 and newer.</b></p>
<p>If sup-psych-ify-config-files is executed by Ruby &lt;= 2.0 it migrates the <i>$HOME/.sup/sources.yaml</i> configuration file by reading it with the SYCK YAML parser and emitting the results with the Psych YAML emitter.</p>
<p>Read more on the Sup wiki</p>
<p>https://github.com/sup-heliotrope/sup/wiki/Migration-0.13-to-0.14</p> <h2>FILES</h2>
<dl> 
<dt><b>$HOME/.sup/config.yaml</b></dt> 
<dd>Sup configuration file</dd>
</dl>

<dl> 
<dt><b>$HOME/.sup/sources.yaml</b></dt> 
<dd>Configuration file for Sup mail sources</dd>
</dl>
 <h2>SEE ALSO</h2>
<p>sup(1), sup-add(1), sup-config(1), sup-dump(1)</p> <h2>REPORTING BUGS</h2>
<p>You are welcome to submit bug reports to the Sup issue tracker, located at</p>
<p>&lt;https://github.com/sup-heliotrope/sup/issues&gt;</p> <h2>CONTACT INFORMATION</h2>
<dl> 
<dt><b>The Sup web page:</b></dt> 
<dd>&lt;http://supmua.org/&gt;</dd>
</dl>

<dl> 
<dt><b>Code repository:</b></dt> 
<dd>&lt;https://github.com/sup-heliotrope/sup/&gt;</dd>
</dl>

<dl> 
<dt><b>Sup Wiki:</b></dt> 
<dd>&lt;https://github.com/sup-heliotrope/sup/wiki/&gt;</dd>
</dl>

<dl> 
<dt><b>Sup IRC channel:</b></dt> 
<dd>#sup @ freenode.net</dd>
</dl>

<dl> 
<dt><b>Mailing list:</b></dt> 
<dd>supmua@googlegroups.com</dd>
</dl> <p>supmua+subscribe@googlegroups.com</p>
<p>Archives: &lt;https://groups.google.com/d/forum/supmua/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2006-2009 William Morgan &lt;mworgan-sup@masanjin.net&gt;</p>
<p>Copyright @ 2013-2014 Sup developers</p>
<p>Permission is granted to copy and distribute this manual under the terms of the GNU General Public License; either version 2 or (at your option) any later version.</p> <h2>AUTHORS</h2>
<p>Sup was originally written by William Morgan &lt;wmorgan-sup@masanjin.net&gt; and is now developed and maintained by the Sup developers.</p>
