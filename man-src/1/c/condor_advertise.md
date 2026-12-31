---

title: "condor_advertise(1)"
name: "condor_advertise"
section: "1"
letter: "c"
url: "/docs/linux/man/1-condor_advertise/"
description: "Send a ClassAd to the condor_collector daemon"
---

<p>condor_advertise – HTCondor Manual</p>
<p>Send a ClassAd to the <i>condor_collector</i> daemon</p>
 <h2>SYNOPSIS</h2>
<p>condor_advertise [-help | -version ]</p><p>condor_advertise [-pool centralmanagerhostname[:portname]] [-debug ] [-tcp ] [-udp ] [-multiple ] [update-command [classad-filename]]</p><h2>DESCRIPTION</h2>
<p><i>condor_advertise</i> sends one or more ClassAds to the <i>condor_collector</i> daemon on the central manager machine. The optional argument <i>update-command</i> says what daemon type's ClassAd is to be updated; if it is absent, it assumed to be the update command corresponding to the type of the (first) ClassAd. The optional argument <i>classad-filename</i> is the file from which the ClassAd(s) should be read. If <i>classad-filename</i> is omitted or is the dash character ('-'), then the ClassAd(s) are read from standard input. You must specify <i>update-command</i> if you do not want to read from standard input.</p>
<p>When <b>-multiple</b> is specified, multiple ClassAds may be published. Publishing many ClassAds in a single invocation of <i>condor_advertise</i> is more efficient than invoking <i>condor_advertise</i> once per ClassAd. The ClassAds are expected to be separated by one or more blank lines. When <b>-multiple</b> is not specified, blank lines are ignored (for backward compatibility). It is best not to rely on blank lines being ignored, as this may change in the future.</p>
<p>The <i>update-command</i> may be one of the following strings:</p> <p>UPDATE_STARTD_AD UPDATE_SCHEDD_AD UPDATE_MASTER_AD UPDATE_GATEWAY_AD UPDATE_CKPT_SRVR_AD UPDATE_NEGOTIATOR_AD UPDATE_HAD_AD UPDATE_AD_GENERIC UPDATE_SUBMITTOR_AD UPDATE_COLLECTOR_AD UPDATE_LICENSE_AD UPDATE_STORAGE_AD</p><p><i>condor_advertise</i> can also be used to invalidate and delete ClassAds currently held by the <i>condor_collector</i> daemon. In this case the <i>update-command</i> will be one of the following strings:</p> <p>INVALIDATE_STARTD_ADS INVALIDATE_SCHEDD_ADS INVALIDATE_MASTER_ADS INVALIDATE_GATEWAY_ADS INVALIDATE_CKPT_SRVR_ADS INVALIDATE_NEGOTIATOR_ADS INVALIDATE_HAD_ADS INVALIDATE_ADS_GENERIC INVALIDATE_SUBMITTOR_ADS INVALIDATE_COLLECTOR_ADS INVALIDATE_LICENSE_ADS INVALIDATE_STORAGE_ADS</p><p>For any of these INVALIDATE commands, the ClassAd in the required file will look like the following:</p> 
<pre>MyType = &quot;Query&quot;
TargetType = &quot;Machine&quot;
Name = &quot;condor.example.com&quot;
Requirements = Name == &quot;condor.example.com&quot;
</pre>
<p>The definition for MyType &lt;href=&quot;../classad-attributes/machine-classad-attributes.html#MyType&quot;&gt; is always <b>Query</b>. TargetType &lt;href=&quot;../classad-attributes/machine-classad-attributes.html#TargetType&quot;&gt; is set to the MyType &lt;href=&quot;../classad-attributes/machine-classad-attributes.html#MyType&quot;&gt; of the ad to be deleted. This MyType &lt;href=&quot;../classad-attributes/machine-classad-attributes.html#MyType&quot;&gt; is <b>DaemonMaster</b> for the <i>condor_master</i> ClassAd, <b>Machine</b> for the <i>condor_startd</i> ClassAd, <b>Scheduler</b> for the <i>condor_schedd</i> ClassAd, and <b>Negotiator</b> for the <i>condor_negotiator</i> ClassAd.</p>
<p><b>Requirements</b> is an expression evaluated within the context of ads of TargetType &lt;href=&quot;../classad-attributes/machine-classad-attributes.html#TargetType&quot;&gt;. When <b>Requirements</b> evaluates to <b>True</b>, the matching ad is invalidated. A full example is given below.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-help</b></dt> 
<dd>Display usage information</dd> 
<dt><b>-version</b></dt> 
<dd>Display version information</dd> 
<dt><b>-debug</b></dt> 
<dd>Print debugging information as the command executes.</dd> 
<dt><b>-multiple</b></dt> 
<dd>Send more than one ClassAd, where the boundary between ClassAds is one or more blank lines.</dd> 
<dt><b>-pool</b> <i>centralmanagerhostname[:portname]</i></dt> 
<dd>Specify a pool by giving the central manager's host name and an optional port number. The default is the COLLECTOR_HOST &lt;href=&quot;../admin-manual/configuration/global.html#COLLECTOR_HOST&quot;&gt; specified in the configuration file.</dd> 
<dt><b>-tcp</b></dt> 
<dd>Use TCP for communication. Used by default if UPDATE_COLLECTOR_WITH_TCP &lt;href=&quot;../admin-manual/configuration/global.html#UPDATE_COLLECTOR_WITH_TCP&quot;&gt; is true.</dd> 
<dt><b>-udp</b></dt> 
<dd>Use UDP for communication.</dd>
</dl>
<h2>GENERAL REMARKS</h2>
<p>The job and machine ClassAds are regularly updated. Therefore, the result of <i>condor_advertise</i> is likely to be overwritten in a very short time. It is unlikely that either HTCondor users (those who submit jobs) or administrators will ever have a use for this command. If it is desired to update or set a ClassAd attribute, the <i>condor_config_val</i> command is the proper command to use.</p>
<p>Attributes are defined in Appendix A of the HTCondor manual.</p>
<p>For those administrators who do need <i>condor_advertise</i>, the following attributes may be included:</p> <p><b>DaemonStartTime</b> <b>UpdateSequenceNumber</b></p><p>If both of the above are included, the <i>condor_collector</i> will automatically include the following attributes:</p> <p><b>UpdatesTotal</b> <b>UpdatesLost</b> UpdatesSequenced &lt;href=&quot;../classad-attributes/classad-attributes-added-by-collector.html#UpdatesSequenced&quot;&gt; UpdatesHistory &lt;href=&quot;../classad-attributes/classad-attributes-added-by-collector.html#UpdatesHistory&quot;&gt;</p>
<p>Affected by COLLECTOR_DAEMON_HISTORY_SIZE &lt;href=&quot;../admin-manual/configuration/collector.html#COLLECTOR_DAEMON_HISTORY_SIZE&quot;&gt;.</p><h2>EXAMPLES</h2>
<p>Assume that a machine called condor.example.com is turned off, yet its <i>condor_startd</i> ClassAd does not expire for another 20 minutes. To avoid this machine being matched, an administrator chooses to delete the machine's <i>condor_startd</i> ClassAd. Create a file (called <b>remove_file</b> in this example) with the three required attributes:</p> 
<pre>MyType = &quot;Query&quot;
TargetType = &quot;Machine&quot;
Name = &quot;condor.example.com&quot;
Requirements = Name == &quot;condor.example.com&quot;
</pre>
<p>This file is used with the command:</p> 
<pre>$ condor_advertise INVALIDATE_STARTD_ADS remove_file
</pre>
<h2>EXIT STATUS</h2>
<p><i>condor_advertise</i> will exit with a status value of 0 (zero) upon success, and it will exit with the value 1 (one) upon failure. Success means that all ClassAds were successfully sent to all <i>condor_collector</i> daemons. When there are multiple ClassAds or multiple <i>condor_collector</i> daemons, it is possible that some but not all publications succeed; in this case, the exit status is 1, indicating failure.</p> <h2>Author</h2>
<p>HTCondor Team</p> <h2>Copyright</h2>
<p>1990-2026, Center for High Throughput Computing, Computer Sciences Department, University of Wisconsin-Madison, Madison, WI, US. Licensed under the Apache License, Version 2.0.</p>
