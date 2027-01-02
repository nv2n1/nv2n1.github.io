---
title: "cdist-type__zypper_service(7)"
name: "cdist-type__zypper_service"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cdist-type__zypper_service/"
description: "cdist-type__zypper_service – Service management with zypper"
---

<p>cdist-type__zypper_service – Service management with zypper</p> <h2>DESCRIPTION</h2>
<p>zypper is usually used on SuSE systems to manage services.</p> <h2>REQUIRED PARAMETERS</h2> <dl> 
<dt><b>uri</b></dt> 
<dd>Uri of the service</dd>
</dl><h2>OPTIONAL PARAMETERS</h2> <dl> 
<dt><b>service_desc</b></dt> 
<dd>If supplied, use the service_desc and not the object id as description for the service.</dd> 
<dt><b>state</b></dt> 
<dd>Either &quot;present&quot; or &quot;absent&quot;, defaults to &quot;present&quot;</dd> 
<dt><b>type</b></dt> 
<dd>Defaults to &quot;ris&quot;, the standard type of services at SLES11. For other values, see manpage of zypper.</dd>
</dl><h2>BOOLEAN PARAMETERS</h2> <dl> 
<dt><b>remove-all-other-services</b></dt> 
<dd>Drop all other services found on the target host before adding the new one.</dd> 
<dt><b>remove-all-repos</b></dt> 
<dd>If supplied, remove all existing repos prior to setup the new service.</dd>
</dl><h2>EXAMPLES</h2> 
<pre># Ensure that internal SLES11 SP3 RIS is in installed and all other services and repos are discarded
__zypper_service INTERNAL_SLES11_SP3 --service_desc &quot;Internal SLES11 SP3 RIS&quot; --uri &quot;http://path/to/your/ris/dir&quot; --remove-all-other-services --remove-all-repos
# Ensure that internal SLES11 SP3 RIS is in installed, no changes to other services or repos
__zypper_service INTERNAL_SLES11_SP3 --service_desc &quot;Internal SLES11 SP3 RIS&quot; --uri &quot;http://path/to/your/ris/dir&quot;
# Drop service by uri, no changes to other services or repos
__zypper_service INTERNAL_SLES11_SP3 --state absent --uri &quot;http://path/to/your/ris/dir&quot;
</pre>
<h2>AUTHORS</h2>
<p>Daniel Heule &lt;&lt;hda--@--sfs.biz&gt;&gt;</p> <h2>COPYING</h2>
<p>Copyright (C) 2013 Daniel Heule. You can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p> <h2>Copyright</h2>
<p>ungleich GmbH 2021</p>
