---
title: "cdist-type__zypper_repo(7)"
name: "cdist-type__zypper_repo"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cdist-type__zypper_repo/"
description: "cdist-type__zypper_repo – Repository management with zypper"
---

<p>cdist-type__zypper_repo – Repository management with zypper</p> <h2>DESCRIPTION</h2>
<p>zypper is usually used on the SuSE distribution to manage repositories.</p> <h2>REQUIRED PARAMETERS</h2>
<p>None</p> <h2>OPTIONAL PARAMETERS</h2> <dl> 
<dt><b>state</b></dt> 
<dd>Either &quot;present&quot; or &quot;absent&quot; or &quot;enabled&quot; or &quot;disabled&quot;, defaults to &quot;present&quot;</dd>
</dl> <ul> <li><b>present</b> - make sure that the repo is available, needs uri and repo_desc for all following states, the repo can be searched via repo_id or uri</li> <li><b>absent</b> - drop the repo if found +</li> <li><b>enabled</b> - a repo can have state disabled if installed via zypper service (ris), in this case, you can enable the repo</li> <li><b>disabled</b> - instead of absent (drop), a repo can also set to disabled, which makes it inaccessible</li>
</ul>
<dl> 
<dt><b>uri</b></dt> 
<dd>If supplied, use the uri and not the object id as repo uri.</dd> 
<dt><b>repo_desc</b></dt> 
<dd>If supplied, use the description and not the object id as repo description, only used if the state is present and the repo has to be created</dd> 
<dt><b>repo_id</b></dt> 
<dd>If supplied, use the id and not the object id as repo id, can be used with state absent, enabled and disabled</dd>
</dl><h2>EXAMPLES</h2> 
<pre># Ensure testrepo in installed
__zypper_repo testrepo --state present --uri http://url.to.your.repo/with/path
# Drop repo by repo uri
__zypper_repo testrepo --state absent --uri http://url.to.your.repo/with/path
# Drop repo by id number (attention: repos are always numbered from 1 to max)
__zypper_repo testrepo --state absent --repo_id 1
# enable repo by id
__zypper_repo testrepo2 --state enabled --repo_id 2
# enable repo by uri
__zypper_repo testrepo3 --state enabled --uri http://url.to.your.repo/with/path
# disable a repo works like enabling it
__zypper_repo testrepo4 --state disabled --repo_id 4
</pre>
<h2>AUTHORS</h2>
<p>Daniel Heule &lt;&lt;hda--@--sfs.biz&gt;&gt;</p> <h2>COPYING</h2>
<p>Copyright (C) 2013 Daniel Heule. You can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p> <h2>Copyright</h2>
<p>ungleich GmbH 2021</p>
