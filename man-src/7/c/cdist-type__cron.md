---
title: "cdist-type__cron(7)"
name: "cdist-type__cron"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cdist-type__cron/"
description: "cdist-type__cron – Installs and manages cron jobs"
---

<p>cdist-type__cron – Installs and manages cron jobs</p> <h2>DESCRIPTION</h2>
<p>This cdist type allows you to manage entries in a users crontab.</p> <h2>REQUIRED PARAMETERS</h2> <dl> 
<dt><b>user</b></dt> 
<dd>The user who's crontab is edited</dd> 
<dt><b>command</b></dt> 
<dd>The command to run.</dd>
</dl><h2>OPTIONAL PARAMETERS</h2>
<p><b>NOTE</b>: All time-related parameters (<b>--minute</b>, <b>--hour</b>, <b>--day_of_month</b> <b>--month</b> and <b>--day_of_week</b>) defaults to <b>*</b>, which means to execute it <b>always</b>. If you set <b>--hour 0</b> to execute the cronjob only at midnight, it will execute <b>every</b> minute in the first hour of the morning all days.</p> <dl> 
<dt><b>state</b></dt> 
<dd>Either present or absent. Defaults to present.</dd> 
<dt><b>minute</b></dt> 
<dd>See <a href="/docs/linux/man/5-crontab/">crontab</a>(5). Defaults to *</dd> 
<dt><b>hour</b></dt> 
<dd>See <a href="/docs/linux/man/5-crontab/">crontab</a>(5). Defaults to *</dd> 
<dt><b>day_of_month</b></dt> 
<dd>See <a href="/docs/linux/man/5-crontab/">crontab</a>(5). Defaults to *</dd> 
<dt><b>month</b></dt> 
<dd>See <a href="/docs/linux/man/5-crontab/">crontab</a>(5). Defaults to *</dd> 
<dt><b>day_of_week</b></dt> 
<dd>See <a href="/docs/linux/man/5-crontab/">crontab</a>(5). Defaults to *</dd> 
<dt><b>raw</b></dt> 
<dd>Take whatever the user has given instead of time and date fields. If given, all other time and date fields are ignored. Can for example be used to specify cron EXTENSIONS like reboot, yearly etc. See <a href="/docs/linux/man/5-crontab/">crontab</a>(5) for the extensions if any that your cron implementation implements.</dd> 
<dt><b>raw_command</b></dt> 
<dd>Take whatever the user has given in the command and ignore everything else. If given, the command will be added to crontab. Can for example be used to define variables like SHELL or MAILTO.</dd>
</dl><h2>EXAMPLES</h2> 
<pre># run Monday to Saturday at 23:15
__cron some-id --user root --command &quot;/path/to/script&quot; \
   --hour 23 --minute 15 --day_of_week 1-6
# run on reboot
__cron some-id --user root --command &quot;/path/to/script&quot; \
   --raw @reboot
# remove cronjob
__cron some-id --user root --command &quot;/path/to/script&quot; --state absent
# define default shell
__cron some-id --user root --raw_command --command &quot;SHELL=/bin/bash&quot; \
   --state present
</pre>
<h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-crontab/">crontab</a></b>(5)</p> <h2>AUTHORS</h2>
<p>Steven Armstrong &lt;&lt;steven-cdist--@--armstrong.cc&gt;&gt;</p> <h2>COPYING</h2>
<p>Copyright (C) 2011-2013 Steven Armstrong. You can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p> <h2>Copyright</h2>
<p>ungleich GmbH 2021</p>
