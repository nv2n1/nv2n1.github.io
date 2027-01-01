---

title: "systool(1)"
name: "systool"
section: "1"
letter: "s"
url: "/docs/linux/man/1-systool/"
description: "systool – view system device information by bus, class, and topology"
---

<p>systool – view system device information by bus, class, and topology</p>
 <h2>SYNOPSIS</h2>
<pre><code>systool [options [device]]</code></pre><h2>DESCRIPTION</h2>
<p>Calling <b>systool</b> without parameters will present all available bus types, device classes, and root devices.</p>
<p>When <i>device</i> is supplied, the information requested by <i>options</i> is shown only for the specified device, otherwise all present devices are displayed.</p>
<p><b>systool</b> uses APIs provided by <b>libsysfs</b> to gather information. <b>systool</b> runs only on Linux systems running kernels 2.5 or later, with the sysfs filesystem mounted.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b></dt> 
<dd>Show attributes of the requested resource.</dd> 
<dt><b>-b <i>bus</i></b></dt> 
<dd>Show information for a specific bus.</dd> 
<dt><b>-c <i>class</i></b></dt> 
<dd>Show information for a specific class.</dd> 
<dt><b>-d</b></dt> 
<dd>Show only devices.</dd> 
<dt><b>-h</b></dt> 
<dd>Show usage.</dd> 
<dt><b>-m <i>module_name</i></b></dt> 
<dd>Show information for a specific module.</dd> 
<dt><b>-p</b></dt> 
<dd>Show absolute sysfs path to the resource.</dd> 
<dt><b>-v</b></dt> 
<dd>Show all attributes with values.</dd> 
<dt><b>-A <i>attribute</i></b></dt> 
<dd>Show attribute value for the requested resource.</dd> 
<dt><b>-D</b></dt> 
<dd>Show only drivers.</dd> 
<dt><b>-P</b></dt> 
<dd>Show device's parent.  </dd>
</dl> <h2>SEE ALSO</h2>
<p>The web page of <b>libsysfs</b> at &lt;http://linux-diag.sourceforge.net/Sysfsutils.html&gt;.</p>
 <h2>AUTHOR</h2>
<p><b>systool</b> was written by Ananth Mavinakayanahalli &lt;ananth@in.ibm.com&gt; and Daniel Stekloff &lt;dsteklof@us.ibm.com&gt;.</p>
<p>This man page was contributed by Martin Pitt &lt;mpitt@debian.org&gt; for the Debian system (but may be used by others).</p>
