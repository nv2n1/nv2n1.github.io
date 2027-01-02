---
title: "lm-profiler.conf(8)"
name: "lm-profiler-conf"
section: "8"
letter: "l"
url: "/docs/linux/man/8-lm-profiler-conf/"
description: "/etc/laptop-mode/lm-profiler.conf – Configuration file for lm-profiler, a profiler for laptop-mode-tools."
---

<p><i>/etc/laptop-mode/lm-profiler.conf</i> - Configuration file for <i>lm-profiler</i>, a profiler for laptop-mode-tools.</p> <h2>DESCRIPTION</h2>
<p>This manual page documents the options that can be set in the <i>/etc/laptop-mode/lm-profiler.conf</i> configuration file. For a description of what lm-profiler does, see the lm-profiler(8) manpage.</p>
 <h2>SETTINGS</h2>
<p>The syntax of options is <b>OPTION=value</b>.</p>

<p>The following settings are available in <i>lm-profiler.conf</i>:</p>

<dl> 
<dt><b>VERBOSE_OUTPUT</b></dt> 
<dd>Set this to 1 if you want to see a lot of output when you run lm-profiler, and 0 if you don't want this. Useful for debugging purposes. (Currently does nothing.)  </dd> 
<dt><b>PROFILE_RUN_LENGTH</b></dt> 
<dd>The length of a profiling run, in seconds. This should be a while, so that lm-profiler can gather enough information. The default is 10 minutes (600 seconds).  </dd> 
<dt><b>ACTIVITY_INTERVAL_MIN</b></dt> 
 
<dt><b>ACTIVITY_INTERVAL_MAX</b></dt> 
<dd>The behaviour that you want to avoid when you have your hard drive spun down, is disk accesses that are spread out over time, because your hard drive will have to spin up for each access. lm-profiler detects when applications perform disk accesses that are at least some time apart (otherwise they can be considered part of the same access) but not TOO far apart (otherwise they are no problem). These settings configure what lm-profiler considers &quot;at least some time apart&quot; and &quot;too far apart&quot;, respectively, in seconds.  </dd> 
<dt><b>RECOMMEND_DEFAULT_SERVICES</b></dt> 
 
<dt><b>DEFAULT_SERVICES</b></dt> 
<dd>If <b>RECOMMEND_DEFAULT_SERVICES</b> is set to 1 (enabled), then lm-profiler will always suggest turning off the services listed in <b>DEFAULT_SERVICES</b> (separated by spaces).  </dd> 
<dt><b>IGNORE_PROGRAMS</b></dt> 
<dd>Programs listed in this option, separated by spaces, will be ignored for disk activity profiling. The default settings (which can be referenced as <b>$DEF_IGNORE_PROGRAMS</b>) include common utility programs and all programs used by lm-profiler itself.  </dd> 
<dt><b>RECOMMEND_NETWORK_SERVICES</b></dt> 
<dd>When this option is enabled (value 1), lm-profiler will detect any services that are listening on network ports, and it will suggest that you disable them.  </dd> 
<dt><b>IGNORE_NETWORK_SERVICES</b></dt> 
<dd>Services listed in this configuration option (separated by spaces) are not suggested as a network service by lm-profiler. The default values can be accessed as <b>$DEF_IGNORE_NETWORK_SERVICES</b>.   </dd>
</dl> <h2>SEE ALSO</h2>
<p>lm-profiler(8).</p>
<p>laptop_mode(8).</p>
<p>laptop-mode.conf(8).</p> <h2>AUTHOR</h2>
<p>This manual page was written by Bart Samwel (bart@samwel.tk). Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 2 any later version published by the Free Software Foundation.</p>
