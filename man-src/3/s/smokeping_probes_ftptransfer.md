---
title: "smokeping_probes_ftptransfer(3)"
name: "smokeping_probes_ftptransfer"
section: "3"
letter: "s"
url: "/docs/linux/man/3-smokeping_probes_ftptransfer/"
description: "Smokeping::probes::FTPtransfer – intrusive bandwidth probe"
---

<p>Smokeping::probes::FTPtransfer – intrusive bandwidth probe</p> <h2>OVERVIEW</h2>
<p>This probe send and retrieve files to or from an ftp server. It will plot the bandwidth it could use.</p> <h2>SYNOPSIS</h2>
<pre><code> *** Probes ***
 +FTPtransfer
 destfile = path/to/destinationfile.xxx
 forks = 5
 min_interval = 1
 mode = get # mandatory
 offset = 50%
 passwordfile = /some/place/secret
 srcfile = src/path/mybig.pdf # mandatory
 step = 300
 timeout = 15 # mandatory
 # The following variables can be overridden in each target section
 /^influx_.+/ = influx_location = In the basement
 localaddr = myhost-nat-if
 passive = yes
 password = test-password
 pings = 5
 port = 3255
 timeout = 10
 username = test-user
 # [...]
 *** Targets ***
 probe = FTPtransfer # if this should be the default probe
 # [...]
 + mytarget
 # probe = FTPtransfer # if the default probe is something else
 host = my.host
 /^influx_.+/ = influx_location = In the basement
 localaddr = myhost-nat-if
 passive = yes
 password = test-password
 pings = 5
 port = 3255
 timeout = 10
 username = test-user</code></pre><h2>DESCRIPTION</h2>
<p>The probe uses the Net::FTP perl client to run performance tests using an FTP server as a target. This probe is <b>intrusive</b> as it transfers real data. By using real data we get a fair shot at figuring out what a link is capable of when it comes to transferring actual files.</p>
<p>The password can be specified either (in order of precedence, with the latter overriding the former) in the probe-specific variable `password', in an external file or in the target-specific variable `password'. The location of this external file is given in the probe-specific variable `passwordfile'. See <b>Smokeping::probes::passwordchecker</b>(3pm) for the format of this file (summary: colon-separated triplets of the form `&lt;host&gt;:&lt;username&gt;:&lt;password&gt;')</p>
<p>The probe tries to be nice to the server and waits at least X seconds between starting filetransfers, where X is the value of the probe specific `min_interval' variable (1 by default).</p>
<p>Many variables can be specified either in the probe or in the target definition, the target-specific variable will override the prove-specific variable.</p>
<p>If your transfer takes a lot of time, you may want to make sure to set the <b>timeout</b> and <b>max_rtt</b> properly so that smokeping does not abort the transfers of limit the graph size.</p> <h2>VARIABLES</h2>
<p>Supported probe-specific variables:</p>
<dl> 
<dt>destfile</dt> 
<dd>Normally the destination filename is the same as the source filename (without the path). If you want keep files in different directories this may not work, and you have to specify destfile as well. <p>Example value: path/to/destinationfile.xxx</p> </dd> 
<dt>forks</dt> 
<dd>Run this many concurrent processes at maximum <p>Example value: 5</p> <p>Default value: 5</p> </dd> 
<dt>min_interval</dt> 
<dd>The minimum interval between each starting ftp sessions in seconds. <p>Default value: 1</p> </dd> 
<dt>mode</dt> 
<dd>The ftp probe can be in either put or get mode. If it is in put mode then it will send a file to the ftp server. In get mode it will retrieve a file from the ftp server. <p>Example value: get</p> <p>This setting is mandatory.</p> </dd> 
<dt>offset</dt> 
<dd>If you run many probes concurrently you may want to prevent them from hitting your network all at the same time. Using the probe-specific offset parameter you can change the point in time when each probe will be run. Offset is specified in % of total interval, or alternatively as 'random', and the offset from the 'General' section is used if nothing is specified here. Note that this does NOT influence the rrds itself, it is just a matter of when data acquisition is initiated. (This variable is only applicable if the variable 'concurrentprobes' is set in the 'General' section.) <p>Example value: 50%</p> </dd> 
<dt>passwordfile</dt> 
<dd>Location of the file containing usernames and passwords. <p>Example value: /some/place/secret</p> </dd> 
<dt>srcfile</dt> 
<dd>The name of the source file. If the probe is in <b>put</b> mode, this file has to be on the local machine, if the probe is in <b>get</b> mode then this file should sit in the remote ftp account. <p>Example value: src/path/mybig.pdf</p> <p>This setting is mandatory.</p> </dd> 
<dt>step</dt> 
<dd>Duration of the base interval that this probe should use, if different from the one specified in the 'Database' section. Note that the step in the RRD files is fixed when they are originally generated, and if you change the step parameter afterwards, you'll have to delete the old RRD files or somehow convert them. (This variable is only applicable if the variable 'concurrentprobes' is set in the 'General' section.) <p>Example value: 300</p> </dd> 
<dt>timeout</dt> 
<dd>The timeout is the maximum amount of time you will allow the probe to transfer the file. If the probe does not succeed to transfer in the time specified, it will get killed and a 'loss' will be logged. <p>Since FTPtransfer is an invasive probe you should make sure you do not load the link for more than a few seconds anyway. Smokeping currently has a hard limit of 180 seconds for any RTT.</p> <p>Example value: 15</p> <p>This setting is mandatory.</p> </dd>
</dl>
<p>Supported target-specific variables:</p>
<dl> 
<dt>/^influx_.+/</dt> 
<dd>This is a tag that will be sent to influxdb and has no impact on the probe measurement. The tag name will be sent without the &quot;influx_&quot; prefix, which will be replaced with &quot;tag_&quot; instead. Tags can be used for filtering. <p>Example value: influx_location = In the basement</p> </dd> 
<dt>localaddr</dt> 
<dd>The local address to be used when making connections <p>Example value: myhost-nat-if</p> </dd> 
<dt>passive</dt> 
<dd>Use passive FTP protocol <p>Example value: yes</p> </dd> 
<dt>password</dt> 
<dd>The password for the user, if not present in the password file. <p>Example value: test-password</p> </dd> 
<dt>pings</dt> 
<dd>How many pings should be sent to each target, if different from the global value specified in the Database section. Note that the number of pings in the RRD files is fixed when they are originally generated, and if you change this parameter afterwards, you'll have to delete the old RRD files or somehow convert them. <p>Example value: 5</p> </dd> 
<dt>port</dt> 
<dd>A non-standard FTP port to be used <p>Example value: 3255</p> </dd> 
<dt>timeout</dt> 
<dd>Timeout in seconds for the FTP transfer to complete. <p>Example value: 10</p> </dd> 
<dt>username</dt> 
<dd>The username to be tested. <p>Example value: test-user</p> </dd>
</dl> <h2>AUTHORS</h2>
<p>Tobias Oetiker &lt;tobi@oetiker.ch&gt; sponsored by Virtela</p> <h2>BUGS</h2>
<p>This probe has the capability for saturating your links, so don't use it unless you know what you are doing.</p>
<p>The FTPtransfer probe measures bandwidth, but we report the number of seconds it took to transfer the 'reference' file. This is because currently the notion of <i>Round Trip Time</i> is at the core of the application. It would take some re-engineering to split this out in plugins and thus make it configurable ...</p>
