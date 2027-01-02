---
title: "discover.conf(5)"
name: "discover-conf"
section: "5"
letter: "d"
url: "/docs/linux/man/5-discover-conf/"
description: "discover.conf – configuration file format for discover(1)"
---

<p>discover.conf – configuration file format for discover(1)</p> <h2>Description</h2>
<p><b>Discover</b> looks for configuration files in a configuration directory, containing a number of files. These define the system buses that should be scanned by default, those that should never be scanned, and the URLs for hardware data files beyond the local copy provided with the software.</p>
<p>The file format is XML; the <i>DTD</i> is provided with the <b>Discover</b> software, and can be used for informational or validation purposes.</p> <h2>Examples</h2>
<p><b>Establishing default buses to scan</b></p>

<pre>&lt;?xml version=&quot;1.0&quot;?&gt; 
 
&lt;!DOCTYPE conffile SYSTEM &quot;conffile.dtd&quot;&gt; 
 
&lt;conffile&gt; 
&lt;busscan scan=&quot;default&quot;&gt; 
&lt;bus name=&quot;ata&quot;/&gt; 
&lt;bus name=&quot;pci&quot;/&gt; 
&lt;bus name=&quot;pcmcia&quot;/&gt; 
&lt;bus name=&quot;scsi&quot;/&gt; 
&lt;bus name=&quot;usb&quot;/&gt; 
&lt;/busscan&gt; 
&lt;/conffile&gt; </pre>
<p><b>A more complex example</b></p>

<pre>&lt;?xml version=&quot;1.0&quot;?&gt; 
 
&lt;!DOCTYPE conffile SYSTEM &quot;conffile.dtd&quot;&gt; 
 
&lt;conffile&gt; 
&lt;busscan scan=&quot;default&quot;&gt; 
&lt;bus name=&quot;ata&quot;/&gt; 
&lt;bus name=&quot;pci&quot;/&gt; 
&lt;bus name=&quot;pcmcia&quot;/&gt; 
&lt;bus name=&quot;usb&quot;/&gt; 
&lt;/busscan&gt; 
&lt;!-- My ancient SCSI card locks up when probed --&gt; 
&lt;busscan scan=&quot;never&quot;&gt; 
&lt;bus name=&quot;scsi&quot;/&gt; 
&lt;/busscan&gt; 
&lt;data-sources&gt; 
&lt;data-source url=&quot;http://www.example.com/discover/xfree86.xml&quot; 
label=&quot;Updated XFree86 hardware information&quot;&gt; 
&lt;/data-sources&gt; 
&lt;/conffile&gt; </pre> <h2>Authors</h2>
<p>Josh Bressers, John R. Daily, and G. Branden Robinson developed the current implementation of <b>Discover</b> for Progeny Linux Systems.</p>
<p>The Linux implementation of the system-dependent interfaces is derived from <b>detect</b>, by MandrakeSoft SA.</p> <h2>See Also</h2>
<p>discover(1)</p>
