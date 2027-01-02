---
title: "fireqos-conf(5)"
name: "fireqos-conf"
section: "5"
letter: "f"
url: "/docs/linux/man/5-fireqos-conf/"
description: "fireqos.conf – FireQOS configuration file"
---

<p>fireqos.conf – FireQOS configuration file</p> <h2>DESCRIPTION</h2>
<p>This file defines the traffic shaping that will be applied by fireqos(1).</p>
<p>The default configuration file is /etc/firehol/fireqos.conf. It can be overridden from the command line.</p>
<p>A configuration consists of a number of input and output interface definitions (see fireqos-interface(5)). Each interface can define any number of (optionally nested) classes (see fireqos-class(5)) which shape the traffic which they match (see fireqos-match(5)).</p> <h2>SPEED UNITS</h2>
<p>In FireQOS, speeds can be expressed in the following units:</p>
<dl> 
<dt>#bps</dt> 
<dd># bytes per second</dd> 
<dt>#kbps; #Kbps</dt> 
<dd># kilobytes per second</dd> 
<dt>#mbps; #Mbps</dt> 
<dd># megabytes per second</dd> 
<dt>#gbps; #Gbps</dt> 
<dd># gigabytes per second</dd> 
<dt>#bit</dt> 
<dd># bits per second</dd> 
<dt>#kbit; #Kbit; #</dt> 
<dd># kilobits per second (default)</dd> 
<dt>#mbit; #Mbit</dt> 
<dd># megabits per second</dd> 
<dt>#gbit; #Gbit</dt> 
<dd># gigabits per second</dd> 
<dt>#%</dt> 
<dd>In a class, uses this percentage of the enclosing rate.</dd>
</dl> <p><b>Note</b></p>
<p>The default, kbit is different to <a href="/docs/linux/man/8-tc/">tc</a>(8) which assumes bytes per second when no unit is specified.</p> <h2>EXAMPLE</h2>
<p>This example uses match statements.</p>
<dl> 
 
<dd> <pre> # incoming traffic from my ADSL router
 interface eth2 adsl-in input rate 10500kbit adsl remote pppoe-llc
   class voip commit 100kbit pfifo
     match udp ports 5060,10000:10100 # asterisk sip and rtp
     match udp ports 16393:16402 # apple facetime
   class realtime commit 10%
     match tcp port 22,1195:1198,1753 # ssh, openvpn, pptp
     match udp port 53 # dns
     match proto GRE
     match icmp
     match tcp syn
     match tcp ack
   class clients commit 10%
     match tcp port 20,21,25,80,143,443,465,873,993 # mail, web, ftp, etc
 # unmatched traffic goes here ('default' is a special name)
   class default max 90%
 # I define torrents beneath the default class, so they slow
 # down when the default class is willing to get bandwidth
   class torrents max 90%
     match port 51414 # my torrent client
 # outgoing traffic to my ADSL router
 interface eth2 adsl-out output rate 800kbit adsl remote pppoe-llc
   class voip commit 100kbit pfifo
     match udp ports 5060,10000:10100 # asterisk sip and rtp
     match udp ports 16393:16402 # apple facetime
   class realtime commit 10%
     match tcp port 22,1195:1198,1753 # ssh, openvpn, pptp
     match udp port 53 # dns
     match proto GRE
     match icmp
     match tcp syn
     match tcp ack
   class clients commit 10%
     match tcp port 20,21,25,80,143,443,465,873,993 # mail, web, ftp, etc
 # unmatched traffic goes here ('default' is a special name)
   class default max 90%
 # I define torrents beneath the default class, so they slow
 # down when the default class is willing to get bandwidth
   class torrents max 90%
     match port 51414 # my torrent client
    </pre> </dd>
</dl>
<p>This example uses server/client statements in a bidirectional interface. Of course match statements can also be specified. FireQOS will create 2 interfaces out of this: world-in and world-out.</p>
<dl> 
 
<dd> <pre>  DEVICE=dsl0
  INPUT_SPEED=&quot;12000kbit&quot;
  OUTPUT_SPEED=&quot;800kbit&quot;
  LINKTYPE=&quot;adsl local pppoe-llc&quot;
  # a few service definitions
  # all the rest that are used in this example
  # are defined by FireQOS
  server_netdata_ports=&quot;tcp/19999&quot;
  server_rtp_ports=&quot;udp/10000:10100&quot;
  server_openvpn_ports=&quot;any/1195:1198&quot;
  server_mytorrent_ports=&quot;any/60000&quot;
  server_mytorrenttransfers_ports=&quot;any/60001:64999&quot;
  server_myssh_ports=&quot;tcp/2222&quot;
  # League Of Legends game (yes! I have kids)
  server_lol_ports=&quot;udp/5000:5500 tcp/8393:8400,2099,5223,5222,8088&quot;
  
  interface $DEVICE world bidirectional $LINKTYPE input rate $INPUT_SPEED output rate $OUTPUT_SPEED
    
    class voip commit 100kbit pfifo
      server sip
      client sip
      server rtp
      client stun
    class interactive input commit 20% output commit 10%
      server icmp limit 50%
      server dns
      client dns
      server ssh
      client ssh
      server myssh
      client myssh
      client teamviewer
      client lol
    class chat input commit 1000kbit output commit 30%
      client facetime
      server hangouts
      client hangouts
      client gtalk
      client jabber
    class vpns input commit 20% output commit 30%
      server pptp
      server GRE
      server openvpn
    class servers
      server netdata
      server http
    # a class group to favor tcp handshake over transfers
    class group surfing prio keep commit 5%
      client surfing
      client rsync
      class synacks
        match tcp syn
        match tcp ack
    class group end
    class synacks commit 5%
      match tcp syn
      match tcp ack
    class default
    class background commit 4%
      client torrents
      server mytorrent
      server mytorrenttransfers
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd>fireqos(1) - FireQOS program</dd> 
<dt>•</dt> 
<dd>fireqos-interface(5) - QOS interface definition</dd> 
<dt>•</dt> 
<dd>fireqos-class(5) - QOS class definition</dd> 
<dt>•</dt> 
<dd>fireqos-match(5) - QOS traffic match</dd> 
<dt>•</dt> 
<dd><a href="http://firehol.org/">FireHOL Website</a></dd> 
<dt>•</dt> 
<dd><a href="http://firehol.org/fireqos-manual.pdf">FireQOS Online PDF Manual</a></dd> 
<dt>•</dt> 
<dd><a href="http://firehol.org/documentation/">FireQOS Online Documentation</a></dd> 
<dt>•</dt> 
<dd><a href="http://lartc.org/manpages/tc.html">tc(8)</a> - show / manipulate traffic control settings</dd>
</dl> <h2>AUTHORS</h2>
<p>FireHOL Team.</p>
