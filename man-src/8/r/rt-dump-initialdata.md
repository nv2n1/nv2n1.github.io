---
title: "rt-dump-initialdata(8)"
name: "rt-dump-initialdata"
section: "8"
letter: "r"
url: "/docs/linux/man/8-rt-dump-initialdata/"
description: "rt-dump-initialdata – Serialize an RT database to disk"
---

<p>rt-dump-initialdata – Serialize an RT database to disk</p> <h2>SYNOPSIS</h2>
<pre><code>    rt-validator --check &amp;&amp; rt-dump-initialdata</code></pre><p>This script is used to write out the objects initialdata supports from RT database to disk, for later import into a different RT instance. It requires that the data in the database be self-consistent, in order to do so; please make sure that the database being exported passes validation by rt-validator before attempting to use "rt-dump-initialdata".</p><p>While running, it will attempt to estimate the number of remaining objects to be dumped; these estimates are pessimistic, and will be incorrect if "--no-users" or "--no-groups" is used.</p><p>If the controlling terminal is large enough (more than 25 columns high) and the "gnuplot" program is installed, it will also show a textual graph of the queue size over time.</p><h3>OPTIONS</h3><dl> 
<dt><b>--directory</b> <i>name</i></dt> 
<dd>The name of the output directory to write data files to, which should not exist yet; it is a fatal error if it does. Defaults to &quot;./<i>$Organization</i>:<i>Date</i>/&quot;, where <i>$Organization</i><i></i> is as set in <i>RT_SiteConfig.pm</i>, and <i>Date</i> is today's date.</dd> 
<dt><b>--force</b></dt> 
<dd>Remove the output directory before starting.</dd> 
<dt><b>--no-users</b></dt> 
<dd>By default, all privileged users are dumped; passing &quot;--no-users&quot; limits it to only those users which are referenced by dumped tickets and history, and are thus necessary for internal consistency.</dd> 
<dt><b>--no-groups</b></dt> 
<dd>By default, all groups are dumped; passing &quot;--no-groups&quot; limits it to only system-internal groups, which are needed for internal consistency.</dd> 
<dt><b>--no-assets</b></dt> 
<dd>By default, all assets are dumped; passing &quot;--no-assets&quot; skips assets during serialization.</dd> 
<dt><b>--no-disabled</b></dt> 
<dd>By default, all queues, custom fields, etc, including disabled ones, are dumped; passing &quot;--no-disabled&quot; skips such disabled records during serialization.</dd> 
<dt><b>--no-deleted</b></dt> 
<dd>By default, all assets, including deleted ones, are dumped; passing &quot;--no-deleted&quot; skips deleted assets.</dd> 
<dt><b>--no-scrips</b></dt> 
<dd>By default, all scrips and templates are dumped; passing &quot;--no-scrips&quot; skips them.</dd> 
<dt><b>--no-acls</b></dt> 
<dd>By default, all ACLs are dumped; passing &quot;--no-acls&quot; skips them.</dd> 
<dt><b>--no-queues</b></dt> 
<dd>By default, all queues are dumped; passing &quot;--no-queues&quot; skips them.</dd> 
<dt><b>--limit-queues</b></dt> 
<dd>Takes a list of queue IDs or names separated by commas. When provided, only that set of queues will be dumped.</dd> 
<dt><b>--sync</b></dt> 
<dd>By default, record ids are ordinarily excluded. Pass &quot;--sync&quot; to include record ids if you intend to use this for sync rather than creating a generic initialdata.</dd> 
<dt><b>--base</b> <i>file</i></dt> 
<dd>The file path which the to be generated <i>initialdata.json</i> will compare to. If there are any changes, they will be saved to <i>changes.json</i>. <p>This option implies &quot;--sync&quot;.</p> </dd> 
<dt><b>--gc</b> <i>n</i></dt> 
<dd>Adjust how often the garbage collection sweep is done; lower numbers are more frequent. It shares the same code with &quot;rt-serializer&quot;, See &quot;GARBAGE COLLECTION&quot; in rt-serializer.</dd> 
<dt><b>--page</b> <i>n</i></dt> 
<dd>Adjust how many rows are pulled from the database in a single query. Disable paging by setting this to 0. Defaults to 100.</dd> 
<dt><b>--quiet</b></dt> 
<dd>Do not show graphical progress UI.</dd> 
<dt><b>--verbose</b></dt> 
<dd>Do not show graphical progress UI, but rather log was each row is written out.</dd>
</dl>
