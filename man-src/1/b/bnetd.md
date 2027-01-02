---
title: "bnetd(1)"
name: "bnetd"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bnetd/"
description: "bnetd – Unix Battle.net daemon"
---

<p>bnetd – Unix Battle.net daemon</p> <h2>SYNOPSIS</h2>
<pre><code>bnetd [-f] [-c configfile] [-d dumpfile]</code></pre><h2>DESCRIPTION</h2>
<p><b>bnetd</b> is a program that will eventually completely emulate a Blizzard Battle.net server. Currently Starcraft, Brood War, Diablo, and Warcraft II BNE are supported as clients.</p>
<p>It is known to work under most versions of Unix and can also be used under Windows as a win32 console application.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-c --config</b></dt> 
<dd>Use this configuration file instead of the compiled-in default location.</dd> 
<dt><b>-d --hexdump</b></dt> 
<dd>Put a hex dump of packets sent and received into the specified file.</dd> 
<dt><b>-f --foreground</b></dt> 
<dd>The server normally acts as a daemon and goes into the background. This forces the server to run in the foreground.</dd> 
<dt><b>-h --help --usage</b></dt> 
<dd>Print server usage information and exit.</dd> 
<dt><b>-v --version</b></dt> 
<dd>Print its version number and exit.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>bnetd.conf</i></dt> 
<dd>The main configuration file. Among other things, it specifies the locations for the other files used by the daemon.</dd> 
<dt><i>bnmotd.txt</i></dt> 
<dd>The &quot;message of the day&quot; file. This is displayed when the user enters the first chat channel.</dd> 
<dt><i>bnetd_default_user</i></dt> 
<dd>This is the default account file. The contains all default account attributes which are used when an attribute is not set on an actual account. <p><i>channel.list</i> This is the permanent channel list. Short names, target clients, and other attributes may be specified here.</p> </dd> 
<dt><i>news.txt</i></dt> 
<dd>The contensts of this file are printed when the /news command is used.</dd> 
<dt><i>ad.list</i></dt> 
<dd>This is the ad banner list which determines which banners to display at which times. The order of display for the banners may be specified as well as the URL which they should follow when clicked.</dd> 
<dt><i>bnban</i></dt> 
<dd>The IP ban file can be used to block connections from certain addresses.</dd> 
<dt><i>bnhelp</i></dt> 
<dd>This file contains the the chat command help.</dd> 
<dt><i>gametrans</i></dt> 
<dd>The game address translation file can be used to allow players from behind a NAT firewall to play with those outside of the firewall.</dd> 
<dt><i>autoupdate</i></dt> 
<dd>This is the autoupdate MPQ archive list. It chooses which versions of which clients to update.</dd> 
<dt><i>tos.txt</i></dt> 
<dd>This is the Terms Of Service file that is displayed before a user can create a new account.</dd> 
<dt><i>icons.bni</i></dt> 
<dd>The icons which the client displays for players in the chat rooms.</dd> 
<dt><i>ad000001.pcx</i></dt> 
<dd>This is the ad Banner. Currently, it says &quot;Welcome to... BNETD&quot;.</dd>
</dl> <h2>NOTES</h2>
<p>The current version is available at:</p>

<p><i>http://www.bnetd.org/</i></p> <h2>SEE ALSO</h2>
<p><b>bntrackd</b>(1), <b>bnproxy</b>(1), <b>bnchat</b>(1), <b>bnbot</b>(1), <b>bnpass</b>(1), <b>bnftp</b>(1), <b>bnetd.conf</b>(5), <b>bnmotd.txt</b>(5)</p> <h2>AUTHORS</h2>
<p>Ross Combs (<i>ross@bnetd.org</i>), Rob Crittenden (<i>rob@bnetd.org</i>), and Mark Baysinger (<i>mark@bnetd.org</i>)</p>
