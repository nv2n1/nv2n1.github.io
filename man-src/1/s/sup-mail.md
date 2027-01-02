---
title: "sup-mail(1)"
name: "sup-mail"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sup-mail/"
description: "sup – a curses-based email client"
---

<p>sup – a curses-based email client</p> <h2>SYNOPSIS</h2>
<pre><code>sup [options]</code></pre><h2>DESCRIPTION</h2>
<p>Sup is a console-based email client for people with a lot of email.</p>
<p>It presents an interface of a list of threads, which are each hierarchical collections email messages. Threads can have multiple tags applied to them. It supports a very fast full-text search, automatic contact-list management, custom code insertion via a Ruby hook system, and more. If you're the type of person who treats email as an extension of your long-term memory, Sup is for you.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-l, --list-hooks</b></dt> 
<dd>List all hooks and descriptions, and quit. Use --hooks-matching to filter</dd>
</dl>

<p>-m, --hooks-matching=&lt;s&gt; : If given, list all hooks and descriptions matching the given pattern. Needs the --list-hooks option (default: )</p>
<dl> 
<dt><b>-n, --no-threads</b></dt> 
<dd>Turn off threading. Helps with debugging. (Necessarily disables background polling for new messages.)</dd>
</dl>

<dl> 
<dt><b>-o, --no-initial-poll</b></dt> 
<dd>Don't poll for new messages when starting.</dd>
</dl>

<dl> 
<dt><b>-s <i>QUERY</i>, --search <i>QUERY</i></b></dt> 
<dd>Search for this query upon startup</dd>
</dl>

<dl> 
<dt><b>-c <i>STRING</i>, --compose <i>STRING</i></b></dt> 
<dd>Compose message to this recipient upon startup</dd>
</dl>

<dl> 
<dt><b>-j <i>STRING</i>, --subject <i>STRING</i></b></dt> 
<dd>When composing, use this subject</dd>
</dl>

<dl> 
<dt><b>-v, --version</b></dt> 
<dd>Print version and exit</dd>
</dl>

<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Show brief help message</dd>
</dl>
 <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>SUP_LOG_LEVEL</b></dt> 
<dd>Set log level verbosity. Valid values ordered by decresing verbosity: debug info warn error. Default log level is info.</dd>
</dl>

<dl> 
<dt><b>SUP_BASE</b></dt> 
<dd>Specify home directory for configuration files and xapian index, defaults to: $HOME/.sup.</dd>
</dl>
 <h2>FILES</h2>
<dl> 
<dt><b>$HOME/.sup/config.yaml</b></dt> 
<dd>Configuration file for Sup</dd>
</dl>

<dl> 
<dt><b>$HOME/.sup/sources.yaml</b></dt> 
<dd>Configuration file for Sup mail sources</dd>
</dl>

<dl> 
<dt><b>$HOME/.sup/colors.yaml</b></dt> 
<dd>Color theme for Sup</dd>
</dl>
 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-mail/">mail</a>(1), sup-add(1), sup-config(1), sup-dump(1), sup-import-dump(1), sup-recover-sources(1), sup-sync(1), sup-sync-back-maildir(1), sup-tweak-labels(1)</p> <h2>REPORTING BUGS</h2>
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
