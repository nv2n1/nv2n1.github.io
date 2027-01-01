---

title: "cache-clean(1)"
name: "cache-clean"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cache-clean/"
description: "cache-clean – Administration tool for the A-REX cache."
---

<p>cache-clean – Administration tool for the A-REX cache.</p>
 <h2>SYNOPSIS</h2>
<pre><code>cache-clean [-h] [-s] [-S] [-m NN -M NN] [-E N] [-D debug_level]
[-f space_command] [ -c &lt;arex_config_file&gt; | &lt;dir1&gt; [&lt;dir2&gt; [...]] ]</code></pre><h2>DESCRIPTION</h2>
<p><b>cache-clean</b> is a tool for administrators of ARC server installations to safely remove A-REX cache data and to provide an overview of the contents of the cache. It is used by the A-REX to automatically manage cache contents.</p>
<p>There are two modes of operation - printing statistics and deleting files. If <b>-s</b> is used, then statistics are printed on each cache. If <b>-m</b> and <b>-M</b> are used then files in each cache are deleted if the space used by the cache on the file system is more than that given by <b>-M,</b> in the order of least recently accessed, until the space used by the cache is equal to what is specified by <b>-m.</b> If <b>-E</b> is used, then all files accessed less recently than the given time are deleted. <b>-E</b> can be used in combination with <b>-m</b> and <b>-M</b> but deleting files using <b>-E</b> is carried out first. If after this the cache used space is still more than that given by <b>-M</b> then cleaning according to those options is performed.</p>
<p>If the cache is on a file system shared with other data then <b>-S</b> should be specified so that the space used by the cache is calculated. Otherwise all the used space on the file system is assumed to be for the cache. Using <b>-S</b> is slower so should only be used when the cache is shared.</p>
<p>By default the &quot;df&quot; command is used to determine total and (if <b>-S</b> is not specified) used space. If this command is not supported on the cache file system then <b>-f</b> can be used to specify an alternate command. The output of this command must be &quot;total_bytes used_bytes&quot;, and so the command would normally be a small script around the file system space information tool. The cache directory is passed as the last argument to this command.</p>
<p>Cache directories are given by <b>dir1, dir2..</b> or taken from the config file specified by <b>-c</b> or the ARC_CONFIG environment variable.</p>
<p><b>-h</b> - print short help</p>
<p><b>-s</b> - print cache statistics, without deleting anything. The output displays for each cache the number of deletable (and locked) files, the total size of these files, the percentage usage of the file system in which the cache is stored, and a histogram of access times of the files in the cache.</p>
<p><b>-S</b> - Calculate the size of the cache instead of taking used space on the file system. This should only be used when the cache file system is shared with other data.</p>
<p><b>-M</b> - the maximum used space (as % of the file system) at which to start cleaning</p>
<p><b>-m</b> - the minimum used space (as % of the file system) at which to stop cleaning</p>
<p><b>-E</b> - files accessed less recently than the given time period will be deleted. Example values of this option are 1800, 90s, 24h, 30d. The default when no suffix is given is seconds.</p>
<p><b>-f</b> - alternative command to &quot;df&quot; for obtaining the file system total and used space. The output of this command must be &quot;total_bytes used_bytes&quot;. The cache directory is passed as the last argument to this command.</p>
<p><b>-D</b> - debug level. Possible values are FATAL, ERROR, WARNING, INFO, VERBOSE or DEBUG. Default level is INFO.</p>
<p><b>-c</b> - path to an A-REX config file, xml or ini format</p>
<p>This tool is run periodically by the A-REX to keep the size of each cache within the limits specified in the configuration file. Therefore cleaning should not be performed manually, unless the cache size needs to be reduced temporarily. For performance reasons it may however be desirable to run cache-clean independently on the machine hosting the cache file system, if this is different from the A-REX host. The most useful function for administrators is to give an overview of the contents of the cache, using the <b>-s</b> option.</p>
<p>Within each cache directory specified in the configuration file, there is a subdirectory for data (data/) and one for per-job hard links (joblinks/). See the A-REX Administration Guide for more details. <b>cache-clean</b> should only operate on the data subdirectory, therefore when giving <b>dir</b> arguments they should be the top level cache directory. <b>cache-clean</b> will then automatically only look at files within the data directory.</p>

 <h2>EXAMPLE</h2>
<p><b>cache-clean -m20 -M30 -E30d -D VERBOSE -c /etc/arc.conf</b></p>
<p>Cache directories are taken from the configuration file <b>/etc/arc.conf</b> and all cache files accessed more than 30 days ago are deleted. Then if the used space in a cache is above 30%, data is deleted until the used space reaches 20%. Verbose debug output is enabled so information is output on each file that is deleted.</p>
 <h2>COPYRIGHT</h2>
<p>APACHE LICENSE Version 2.0</p>
 <h2>AUTHOR</h2>
<p>ARC software is developed by the NorduGrid Collaboration (http://www.nordugrid.org), please consult the AUTHORS file distributed with ARC. Please report bugs and feature requests to http://bugzilla.nordugrid.org</p>
