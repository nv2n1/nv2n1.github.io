---
title: "edusers(1)"
name: "edusers"
section: "1"
letter: "e"
url: "/docs/linux/man/1-edusers/"
description: "edusers – edit users list created by package"
---

<p>edusers – edit users list created by package</p> <h2>SYNOPSIS</h2>
<pre><code>edusers [system [version]]</code></pre><h2>DESCRIPTION</h2>
<p>This command lets you safely edit the <i>users</i> list created by the <i>package</i> command. It locks the file before launching the editor, hence protecting against any concurrent update by some <i>package</i> command that could arrive at the same time (by e-mail). The level of protection this locking buys you depends on the locking policy you have configured in your <i>~/.mailagent</i>.</p>
<p>If you are within a package source tree, all you need to say is</p>

<pre>edusers

</pre><p>to edit the <i>users</i> file for that package. In order for that particular feature to work properly, the package must have been placed under dist control, or at least the <i>packinit</i> command from the dist package must have been run.</p><p>Otherwise, you may specify a system name, and optionally a version number if that is not enough to disambiguate. Using '-' will get you the lattest version available.</p>
<p>In any case, there must be a proper setting of the <i>distribs</i> file to use this command. If that file is not accurate, the <i>package</i> command will not be able to produce a <i>users</i> file anyway.</p> <h2>ENVIRONMENT</h2>
<p>The editor is taken out of the EDITOR variable if defined, then from the VISUAL variable, defaulting to <i>/usr/ae</i> if none of the variables is set.</p> <h2>FILES</h2>
<dl> 
<dt>~/.mailagent</dt> 
<dd>configuration file for mailagent.</dd> 
<dt>Spool/distribs</dt> 
<dd>distribution list, same file as the one used for mailpatch.</dd> 
<dt>System/.package</dt> 
<dd>file created by dist's packinit command to indicate the root of the source tree for that package.</dd> 
<dt>System/users</dt> 
<dd>list of users of that system.</dd> 
<dt>Log/agentlog</dt> 
<dd>mailagent's log file.</dd>
</dl> <h2>AUTHOR</h2>
<p>Raphael Manfredi &lt;Raphael_Manfredi@pobox.com&gt;</p> <h2>SEE ALSO</h2>
<p>mailagent(1), metaconfig(1), package(1), packinit(1).</p>
