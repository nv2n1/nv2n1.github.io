---
title: "nala(8)"
name: "nala"
section: "8"
letter: "n"
url: "/docs/linux/man/8-nala/"
description: "Nala – Front-end for libapt-pkg"
---

<p>Nala – Front-end for libapt-pkg</p> <h2>SYNOPSIS</h2>
<pre><code>nala &lt;command&gt; [--options] PKGS ...</code></pre><h2>DESCRIPTION</h2>
<p><b>nala</b> is a prettier front-end for libapt-pkg.</p>
<p>The goals of <b>nala</b> are to be similar to <b>apt</b> but add quality of life changes, and improve the output to make it more reader friendly.</p> <h2>COMMANDS</h2>
<p><b>install</b></p> <p><b>nala</b> takes multiple packages as arguments and will install all of them just like <b>apt</b>.</p>
<p><b>nala</b> downloads packages in parallel. Along with this <b>nala</b> can download packages from multiple mirrors concurrently to speed up downloads further. We put in place a limit to 3 packages per mirror so we don't put too much pressure on them. This caps out at a maximum of 16.</p>
<p>For more information and options run <b>nala install</b> <i>--help</i></p> <p><b>remove</b></p> <p><b>remove</b> works similar to the way it does in <b>apt</b>, but <b>nala</b> will also autoremove packages.</p>
<p>For more information and options run <b>nala remove</b> <i>--help</i></p> <p><b>purge</b></p> <p><b>purge</b> works similar to <b>remove</b>, but also gets rid of configuration files.</p>
<p>For more information and options run <b>nala purge</b> <i>--help</i></p> <p><b>update</b></p> <p><b>update</b> updates the package list. Works exactly like <b>apt update</b> with better formatting.</p> <p><b>upgrade</b></p> <p><b>upgrade</b> Only Upgrades packages, does NOT Install or Remove any packages.</p>
<p>By default <b>nala</b> will run the equivalent of <b>apt update &amp;&amp;</b> <b>apt-get upgrade</b> <i>--auto-remove</i>.</p>
<p>This behavior can be changed in the configuration file or you can use <b>nala upgrade</b> <i>--no-update</i>.</p>
<p><i>upgrade with Nala is not the same as upgrade with apt.</i> <i>It is equivalent to apt-get upgrade</i></p>
<p>For more information and options run <b>nala upgrade</b> <i>--help</i></p> <p><b>full-upgrade</b></p> <p><b>full-upgrade</b> Upgrades and Installs NEW packages and Removes packages if necessary.</p>
<p>By default <b>nala</b> will run the equivalent of <b>apt update &amp;&amp;</b> <b>apt full-upgrade</b> <i>--auto-remove</i>.</p>
<p>This behavior can be changed in the configuration file or you can use <b>nala upgrade</b> <i>--no-update</i>.</p>
<p>For more information and options run <b>nala upgrade</b> <i>--help</i></p> <p><b>autoremove</b></p> <p><b>autoremove</b> removes any packages that are no longer needed.</p>
<p>For more information and options run <b>nala autoremove</b> <i>--help</i></p> <p><b>autopurge</b></p> <p><b>autopurge</b> purges any packages that are no longer needed.</p>
<p>For more information and options run <b>nala autopurge</b> <i>--help</i></p> <p><b>clean</b></p> <p><b>clean</b> will remove any <i>.deb</i> files in the archive directory, typically <i>/var/cache/apt/archives</i></p>
<p>For more information and options run <b>nala clean</b> <i>--help</i></p> <p><b>fetch</b></p> <p><b>fetch</b> is the first command that doesn't have an <b>apt</b> counterpart.</p>
<dl> 
<dt><b>nala</b> will parse either:</dt> 
<dd>the <b>Debian</b> mirror list from <i>https://mirror-master.debian.org/status/Mirrors.masterlist</i>,</dd>
</dl> <p>or the <b>Ubuntu</b> mirror list from <i>https://launchpad.net/ubuntu/+archivemirrors-rss</i></p> <p><b>nala</b> will then select the mirrors that it has determined are the fastest.</p>
<p>This is done by downloading the Release file and timing how long it takes.</p>
<p>For more information and options run <b>nala fetch</b> <i>--help</i></p> <p><b>show</b></p> <p><b>show</b> information about the given package(s) highlighted with color to improve readability.</p>
<p>For more information and options run <b>nala show</b> <i>--help</i></p> <p><b>search</b></p> <p><b>search</b> all packages in the cache with a regex string. By default searches package names, source names, and descriptions.</p>
<p>For more information and options run <b>nala search</b> <i>--help</i></p> <p><b>list</b></p> <p><b>list</b> packages in the cache.</p>
<p>For more information and options run <b>nala list</b> <i>--help</i></p> <p><b>history</b></p> <p><b>history</b> is another command not found in <b>apt</b>. Every <b>install</b>, <b>remove</b>, or <b>upgrade</b> command is stored with an id. You can use <b>history</b> to view these in a summary style view, and even go more in depth with <b>history info [id]</b>. If you're familiar with how <i>Fedora</i>'s <b>dnf</b> <b>history</b> command works, then you'll feel right at home.</p>
<p>This command is inspired by <b>dnf</b>'s history functionality.</p>
<p>For more information and options run <b>nala history</b> <i>--help</i></p> <h2>EXAMPLES</h2>
<dl> 
<dt><b>nala install</b> <i>--update</i> <b>wine</b></dt> 
<dd>downloads and installs wine, updating the package cache first.</dd> 
<dt><b>nala upgrade</b> <i>--no-update</i></dt> 
<dd>upgrades the system without updating the package cache.</dd> 
<dt><b>nala fetch</b> <i>--auto --fetches</i> <b>8</b> <i>--country</i> <b>US</b></dt> 
<dd>fetches 8 mirrors in the United States uninteractively.</dd>
</dl> <h2>BUGS</h2>
<p>Submit bug reports and feature requests online at:</p> <p>&lt;<i>https://gitlab.com/volian/nala/-/issues</i>&gt;</p> <h2>SEE ALSO</h2>
<p>Sources at: &lt;<i>https://gitlab.com/volian/nala</i>&gt;</p> <h2>AUTHORS</h2>
<p>Blake Lee &lt;<i>https://gitlab.com/volitank</i>&gt; &lt;<i>blake@volian.org</i>&gt;</p>
<p>volian-team &lt;<i>https://gitlab.com/volian</i>&gt; &lt;<i>volian-devel@volian.org</i>&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2021, 2022 Blake Lee</p>
