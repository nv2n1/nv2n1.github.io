---
title: "cups-snmp(8)"
name: "cups-snmp"
section: "8"
letter: "c"
url: "/docs/linux/man/8-cups-snmp/"
description: "snmp – cups snmp backend (deprecated)"
---

<p>snmp – cups snmp backend (deprecated)</p> <h2>SYNOPSIS</h2>
<pre><code>/usr/lib/cups/backend/snmp ip-address-or-hostname
  
  /usr/libexec/cups/backend/snmp ip-address-or-hostname
  
  lpinfo -v --include-schemes snmp</code></pre><h2>DESCRIPTION</h2>
<p>The <b>DEPRECATED</b> CUPS SNMP backend provides legacy discovery and identification of network printers using SNMPv1. When used for discovery through the scheduler, the backend will list all printers that respond to a broadcast SNMPv1 query with the &quot;public&quot; community name. Additional queries are then sent to printers that respond in order to determine the correct device URI, make and model, and other information needed for printing.</p>
<p>In the first form, the SNMP backend is run directly by the user to look up the device URI and other information when you have an IP address or hostname. This can be used for programs that need to configure print queues where the user has supplied an address but nothing else.</p>
<p>In the second form, the SNMP backend is run indirectly using the <b><a href="/docs/linux/man/8-lpinfo/">lpinfo</a></b>(8) command. The output provides all printers detected via SNMP on the configured broadcast addresses. <i>Note: no broadcast addresses are configured by default.</i></p> <h2>ENVIRONMENT</h2>
<p>The DebugLevel value can be overridden using the CUPS_DEBUG_LEVEL environment variable. The MaxRunTime value can be overridden using the CUPS_MAX_RUN_TIME environment variable.</p> <h2>FILES</h2>
<p>The SNMP backend reads the <i>/etc/cups/snmp.conf</i> configuration file, if present, to set the default broadcast address, community name, and logging level.</p> <h2>NOTES</h2>
<p>The CUPS SNMP backend is deprecated and will no longer be supported in a future version of CUPS.</p> <h2>CONFORMING TO</h2>
<p>The CUPS SNMP backend uses the information from the Host, Printer, and Port Monitor MIBs along with some vendor private MIBs and intelligent port probes to determine the correct device URI and make and model for each printer.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-backend/">backend</a></b>(7), <b>cups-snmp.conf</b>(5), <b><a href="/docs/linux/man/8-cupsd/">cupsd</a></b>(8), <b><a href="/docs/linux/man/8-lpinfo/">lpinfo</a></b>(8), CUPS Online Help (http://localhost:631/help)</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2020-2024 by OpenPrinting.</p>
