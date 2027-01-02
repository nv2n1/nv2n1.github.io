---
title: "ql-hba-snapshot(8)"
name: "ql-hba-snapshot"
section: "8"
letter: "q"
url: "/docs/linux/man/8-ql-hba-snapshot/"
description: "ql-hba-snapshot – display specific information of the QLogic HBA."
---

<p>ql-hba-snapshot – display specific information of the QLogic HBA.</p> <h2>SYNOPSIS</h2>
<pre><code>ql-hba-snapshot &lt;Host number&gt; [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>FC HBA Snapshot Utility</p>
<p>This utility displays the details of the QLogic HBA attached to the system. It uses one of the two file systems for scanning: proc or sysfs.</p>
<p>&lt;Host number&gt; | &lt;-a/--all&gt; [optional]</p>
<dl> 
 
<dd>Provide the &lt;HOST NUMBER&gt; to display the detailed information of the HBA. With no option specified, general information of all hosts will be displayed. Ex. # /usr/sbin/ql-hba-snapshot &lt;Host Number&gt; # /usr/sbin/ql-hba-snapshot <b>--procfs</b> &lt;Host Number&gt; (For procfs)</dd>
</dl>
<p><b>-h</b>, <b>--help</b></p>
<dl> 
 
<dd>Prints the help message. Ex. # /usr/sbin/ql-hba-snapshot <b>--help</b></dd>
</dl>
<p><b>-hl</b>, <b>--hostlist</b></p>
<dl> 
 
<dd>This option displays the list of QLogic hosts (HBAs) connected to this system. The &lt;HOST NUMBER&gt; can be obtained by using following command Ex. # /usr/sbin/ql-hba-snapshot <b>--hostlist</b></dd>
</dl>
<p><b>-p</b>, <b>--parameters</b></p>
<dl> 
 
<dd>This option displays the command line parameters that can be passed to the QLogic HBA driver. Ex. # /usr/sbin/ql-hba-snapshot <b>--parameters</b> &lt;Host Number&gt;</dd>
</dl>
<p><b>-s</b>, <b>--statistics</b></p>
<dl> 
 
<dd>This option displays the statistical information for specified host. Stastics option is only supported in &quot;sysfs&quot; based scan. Ex. # /usr/sbin/ql-hba-snapshot <b>--statistics</b> &lt;Host number/--all&gt;</dd>
</dl>
<p><b>-proc</b>, <b>--procfs</b></p>
<dl> 
 
<dd>This options forces the the utility to scans information based on &quot;procfs&quot;, instead of default sysfs. Ex. # /usr/sbin/ql-hba-snapshot <b>--procfs</b> [Other valid option]</dd>
</dl>
<p><b>-v</b>, <b>--verbose</b></p>
<dl> 
 
<dd>This enables verbose display. The detailed information of LUNs will be displayed in addition to standard one. This option is only supported in sysfs. Ex. # /usr/sbin/ql-hba-snapshot <b>--verbose</b> &lt;Host number/-a&gt;</dd>
</dl> <h2>SEE ALSO</h2>
<p>ql-dynamic-tgt-lun-disc(8), ql-lun-state-online(8), ql-set-cmd-timeout(8)</p>
