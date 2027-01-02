---
title: "tmpreaper.conf(5)"
name: "tmpreaper-conf"
section: "5"
letter: "t"
url: "/docs/linux/man/5-tmpreaper-conf/"
description: "tmpreaper.conf – defines parameters for daily run of tmpreaper"
---

<p>tmpreaper.conf – defines parameters for daily run of tmpreaper</p>
 <h2>DESCRIPTION</h2>
<p><b>tmpreaper</b> is run daily via the /etc/cron.daily/tmpreaper script. Its behaviour can be tuned via the /etc/tmpreaper.conf file. This file can contain settings entries to override the defaults in the cron.daily script itself. These settings are:</p>

<dl> 
<dt><b>TMPREAPER_TIME</b></dt> 
<dd>the max. age of files before they're removed. Default: <br/> TMPREAPER_TIME=7d  </dd> 
<dt><b>TMPREAPER_PROTECT_EXTRA</b></dt> 
<dd>extra patterns that you may want to protect. Example: <br/> TMPREAPER_PROTECT_EXTRA='/tmp/isdnctrl* /tmp/important*' <br/> Don't forget to enclose the patterns in quotes, like above.  </dd> 
<dt><b>TMPREAPER_DIRS</b></dt> 
<dd>the directories to clean up. <br/> <b>NEVER</b> supply / here! That will wipe most of your system! <br/> Example: <br/> TMPREAPER_DIRS='/tmp/. /var/tmp/.' <br/> Again, don't forget to enclose the patterns in quotes, like above.  </dd> 
<dt><b>TMPREAPER_DELAY</b></dt> 
<dd>defines the maximum (randomized) delay before starting processing. This is passed as the --delay parameter.  </dd> 
<dt><b>TMPREAPER_ADDITIONALOPTIONS</b></dt> 
<dd>defines any additional parameters you want to pass to the tmpreaper program, e.g. --all  </dd>
</dl> <h2>SEE ALSO</h2>
<p><i>tmpreaper</i>(8)</p>
 <h2>AUTHOR</h2>
<pre>    Paul Slootman &lt;paul@debian.org&gt;</pre>
