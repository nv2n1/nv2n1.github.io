---
title: "tgtd(8)"
name: "tgtd"
section: "8"
letter: "t"
url: "/docs/linux/man/8-tgtd/"
description: "tgtd – The SCSI Target Daemon"
---

<p>tgtd – The SCSI Target Daemon</p> <h2>SYNOPSIS</h2>
<p>tgtd</p><p>tgtd [-C --control-port &lt;INTEGER&gt;] [-d --debug &lt;INTEGER&gt;] [-f --foregound] [-h --help] [--iscsi &lt;...&gt;]</p><h2>DESCRIPTION</h2>
<p>Tgtd is a SCSI Target daemon. It can be used to provide SCSI target service to a network. The most common service is iSCSI but other services are also supported.</p> <h2>DEVICE TYPES</h2>
<p>Tgtd provides support for both emulated and passthrough of real devices.</p>
 <pre>    Tgtd can emulate the following types of devices:
    
    disk       : Normal disk device. Emulates a SCSI harddisk.
    tape       : Tape device. Emulates a SCSI tape drive.
    cd         : CD device. Emulates a SCSI DVD burner.
    changer    : Media changer. Emulate the changer device for a virtual tape library or DVD jukebox.
  </pre> <h2>OPTIONS</h2>
<p>-d --debug &lt;INTEGER&gt;</p>
<p>Set to non-zero value to activate additional debugging messages to be logged.</p>
<p>-f --foreground</p>
<p>Run the daemon in the foreground.</p>
<p>-h --help</p>
<p>Print help text to the screen.</p>
<p>-C --control-port &lt;INTEGER&gt;</p>
<p>This comamnd is used to specify the control port to use for this instance of tgtd. This allows to run multiple instances of TGTD on a host.</p><p>TGTADM has a matching argument to control which instance to connect to.</p> <p>--iscsi &lt;...&gt;</p>
<p>ISCSI specific options. See the ISCSI section below for options specific to this frontend.</p> <h2>ISCSI OPTIONS</h2>
<p>These parameters apply only to the iSCSI frontend.</p> <h3>portal=&lt;ip-address[:port]&gt;</h3>
<p>This option is used to bind tgtd to a specific ip-address/portal and/or port. By default tgtd will bind to port 3260 on the wildcard address. The ip-address part (before the &quot;:&quot;) can be missing to designate the wildcard address with a none-default port.</p>
<p>Example: to bind tgtd to a specific address and port</p>
 <pre>	tgtd --iscsi portal=192.0.2.1:3260
      </pre> <p>Example: to bind tgtd to any address but a none-default port</p>
 <pre>	tgtd --iscsi portal=:3251
      </pre>  <h3>nop_interval=&lt;integer&gt;</h3>
<p>This sets the default interval for sending NOP-OUT to probe for connected initiators. This parameter only controls the default value for targets. Individual targets can be controlled using tgtadm.</p>
<p>The default value is 0 which means that the feature is disabled TGTD will not send any NOP-OUT probes.</p> <h3>nop_count=&lt;integer&gt;</h3>
<p>This sets the default value for after how many failed probes TGTD will consider the initiator dead and tear down the session. This parameter only controls the default value for targets. Individual targets can be controlled using tgtadm.</p>
<p>The default value is 0.</p>
<p>Example: send NOP-OUT every 5 seconds and abort the session after 6 failures.</p>
 <pre>	tgtd --iscsi portal=192.0.2.1:3260,nop_interval=5,nop_count=6
      </pre>  <h2>ENVIRONMENT VARIABLES</h2> <h3>TGT_IPC_SOCKET=&lt;path&gt;</h3>
<p>When set tgtd and tgtadm will use the specified path as the IPC socket instead of the default '/var/run/tgtd/socket.0'</p> <h2>SEE ALSO</h2>
<p>targets.conf(5), tgtadm(8), tgt-admin(8), tgtimg(8), tgt-setup-lun(8). <b>https://github.com/fujita/tgt</b></p> <h2>COPYRIGHT/LICENSE</h2> <pre>This program is free software; you can redistribute it and/or modify
it under the terms of the GNU General Public License as published by
the Free Software Foundation; either version 2 of the License, or (at
your option) any later version.
This program is distributed in the hope that it will be useful, but
WITHOUT ANY WARRANTY; without even the implied warranty of
MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the GNU
General Public License for more details.
You should have received a copy of the GNU General Public License
along with this program; if not, see http://www.gnu.org/licenses/.</pre>
