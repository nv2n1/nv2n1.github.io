---
title: "kitpost(1)"
name: "kitpost"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kitpost/"
description: "kitpost – posts distribution kits"
---

<p>kitpost – posts distribution kits</p> <h2>SYNOPSIS</h2>
<pre><code>kitpost [ -hrV ] [ -H file ] [ -D desc ] [ -m dest1,dest2 ] [ kits ] [ newsgroups ]</code></pre><h2>DESCRIPTION</h2>
<p><i>Kitpost</i> posts distribution kits made by <i>makedist</i> to some (source) newsgroups specified on the command line. If you do not specify any kit list, then all the kits are sent. Otherwise, only the specified kits will be (re)sent.</p>
<p>A kit list may include ranges, <i>1-10</i> specifying kits 1 through 10, and <i>5-</i> meaning kits 5 up to the last one. You may also specify kit numbers by separating them with commas or spaces, and even mix with ranges, such as: <i>1 3 5-7 9</i>.</p>
<p><i>Kitpost</i> ensures correct <i>References:</i> lines are inserted in your postings so that all parts but the first point to the root article. Threaded newsreaders and end-users traditionally appreciate that.</p> <h2>OPTIONS</h2>
<p>The following options are recognized by <i>kitpost</i>:</p>
<dl> 
<dt><b>-h</b></dt> 
<dd>Print help message and exit.</dd> 
<dt><b>-m</b><i> dest1,destn</i></dt> 
<dd>Sends kits by e-mail to the specified recipients. This option may be used in conjunction with newsgroup posting. It is mainly intended for sites where direct posting to a moderated newsgroup is not allowed by <i>inews</i>. You may thus send your kits to the newsgroup moderator in a form that will ease the whole posting process.</dd> 
<dt><b>-r</b></dt> 
<dd>Signals a repost.</dd> 
<dt><b>-D</b><i> description</i></dt> 
<dd>Specify a description string that will be added to the subject line. Usually a brief sentence (less than, say, 40 characters).</dd> 
<dt><b>-H</b><i> file</i></dt> 
<dd>Specify a file to be used as header introduction in the first part of your posting. Usually the root README file.</dd> 
<dt><b>-V</b></dt> 
<dd>Print version number and exit.</dd>
</dl> <h2>BUGS</h2>
<p>Article cross-referencing is properly set-up only when the whole package is (re)posted in one batch.</p>
<p>It is not currently possible to set-up the article headers manually or better, interactively.</p> <h2>AUTHOR</h2>
<p>Raphael Manfredi &lt;Raphael.Manfredi@pobox.com&gt;</p> <h2>SEE ALSO</h2>
<p>makedist(1), kitsend(1).</p>
