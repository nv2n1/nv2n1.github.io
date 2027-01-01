---
title: "and.conf(5)"
name: "and-conf"
section: "5"
letter: "a"
url: "/docs/linux/man/5-and-conf/"
description: "/etc/and.conf – general configuration parameters for the auto nice daemon."
---

<p>/etc/and.conf – general configuration parameters for the auto nice daemon.</p>

 <h2>VERSION</h2>
<p>This manual page documents and.conf for <b>and</b> version 1.2.2.</p>

 <h2>DESCRIPTION</h2>
<p>This is the general configuration file for <b>and.</b> It stores settings like the default nice level, the renice intervals, the three stages of renicing, and the affinity of the priority database, i.e. the weight of (user, group, command) when resolving nice levels from the database. These settings are described below.</p>
<p>Comments start with a # in the <b>first column.</b> Empty lines are ignored. Unlike with other configuration files, lines <b>cannot be concatenated</b> with a backslash. Furthermore, this file is <b>case sensitive.</b></p>
<p><b>and</b> allows for host-specific sections in the configuration file. These work as lines of the form <i>on somehost</i> and work as follows: the parser determines if the host name (as returned by gethostname) matches the extended regular expression that follows the <i>on</i> keyword. If it does, it just keeps processing the file as if nothing had happened. If it does not match, however, everything up to the next <i>on</i> keyword is skipped. So if you want to end a host-specific section, you must write <i>on .*</i> (which matches all hosts) to switch back to normal.</p>
<p>Don't forget to <b>kill -HUP</b> the auto nice daemon to enable the changes.</p>

 <h2>SETTINGS</h2>
<dl> 
<dt><b>defaultnice</b></dt> 
<dd>The default nice level. A number between 0 and 19. Jobs for which no entry can be found in <i>/etc/and.priorities</i> are reniced to this level, regardless of the CPU time they've used so far. If you prefer to renice unknown jobs gradually, you can do so by supplying three asterisks as (user, group, command) tuple in <i>/etc/and.priorities.</i> The default nice level is <i>0</i>  </dd> 
<dt><b>interval</b></dt> 
<dd>The default interval between nice checks of the auto nice daemon, in seconds. This value can be overridden by the <i>-i</i> command-line option of <b>and.</b> The default interval is <i>60</i> seconds.  </dd> 
<dt><b>lv1time</b></dt> 
 
<dt><b>lv2time</b></dt> 
 
<dt><b>lv3time</b></dt> 
<dd>Ranges for the nice levels. Jobs with less than lv1time seconds CPU time are not reniced; jobs between lv1time and lv2time seconds are reniced to the first level in an.priorities; jobs between lv2time and lv3time seconds to the second level; jobs with more than lv3time seconds are reniced to the third level. Defaults are <i>120</i> , <i>1200</i> , and <i>3600</i> seconds.  </dd> 
<dt><b>minuid, mingid</b></dt> 
<dd>Minimum user id and group id to be considered for renicing. Processes whose user id is below <i>minuid</i> are left alone, as are processes with a group id of below <i>mingid.</i> (Note that even if you set minuid to zero, root processes are left alone.)  </dd> 
<dt><b>affinity</b></dt> 
<dd>Strategy for picking the right priority entry for a user/group/job triple. The strategy is a permutation of &quot;cgu&quot;, &quot;c&quot;ommand, &quot;g&quot;roup, &quot;u&quot;ser. The order specifies the affinity of the priority lookup method. Suppose you have an entry for all jobs of user <i>foo,</i> another entry for all jobs of group <i>bar,</i> and yet another entry for the command <i>baz.</i> Furthermore suppose user <i>foo</i> (who happens to belong to group <i>bar</i> ) starts a job named <i>baz</i> -- which entry should be chosen? This is what the affinity setting means, for example &quot;cug&quot; means an exact match of the command has priority over both an exact match of the user and the group. The default affinity is &quot;cug&quot;, which is probably sensible for most cases, since it's the job which takes up CPU time, not the user or group ID.   </dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt><b>Default Configuration</b></dt> 
<dd># This is the default configuration: <br/> defaultnice 0 <br/> interval 60 <br/> lv1time 300 <br/> lv2time 1800 <br/> lv3time 3600 <br/> affinity cug <br/> minuid 0 <br/> mingid 0  </dd> 
<dt><b>Default Configuration, with terminals</b></dt> 
<dd># Normal default configuration for all <br/> defaultnice 0 <br/> interval 60 <br/> lv1time 300 <br/> lv2time 1800 <br/> lv3time 3600 <br/> # Hosts foo, bar, baz are terminals and must <br/> # be more responsive, so earlier renice. <br/> on (foo|bar) <br/> lv1time 120 <br/> lv2time 600 <br/> lv3time 1200 <br/> on .* <br/> # This is for all hosts again <br/> affinity cug  </dd> 
<dt><b>Group-specific Hosts</b></dt> 
<dd>defaultnice 0 <br/> interval 60 <br/> lv1time 300 <br/> lv2time 1800 <br/> lv3time 3600 <br/> # Normal affinity for all hosts. <br/> affinity cug <br/> # Hosts bar, baz belong to group foo, which <br/> # is privileged on these hosts, so override <br/> # affinity. (Note regexp!) <br/> on ba[rz] <br/> affinity guc <br/> on .* <br/> minuid 500 <br/> mingid 100   </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><b>/etc/and.conf</b></dt> 
<dd>General configuration file. Stores default nice level, default interval, the &quot;time zones&quot; and the database lookup affinity. This is what this manual page is about.   </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-and/">and</a></b>(8), <b>and.priorities</b>(5), <b><a href="/docs/linux/man/1-kill/">kill</a></b>(1), <b><a href="/docs/linux/man/7-regex/">regex</a></b>(7), <b>renice</b>(8)</p>

 <h2>INTERNET</h2>
<p><b>http://and.sourceforge.net/</b></p>

 <h2>AUTHOR</h2>
<p>The auto nice daemon and this manual page were written by Patrick Schemitz &lt;schemitz@users.sourceforge.net&gt;</p>
