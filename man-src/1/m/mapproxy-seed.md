---
title: "mapproxy-seed(1)"
name: "mapproxy-seed"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mapproxy-seed/"
description: "mapproxy-seed – pre-generate tiles for MapProxy"
---

<p>mapproxy-seed – pre-generate tiles for MapProxy</p> <h2>SYNOPSIS</h2>
<pre><code>mapproxy-seed
[OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p><b>mapproxy-seed</b> pre-generates tiles for MapProxy to improve the performance for commonly requested views, because MapProxy creates all tiles on demand otherwise.</p>
<p>The tool can seed one or more polygon or BBOX areas for each cached layer.</p>
<p>MapProxy does not seed the tile pyramid level by level, but traverses the tile pyramid depth-first, from bottom to top. This is optimized to work with the caches of your operating system and geospatial database, and not against.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-s</b> <i>seed.yaml</i>, <b>--seed-conf</b> <i>seed.yaml</i></dt> 
<dd>The seed configuration. You can also pass the configuration as the last argument to <b>mapproxy-seed</b>.</dd> 
<dt><b>-f</b> <i>mapproxy.yaml</i>, <b>--proxy-conf</b> <i>mapproxy.yaml</i></dt> 
<dd>The MapProxy configuration to use. This file should describe all caches and grids that the seed configuration references.</dd> 
<dt><b>-c</b> <i>N</i>, <b>--concurrency</b> <i>N</i></dt> 
<dd>The number of concurrent seed worker. Some parts of the seed tool are CPU intensive (image splitting and encoding), use this option to distribute that load across multiple CPUs. To limit the concurrent requests to the source WMS see wms_source_concurrent_requests_label.</dd> 
<dt><b>-n</b>, <b>--dry-run</b></dt> 
<dd>This will simulate the seed/cleanup process without requesting, creating or removing any tiles.</dd> 
<dt><b>--summary</b></dt> 
<dd>Print a summary of all seeding and cleanup tasks and exit.</dd> 
<dt><b>-i</b>, <b>--interactive</b></dt> 
<dd>Print a summary of each seeding and cleanup task and ask if <b>mapproxy-seed</b> should seed/cleanup that task. It will query for each task before it starts.</dd> 
<dt><b>--seed</b> <i>task1,task2,..</i></dt> 
<dd>Only seed the named seeding tasks. You can select multiple tasks with a list of comma separated names, or you can use the <b>--seed</b> option multiple times. You can use ALL to select all tasks. This disables all cleanup tasks unless you also use the <b>--cleanup</b> option.</dd> 
<dt><b>--cleanup</b> <i>task1,task2,..</i></dt> 
<dd>Only cleanup the named tasks. You can select multiple tasks with a list of comma separated names, or you can use the <b>--cleanup</b> option multiple times. You can use ALL to select all tasks. This disables all seeding tasks unless you also use the <b>--seed</b> option.</dd> 
<dt><b>--continue</b></dt> 
<dd>Continue an interrupted seed progress. MapProxy will start the seeding progress at the beginning if the progress file (<b>--progress-file</b>) was not found. MapProxy can only continue if the previous seed was started with the <b>--progress-file</b> or <b>--continue</b> option.</dd> 
<dt><b>--progress-file</b></dt> 
<dd>Filename where MapProxy stores the seeding progress for the <b>--continue</b> option. Defaults to .mapproxy_seed_progress in the current working directory. MapProxy will remove that file after a successful seed.</dd> 
<dt><b>--duration</b></dt> 
<dd>Stop seeding process after this duration. This option accepts duration in the following format: 120s, 15m, 4h, 0.5d Use this option in combination with <b>--continue</b> to be able to resume the seeding.</dd> 
<dt><b>--reseed-file</b></dt> 
<dd>File created by <b>mapproxy-seed</b> at the start of a new seeding.</dd> 
<dt><b>--reseed-interval</b></dt> 
<dd>Only start seeding if <b>--reseed-file</b> is older then this duration. This option accepts duration in the following format: 120s, 15m, 4h, 0.5d Use this option in combination with <b>--continue</b> to be able to resume the seeding.</dd> 
<dt><b>--use-cache-lock</b></dt> 
<dd>Lock each cache to prevent multiple parallel <b>mapproxy-seed</b> calls to work on the same cache. It does not lock normal operation of MapProxy.</dd> 
<dt><b>--log-config</b></dt> 
<dd>The logging configuration file to use.</dd>
</dl> <h2>EXAMPLE</h2>
<p>Seed with concurrency of 4:</p>

<pre><b>mapproxy-seed</b> <b>-f</b> mapproxy.yaml <b>-c</b> 4 seed.yaml
    </pre>
<p>Print summary of all seed tasks and exit:</p>

<pre><b>mapproxy-seed</b> <b>-f</b> mapproxy.yaml <b>-s</b> seed.yaml <b>--summary</b> <b>--seed</b> ALL
    </pre>
<p>Interactively select which tasks should be seeded:</p>

<pre><b>mapproxy-seed</b> <b>-f</b> mapproxy.yaml <b>-s</b> seed.yaml <b>-i</b>
    </pre>
<p>Seed task1 and task2 and cleanup task3 with concurrency of 2:</p>

<pre><b>mapproxy-seed</b> <b>-f</b> mapproxy.yaml <b>-s</b> seed.yaml <b>-c</b> 2 <b>--seed</b> task1,task2 \
 <b>--cleanup</b> task3
    </pre>
