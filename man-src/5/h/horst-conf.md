---
title: "horst.conf(5)"
name: "horst-conf"
section: "5"
letter: "h"
url: "/docs/linux/man/5-horst-conf/"
description: "horst.conf – configuration file for horst(8)"
---

<p>horst.conf – configuration file for <b>horst(8)</b></p> <h2>SYNOPSIS</h2>
<pre><code>/etc/horst.conf</code></pre><h2>DESCRIPTION</h2>
<p>The file <i>/etc/horst.conf</i> is the default configuration file. The configuration file consists of zero or more lines. Each line must be either <b>EMPTY</b>, <b>COMMENT</b> or <b>OPTION</b> and must end with a new line character ('\n', ASCII 0xa).</p>
<p><b>EMPTY</b> lines must have zero or more spaces (' ', ASCII 0x20).</p>
<p><b>COMMENT</b> lines must begin with a hash sign ('#', ASCII 0x23).</p>
<p><b>OPTION</b> lines must be in the following form:</p>

<p>option[=value]</p>
<p>Options and their acceptable values are described below in section <b>OPTIONS</b>.</p>
<p>Lines not matching the format described above will cause <b>horst</b> to exit with non-zero status.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>channel=CHANNEL_NUMBER</dt> 
<dd>Set the initial channel number to which <b>horst</b> tunes the radio at startup.  </dd> 
<dt>channel_dwell=MILLISECONDS</dt> 
<dd>Set the time <b>horst</b> scans each channel when channel_scan=1 is defined.  </dd> 
<dt>channel_scan</dt> 
<dd>Make <b>horst</b> change/scan channels automatically in ascending numeric order.  </dd> 
<dt>channel_scan_rounds=N</dt> 
<dd>Set the number of rounds <b>horst</b> scans the channel range when channel_scan=1 is defined. When N is reached, <b>horst</b> exits with zero status. If N is a negative number, <b>horst</b> scans the channel range infinitely.  </dd> 
<dt>channel_upper=CHANNEL_NUMBER</dt> 
<dd>Set the highest channel <b>horst</b> will change to when channel_scan=1 is defined. When CHANNEL_NUMBER is reached, the next channel will be 1.  </dd> 
<dt>client=SERVER_ADDRESS</dt> 
<dd>Run <b>horst</b> in client mode and connect to a server running in SERVER_ADDRESS.  </dd> 
<dt>control_pipe=FILEPATH</dt> 
<dd>Accept control commands on a named pipe.  </dd> 
<dt>display_interval=MILLISECONDS</dt> 
<dd>Set the refresh interval of the user interface display. This option can be used to reduce CPU load by using longer intervals.  </dd> 
<dt>display_view=history|essid|statistics|spectrum</dt> 
<dd>Set the initial display view.  </dd> 
<dt>filter_bssid=BSSID[,BSSID]...</dt> 
<dd>Ignore all packets except packets belonging to BSSID.  </dd> 
<dt>filter_mac=MAC_ADDRESS[,MAC_ADDRESS]...</dt> 
<dd>Ignore all packets except packets originating from MAC_ADDRESS.  </dd> 
<dt>filter_mode=MODE[,MODE]...</dt> 
<dd>Ignore all packets/nodes except packets/nodes of mode MODE.  </dd> 
<dt>filter_packet=PACKET_TYPE[,PACKET_TYPE]...</dt> 
<dd>Ignore all packets except packets of type PACKET_TYPE.  </dd> 
<dt>interface=INTERFACE_NAME</dt> 
<dd>Set the wireless interface which <b>horst</b> uses to monitor the radio spectrum. If interface INTERFACE_NAME is not already in monitor mode at startup, <b>horst</b> first tries to put the interface in monitor mode and if it fails, a temporary virtual monitor interface is added and used instead. The name of the temporary virtual monitor interface is in the form horst[0-9]+. The virtual interface created by <b>horst</b> is deleted at exit.  </dd> 
<dt>add_monitor</dt> 
<dd>Always add virtual monitor interface. Don't try to set existing interface to monitor mode.  </dd> 
<dt>mac_names=FILEPATH</dt> 
<dd>The file containing a mapping from MAC addresses to host names. The file can either be a dhcp.leases file from dnsmasq or contain mappings in the form &quot;MAC&lt;space&gt;name&quot; (e.g.: &quot;00:01:02:03:04:05 test&quot;) line by line.  </dd> 
<dt>node_timeout=SECONDS</dt> 
<dd>Set the time after nodes will be removed if no frames have been received from them.  </dd> 
<dt>outfile=FILEPATH</dt> 
<dd>Write information about each received packet to FILEPATH.  </dd> 
<dt>port=PORT_NUMBER</dt> 
<dd>Set the port <b>horst</b> listens to when run in server mode or the port which <b>horst</b> connects to when run in client mode.  </dd> 
<dt>quiet</dt> 
<dd>Make <b>horst</b> less verbose and suppress the user interface.  </dd> 
<dt>receive_buffer=BYTES</dt> 
<dd>Set the size of the receive buffer. This option can be used to tune memory consumption and reduce packet loss under high load.  </dd> 
<dt>server</dt> 
<dd>Run <b>horst</b> in server mode.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>horst</b>(8)</p>
