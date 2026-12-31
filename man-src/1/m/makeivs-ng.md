---

title: "makeivs-ng(1)"
name: "makeivs-ng"
section: "1"
letter: "m"
url: "/docs/linux/man/1-makeivs-ng/"
description: "makeivs – generate a dummy IVS dump file with a specific WEP key"
---

<p>makeivs – generate a dummy IVS dump file with a specific WEP key</p> <h2>SYNOPSIS</h2>
<pre><code>makeivs &lt;ivs file&gt; &lt;104-bit key&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>makeivs-ng</b> is a tool designed to generate an IVS dump file with an inputted WEP key. The aim of is tools is to provide a way to create dumps with a known encryption key for tests.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>Common options:</b></dt> 
 
<dt><i>-b &lt;bssid&gt; or --bssid &lt;bssid&gt;</i></dt> 
<dd>Set the BSSID (Access Point MAC)</dd> 
<dt><i>-f &lt;num&gt; or --first &lt;num&gt;</i></dt> 
<dd>Value for the first IV generated.</dd> 
<dt><i>-k &lt;key&gt; or --key &lt;key&gt;</i></dt> 
<dd>Target network WEP key in hex. Separator between bytes is accepted but not necessary.</dd> 
<dt><i>-s &lt;num&gt; or --seed &lt;num&gt;</i></dt> 
<dd>Seed used to setup random generator. May be used in combination with -p or --prng.</dd> 
<dt><i>-w &lt;file&gt; or --write &lt;file&gt;</i></dt> 
<dd>Filename to write IVs into.</dd> 
<dt><i>-c &lt;num&gt; or --count &lt;num&gt;</i></dt> 
<dd>Amount of IVs to generate. Default value is 100000.</dd> 
<dt><i>-d &lt;num&gt; or --dupe &lt;num&gt;</i></dt> 
<dd>Percentage of duplicate IVs.</dd> 
<dt><i>-e &lt;num&gt; or --error &lt;num&gt;</i></dt> 
<dd>Percentage of erroneous keystreams.</dd> 
<dt><i>-l &lt;num&gt; or --length &lt;num&gt;</i></dt> 
<dd>Size of keystreams. Default: 16 bytes.</dd> 
<dt><i>-n or --nofms</i></dt> 
<dd>Ignores weak IVs.</dd> 
<dt><i>-p or --prng</i></dt> 
<dd>Use random values when generating IVs. Default is to use sequential values.</dd> 
<dt><i>--help</i></dt> 
<dd>Show help screen.</dd>
</dl> <h2>EXAMPLE</h2>
<p><b>makeivs</b> makeivs -w out.ivs -k 123456789ABCDEF123456789AB</p> <h2>AUTHOR</h2>
<p>This manual page was written by Adam Cecile &lt;gandalf@le-vert.net&gt; for the Debian system (but may be used by others). Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 2 or any later version published by the Free Software Foundation On Debian systems, the complete text of the GNU General Public License can be found in /usr/share/common-licenses/GPL.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-airbase-ng/">airbase-ng</a>(8)</b> <br/> <b><a href="/docs/linux/man/8-aireplay-ng/">aireplay-ng</a>(8)</b> <br/> <b><a href="/docs/linux/man/8-airmon-ng/">airmon-ng</a>(8)</b> <br/> <b><a href="/docs/linux/man/8-airodump-ng/">airodump-ng</a>(8)</b> <br/> <b><a href="/docs/linux/man/8-airodump-ng-oui-update/">airodump-ng-oui-update</a>(8)</b> <br/> <b><a href="/docs/linux/man/8-airserv-ng/">airserv-ng</a>(8)</b> <br/> <b><a href="/docs/linux/man/8-airtun-ng/">airtun-ng</a>(8)</b> <br/> <b><a href="/docs/linux/man/8-besside-ng/">besside-ng</a>(8)</b> <br/> <b><a href="/docs/linux/man/8-easside-ng/">easside-ng</a>(8)</b> <br/> <b><a href="/docs/linux/man/8-tkiptun-ng/">tkiptun-ng</a>(8)</b> <br/> <b><a href="/docs/linux/man/8-wesside-ng/">wesside-ng</a>(8)</b> <br/> <b><a href="/docs/linux/man/1-aircrack-ng/">aircrack-ng</a>(1)</b> <br/> <b><a href="/docs/linux/man/1-airdecap-ng/">airdecap-ng</a>(1)</b> <br/> <b><a href="/docs/linux/man/1-airdecloak-ng/">airdecloak-ng</a>(1)</b> <br/> <b><a href="/docs/linux/man/1-airolib-ng/">airolib-ng</a>(1)</b> <br/> <b><a href="/docs/linux/man/1-besside-ng-crawler/">besside-ng-crawler</a>(1)</b> <br/> <b><a href="/docs/linux/man/1-buddy-ng/">buddy-ng</a>(1)</b> <br/> <b><a href="/docs/linux/man/1-ivstools/">ivstools</a>(1)</b> <br/> <b><a href="/docs/linux/man/1-kstats/">kstats</a>(1)</b> <br/> <b><a href="/docs/linux/man/1-packetforge-ng/">packetforge-ng</a>(1)</b> <br/> <b><a href="/docs/linux/man/1-wpaclean/">wpaclean</a>(1)</b> <br/> <b>airventriloquist(8)</b></p>
