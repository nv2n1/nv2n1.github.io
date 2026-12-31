---
title: "atalkd(8)"
name: "atalkd"
section: "8"
letter: "a"
url: "/docs/linux/man/8-atalkd/"
description: "atalkd – userland AppleTalk network manager daemon"
---

<p>atalkd – userland AppleTalk network manager daemon</p> <h2>Synopsis</h2>
<p>atalkd [-f configfile] [-P pidfile] [-1] [-2] [-d] [-t]</p><p>atalkd [-v | -V]</p><h2>Description</h2>
<p><b>atalkd</b> is responsible for all user level AppleTalk network management. This includes routing, name registration and lookup, zone lookup, and the AppleTalk Echo Protocol (similar to <b><a href="/docs/linux/man/8-ping/">ping</a></b>(8)). Specifically, this corresponds to the RTMP, NBP, ZIP, and AEP protocols in the AppleTalk protocol family.</p>
<p>The init system of your OS will typically start the <b>atalkd</b> daemon at bootup. The daemon first reads from its configuration file, <b>atalkd.conf</b>. If there is no configuration file, or if no interfaces have been defined, <b>atalkd</b> will attempt to configure all available interfaces and will create a configuration file. See <b>atalkd.conf</b>(5) for details on the configuration file format.</p> <h2>Options</h2>
<p><b>-1</b></p> <p>Forces AppleTalk Phase 1.</p> <p><b>-2</b></p> <p>Forces AppleTalk Phase 2.</p> <p><b>-d</b></p> <p>Do not disassociate daemon from terminal. Writes some additional debugging information to stdout.</p> <p><b>-f</b> <i>configfile</i></p> <p>Consult <i>configfile</i> instead of <b>atalkd.conf</b> for the configuration information.</p> <p><b>-P</b> <i>pidfile</i></p> <p>Specifies the file in which <b>atalkd</b> stores its process id.</p> <p><b>-t</b></p> <p>Turns on transition routing.</p> <p><b>-v</b> | <b>-V</b></p> <p>Print version information and exit.</p> <h2>Routing</h2>
<p>If you are connecting an <b>atalkd</b> router to an existing AppleTalk network, you should first contact your local network administrators to obtain appropriate network addresses.</p>
<p><b>atalkd</b> can provide routing between interfaces by configuring multiple interfaces. Each interface must be assigned a unique net-range between 1 and 65279 (0 and 65535 are illegal, and addresses between 65280 and 65534 are reserved for startup). It is best to choose the smallest useful net-range, i.e. if you have three machines on a LAN, choose a net-range below 1000. Each net-range may have an arbitrary list of zones associated with it.</p>
<p>Note that <b>atalkd</b> automatically acts as a router if there is more than one interface, and no other configurations are present.</p> <h2>Files</h2>
<p><i>atalkd.conf</i> configuration file</p> <h2>See Also</h2>
<p>atalkd.conf(5)</p> <h2>Author</h2>
<p>Contributors to the Netatalk Project (https://netatalk.io/contributors)</p>
