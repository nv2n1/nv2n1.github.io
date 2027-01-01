---
title: "gfs2_lockcapture(8)"
name: "gfs2_lockcapture"
section: "8"
letter: "g"
url: "/docs/linux/man/8-gfs2_lockcapture/"
description: "gfs2_lockcapture – capture locking information from GFS2 file systems and DLM."
---

<p>gfs2_lockcapture – capture locking information from GFS2 file systems and DLM.</p>
 <h2>SYNOPSIS</h2>
<p>gfs2_lockcapture [-dqyP] [-o output directory] [-r number of runs] [-s seconds to sleep] [-n name of GFS2 file system]</p><p>gfs2_lockcapture [-dqyi]</p><h2>DESCRIPTION</h2>
<p><i>gfs2_lockcapture</i> is used to capture the GFS2 lockdump data and corresponding DLM data for GFS2 file systems. The number of captures and their frequency can be configured. By default all of the mounted GFS2 file systems will have their data collected unless GFS2 file systems are specified.</p>
<p>Please note that sysrq -t (thread) and -m (memory) dumps and the pid directories in /proc are collected unless they are disabled with the -P option.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Prints out a short usage message and exits.</dd> 
<dt><b>-d, --debug</b></dt> 
<dd>Enables debug logging.</dd> 
<dt><b>-q, --quiet</b></dt> 
<dd>Disables logging to console.</dd> 
<dt><b>-y, --no_ask</b></dt> 
<dd>Disables all questions and assumes yes.</dd> 
<dt><b>-i, --info</b></dt> 
<dd>Prints information about the mounted GFS2 file systems.</dd> 
<dt><b>-P, --disable_process_gather</b></dt> 
<dd>The gathering of process information will be disabled.</dd> 
<dt><b>-o </b><i>&lt;output directory&gt;, </i><b>--path_to_output_dir</b>=<i>&lt;output directory&gt;</i></dt> 
<dd>The directory where all the collect data will be stored.</dd> 
<dt><b>-r </b><i>&lt;number of runs&gt;, </i><b>--num_of_runs</b>=<i>&lt;number of runs&gt;</i></dt> 
<dd>The number of runs capturing the lockdump data. The default is 3 runs.</dd> 
<dt><b>-s </b><i>&lt;seconds to sleep&gt;, </i><b>--seconds_sleep</b>=<i>&lt;seconds to sleep&gt;</i></dt> 
<dd>The number of seconds to sleep between runs of capturing the lockdump data. The default is 120 seconds.</dd> 
<dt><b>-n </b><i>&lt;name of GFS2 filesystem&gt;, </i><b>--fs_name</b>=<i>&lt;name of GFS2 filesystem&gt;</i></dt> 
<dd>The name of the GFS2 filesystem(s) that will have their lockdump data captured. By default, all mounted GFS2 file systems will have their data captured.</dd>
</dl> <h2>NOTES</h2>
<p>The output of the following commands will be captured:</p>
<ul> <li>uname -a</li> <li>uptime</li> <li>ps h -AL -o &quot;tid,s,cmd&quot;</li> <li>df -h</li> <li>lsof</li> <li>mount -l</li> <li>dlm_tool ls</li> <li>dlm_tool lockdebug -v -s -w &lt;lockspace name&gt;</li> <li>echo &quot;t&quot; &gt; /proc/sysrq-trigger (If /proc/1/stack does not exist)</li> <li>echo &quot;m&quot; &gt; /proc/sysrq-trigger (If /proc/1/stack does not exist)  </li>
</ul> <h2>AUTHOR</h2>
<pre>Shane Bradley &lt;sbradley@fedoraproject.org&gt;</pre> <h2>FILES</h2>
<p><i>/proc/mounts</i> <br/> <i>/proc/slabinfo</i> <br/> <i>/sys/kernel/config/dlm/cluster/lkbtbl_size</i> <br/> <i>/sys/kernel/config/dlm/cluster/dirtbl_size</i> <br/> <i>/sys/kernel/config/dlm/cluster/rsbtbl_size</i> <br/> <i>/sys/kernel/debug/gfs2/</i> <br/> <i>/sys/kernel/debug/dlm/</i> <br/> <i>/proc/&lt;int&gt;/</i> (If /proc/1/stack does exists) <br/> <i>/var/log/messages</i> <br/> <i>/var/log/cluster/</i></p>
