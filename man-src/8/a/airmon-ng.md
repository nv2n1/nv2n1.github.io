---
title: "airmon-ng(8)"
name: "airmon-ng"
section: "8"
letter: "a"
url: "/docs/linux/man/8-airmon-ng/"
description: "airmon-ng – POSIX sh script designed to turn wireless cards into monitor mode."
---

<p>airmon-ng – POSIX sh script designed to turn wireless cards into monitor mode.</p> <h2>SYNOPSIS</h2>
<pre><code>airmon-ng &lt;start|stop&gt; &lt;interface&gt; [channel] airmon-ng &lt;check&gt; [kill]</code></pre><h2>DESCRIPTION</h2>
<p><b>airmon-ng</b> This script can be used to enable monitor mode on wireless interfaces. It may also be used to go back from monitor mode to managed mode. Entering the airmon-ng command without parameters will show the interfaces status. It can also list/kill programs that can interfere with the wireless card operation.</p> <h2>OPTIONAL PARAMETERS</h2>
<dl> 
<dt><i>start &lt;interface&gt; [channel]</i></dt> 
<dd>Enable monitor mode on an interface (and specify a channel). Note: Madwifi-ng is a special case, 'start' has to be used on wifi interfaces and 'stop' on ath interfaces.</dd> 
<dt><i>start &lt;interface&gt; [frequency]</i></dt> 
<dd>Enable monitor mode on an interface (and specify a frequency in MHz). Note: Madwifi-ng is a special case, 'start' has to be used on wifi interfaces and 'stop' on ath interfaces.</dd> 
<dt><i>stop &lt;interface&gt;</i></dt> 
<dd>Disable monitor mode and go back to managed mode (except for madwifi-ng where it kills the ath VAP).</dd> 
<dt><i>check [kill]</i></dt> 
<dd>List all possible programs that could interfere with the wireless card. If 'kill' is specified, it will try to kill all of them.</dd> 
<dt><i>--verbose</i></dt> 
<dd>This flag must precede start/stop/check and can be combined with other parameters or used alone. This flag will increase the verbosity to provide additional useful information which may not be needed for normal operation.</dd> 
<dt><i>--debug</i></dt> 
<dd>This flag must precede start/stop/check and can be combined with other parameters or used alone. This flag will increase the verbosity to debug level to assist in troubleshooting errors in airmon-ng. Use this flag when opening a bug, but only use --verbose when requesting support in irc.</dd> 
<dt><i>--elite</i></dt> 
<dd>WARNING: DO NOT USE: This flag must precede start or stop and will prevent airmon-ng from removing interfaces. WARNING: Use of this flag will immediately disqualify receiving any support from the aircrack-ng team, due to the fact that this behavior is known to be broken. WARNING!  </dd>
</dl> <h2>AUTHOR</h2>
<p>This manual page was written by Adam Cecile &lt;gandalf@le-vert.net&gt; for the Debian system (but may be used by others). And modified to fit airmon-ng by David Francos Cuartero &lt;xayon@xayon.net&gt;. Most recently modified by Zero_Chaos to update for the airmon-zc rewrite. Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 2 or any later version published by the Free Software Foundation On Debian systems, the complete text of the GNU General Public License can be found in /usr/share/common-licenses/GPL.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-airbase-ng/">airbase-ng</a>(8)</b> <br/> <b><a href="/docs/linux/man/8-aireplay-ng/">aireplay-ng</a>(8)</b> <br/> <b><a href="/docs/linux/man/8-airodump-ng/">airodump-ng</a>(8)</b> <br/> <b><a href="/docs/linux/man/8-airodump-ng-oui-update/">airodump-ng-oui-update</a>(8)</b> <br/> <b><a href="/docs/linux/man/8-airserv-ng/">airserv-ng</a>(8)</b> <br/> <b><a href="/docs/linux/man/8-airtun-ng/">airtun-ng</a>(8)</b> <br/> <b><a href="/docs/linux/man/8-besside-ng/">besside-ng</a>(8)</b> <br/> <b><a href="/docs/linux/man/8-easside-ng/">easside-ng</a>(8)</b> <br/> <b><a href="/docs/linux/man/8-tkiptun-ng/">tkiptun-ng</a>(8)</b> <br/> <b><a href="/docs/linux/man/8-wesside-ng/">wesside-ng</a>(8)</b> <br/> <b><a href="/docs/linux/man/1-aircrack-ng/">aircrack-ng</a>(1)</b> <br/> <b><a href="/docs/linux/man/1-airdecap-ng/">airdecap-ng</a>(1)</b> <br/> <b><a href="/docs/linux/man/1-airdecloak-ng/">airdecloak-ng</a>(1)</b> <br/> <b><a href="/docs/linux/man/1-airolib-ng/">airolib-ng</a>(1)</b> <br/> <b><a href="/docs/linux/man/1-besside-ng-crawler/">besside-ng-crawler</a>(1)</b> <br/> <b><a href="/docs/linux/man/1-buddy-ng/">buddy-ng</a>(1)</b> <br/> <b><a href="/docs/linux/man/1-ivstools/">ivstools</a>(1)</b> <br/> <b><a href="/docs/linux/man/1-kstats/">kstats</a>(1)</b> <br/> <b><a href="/docs/linux/man/1-makeivs-ng/">makeivs-ng</a>(1)</b> <br/> <b><a href="/docs/linux/man/1-packetforge-ng/">packetforge-ng</a>(1)</b> <br/> <b><a href="/docs/linux/man/1-wpaclean/">wpaclean</a>(1)</b></p>
