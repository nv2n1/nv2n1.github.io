---
title: "es_repo_mgr(1)"
name: "es_repo_mgr"
section: "1"
letter: "e"
url: "/docs/linux/man/1-es_repo_mgr/"
description: "es_repo_mgr – snapshot repository manager for Elasticsearch curator(1)."
---

<p><b>es_repo_mgr</b> - snapshot repository manager for Elasticsearch <b><a href="/docs/linux/man/1-curator/">curator</a></b>(1).</p>
 <h2>SYNOPSIS</h2>
<pre><code>es_repo_mgr [-h] [-v] [--host HOST] [--url_prefix URL_PREFIX] [--port PORT] [--ssl] [--auth AUTH] [-t TIMEOUT] [-n] [-D] [--loglevel LOG_LEVEL] [-l LOG_FILE] [--logformat LOGFORMAT] COMMAND [COMMAND_OPTS] ARGUMENTS</code></pre><h2>DESCRIPTION</h2>
<p><b>es_repo_mgr</b> is a helper script to assist in creating Elasticsearch index snapshot repositories. At this time, only <b>fs</b> and <b>s3</b> types are supported. Please be sure to read the documentation for the indicated type before creating a repository. For example, each node using a <b>fs</b> type repository must be able to access the same shared filesystem, in the same path, identified by --location.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this program usage and exit</dd> 
<dt><b>--config</b> PATH</dt> 
<dd>Path to configuration file. Default: ~/.curator/curator.yml  </dd>
</dl> <h2>COMMANDS</h2>
<p>Each command accepts a number of options and positional arguments. Run <b>es_repo_mgr</b> <i>COMMAND</i> <b>--help</b> for command-specific help. The following commands are available:</p>
<dl> 
<dt><b>create</b></dt> 
<dd>Create a new repository</dd> 
<dt><b>delete</b></dt> 
<dd>Delete a named repository</dd> 
<dt><b>show</b></dt> 
<dd>Show all repositories  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-curator/">curator</a></b>(1)<b></b>, <b>curator_cli</b>(1)</p>
<p>Additional documentation for <b>es_repo_mgr</b> can be found at curator's wiki at https://github.com/elasticsearch/curator/wiki. On Debian systems, information about the curator.yml configuration file can be found in <b>/usr/share/doc/elasticsearch-curator/reference.txt.gz</b>.</p>
 <h2>AUTHOR</h2>
<p><b>curator</b> was originally written by Aaron Mildenstein &lt;aaron@mildensteins.com&gt;. It is currently maintained by Elasticsearch &lt;http://www.elasticsearch.org/&gt;.</p>
<p>This manual page was written by Apollon Oikonomopoulos &lt;apoikos@debian.org&gt; for the Debian project (but may be used by others).</p>
 <h2>LICENSE</h2>
<p>This software is released under the Apache License, Version 2.0. See /usr/share/doc/elasticsearch-curator/copyright for more details.</p>
<p>Copyright 2011-2016 Elasticsearch and contributors.</p>
