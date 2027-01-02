---
title: "gb-storage-tool(1)"
name: "gb-storage-tool"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gb-storage-tool/"
description: "gb-storage-tool – Manage guerillabackup backup data storages"
---

<p>gb-storage-tool – Manage guerillabackup backup data storages</p> <h2>SYNOPSIS</h2>
<pre><code>gb-storage-tool --Config file --DryRun</code></pre><h2>DESCRIPTION</h2>
<p>This is the manual page for the <b>gb-storage-tool</b> command. The tool is used to perform operations on backup file storage locations as used by <b>gb-backup-generator</b> or <b>gb-transfer-service</b> to store backup data.</p>
<p>Currently the tool supports checking storage file naming to identify incomplete backups due to aborts during backup generation or transfer e.g. by reboots or crashes. To ignore files for a reason, e.g. notes, add entries to the status file, e.g.</p>
<p>For all files defining valid backup data elements, configurable policies are applied. See POLICIES section below for supported policies.</p> <h2>OPTIONS</h2>
<p><b>--Config </b><b></b><i>file</i></p>
<p>This optional parameter specifies an alternative configuration file instead of /etc/guerillabackup/storage-tool-config.json.</p>
<p><b>--DryRun</b></p>
<p>This optional parameter will make gb-storage-tool perform policy checks only but will not modify the storage, e.g. by deleting files flagged for deletion by a retention policy.</p> <h2>POLICIES</h2>
<p>gb-storage-tool can apply multiple policies to each backup data source but it is only possible to have one policy of a given type (see policy types below). Which policies to apply is defined by the gb-storage-tool configuration file &quot;Policies&quot; parameter. A regular expression is used to select which sources policies should be applied to with the first matching expression taking precedence. For each regular expression a list of polices with parameters is defined. See /data/etc/storage-tool-config.json.template for examples.</p>
<p>To ease policy selection in large setups, policy inheritance can be used. A included configuration (see &quot;Include&quot; configuration parameter) may also define policies, which can extend or override the policies from the parent configuration(s) but also policies defined just earlier in the same configuration. The overriding policy definition has to have a higher priority, otherwise it will be ignored. To disable policy inheritance a subconfiguration may set the &quot;Inherit&quot; configuration parameter to false (default is true). This will also prevent any policies defined earlier in the very same configuration to be ignored. Thus to disable inheritance for all sources in a configuration, the first entry in the policy list should match all sources (.*) and disable inheritance.</p>
<p>Each policy defined in the gb-storage-tool configuration file may also keep policy status information in the status file. The status data is usually updated as the policy is applied unless there is a significant policy violation. That will require the user either to fix the root cause of the violation (e.g. backup data was found to be missing) or the user may update the status to ignore the violation. The later cannot be done interactively via gb-storage-tool yet, one has to adjust the storage status configuration manually. Therefore the user has to create or update the status configuration with the the backup element name (the filename relative to the data directory without any suffix) as key and the status information for the policy as described below (and sometimes given as hint on the console too).</p>
<p>gb-storage-tool supports following policies:</p>
<p><b>Interval:</b></p>
<p>Verify that all sources generate backups at expected rates and all backups were transferred successfully. Thus this policy eases spotting of system failures in the backup system. An example policy configuration is:</p> <pre>...
  &quot;Policies&quot;: [
    {
      &quot;Sources&quot;: &quot;^(.*/)?root$&quot;,
      &quot;Inherit&quot;: false,
      &quot;List&quot;: [
        {
          &quot;Name&quot;: &quot;Interval&quot;,
          &quot;Priority&quot;: 100,
          &quot;FullMin&quot;: &quot;6d20H&quot;,
          &quot;FullMax&quot;: &quot;6d28H&quot;,
          &quot;IncMin&quot;: &quot;20H&quot;,
          &quot;IncMax&quot;: &quot;28H&quot;
        }, {
...</pre> <p>This configuration specifies that to all backups from source with name &quot;root&quot; (the default backup created by the <b>gb-backup-generator</b>) an Interval policy shall be applied. The policy will expect full backups every 7 days +- 4 hours and incremental backups each day +- 4 hours.</p>
<p>When policy validation fails for a given source, the policy configuration may be adjusted but also the violation may be ignored by updating the check status. Thus the validation error will not be reported any more in the next run. The status data in that case may look like:</p>
 <pre>...
  &quot;20200102000000-root-full&quot;: {
    &quot;Interval&quot;: {
      &quot;Ignore&quot;: &quot;both&quot;
    }
  },
...</pre> <p>This status indicates, that the both interval checks for the interval from the previous full and incremental backup to the backup named above should be disabled. Do disable only one type of checks, the &quot;full&quot; or &quot;inc&quot; type keyword is used instead of &quot;both&quot;.</p>
<p>While above is fine to ignore singular policy violations, also the policy itself may be adjusted. This is useful when e.g. the backup generation intervals where changed at the source. The status data in that case could look like:</p>
 <pre>...
  &quot;20200102000000-root-full&quot;: {
    &quot;Interval&quot;: {
      &quot;Config&quot;: {
        &quot;FullMax&quot;: &quot;29d28H&quot;,
        &quot;FullMin&quot;: &quot;29d20H&quot;,
        &quot;IncMax&quot;: &quot;6d28H&quot;,
        &quot;IncMin&quot;: &quot;6d20H&quot;
      }
    }
  },
...</pre> <p><b>LevelRetention:</b></p>
<p>This defines a retention policy defined by retention levels, e.g. on first level keep each backup for 30 days, next level keep 12 weekly backups, on the next level keep 12 monthly backups, then 12 every three month and from that on only yearly ones.</p> <pre>...
  &quot;Policies&quot;: [
    {
      &quot;Sources&quot;: &quot;^(.*/)?root$&quot;,
      &quot;List&quot;: [
        {
          &quot;Name&quot;: &quot;LevelRetention&quot;,
          &quot;Levels&quot;: [
# Keep weekly backups for 30 days, including incremental backups.
            {
              &quot;KeepCount&quot;: 30,
              &quot;Interval&quot;: &quot;day&quot;,
              &quot;TimeRef&quot;: &quot;latest&quot;,
              &quot;KeepInc&quot;: true
            },
# Keep weekly backups for 3 month, approx. 13 backups.
            {
              &quot;KeepCount&quot;: 13,
              &quot;Interval&quot;: &quot;day&quot;,
              &quot;AlignModulus&quot;: 7
            },
...
            {
              &quot;KeepCount&quot;: 12,
              &quot;Interval&quot;: &quot;month&quot;,
              &quot;AlignModulus&quot;: 3,
              &quot;AlignValue&quot;: 1
            },
...</pre> <p>This configuration defines, that on the finest level, backups for 30 days should be kept counting from the most recent on (&quot;TimeRef&quot;: &quot;latest&quot;), including incremental backups (&quot;KeepInc&quot;: true). Thus for machines not producing backups any more, the most recent ones are kept unconditionally.</p>
<p>On the next level, 13 weekly backups are kept, while may overlap with backups already kept due to the first level configuration from above. But here only full backups will be kept, that were generated after every 7th day due to &quot;AlignModulus&quot;, preferring the one generated on day 0.</p>
<p>At another level, only one backup is kept every three month, preferring the one from the month numbered 1, 4, 7, 10 due to &quot;AlignModulus&quot; and &quot;AlignValue&quot;. Hence the first backup in January, April, ... should be kept.</p> <p><b>Size:</b></p>
<p>This policy checks that backup data sizes are as expected as size changes may indicate problems, e.g. a size increase due to archives, database dumps, local file backups ... forgotten by the administrator (thus wasting backup space but sometimes also causing security issues due to lack of as strict access permissions on those files compared to their source), size increase due to rampant processes filling up database tables or log files in retry loops (also monitoring should catch that), core dumps accumulating, ...</p><p>A &quot;Size&quot; policy can be defined for both full and incremental backups. For each backup type, the accepted size range can be defined by absolute or relative values. Without providing an expected size, the size of the first backup of that type seen is used. Therefore for servers without accumulating data, following policy could be defined:</p>
 <pre>...
  &quot;Policies&quot;: [
    {
      &quot;Sources&quot;: &quot;^(.*/)?root$&quot;,
      &quot;List&quot;: [
        {
          &quot;Name&quot;: &quot;Size&quot;,
          &quot;Priority&quot;: 0,
          &quot;FullSizeMinRel&quot;: 0.9,
          &quot;FullSizeMaxRel&quot;: 1.1,
          &quot;IncSizeMin&quot;: 100000,
          &quot;IncSizeMaxRel&quot;: 10.0
        }, {
...</pre> <p>This configuration will check sizes of &quot;root&quot; backups using the first full and incremental size as reference. Full backups may vary in size between 90% and 110% while incremental backups have to be at least 100kb large but may vary 10-fold in size. All supported policy parameters are:</p>
<p><b>FullSizeExpect </b><b></b><i>[size (int)]</i></p>
<p>Specify the expected full backup size. When missing the size of first full backup seen is used as default.</p>
<p><b>FullSizeMax </b><b></b><i>[size (int)]</i></p>
<p>Specify the absolute maximum backup size. You cannot use &quot;FullSizeMaxRel&quot; at the same time.</p>
<p><b>FullSizeMin </b><b></b><i>[size (int)]</i></p>
<p>Specify the absolute minimum backup size. You cannot use &quot;FullSizeMinRel&quot; at the same time.</p>
<p><b>IncSizeExpect, IncSizeMax, IncSizeMin </b><b></b><i>[size (int)]</i></p>
<p>Same as &quot;Full...&quot; parameters just for incremental backups. See above.</p>
<p><b>FullSizeMaxRel </b><b></b><i>[ratio (float)]</i></p>
<p>Specify the maximum backup size in relation to the expected size (see &quot;FullSizeExpect&quot;). You cannot use &quot;FullSizeMax&quot; at the same time.</p>
<p><b>FullSizeMinRel </b><b></b><i>[ratio (float)]</i></p>
<p>Specify the minimum backup size in relation to the expected size (see &quot;FullSizeExpect&quot;). You cannot use &quot;FullSizeMin&quot; at the same time.</p>
<p><b>IncSizeExpectRel </b><b></b><i>[ratio (float)]</i></p>
<p>Specify the expected incremental backup size in relation to the expected full backup size (see &quot;FullSizeExpect&quot;). You cannot use &quot;IncSizeExpect&quot; at the same time.</p>
<p><b>IncSizeMaxRel, IncSizeMinRel </b><b></b><i>[ratio (float)]</i></p>
<p>Same as &quot;Full...&quot; parameters just for incremental backups. See above.</p>
<p>When policy validation fails for a given source, the policy configuration may be adjusted but also the violation may be ignored by updating the check status. Thus the validation error will not be reported any more in the next run. The status data in that case may look like:</p>
 <pre>...
  &quot;20200102000000-root-full&quot;: {
    &quot;Size&quot;: {
      &quot;Ignore&quot;: true
    }
  },
...</pre> <p>While above is fine to ignore singular policy violations, also the policy itself may be adjusted. This is useful when e.g. the size of backups changed due to installing of new software or services. The updated policy configuration can then be attached to the first element it should apply to:</p>
 <pre>...
  &quot;20200102000000-root-full&quot;: {
    &quot;Size&quot;: {
      &quot;Config&quot;: {
        &quot;FullSizeExpect&quot;: 234567890,
        &quot;FullSizeMinRel&quot;: 0.9,
        &quot;FullSizeMaxRel&quot;: 1.1,
        &quot;IncSizeMin&quot;: 100000,
        &quot;IncSizeMaxRel&quot;: 10.0
      }
    }
  },
...</pre> <h2>FILES</h2>
<p>/etc/guerillabackup/storage-tool-config.json</p>
<p>The default configuration file for gb-storage-tool tool. Use storage-tool-config.json.template to create it. The template also contains the documentation for each available parameter. The most relevant parameters for <b>gb-storage-tool</b> are DataDir, Include and Status.</p>
<p>/var/lib/guerillabackup/state/storage-tool-status.json</p>
<p>This is the recommended location for the toplevel gb-storage-tool status file. The file has to contain valid JSON data but also comment lines starting with #. See POLICIES section above for description of policy specific status data.</p> <h2>BUGS</h2>
<p>For guerillabackup setups installed from packages, e.g. .deb or .rpm files usually installed via package management software, e.g. apt-get, aptitude, rpm, yast, please report bugs to the package maintainer.</p>
<p>For setups from unpackaged software trunk, please report at <b>https://github.com/halfdog/guerillabackup/issues</b>.</p> <h2>SEE ALSO</h2>
<p><b>gb-transfer-service</b>(1)</p> <h2>AUTHOR</h2>
<p><b>halfdog </b> &lt;me@halfdog.net&gt;</p>
<p>Wrote this manual page.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2022-2023 halfdog <br/>
</p>
<p>This manual page was written for guerillabackup system on Linux systems, e.g. Debian.</p>
<p>Permission is granted to copy, distribute and/or modify this document under the terms of the Lesser GNU General Public License, Version 3.</p>
<p>On Debian systems, the complete text of the Lesser GNU General Public License can be found in /usr/share/common-licenses/LGPL-3.</p>
