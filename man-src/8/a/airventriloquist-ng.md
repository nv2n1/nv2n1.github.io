---
title: "airventriloquist-ng(8)"
name: "airventriloquist-ng"
section: "8"
letter: "a"
url: "/docs/linux/man/8-airventriloquist-ng/"
description: "airventriloquist-ng – encrypted WiFi packet injection"
---

<p>airventriloquist-ng – encrypted WiFi packet injection</p> <h2>SYNOPSIS</h2>
<pre><code>airventriloquist-ng [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>airventriloquist-ng</b> injects on encrypted WiFi packet and circumvents wireless intrusion prevention systems.</p> <h2>OPTIONS</h2>
<dl> 
<dt><i>--help</i></dt> 
<dd>Shows the help screen.</dd> 
<dt><i>-i &lt;replay interface&gt;</i></dt> 
<dd>Interface to capture and inject. Mandatory option.</dd> 
<dt><i>-d, --deauth</i></dt> 
<dd>Sends active deauthentications frames to encrypted stations.</dd> 
<dt><i>-e &lt;value&gt;, --essid &lt;value&gt;</i></dt> 
<dd>ESSID of target network. For SSID containing special characters, see https://www.aircrack-ng.org/doku.php?id=faq#how_to_use_spaces_double_quote_and_single_quote_etc_in_ap_names</dd> 
<dt><i>-p &lt;value&gt;, --passphrase &lt;value&gt;</i></dt> 
<dd>WPA Passphrase of the target network. Passphrase is between 8 and 63 characters long.</dd> 
<dt><i>-c, --icmp</i></dt> 
<dd>Respond to all ICMP frames (Debug).</dd> 
<dt><i>-n, --dns</i></dt> 
<dd>IP to resolve all DNS queries to.</dd> 
<dt><i>-s &lt;URL&gt;, --hijack &lt;URL&gt;</i></dt> 
<dd>URL to look for in HTTP requests when hijacking connections. The URL can have wildcards characters. Example: *jquery*.js*</dd> 
<dt><i>-r &lt;URL&gt;, --redirect &lt;URL&gt;</i></dt> 
<dd>URL to redirect hijacked connections to.</dd> 
<dt><i>-v, --verbose</i></dt> 
<dd>Verbose output.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-airbase-ng/">airbase-ng</a>(8)</b> <br/> <b><a href="/docs/linux/man/8-aireplay-ng/">aireplay-ng</a>(8)</b> <br/> <b><a href="/docs/linux/man/8-airmon-ng/">airmon-ng</a>(8)</b> <br/> <b><a href="/docs/linux/man/8-airodump-ng/">airodump-ng</a>(8)</b> <br/> <b><a href="/docs/linux/man/8-airodump-ng-oui-update/">airodump-ng-oui-update</a>(8)</b> <br/> <b><a href="/docs/linux/man/8-airserv-ng/">airserv-ng</a>(8)</b> <br/> <b><a href="/docs/linux/man/8-besside-ng/">besside-ng</a>(8)</b> <br/> <b><a href="/docs/linux/man/8-easside-ng/">easside-ng</a>(8)</b> <br/> <b><a href="/docs/linux/man/8-tkiptun-ng/">tkiptun-ng</a>(8)</b> <br/> <b><a href="/docs/linux/man/8-wesside-ng/">wesside-ng</a>(8)</b> <br/> <b><a href="/docs/linux/man/1-aircrack-ng/">aircrack-ng</a>(1)</b> <br/> <b><a href="/docs/linux/man/1-airdecap-ng/">airdecap-ng</a>(1)</b> <br/> <b><a href="/docs/linux/man/1-airdecloak-ng/">airdecloak-ng</a>(1)</b> <br/> <b><a href="/docs/linux/man/1-airolib-ng/">airolib-ng</a>(1)</b> <br/> <b><a href="/docs/linux/man/1-besside-ng-crawler/">besside-ng-crawler</a>(1)</b> <br/> <b><a href="/docs/linux/man/1-buddy-ng/">buddy-ng</a>(1)</b> <br/> <b><a href="/docs/linux/man/1-ivstools/">ivstools</a>(1)</b> <br/> <b><a href="/docs/linux/man/1-kstats/">kstats</a>(1)</b> <br/> <b><a href="/docs/linux/man/1-makeivs-ng/">makeivs-ng</a>(1)</b> <br/> <b><a href="/docs/linux/man/1-packetforge-ng/">packetforge-ng</a>(1)</b> <br/> <b><a href="/docs/linux/man/1-wpaclean/">wpaclean</a>(1)</b> <br/> <b><a href="/docs/linux/man/8-airtun-ng/">airtun-ng</a>(8)</b></p>
