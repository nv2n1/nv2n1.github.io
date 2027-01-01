---
title: "pg_conftool(1)"
name: "pg_conftool"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pg_conftool/"
description: "pg_conftool – read and edit PostgreSQL cluster configuration files"
---

<p>pg_conftool – read and edit PostgreSQL cluster configuration files</p> <h2>SYNOPSIS</h2>
<pre><code>pg_conftool [options] [version cluster] [configfile] command</code></pre><h2>DESCRIPTION</h2>
<p><b>pg_conftool</b> allows showing and setting parameters in PostgreSQL configuration files.</p>
<p>If <i>version</i> <i>cluster</i> is omitted, it defaults to the default cluster (see <b><a href="/docs/linux/man/5-user_clusters/">user_clusters</a></b>(5) and <b><a href="/docs/linux/man/5-postgresqlrc/">postgresqlrc</a></b>(5)). If <i>configfile</i> is omitted, it defaults to <b>postgresql.conf</b>. <i>configfile</i> can also be a path, in which case <i>version</i> <i>cluster</i> is ignored.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-b</b>, <b>--boolean</b></dt> 
<dd>Format boolean value as <b>on</b> or <b>off</b> (not for &quot;show all&quot;).</dd> 
<dt><b>-s</b>, <b>--short</b></dt> 
<dd>Show only the value (instead of key = value pair).</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Verbose output.</dd> 
<dt><b>--help</b></dt> 
<dd>Print help.</dd>
</dl> <h2>COMMANDS</h2>
<dl> 
<dt><b>show</b> <i>parameter</i>|<b>all</b></dt> 
<dd>Show a parameter, or all present in this config file.</dd> 
<dt><b>set</b> <i>parameter</i> <i>value</i></dt> 
<dd>Set or update a parameter.</dd> 
<dt><b>remove</b> <i>parameter</i></dt> 
<dd>Remove (comment out) a parameter from a config file.</dd> 
<dt><b>edit</b></dt> 
<dd>Open the config file in an editor. Unless <b>$EDITOR</b><b></b> is set, <b>vi</b> is used.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-user_clusters/">user_clusters</a></b>(5), <b><a href="/docs/linux/man/5-postgresqlrc/">postgresqlrc</a></b>(5)</p> <h2>AUTHOR</h2>
<p>Christoph Berg &lt;myon@debian.org&gt;</p>
