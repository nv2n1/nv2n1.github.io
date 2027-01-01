---
title: "nilfs_cleanerd.conf(5)"
name: "nilfs_cleanerd-conf"
section: "5"
letter: "n"
url: "/docs/linux/man/5-nilfs_cleanerd-conf/"
description: "nilfs_cleanerd.conf – nilfs_cleanerd(8) configuration file"
---

<p>nilfs_cleanerd.conf – <a href="/docs/linux/man/8-nilfs_cleanerd/">nilfs_cleanerd</a>(8) configuration file</p> <h2>DESCRIPTION</h2>
<p>The <i>nilfs_cleanerd.conf</i> file is the configuration file for the <b><a href="/docs/linux/man/8-nilfs_cleanerd/">nilfs_cleanerd</a></b>(8) which reclaims disk space of the NILFS2 filesystem. This file specifies the parameters related to garbage collection (GC) and behaviour of the daemon program.</p>
<p>The file contains keyword argument pairs or keyword-only directives, one per line. Lines starting with '#' are interpreted as comments. The comment lines and empty lines are ignored.</p> <h2>PARAMETERS</h2>
<p>The possible keywords and their meanings are as follows (keywords and arguments are both case-sensitive):</p>
<dl> 
<dt><b>protection_period</b></dt> 
<dd>Specify the period during which each checkpoint is protected from the garbage collector (in seconds). NILFS2 GC never deletes checkpoints and their blocks whose duration time is less than the value. The default value is 3600, meaning one hour.</dd> 
<dt><b>min_clean_segments</b></dt> 
<dd>Specify the minimum number of clean segments. A value of 0 means continuous cleaning. A value greater than 0 means pause cleaning until less than min_clean_segments are available.</dd> 
<dt><b>max_clean_segments</b></dt> 
<dd>Specify the maximum number of clean segments. If min_clean_segments is 0, this value is ignored. If more than max_clean_segments are available cleaning is paused until less than min_clean_segments are available.</dd>
</dl>
<p><b>min_clean_segments</b> and <b>max_clean_segments</b> may be followed by a percent sign or the following multiplicative suffixes: kB 1000, K 1024, MB 1000*1000, M 1024*1024, GB 1000*1000*1000, G 1024*1024*1024, and so on for T, P, E. If the argument is followed by a percent sign, it represents a disk capacity ratio.</p>
<p>The default values of <b>min_clean_segments</b> and <b>max_clean_segments</b> are 10 percent and 20 percent respectively.</p>
<dl> 
<dt><b>clean_check_interval</b></dt> 
<dd>Specify the interval to wait between checks of min_clean_segments. If min_clean_segments is 0, this value is ignored. The default value is 10.</dd> 
<dt><b>selection_policy</b></dt> 
<dd>Specify the GC policy. At present, only the `<b>timestamp</b>' policy, which reclaims segments in order from oldest to newest, is support.</dd> 
<dt><b>nsegments_per_clean</b></dt> 
<dd>Specify the number of segments reclaimed by a single cleaning step. The default value is 2.</dd> 
<dt><b>mc_nsegments_per_clean</b></dt> 
<dd>Specify the number of segments reclaimed by a single cleaning step if clean segments &lt; min_clean_segments. The default value is 4.</dd> 
<dt><b>cleaning_interval</b></dt> 
<dd>Specify the cleaning interval in seconds. The default value is 5.</dd> 
<dt><b>mc_cleaning_interval</b></dt> 
<dd>Specify the cleaning interval in seconds if clean segments &lt; min_clean_segments. The default value is 1.</dd> 
<dt><b>retry_interval</b></dt> 
<dd>Specify retry interval in seconds. This value provides the retry interval of GC in case of resource shortages. The default value is 60.</dd> 
<dt><b>use_mmap</b></dt> 
<dd>Specify whether to use <b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2) for reading segments. At present, this option is enabled if supported regardless of this directive.</dd> 
<dt><b>use_set_suinfo</b></dt> 
<dd>Specify whether to use the set_suinfo ioctl if it is supported. This is necessary for the <b>min_reclaimable_blocks</b> feature. By disabling this switch <b>min_reclaimable_blocks</b> is also disabled.</dd> 
<dt><b>min_reclaimable_blocks</b></dt> 
<dd>Specify the minimum number of reclaimable blocks in a segment before it can be cleaned.</dd> 
<dt><b>mc_min_reclaimable_blocks</b></dt> 
<dd>Specify the minimum number of reclaimable blocks in a segment before it can be cleaned. if clean segments &lt; min_clean_segments.</dd>
</dl>
<p><b>min_reclaimable_blocks</b> and <b>mc_min_reclaimable_blocks</b> may be followed by a percent sign or the following multiplicative suffixes: kB 1000, K 1024, MB 1000*1000, M 1024*1024, GB 1000*1000*1000, G 1024*1024*1024, and so on for T, P, E. If the argument is followed by a percent sign, it represents the ratio of blocks in a segment.</p>
<p>The default values of <b>min_reclaimable_blocks</b> and <b>mc_min_reclaimable_blocks</b> are 10 percent and 1 percent respectively.</p>
<dl> 
<dt><b>log_priority</b></dt> 
<dd>Gives the verbosity level that is used when logging messages from <b><a href="/docs/linux/man/8-nilfs_cleanerd/">nilfs_cleanerd</a></b>(8). The possible values are: <b>emerg</b>, <b>alert</b>, <b>crit</b>, <b>err</b>, <b>warning</b>, <b>notice</b>, <b>info</b>, and <b>debug</b>. The default is <b>info</b>.</dd>
</dl>
<p>Since nilfs-utils 2.1, subsecond value can be specified for time interval parameters in decimal fraction format. This applies to <b>protection_period</b>, <b>clean_check_interval</b>, <b>cleaning_interval</b>, <b>mc_cleaning_interval</b>, and <b>retry_interval</b>.</p> <h2>FILES</h2>
<dl> 
<dt><i>/etc/nilfs_cleanerd.conf</i></dt> 
<dd>Configuration file for <b><a href="/docs/linux/man/8-nilfs_cleanerd/">nilfs_cleanerd</a></b>(8).</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-nilfs_cleanerd/">nilfs_cleanerd</a></b>(8).</p>
