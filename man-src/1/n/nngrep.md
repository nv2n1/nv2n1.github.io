---
title: "nngrep(1)"
name: "nngrep"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nngrep/"
description: "nngrep – grep for news group names (nn)"
---

<p>nngrep – grep for news group names (nn)</p> <h2>SYNOPSIS</h2>
<pre><code>nngrep [ -ainprsu ] [ -l ] [ pattern ]</code></pre><h2>DESCRIPTION</h2>
<p><i>nngrep</i> can print various selections of the available news groups.</p>
<p>Without options, <i>nngrep</i> will list all currently <i>subscribed</i> newsgroups whose name matches any of the specified <i>patterns</i>. If no pattern is specified, all subscribed groups will be listed.</p>
<p>The selection of news groups against which the patterns are matches, and subsequently printed by <i>nngrep</i> can be limited or expanded using the following command line options and arguments:</p>
<dl> 
<dt><b>-a</b></dt> 
<dd>Use <i>both</i> subscribed and unsubscribed groups. Overrides the <b>-u</b> option.</dd> 
<dt><b>-i</b></dt> 
<dd>Use only <i>ignored</i> groups, i.e. which are <i>not</i> in the presentation sequence.</dd> 
<dt><b>-n</b></dt> 
<dd>Use only <i>new</i> groups. Notice that <i>nn</i> considers a group to be new until you have read at least one article in the group, or you have unsubscribed to the group. This means that even reasonable active news groups may remain &quot;new&quot; for quite some time if it only contains articles which are cross-posted to other groups which occur earlier in your presentation sequence.</dd> 
<dt><b>-p</b></dt> 
<dd>Use only groups with <i>unread</i> (pending) articles.</dd> 
<dt><b>-r</b></dt> 
<dd>Use only <i>read</i> groups, i.e. without unread articles.</dd> 
<dt><b>-s</b></dt> 
<dd>Use only groups which are in the presentation <i>sequence</i>.</dd> 
<dt><b>-u</b></dt> 
<dd>Use only <i>unsubscribed</i> groups.</dd>
</dl>
<p>These options can be combined if they don't logically exclude each other.</p>
<p>For example, to get the names of all &quot;source&quot; groups, you can use the command <br/> nngrep source</p>
<p>You can use this to read a specific subset of news groups with <i>nn</i>; for example <br/> nn `nngrep -sp source`</p> <h2>LONG LISTING</h2>
<p>A <i>long</i> listing of the matched groups can be requested with the <b>-l</b> option. It will include the following information:</p>
<p>SUBSCR	Specifies whether the group is subscribed or not (yes/no). <br/> NEW	Specifies whether the group is new or not (yes/no). <br/> UNREAD	Shows the number of unread articles in the group (if any). <br/> SEQUENCE	Shows the group's index in the presentation sequence. <br/> GROUP	The name of the group. <br/>
</p> <h2>FILES</h2>
<p>~/.newsrc	The record of read articles <br/> ~/.nn/init	The presentation sequence</p> <h2>SEE ALSO</h2>
<p>nn(1), nncheck(1), nngoback(1), nngrab(1), nnpost(1), nntidy(1) <br/> nnadmin(1M), nnusage(1M), nnmaster(8)</p> <h2>AUTHOR</h2>
<p>Kim F. Storm, Texas Instruments A/S, Denmark <br/> E-mail: storm@texas.dk</p>
