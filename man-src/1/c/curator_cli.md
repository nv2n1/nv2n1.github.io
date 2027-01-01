---
title: "curator_cli(1)"
name: "curator_cli"
section: "1"
letter: "c"
url: "/docs/linux/man/1-curator_cli/"
description: "curator – Elasticsearch time-series index manager"
---

<p><b>curator</b> - Elasticsearch time-series index manager</p>
 <h2>SYNOPSIS</h2>
<pre><code>curator_cli [-h] [-v] [--host HOST] [--url_prefix URL_PREFIX] [--port PORT] [--use_ssl] [--http_auth AUTH] [--timeout TIMEOUT] [--master-only] [--dry-run] [--loglevel LOG_LEVEL] [--logfile LOG_FILE] [--logformat LOGFORMAT] COMMAND [COMMAND_OPTS] ARGUMENTS</code></pre><h2>DESCRIPTION</h2>
<p><b>curator</b> helps manage Elasticsearch time-series indices. It provides an easy way to perform index administration tasks, such as managing aliases, optimizing indices, changing the replica count and modifying index allocation using routing tags.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show program usage and exit</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>show program's version number and exit</dd> 
<dt><b>--host</b> HOST</dt> 
<dd>Elasticsearch host. Default: localhost</dd> 
<dt><b>--url_prefix</b> URL_PREFIX</dt> 
<dd>Elasticsearch HTTP url prefix. Default: none</dd> 
<dt><b>--port</b> PORT</dt> 
<dd>Elasticsearch port. Default: 9200</dd> 
<dt><b>--use_ssl</b></dt> 
<dd>Connect to Elasticsearch through SSL. Default: false</dd> 
<dt><b>--certificate</b></dt> 
<dd>Path to certificate to use for SSL validation.</dd> 
<dt><b>--client-cert</b></dt> 
<dd>Path to file containing SSL certificate for client auth.</dd> 
<dt><b>--ssl-no-validate</b></dt> 
<dd>Do not validate SSL certificate</dd> 
<dt><b>--http_auth</b> AUTH</dt> 
<dd>Use Basic Authentication ex: user:pass Default: None</dd> 
<dt><b>--timeout</b> TIMEOUT</dt> 
<dd>Connection timeout in seconds.</dd> 
<dt><b>--master-only</b></dt> 
<dd>Verify that the node is the elected master before continuing</dd> 
<dt><b>--dry-run</b></dt> 
<dd>If true, does not perform any changes to the Elasticsearch indices.</dd> 
<dt><b>--loglevel</b> LOG_LEVEL</dt> 
<dd>Log level</dd> 
<dt><b>--logfile</b> LOG_FILE</dt> 
<dd>log file</dd> 
<dt><b>--logformat</b> LOGFORMAT</dt> 
<dd>Log output format [default|logstash]. Default: default  </dd>
</dl> <h2>COMMANDS</h2>
<p>Each of the following commands accepts a number of options and positional arguments. Run <b>curator</b> <i>COMMAND</i> <b>--help</b> for command-specific help. Available commands are:</p>
<dl> 
<dt><b>allocation</b></dt> 
<dd>Apply required index routing allocation rule</dd> 
<dt><b>close</b></dt> 
<dd>Close indices</dd> 
<dt><b>delete_indices</b></dt> 
<dd>Delete indices</dd> 
<dt><b>delete_snapshots</b></dt> 
<dd>Delete snapshots</dd> 
<dt><b>forcemerge</b></dt> 
<dd>forceMerge index/shard segments</dd> 
<dt><b>open</b></dt> 
<dd>Open indices</dd> 
<dt><b>replicas</b></dt> 
<dd>Change replica count of indices</dd> 
<dt><b>show_indices</b></dt> 
<dd>Show indices</dd> 
<dt><b>show_snapshots</b></dt> 
<dd>Show snapshots</dd> 
<dt><b>snapshot</b></dt> 
<dd>Take snapshots of indices  </dd>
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
<p><b>es_repo_mgr</b>(1)<b></b>, <b><a href="/docs/linux/man/1-curator/">curator</a></b>(1)</p>
<p>Additional documentation for <b>curator_cli</b> can be found at the project's wiki at https://github.com/elasticsearch/curator/wiki and (on Debian systems) under <b>/usr/share/doc/elasticsearch-curator/reference.txt.gz</b>.</p>
 <h2>AUTHOR</h2>
<p><b>curator</b> was originally written by Aaron Mildenstein &lt;aaron@mildensteins.com&gt;. It is currently maintained by Elasticsearch &lt;http://www.elasticsearch.org/&gt;.</p>
<p>This manual page was written by Apollon Oikonomopoulos &lt;apoikos@debian.org&gt; for the Debian project (but may be used by others).</p>
 <h2>LICENSE</h2>
<p>This software is released under the Apache License, Version 2.0. See /usr/share/doc/elasticsearch-curator/copyright for more details.</p>
<p>Copyright 2011-2016 Elasticsearch and contributors.</p>
