---
title: "ibidsverify(8)"
name: "ibidsverify"
section: "8"
letter: "i"
url: "/docs/linux/man/8-ibidsverify/"
description: "ibidsverify – validate IB identifiers in subnet and report errors"
---

<p>ibidsverify - validate IB identifiers in subnet and report errors</p> <h2>SYNOPSIS</h2>
<pre><code>ibidsverify.pl [-h] [-R]</code></pre><h2>DESCRIPTION</h2>
<p>ibidsverify.pl is a perl script which uses a full topology file that was created by ibnetdiscover, scans the network to validate the LIDs and GUIDs in the subnet. The validation consists of checking that there are no zero or duplicate identifiers.</p>
<p>Finally, ibidsverify.pl will also reuse the cached ibnetdiscover output from some of the other diag tools which makes it a bit faster than running ibnetdiscover from scratch.</p> <h2>OPTIONS</h2>
<p><b>-R</b> Recalculate the ibnetdiscover information, ie do not use the cached information. This option is slower but should be used if the diag tools have not been used for some time or if there are other reasons to believe the fabric has changed.</p>
<p><b>-C &lt;ca_name&gt;</b> use the specified ca_name.</p>
<p><b>-P &lt;ca_port&gt;</b> use the specified ca_port.</p> <h2>EXIT STATUS</h2>
<p>Exit status is 1 if errors are found, 0 otherwise.</p> <h2>FILES</h2> <h3>CONFIG FILE</h3>
<p>/etc/infiniband-diags/ibdiag.conf</p>
<p>A global config file is provided to set some of the common options for all tools. See supplied config file for details.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-ibnetdiscover/">ibnetdiscover</a>(8)</b></p> <h2>AUTHOR</h2> <dl> 
<dt><b>Hal Rosenstock</b></dt> 
<dd>&lt; &lt;halr@voltaire.com&gt; &gt;</dd>
</dl>
