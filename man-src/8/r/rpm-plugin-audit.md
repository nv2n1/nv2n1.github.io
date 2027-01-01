---
title: "rpm-plugin-audit(8)"
name: "rpm-plugin-audit"
section: "8"
letter: "r"
url: "/docs/linux/man/8-rpm-plugin-audit/"
description: "rpm-plugin-audit – Audit plugin for the RPM Package Manager"
---

<p>rpm-plugin-audit – Audit plugin for the RPM Package Manager</p> <h2>DESCRIPTION</h2>
<p>The plugin writes basic information about rpm transactions to the audit log - like packages installed or removed. The entries can be viewed with</p>
<p><b>ausearch -m SOFTWARE_UPDATE</b></p> <h3>Data fields</h3>
<p>The entries in the audit log have the following fields:</p>

<table border="1" style="border-style: solid;"> <tr> <td><b>Field</b></td> <td><b>Description</b></td> <td style="text-align: center;"><b>Possible values</b></td> </tr> <tr> <td><b>op</b></td> <td>Package operation</td> <td style="text-align: center;">install/update/remove</td> </tr> <tr> <td><b>sw</b></td> <td>Package identifier</td> <td style="text-align: center;">name-version-release.arch</td> </tr> <tr> <td><b>key_enforce</b></td> <td>Are signatures being enforced (no/yes)</td> <td style="text-align: center;">0/1</td> </tr> <tr> <td><b>gpg_res</b></td> <td>Signature check result (fail/success)</td> <td style="text-align: center;">0/1</td> </tr> <tr> <td><b>root_dir</b></td> <td>Root directory of the operation (normally &quot;/&quot;)</td> <td style="text-align: center;">&lt;path&gt;</td> </tr> <tr> <td><b>sw_type</b></td> <td>Package format</td> <td style="text-align: center;">rpm</td> </tr>
</table>
 <h2>CONFIGURATION</h2>
<p>There are currently no options for this plugin in particular. See <b>rpm-plugins</b>(8) on how to control plugins in general.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-ausearch/">ausearch</a></b>(8), <b>rpm-plugins</b>(8)</p>
