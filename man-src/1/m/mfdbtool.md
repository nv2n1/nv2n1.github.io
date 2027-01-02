---
title: "mfdbtool(1)"
name: "mfdbtool"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mfdbtool/"
description: "mfdbtool – Mailfromd database management tool"
---

<p>mfdbtool – Mailfromd database management tool</p> <h2>SYNOPSIS</h2>
<pre><code>mfdbtool [OPTION...]</code></pre><h2>DESCRIPTION</h2>
<p>mfdbtool <b>--</b> Mailfromd database management tool</p>
<dl> 
 
<dd>Database management commands</dd>
</dl>
<dl> 
<dt><b>--compact</b></dt> 
<dd>compact the database</dd> 
<dt><b>--delete</b></dt> 
<dd>delete given entries from the database</dd> 
<dt><b>--expire</b></dt> 
<dd>delete expired entries from the database</dd> 
<dt><b>--list</b></dt> 
<dd>list given database (default cache)</dd>
<dd>Command modifiers</dd></dl>
<dl> 
<dt><b>--[no-]all</b></dt> 
<dd>with <b>--compact</b> or <b>--expire</b>: apply the operation to all available databases</dd> 
<dt><b>-d</b>, <b>--debug</b>=<i>LEVEL</i></dt> 
<dd>set debugging level</dd> 
<dt><b>-f</b>, <b>--file</b>=<i>FILE</i></dt> 
<dd>DB file name to operate upon</dd> 
<dt><b>-H</b>, <b>--format</b>=<i>FORMAT</i></dt> 
<dd>format of the DB file to operate upon</dd> 
<dt><b>--[no-]ignore-failed-reads</b></dt> 
<dd>ignore failed reads while compacting the database</dd> 
<dt><b>--predict</b>=<i>RATE</i></dt> 
<dd>predict when the user will be able to send next message</dd>
<dd>Configuration modifiers</dd></dl>
<dl> 
<dt><b>-e</b>, <b>--expire-interval</b>=<i>NUMBER</i></dt> 
<dd>set database expiration interval to NUMBER seconds</dd> 
<dt><b>--state-directory</b>=<i>DIR</i></dt> 
<dd>set new program state directory</dd>
<dd>Global debugging settings</dd></dl>
<dl> 
<dt><b>--debug-level</b>=<i>LEVEL</i></dt> 
<dd>set Mailutils debugging level</dd>
</dl>
<p><b>--[no-]debug-line-info</b> show source info with debugging messages</p>
<dl> 
 
<dd>Configuration handling</dd>
</dl>
<dl> 
<dt><b>--config-file</b>=<i>FILE</i></dt> 
<dd>load this configuration file; implies <b>--no-config</b></dd> 
<dt><b>--config-lint</b></dt> 
<dd>check configuration file syntax and exit</dd> 
<dt><b>--config-verbose</b></dt> 
<dd>verbosely log parsing of the configuration files</dd> 
<dt><b>--no-site-config</b>, <b>--no-config</b></dt> 
<dd>do not load site-wide configuration file</dd> 
<dt><b>--set</b>=<i>PARAM=VALUE</i></dt> 
<dd>set configuration parameter</dd>
<dd>Informational options</dd></dl>
<dl> 
<dt><b>--config-help</b></dt> 
<dd>show configuration file summary</dd> 
<dt><b>--show-config-options</b></dt> 
<dd>show compilation options</dd> 
<dt>-?, <b>--help</b></dt> 
<dd>give this help list</dd> 
<dt><b>--usage</b></dt> 
<dd>give a short usage message</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>print program version</dd>
</dl>
<p>Mandatory or optional arguments to long options are also mandatory or optional for any corresponding short options.</p> <h2>AUTHOR</h2>
<p>Written by Sergey Poznyakoff.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-mailfromd@gnu.org.ua&gt;. mailfromd home page: &lt;http://www.gnu.org.ua/software/mailfromd&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2005-2023 Sergey Poznyakoff License GPLv3+: GNU GPL version 3 or later &lt;http://gnu.org/licenses/gpl.html&gt; <br/> This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>mfdbtool</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>mfdbtool</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info mfdbtool</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
