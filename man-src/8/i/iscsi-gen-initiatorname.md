---
title: "iscsi-gen-initiatorname(8)"
name: "iscsi-gen-initiatorname"
section: "8"
letter: "i"
url: "/docs/linux/man/8-iscsi-gen-initiatorname/"
description: "iscsi-gen-initiatorname – smart iSCSI initiator name generation tool"
---

<p>iscsi-gen-initiatorname – smart iSCSI initiator name generation tool</p> <h2>SYNOPSIS</h2>
<pre><code>iscsi-gen-initiatorname [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p><b>iscsi-gen-initiatorname</b> generates an iSCSI Initiator Name in the <i>initiatorname.iscsi</i> file. It is an error to try to overwrite an existing Initiator Name, unless the <b>-f</b> (<i>force</i>) option is supplied.</p>
<p>The Initiator Name will be taken from the kernel command line, if present (from the <i>rd.initiatorname</i> parameter), else from the iBFT subsystem (if present in <i>sysfs</i>), else it will be generated using the <b>iscsi-iname</b> command.</p>
<p>It is an error if both the kernel command-line Initiator Name and the iBFT Initiator Name are both set, and they are different. it is also an error to try to write over an Initiator Name file if it read-only, or to create one if its directory is not writable.</p>
<p>You <b>must</b> be <i>root</i> to run this command.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>[-h]</b></dt> 
<dd>Display a help message and exit.</dd> 
<dt><b>[-f]</b></dt> 
<dd>Force overwrite of existing initiator name, if present.</dd> 
<dt><b>[-p]</b><i><i>IQN-PREFIX</i></i></dt> 
<dd>Use <i>IQN-PREFIX</i> as the prefix to the IQN generated, instead of the default of <b>iqn.1996-04.de.suse:01</b>.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>/etc/iscsi/initiatorname.iscsi</dt> 
<dd>The file containing the initiator name. Do not edit manually.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-iscsi-iname/">iscsi-iname</a></b>(8)</p> <h2>AUTHORS</h2>
<p>Open-iSCSI project &lt;http://www.open-iscsi.com/&gt; <br/> Hannes Reinecke &lt;hare@suse.de&gt; <br/> Lee Duncan &lt;lduncan@suse.com&gt;</p>
