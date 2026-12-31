---
title: "vomses(5)"
name: "vomses"
section: "5"
letter: "v"
url: "/docs/linux/man/5-vomses/"
description: "vomses – The VOMS server contact table"
---

<p>vomses – The VOMS server contact table</p> <h2>SYNOPSIS</h2>
<p>/etc/vomses</p><p>~/.glite/vomses</p><h2>DESCRIPTION</h2>
<p>This manual page describes the format of <i>vomses</i> files. <i>vomses</i> files contain contact information for VOMS servers and are typically organized in the <b>/etc/vomses</b> directory. A <i>vomses</i> file is a simple text file which contains one or more lines formatted as follows:</p>
<p>&quot;alias&quot; &quot;hostname&quot; &quot;port&quot; &quot;server DN&quot; &quot;vo_name&quot;</p>
<p>Where:</p>
<p><b>alias</b>: an alias that can be used for this VOMS server (this is typically identical to the vo_name)</p>
<p><b>hostname</b>: the hostname where the VOMS server is running</p>
<p><b>vo_name</b>: the name of the VO served by the VOMS server</p>
<p><b>port</b>: the port where the VOMS server is listening for incoming requests</p>
<p><b>server DN</b>: the certificate subject of the VOMS server</p>
<p>System wide VOMSES configuration is maintained in the <b>/etc/vomses</b> file or directory. If <b>/etc/vomses</b> is a directory, all the files contained in such directory are parsed looking for VOMS contact information.</p>
<p>A user can define its custom <b>vomses</b> configuration in the <b>~/.glite/vomses</b> file or directory, which will be parsed in the same way as just described.</p> <h2>EXAMPLES</h2>
<p>The following is an example of valid vomes file for the <b>cms</b> VO:</p>
 <pre>&quot;cms&quot; &quot;lcg-voms.cern.ch&quot; &quot;15002&quot; &quot;/DC=ch/DC=cern/OU=computers/CN=lcg-voms.cern.ch&quot; &quot;cms&quot;
&quot;cms&quot; &quot;voms.cern.ch&quot; &quot;15002&quot; &quot;/DC=ch/DC=cern/OU=computers/CN=voms.cern.ch&quot; &quot;cms&quot;</pre> <h2>BUGS</h2>
<p>To report bugs or ask for support, use GGUS: <i></i> &lt;https://ggus.eu/pages/home.php&gt;</p> <h2>AUTHORS</h2>
<p>Enrico Vianello <i></i> &lt;enrico.vianello@cnaf.infn.it&gt;</p>
<p>Francesco Giacomini <i></i> &lt;francesco.giacomini@cnaf.infn.it&gt;</p> <h2>SEE ALSO</h2>
<p>voms-proxy-destroy(1), voms-proxy-info(1), <a href="/docs/linux/man/5-vomsdir/">vomsdir</a>(5)</p>
