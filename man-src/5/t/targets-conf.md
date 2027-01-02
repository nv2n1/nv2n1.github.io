---
title: "targets.conf(5)"
name: "targets-conf"
section: "5"
letter: "t"
url: "/docs/linux/man/5-targets-conf/"
description: "targets.conf – Linux SCSI Target Configuration File"
---

<p>targets.conf – Linux SCSI Target Configuration File</p> <h2>DESCRIPTION</h2>
<p>tgt-admin uses /etc/tgt/targets.conf to initialize tgtd configuration, by default. Its layout uses a HTML-like structure, with a hierarchy of nested tags to define targets and LUNs.</p> <h2>CONFIGURATION FILE SYNTAX</h2>
<p>Global directives configure options that are global to tgtd's configuration, as well as defining exported targets, via target sections.</p>
<p>Target sections contain directives specific to one target device. They define each target's exported LUNs via &quot;backing-store&quot; and &quot;direct-store&quot; directives, as well as other target-wide options.</p>
<p>LUN directives (&quot;backing-store&quot; and &quot;direct-store&quot;) may contain options specific to a single exported logical unit.</p> <h2>GLOBAL DIRECTIVES</h2>
<p>With the exception of target directives, each of these should occur at most once.</p>
<p><b>&lt;target &lt;IQN&gt;&gt;</b></p>
<p>Defines a the start of a target definition. IQN is an ISCSI Qualified Name such as &quot;iqn.2001-04.com.example:storage1&quot;.</p><p>Within this block should be target-level directives, as documented below.</p>
<p>The target definition ends with &quot;&lt;/target&gt;&quot;</p> <p><b>default-driver &lt;lld&gt;</b></p>
<p>Instead of specifying a driver type for each target, default-driver defines a default low-level driver for all exported targets. It may be overriden on a per-target basis. Valid lld values are &quot;iscsi&quot; or &quot;iser&quot;. Since iscsi is assumed if this directive is not present, it is only generally needed if iser is the desired default.</p>
<p><b>include &lt;path&gt;</b></p>
<p>Include the configuration from another configuration file. Wildcards are allowed, so an example like &quot;include /etc/tgt/xen/*.conf&quot; is allowed.</p>
<p><b>ignore-errors yes</b></p>
<p>Errors from tgtadm will be ignored. Default is no.</p>
<p><b>control-port &lt;port&gt;</b></p>
<p>Define a different local socket key for communicating with tgtd. Defaults to 0. This is only generally useful if multiple instances of tgtd are in use.</p>
<p><b>iSNSServerIP &lt;addr&gt;</b></p>
<p>Define the address of the iSNS server in IPv4 dotted-quad address format. Required when using iSNS, otherwise ignored.</p>
<p><b>iSNSAccessControl &lt;value&gt;</b></p>
<p>Set iSNS access control. Valid values are &quot;On&quot; or &quot;Off&quot;. Required when using iSNS, otherwise ignored.</p>
<p><b>iSNSServerPort &lt;port&gt;</b></p>
<p>Set a different iSNS server port. Default is 3205. Optional when using iSNS, otherwise ignored.</p>
<p><b>iSNS On</b></p>
<p>Enable iSNS. Only valid value is &quot;On&quot;. Default is off.</p>
<p><b>incomingdiscoveryuser &lt;user&gt; &lt;userpassword&gt;</b></p>
<p>Define iscsi incoming discovery authentication setting. If no value is given, no authentication is performed.</p>
<p><b>outgoingdiscoveryuser &lt;user&gt; &lt;userpassword&gt;</b></p>
<p>Define iscsi outgoing discovery authentication setting. If no value is given, no authentication is performed.</p> <h2>TARGET-LEVEL DIRECTIVES</h2>
<p>Each target may export multiple block devices, or logical units (LUNs). For the purposes of LUN numbering, backing-store directives are processed before direct-store directives.</p>
<p><b>backing-store &lt;path&gt;</b></p>
<p>Defines a logical unit (LUN) exported by the target. This may specify either a regular file, or a block device.</p>
<p><b>direct-store &lt;path&gt;</b></p>
<p>Defines a direct mapped logical unit (LUN) with the same properties as the physical device (such as VENDOR_ID, SERIAL_NUM, etc.)</p>
<p><b>driver &lt;lld&gt;</b></p>
<p>Define the low-level driver to use for this target, either &quot;iscsi&quot; or &quot;iser&quot; (without quotes). This overrides the &quot;default-driver&quot; global directive.</p>
<p><b>initiator-address &lt;addr&gt;</b></p>
<p>Allows connections only from the specified IP address. Defaults to ALL if no initiator-address directive is specified.</p>
<p><b>initiator-name &lt;addr&gt;</b></p>
<p>Allows connections only from the specified initiator name.</p>
<p><b>incominguser &lt;user&gt; &lt;userpassword&gt;</b></p>
<p>Define iscsi incoming authentication setting. If no &quot;incominguser&quot; is specified, it is not used. This directive may be used multiple times per target.</p>
<p><b>outgoinguser &lt;user&gt; &lt;userpassword&gt;</b></p>
<p>Define iscsi outgoing authentication setting. If no &quot;outgoinguser&quot; is specified, it is not used. This directive may be used multiple times per target.</p>
<p><b>controller_tid &lt;val&gt;</b></p>
<p>Define the tid of the controller. Default is next available integer.</p> <h2>LUN-LEVEL DIRECTIVES</h2>
<p>All of these may be listed at the target level (and apply to all LUNs) or within an individual LUN's definition, if it is defined using the container-style, multi-line definition, rather than single-line definition format:</p>
 <pre>&lt;backing-store /dev/sdb1&gt;
  # LUN directives go here
&lt;/backing-store&gt;
&lt;direct-store /dev/sdb1&gt;
  # LUN directives go here
&lt;/direct-store&gt;
    </pre> <p>It is recommended to use either single-line or container-style LUN definitions within a target. Mixing styles can cause parser errors.</p>
<p><b>write-cache &lt;val&gt;</b></p>
<p>&quot;on&quot; or &quot;off&quot;, default on.</p>
<p><b>scsi_id &lt;val&gt;</b></p>

<p><b>scsi_sn &lt;val&gt;</b></p>

<p><b>vendor_id &lt;val&gt;</b></p>

<p><b>product_id &lt;val&gt;</b></p>

<p><b>product_rev &lt;val&gt;</b></p>

<p><b>sense_format &lt;val&gt;</b></p>

<p><b>removable &lt;val&gt;</b></p>

<p><b>path &lt;val&gt;</b></p>

<p><b>mode_page &lt;val&gt;</b></p>

<p><b>readonly &lt;val&gt;</b></p>

<p><b>device-type &lt;val&gt;</b></p>

<p><b>bs-type &lt;val&gt;</b></p>

<p><b>allow-in-use &lt;val&gt;</b></p>

<p><b>block-size &lt;val&gt;</b></p>
<p>Specify the block size for this LUN.</p>
<p><b>lbppbe &lt;val&gt;</b></p>
<p>Specify the Logical blocks per physical block exponent. By default TGTD will set the lbppbe to automatically match the underlying filesystem. Use this parameter to override that setting.</p><p>This is an internal option that should not be set directly.</p> <p><b>la_lba &lt;val&gt;</b></p>
<p>Specify the lowest aligned logical block address. This is an internal option that should not be set directly.</p>
<p><b>optimal_xfer_gran &lt;val&gt;</b></p>
<p>Specify the optimal transfer granularity, to be reflected in the Block Limits VPD. This is an internal option that should not be set directly.</p>
<p><b>optimal_xfer_len &lt;val&gt;</b></p>
<p>Specify the optimal transfer length, to be reflected in the Block Limits VPD. This is an internal option that should not be set directly.</p>
<p><b>params &lt;vals&gt;</b></p>
<p>Pass additional parameters to tgtadm.</p> <h2>CONFIGURATION FILE EXAMPLE</h2> <pre>Example configuration file:
&lt;target iqn.2007-04.com.example:san.monitoring&gt;
  backing-store /dev/san/monitoring
  # if no &quot;incominguser&quot; is specified, it is not used
  incominguser backup secretpass12
  # defaults to ALL if no &quot;initiator-address&quot; is specified
  initiator-address 192.168.1.2
&lt;/target&gt;
&lt;target iqn.2007-02.com.example:san.xen1&gt;
  backing-store /dev/san/xen1-disk1 # LUN1
  direct-store /dev/san/xen1-disk2  # LUN2
  initiator-address 192.168.1.2     # Allowed IP
  initiator-address 192.168.5.6     # Allowed IP
  incominguser user1 secretpass12
  incominguser user2 secretpass23
  outgoinguser userA secretpassA
&lt;/target&gt;
&lt;target iqn.2007-02.com.example:san.xen2&gt;
  backing-store /dev/san/xen2
&lt;/target&gt;
&lt;target iqn.2007-06.com.example:san.vmware1&gt;
  backing-store /dev/san/vmware1
&lt;/target&gt;
	</pre> <h2>FILES</h2>
<p><b>/etc/tgt/targets.conf</b></p>
<p>Configuration file for tgt-admin.</p>
<p><b>/usr/share/doc/tgt/examples/targets.conf.example</b></p>
<p>Example configuration file for tgt-admin.</p> <h2>SEE ALSO</h2>
<p>tgtd(8), tgtadm(8), tgtimg(8), tgt-setup-lun(8). <b>https://github.com/fujita/tgt</b></p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;stgt@vger.kernel.org&gt;</p>
