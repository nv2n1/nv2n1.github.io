---
title: "condor_adstash(1)"
name: "condor_adstash"
section: "1"
letter: "c"
url: "/docs/linux/man/1-condor_adstash/"
description: "condor_adstash – HTCondor Manual"
---

<p>condor_adstash – HTCondor Manual</p>
<p>Gather schedd and/or startd job history ClassAds and push them via a search engine or file interface.</p>
 <h2>SYNOPSIS</h2>
<p>condor_adstash [--help ]</p><p>condor_adstash [--process_name NAME] [--standalone ] [--sample_interval SECONDS] [--checkpoint_file PATH] [--log_file PATH] [--log_level LEVEL] [--threads THREADS] [--interface {null,elasticsearch,jsonfile}] [--collectors COLLECTORS] [--schedds SCHEDDS] [--startds STARTDS] [--schedd_history ] [--startd_history ] [--schedd_job_epoch_history ] [--schedd_transfer_epoch_history ] [--ad_file PATH] [--schedd_history_max_ads NUM_ADS] [--startd_history_max_ads NUM_ADS] [--schedd_history_timeout SECONDS] [--startd_history_timeout SECONDS] [--schedd_history_projection ATTRIBUTES] [--startd_history_projection ATTRIBUTES] [--se_host HOST[:PORT]] [--se_url_prefix PREFIX] [--se_username USERNAME] [--se_use_https ] [--se_timeout SECONDS] [--se_bunch_size NUM_DOCS] [--es_index_name INDEX_NAME] [--se_no_log_mappings] [--se_ca_certs PATH] [--json_dir PATH]</p><h2>DESCRIPTION</h2>
<p><b>condor_adstash</b> is a tool that assists in monitoring usage by gathering job ClassAds (typically from <i>condor_schedd</i> and/or <i>condor_startd</i> history queries) and pushing the ClassAds as documents to some target (typically Elasticsearch).</p>
<p>Unless run in <b>--standalone</b> mode, <i>condor_adstash</i> expects to be invoked as a daemon by a <i>condor_master</i>, i.e. <i>condor_adstash</i> should be invoked in standalone mode when run on the command-line. Whether invoked by <i>condor_master</i> or run standalone, <i>condor_adstash</i> gets its configuration, in increasing priority, from the HTCondor configuration macros beginning with <b>ADSTASH_</b> (when <b>--process_name</b> is not provided), then environment variables, and finally command-line options.</p>
<p><i>condor_adstash</i> must be able to write its <b>--checkpoint_file</b> to a persistent location so that duplicate job ClassAds are not fetched from the daemons' histories in consecutive polls.</p>
<p>A named Elasticsearch index will be created if it doesn't exist, and may be modified if new fields (corresponding to ClassAd attribute names) need to be added. It is up to the administrator of the Elasticsearch instance to install rollover policies (e.g. ILM) on the named index and/or to set up the index as an alias.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display the help message and exit.</dd> 
<dt><b>--process_name</b> <i>PREFIX</i></dt> 
<dd>Give <i>condor_adstash</i> a different name for looking up HTCondor configuration and environment variable values (see examples).</dd> 
<dt><b>--standalone</b></dt> 
<dd>Run condor_adstash in standalone mode (runs once, does not attempt to contact <i>condor_master</i>)</dd> 
<dt><b>--sample_interval</b> <i>SECONDS</i></dt> 
<dd>Number of seconds between polling the list(s) of daemons (ignored in standalone mode)</dd> 
<dt><b>--checkpoint_file</b> <i>PATH</i></dt> 
<dd>Location of checkpoint file (will be created if missing)</dd> 
<dt><b>--log_file</b> <i>PATH</i></dt> 
<dd>Location of log file</dd> 
<dt><b>--log_level</b> <i>LEVEL</i></dt> 
<dd>Log level (uses Python logging library levels: CRITICAL/ERROR/WARNING/INFO/DEBUG)</dd> 
<dt><b>--threads</b> <i>THREADS</i></dt> 
<dd>Number of parallel threads to use when polling for job ClassAds and when pushing documents to Elasticsearch</dd> 
<dt><b>--interface</b> <i>{null,elasticsearch,opensearch,jsonfile}</i></dt> 
<dd>Push ads via the chosen interface</dd>
</dl>
<h2>CLASSAD SOURCE OPTIONS</h2> <dl> 
<dt><b>--schedd_history</b></dt> 
<dd>Poll and push <i>condor_schedd</i> job histories</dd> 
<dt><b>--startd_history</b></dt> 
<dd>Poll and push <i>condor_startd</i> job histories</dd> 
<dt><b>--schedd_job_epoch_history</b></dt> 
<dd>Poll and push <i>condor_schedd</i> job epoch histories</dd> 
<dt><b>--schedd_job_epoch_history</b></dt> 
<dd>Poll and push <i>condor_schedd</i> transfer epoch histories</dd> 
<dt><b>--ad_file</b> <i>PATH</i></dt> 
<dd>Load Job ClassAds from a file instead of querying daemons (Ignores <i>--schedd_history</i> and <i>--startd_history</i>.)</dd>
</dl>
<h2>OPTIONS FOR HTCONDOR DAEMON (SCHEDD, STARTD, ETC.) HISTORY SOURCES</h2> <dl> 
<dt><b>--collectors</b> <i>COLLECTORS</i></dt> 
<dd>Comma-separated list of <i>condor_collector</i> addresses to contact to locate <i>condor_schedd</i> and <i>condor_startd</i> daemons</dd> 
<dt><b>--schedds</b> <i>SCHEDDS</i></dt> 
<dd>Comma-separated list of <i>condor_schedd</i> names to poll job histories from</dd> 
<dt><b>--startds</b> <i>STARTDS</i></dt> 
<dd>Comma-separated list of <i>condor_startd</i> machines to poll job histories from</dd> 
<dt><b>--schedd_history_max_ads</b> <i>NUM_ADS</i></dt> 
<dd>Abort after reading NUM_ADS from a <i>condor_schedd</i></dd> 
<dt><b>--startd_history_max_ads</b> <i>NUM_ADS</i></dt> 
<dd>Abort after reading NUM_ADS from a <i>condor_startd</i></dd> 
<dt><b>--schedd_history_timeout</b> <i>SECONDS</i></dt> 
<dd>Abort if reading from a <i>condor_schedd</i> takes more than this many seconds</dd> 
<dt><b>--startd_history_timeout</b> <i>SECONDS</i></dt> 
<dd>Abort if reading from a <i>condor_startd</i> takes more than this many seconds</dd> 
<dt><b>--schedd_history_projection</b> <i>ATTRIBUTES</i></dt> 
<dd>Fetch only these attributes (comma-separated) from the Schedd history</dd> 
<dt><b>--startd_history_projection</b> <i>ATTRIBUTES</i></dt> 
<dd>Fetch only these attributes (comma-separated) from the Startd history</dd>
</dl>
<h2>SEARCH ENGINE (ELASTICSEARCH, OPENSEARCH, ETC.) INTERFACE OPTIONS</h2> <dl> 
<dt><b>--se_host</b> <i>HOST[:PORT]</i></dt> 
<dd>Search engine host:port</dd> 
<dt><b>--se_url_prefix</b> <i>PREFIX</i></dt> 
<dd>Search engine URL prefix</dd> 
<dt><b>--se_username</b> <i>USERNAME</i></dt> 
<dd>Search engine username</dd> 
<dt><b>--se_use_https</b></dt> 
<dd>Use HTTPS when connecting to search engine</dd> 
<dt><b>--se_timeout</b> <i>SECONDS</i></dt> 
<dd>Max time to wait for search engine queries</dd> 
<dt><b>--se_bunch_size</b> <i>NUM_DOCS</i></dt> 
<dd>Group ads in bunches of this size to send to search engine</dd> 
<dt><b>--se_index_name</b> <i>INDEX_NAME</i></dt> 
<dd>Push ads to this search engine index or alias</dd> 
<dt><b>--se_no_log_mappings</b></dt> 
<dd>Don't write a JSON file with mappings to the log directory</dd> 
<dt><b>--se_ca_certs</b> <i>PATH</i></dt> 
<dd>Path to root certificate authority file (will use certifi's CA if not set)</dd>
</dl>
<h2>JSON FILE INTERFACE OPTIONS</h2> <dl> 
<dt><b>--json_dir</b> <i>PATH</i></dt> 
<dd>Directory to store JSON files, which are named by timestamp</dd>
</dl>
<h2>EXAMPLES</h2>
<p>Running <i>condor_adstash</i> in standalone mode on the command-line will result in <i>condor_adstash</i> reading its configuration from the current HTCondor configuration:</p> 
<pre>$ condor_adstash --standalone
</pre>
<p>By default, <i>condor_adstash</i> looks for HTCondor configuration variables with names are prefixed with <b>ADSTASH_</b>, e.g. <b>ADSTASH_READ_SCHEDDS = *</b>. These values can be overridden on the command-line:</p> 
<pre>$ condor_adstash --standalone --schedds=myschedd.localdomain
</pre>
<p><i>condor_adstash</i> configuration variables can be also be named using custom prefixes, with the prefix passed in using <b>-\-process_name=PREFIX</b>. For example, if the HTCondor configuration contained <b>FOO_SCHEDD_HISTORY = False</b> and <b>FOO_STARTD_HISTORY = True</b>, <i>condor_adstash</i> can be invoked to read these instead of <b>ADSTASH_SCHEDD_HISTORY</b> and <b>ADSTASH_STARTD_HISTORY</b>:</p> 
<pre>$ condor_adstash --standalone --process_name=FOO
</pre>
<p>Providing a <b>PREFIX</b> to <b>--process_name</b> that does not match any HTCondor configuration variables will cause <i>condor_adstash</i> to fallback to a default set of configuration values, which may be useful in debugging.</p>
<p>The configuration values that <i>condor_adstash</i> reads from the current HTCondor configuration can be previewed by printing the help message. The values will be listed as the default values for each command-line option:</p> 
<pre>$ condor_adstash --help
$ condor_adstash --process_name=FOO --help
</pre>
<h2>Author</h2>
<p>HTCondor Team</p> <h2>Copyright</h2>
<p>1990-2026, Center for High Throughput Computing, Computer Sciences Department, University of Wisconsin-Madison, Madison, WI, US. Licensed under the Apache License, Version 2.0.</p>
