---
title: "rt-shredder(8)"
name: "rt-shredder"
section: "8"
letter: "r"
url: "/docs/linux/man/8-rt-shredder/"
description: "rt-shredder – Script which wipes out tickets from RT DB"
---

<p>rt-shredder – Script which wipes out tickets from RT DB</p> <h2>SYNOPSIS</h2>
<pre><code>  rt-shredder --plugin list
  rt-shredder --plugin help-Tickets
  rt-shredder --plugin 'Tickets=query,Queue="general" and Status="deleted"'
  rt-shredder --sqldump unshred.sql --plugin ...
  rt-shredder --force --plugin ...</code></pre><h2>DESCRIPTION</h2>
<p>rt-shredder wipes out objects from your RT database. This script uses an API that the RT::Shredder module adds to RT. This script can also be used as example of usage of the shredder API.</p> <h2>USAGE</h2>
<p>You can use several options to control which objects rt-shredder should wipe out.</p>
<p>When using other options, the --plugin option must be provided last.</p> <h2>OPTIONS</h2> <h3>--sqldump &lt;filename&gt;</h3>
<p>Outputs INSERT queries into a file for all shredded records. This dump can be used to restore data after wiping out.</p>
<p>By default rt-shredder creates files named <i>&lt;ISO_date&gt;-XXXX.sql</i> in the current directory.</p> <h3>--no-sqldump</h3>
<p>Don't generate the SQL dump file.</p>
<p>The SQL dump file provides you with a way to &quot;undo&quot; the removal of records from your RT database, if needed. Use this option only if you are sure you have a recent, valid database backup in case you need to recover data that may have been shredded in error.</p> <h3>--object (DEPRECATED)</h3>
<p>Option has been deprecated, use plugin &quot;Objects&quot; instead.</p> <h3>--plugin '&lt;plugin name&gt;[=&lt;arg&gt;,&lt;val&gt;[;&lt;arg&gt;,&lt;val&gt;]...]'</h3>
<p>You can use plugins to select RT objects with various conditions. See also --plugin list and --plugin help options.</p> <h3>--plugin list</h3>
<p>Output list of the available plugins.</p> <h3>--plugin help-&lt;plugin name&gt;</h3>
<p>Outputs help for specified plugin.</p> <h3>--force</h3>
<p>Don't prompt with questions before shredding objects.</p> <h3>--include-external-storage</h3>
<p>Shred externalized contents too. When this is enabled, a separate dump file that contains commands to re-externalize objects will be generated, along with SQL dump file, so you can fully &quot;undo&quot; if needed.</p>
<p>By default this is not enabled.</p>
<p>See also &quot;%ExternalStorage&quot; in RT_Config.</p> <h2>SEE ALSO</h2>
<p>RT::Shredder</p>
