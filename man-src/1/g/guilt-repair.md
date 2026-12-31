---

title: "guilt-repair(1)"
name: "guilt-repair"
section: "1"
letter: "g"
url: "/docs/linux/man/1-guilt-repair/"
description: "guilt-repair – Repair the repository state"
---

<p>guilt-repair – Repair the repository state</p> <h2>SYNOPSIS</h2>
<pre><code>guilt repair --full | --status</code></pre><h2>DESCRIPTION</h2>
<p>Perform various repository repairs. You must specify one mode of repair:</p>

<p>--full</p>
<p>Tries to repair everything possible. Additionally, it resets the repository state by resetting the HEAD to what’s believed to be the proper commit, and resetting the applied stack. The end result should be a repository with no patches applied.</p>
 <pre>WARNING: Running this command may result in commits and working
directory changes being lost. You may want to create a new reference
(e.g., branch, or reflog) to the original HEAD before using
&quot;guilt repair&quot;.</pre> <p>--status</p>
<p>Upgrade the status file from old format to new.</p> <h2>AUTHOR</h2>
<p>Written by Josef &quot;Jeff&quot; Sipek &lt;<b>jeffpc@josefsipek.net</b>[1]&gt;</p> <h2>DOCUMENTATION</h2>
<p>Documentation by Josef &quot;Jeff&quot; Sipek &lt;<b>jeffpc@josefsipek.net</b>[1]&gt;</p> <h2>GUILT</h2>
<p>Part of the <b><a href="/docs/linux/man/7-guilt/">guilt</a></b>(7) suite (Generated for Guilt v0.36)</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>jeffpc@josefsipek.net</dd>
</dl>
<p>mailto:jeffpc@josefsipek.net</p>
