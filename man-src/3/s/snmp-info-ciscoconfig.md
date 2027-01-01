---
title: "SNMP::Info::CiscoConfig(3)"
name: "snmp-info-ciscoconfig"
section: "3"
letter: "s"
url: "/docs/linux/man/3-snmp-info-ciscoconfig/"
description: "SNMP::Info::CiscoConfig – SNMP Interface to Cisco Configuration Files"
---

<p>SNMP::Info::CiscoConfig – SNMP Interface to Cisco Configuration Files</p> <h2>AUTHOR</h2>
<p>Justin Hunter, Eric Miller</p> <h2>SYNOPSIS</h2>
<pre><code>    my $ciscoconfig = new SNMP::Info(
                          AutoSpecify =&gt; 1,
                          Debug       =&gt; 1,
                          DestHost    =&gt; 'myswitch',
                          Community   =&gt; 'public',
                          Version     =&gt; 2
                        )
    or die "Can't connect to DestHost.\n";
    my $class = $ciscoconfig-&gt;class();
    print " Using device sub class : $class\n";</code></pre><h2>DESCRIPTION</h2>
<p>SNMP::Info::CiscoConfig is a subclass of SNMP::Info that provides an interface to <i>CISCO-CONFIG-COPY-MIB</i>, <i>CISCO-FLASH-MIB</i>, and <i>OLD-CISCO-SYS-MIB</i>. These MIBs facilitate the writing of configuration files.</p>
<p>Use or create a subclass of SNMP::Info that inherits this one. Do not use directly.</p> <h3>Inherited Classes</h3>
<p>None.</p> <h3>Required MIBs</h3>
<dl> 
<dt><i>CISCO-CONFIG-COPY-MIB</i></dt> 
 
<dt><i>CISCO-FLASH-MIB</i></dt> 
 
<dt><i>OLD-CISCO-SYS-MIB</i></dt> 

</dl> <h2>GLOBALS</h2>
<p>These are methods that return scalar value from SNMP</p>
<dl> 
<dt>$ciscoconfig-&gt;<b>old_write_mem()</b></dt> 
<dd>(&quot;writeMem&quot;)</dd> 
<dt>$ciscoconfig-&gt;<b>old_write_net()</b></dt> 
<dd>(&quot;writeNet&quot;)</dd>
</dl> <h2>TABLE METHODS</h2>
<p>These are methods that return tables of information in the form of a reference to a hash.</p> <h3>Config Copy Request Table (&quot;ccCopyTable&quot;)</h3>
<dl> 
<dt>$ciscoconfig-&gt;<b>config_protocol()</b></dt> 
<dd>(&quot;ccCopyProtocol&quot;)</dd> 
<dt>$ciscoconfig-&gt;<b>config_source_type()</b></dt> 
<dd>(&quot;ccCopySourceFileType&quot;)</dd> 
<dt>$ciscoconfig-&gt;<b>config_dest_type()</b></dt> 
<dd>(&quot;ccCopyDestFileType&quot;)</dd> 
<dt>$ciscoconfig-&gt;<b>config_server_addr()</b></dt> 
<dd>(&quot;ccCopyServerAddress&quot;)</dd> 
<dt>$ciscoconfig-&gt;<b>config_filename()</b></dt> 
<dd>(&quot;ccCopyFileName&quot;)</dd> 
<dt>$ciscoconfig-&gt;<b>config_username()</b></dt> 
<dd>(&quot;ccCopyUserName&quot;)</dd> 
<dt>$ciscoconfig-&gt;<b>config_password()</b></dt> 
<dd>(&quot;ccCopyUserPassword&quot;)</dd> 
<dt>$ciscoconfig-&gt;<b>config_notify_complete()</b></dt> 
<dd>(&quot;ccCopyNotificationOnCompletion&quot;)</dd> 
<dt>$ciscoconfig-&gt;<b>config_copy_state()</b></dt> 
<dd>(&quot;ccCopyState&quot;)</dd> 
<dt>$ciscoconfig-&gt;<b>config_copy_start_time()</b></dt> 
<dd>(&quot;ccCopyTimeStarted&quot;)</dd> 
<dt>$ciscoconfig-&gt;<b>config_copy_complete_time()</b></dt> 
<dd>(&quot;ccCopyTimeCompleted&quot;)</dd> 
<dt>$ciscoconfig-&gt;<b>config_fail_cause()</b></dt> 
<dd>(&quot;ccCopyFailCause&quot;)</dd> 
<dt>$ciscoconfig-&gt;<b>config_row_status()</b></dt> 
<dd>(&quot;ccCopyEntryRowStatus&quot;)</dd>
</dl> <h3>Flash Copy Table (&quot;ciscoFlashCopyTable&quot;)</h3>
<p>Table of Flash copy operation entries.</p>
<dl> 
<dt>$ciscoconfig-&gt;<b>flash_copy_cmd()</b></dt> 
<dd>(&quot;ciscoFlashCopyCommand&quot;)</dd> 
<dt>$ciscoconfig-&gt;<b>flash_copy_protocol()</b></dt> 
<dd>(&quot;ciscoFlashCopyProtocol&quot;)</dd> 
<dt>$ciscoconfig-&gt;<b>flash_copy_address()</b></dt> 
<dd>(&quot;ciscoFlashCopyServerAddress&quot;)</dd> 
<dt>$ciscoconfig-&gt;<b>flash_copy_source()</b></dt> 
<dd>(&quot;ciscoFlashCopySourceName&quot;)</dd> 
<dt>$ciscoconfig-&gt;<b>flash_copy_dest()</b></dt> 
<dd>(&quot;ciscoFlashCopyDestinationName&quot;)</dd> 
<dt>$ciscoconfig-&gt;<b>flash_copy_row_status()</b></dt> 
<dd>(&quot;ciscoFlashCopyEntryStatus&quot;)</dd>
</dl> <h2>SET METHODS</h2>
<p>These are methods that provide SNMP set functionality for overridden methods or provide a simpler interface to complex set operations. See &quot;SETTING DATA VIA SNMP&quot; in SNMP::Info for general information on set operations.</p>
<dl> 
<dt>$ciscoconfig-&gt;copy_run_tftp (tftpserver, tftpfilename )</dt> 
<dd>Store the running configuration on a TFTP server. Equivalent to the CLI commands &quot;copy running-config tftp&quot; or &quot;write net&quot;. <p>This method attempts to use newer &quot;copy running-config tftp&quot; procedure first and then the older &quot;write net&quot; procedure if that fails. The newer procedure is supported Cisco devices with the <i>CISCO-CONFIG-COPY-MIB</i> available, Cisco IOS software release 12.0 or on some devices as early as release 11.2P. The older procedure has been depreciated by Cisco and is utilized only to support devices running older code revisions.</p>  <pre> Example:
 $ciscoconfig-&gt;copy_run_tftp('1.2.3.4', 'myconfig')
    or die &quot;Couldn't save config. &quot;,$ciscoconfig-&gt;error(1);
    </pre> </dd> 
<dt>$ciscoconfig-&gt;<b>copy_run_start()</b></dt> 
<dd>Copy the running configuration to the start up configuration. Equivalent to the CLI command &quot;copy running-config startup-config&quot; or &quot;write mem&quot;. <p>This method attempts to use newer &quot;copy running-config startup-config&quot; procedure first and then the older &quot;write mem&quot; procedure if that fails. The newer procedure is supported Cisco devices with the <i>CISCO-CONFIG-COPY-MIB</i> available, Cisco IOS software release 12.0 or on some devices as early as release 11.2P. The older procedure has been depreciated by Cisco and is utilized only to support devices running older code revisions.</p>  <pre> Example:
 $ciscoconfig-&gt;copy_run_start()
    or die &quot;Couldn't save config. &quot;,$ciscoconfig-&gt;error(1);
    </pre> </dd>
</dl>
