---
title: "docheckgroups(8)"
name: "docheckgroups"
section: "8"
letter: "d"
url: "/docs/linux/man/8-docheckgroups/"
description: "docheckgroups – Process checkgroups and output a list of changes"
---

<p>docheckgroups – Process checkgroups and output a list of changes</p> <h2>SYNOPSIS</h2>
<pre><code>docheckgroups [-u] [include-pattern [exclude-pattern]]</code></pre><h2>DESCRIPTION</h2>
<p><b>docheckgroups</b> is usually run by <b>controlchan</b> in order to process checkgroups control messages. It reads a list of newsgroups along with their descriptions on its standard input. That list should be formatted like the <a href="/docs/linux/man/5-newsgroups/">newsgroups</a>(5) file: each line contains the name of a newsgroup followed by one or more tabulations and its description.</p>
<p><b>docheckgroups</b> will only check the presence of newsgroups which match <i>include-pattern</i> (an <b>egrep</b> expression like &quot;^comp\..*$&quot; for newsgroups starting with &quot;comp.&quot;) and which do not match <i>exclude-pattern</i> (also an <b>egrep</b> expression) except for newsgroups mentioned in the <i>pathetc</i>/localgroups file. This file is also formatted like the <a href="/docs/linux/man/5-newsgroups/">newsgroups</a>(5) file and should contain local newsgroups which would otherwise be mentioned for removal. There is no need to put local newsgroups of hierarchies for which no checkgroups control messages are sent, unless you manually process checkgroups texts for them. Lines beginning with a hash sign (&quot;#&quot;) are not taken into account in this file. All the newsgroups and descriptions mentioned in <i>pathetc</i>/localgroups are appended to the processed checkgroups.</p>
<p>If <i>exclude-pattern</i> is given, <i>include-pattern</i> should also be given before (you can use an empty string (&quot;&quot;) if you want to include all the newsgroups). Be that as it may, <b>docheckgroups</b> will only check newsgroups in the top-level hierarchies which are present in the checkgroups.</p>
<p>Then, <b>docheckgroups</b> checks the <i>active</i> and <i>newsgroups</i> files and displays on its standard output a list of changes, if any. It does not change anything by default; it only points out what should be changed:</p>
<ul> <li>Newsgroups which should be removed (they are in the <i>active</i> file but not in the checkgroups) and the relevant <b>ctlinnd</b> commands to achieve that;</li> <li>Newsgroups which should be added (they are not in the <i>active</i> file but in the checkgroups) and the relevant <b>ctlinnd</b> commands to achieve that;</li> <li>Newsgroups which are incorrectly marked as moderated or unmoderated (they are both in the <i>active</i> file and the checkgroups but their status differs) and the relevant <b>ctlinnd</b> commands to fix that;</li> <li>Descriptions which should be removed (they are in the <i>newsgroups</i> file but not in the checkgroups);</li> <li>Descriptions which should be added (they are not in the <i>newsgroups</i> file but in the checkgroups).</li>
</ul>
<p>The output of <b>docheckgroups</b> can be fed into <b>mod-active</b> (it will pause the news server, update the <i>active</i> file accordingly, reload it and resume the work of the news server) or into the shell (commands for <b>ctlinnd</b> will be processed one by one). In order to update the <i>newsgroups</i> file, the <b>-u</b> flag must be given to <b>docheckgroups</b>.</p>
<p>When processing a checkgroups manually, it is always advisable to first check the raw output of <b>docheckgroups</b>. Then, if everything looks fine, use <b>mod-active</b> and the <b>-u</b> flag.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-u</b></dt> 
<dd>If this flag is given, <b>docheckgroups</b> will update the <i>newsgroups</i> file: it removes obsolete descriptions and adds new ones. It also sorts this file alphabetically and improves its general format (see <a href="/docs/linux/man/5-newsgroups/">newsgroups</a>(5) for an explanation of the preferred number of tabulations).</dd>
</dl> <h2>EXAMPLES</h2>
<p>So as to better understand how <b>docheckgroups</b> works, here are examples with the following <i>active</i> file:</p>

<pre>    a.first 0000000000 0000000001 y
    a.second.announce 0000000000 0000000001 y
    a.second.group 0000000000 0000000001 y
    b.additional 0000000000 0000000001 y
    b.third 0000000000 0000000001 y
    c.fourth 0000000000 0000000001 y
</pre>
<p>the following <i>newsgroups</i> file (using tabulations):</p>

<pre>    a.first             First group.
    a.second.announce   Announce group.
    a.second.group      Second group.
    b.third             Third group.
    c.fourth            Fourth group.
</pre>
<p>and the following <i>localgroups</i> file (using tabulations):</p>

<pre>    b.additional        A local newsgroup I want to keep.
</pre>
<p>The checkgroups we process is in the file <i>test</i> which contains:</p>

<pre>    a.first             First group.
    a.second.announce   Announce group. (Moderated)
    a.second.group      Second group.
    b.third             Third group.
    c.fourth            Fourth group.
</pre>
<p>If we run:</p>

<pre>    cat test | docheckgroups
</pre>
<p><b>docheckgroups</b> will output that a.second.announce is incorrectly marked as unmoderated and that its description is obsolete. Besides, two new descriptions will be mentioned for addition (the new one for a.second.announce and the missing description for b.additional -- it should indeed be in the <i>newsgroups</i> file and not only in <i>localgroups</i>). Now that we have checked the output of <b>docheckgroups</b> and that we agree with the changes, we run it with the <b>-u</b> flag to update the <i>newsgroups</i> file and we redirect the standard output to <b>mod-active</b> to update the <i>active</i> file:</p>

<pre>    cat test | docheckgroups -u | mod-active
</pre>
<p>That's all!</p>
<p>Now, suppose we run:</p>

<pre>    cat test | docheckgroups &quot;^c\..*$&quot;
</pre>
<p>Nothing is output (indeed, everything is fine for the c.* hierarchy). It would have been similar if the <i>test</i> file had only contained the checkgroups for the c.* hierarchy (<b>docheckgroups</b> would not have checked a.* and b.*, even if they had been in <i>include-pattern</i>).</p>
<p>In order to check both a.* and c.*, you can run:</p>

<pre>    cat test | docheckgroups &quot;^a\..*$|^c\..*$&quot;
</pre>
<p>And if you want to check a.* but not a.second.*, you can run:</p>

<pre>    cat test | docheckgroups &quot;^a\..*$&quot; &quot;^a\.second\..*$&quot;
</pre>
<p>In our example, <b>docheckgroups</b> will then mention a.second.announce and a.second.group for removal since they are in the <i>active</i> file (the same goes for their descriptions). Notwithstanding, if you do want to keep a.second.announce, just add this group to <i>localgroups</i> and <b>docheckgroups</b> will no longer mention it for removal.</p> <h2>FILES</h2>
<dl> 
<dt><i>pathbin</i>/docheckgroups</dt> 
<dd>The Shell script itself used to process checkgroups.</dd> 
<dt><i>pathetc</i>/localgroups</dt> 
<dd>The list of local newsgroups along with their descriptions.</dd>
</dl> <h2>HISTORY</h2>
<p>Documentation written by Julien Elie for InterNetNews.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/5-active/">active</a>(5), <a href="/docs/linux/man/8-controlchan/">controlchan</a>(8), <a href="/docs/linux/man/8-ctlinnd/">ctlinnd</a>(8), <a href="/docs/linux/man/8-mod-active/">mod-active</a>(8), <a href="/docs/linux/man/5-newsgroups/">newsgroups</a>(5).</p>
