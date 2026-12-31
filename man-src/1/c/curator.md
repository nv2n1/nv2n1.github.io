---

title: "curator(1)"
name: "curator"
section: "1"
letter: "c"
url: "/docs/linux/man/1-curator/"
description: "curator – Elasticsearch time-series index manager"
---

<p><b>curator</b> - Elasticsearch time-series index manager</p>
 <h2>SYNOPSIS</h2>
<pre><code>curator [--config CONFIG.YML] [--dry-run] ACTION_FILE.YML</code></pre><h2>DESCRIPTION</h2>
<p><b>curator</b> helps manage Elasticsearch time-series indices. It provides an easy way to perform index administration tasks, such as managing aliases, optimizing indices, changing the replica count and modifying index allocation using routing tags.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show program usage and exit</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>show program's version number and exit</dd> 
<dt><b>--config</b> PATH</dt> 
<dd>Path to configuration file. Default: ~/.curator/curator.yml</dd> 
<dt><b>--dry-run</b></dt> 
<dd>Do not perform any changes. <p>ACTION_FILE is a YAML curator action file. For more information on action files, consult <b>/usr/share/doc/elasticsearch-curator/reference.txt.gz</b>.</p>  </dd>
</dl> <h2>EXIT CODES</h2>
<p>Exit codes will indicate success or failure.</p>

<dl> 
<dt>0</dt> 
<dd>Success</dd> 
<dt>1</dt> 
<dd>Failure</dd> 
<dt>-1</dt> 
<dd>An exception was raised that does not result in an exit code of 1  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>es_repo_mgr</b>(1)<b></b>, <b>curator_cli</b>(1)</p>
<p>Additional documentation for <b>curator</b> can be found at the project's wiki at https://github.com/elasticsearch/curator/wiki and (on Debian systems) under <b>/usr/share/doc/elasticsearch-curator/reference.txt.gz</b>.</p>
 <h2>AUTHOR</h2>
<p><b>curator</b> was originally written by Aaron Mildenstein &lt;aaron@mildensteins.com&gt;. It is currently maintained by Elasticsearch &lt;http://www.elasticsearch.org/&gt;.</p>
<p>This manual page was written by Apollon Oikonomopoulos &lt;apoikos@debian.org&gt; for the Debian project (but may be used by others).</p>
 <h2>LICENSE</h2>
<p>This software is released under the Apache License, Version 2.0. See /usr/share/doc/elasticsearch-curator/copyright for more details.</p>
<p>Copyright 2011-2016 Elasticsearch and contributors.</p>
