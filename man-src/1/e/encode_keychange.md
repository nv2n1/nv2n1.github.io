---

title: "encode_keychange(1)"
name: "encode_keychange"
section: "1"
letter: "e"
url: "/docs/linux/man/1-encode_keychange/"
description: "encode_keychange – produce the KeyChange string for SNMPv3"
---

<p>encode_keychange – produce the KeyChange string for SNMPv3</p> <h2>SYNOPSIS</h2>
<pre><code>encode_keychange -t md5|sha1 [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p><b>encode_keychange</b> produces a KeyChange string using the old and new passphrases as described in Section 5 of RFC 2274 &quot;User-based Security Model (USM) for version 3 of the Simple Network Management Protocol (SNMPv3)&quot;. <b>-t</b> option is mandatory and specifies the hash transform type to use.</p>
<p>The transform is used to convert passphrase to master key for a given user (Ku), convert master key to the localized key (Kul), and to hash the old Kul with the random bits.</p>
<p>Passphrases are obtained by examining a number of sources until success (in order listed):</p>
<dl> 
 
<dd>command line options (see <b>-N</b> and <b>-O</b> options below);</dd> 
 
<dd>the file <b>$HOME/.snmp/passphrase.ek</b> which should only contain two lines with old and new passphrase;</dd> 
 
<dd>standard input <b>-or-</b> user input from the terminal.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-E</b> [0x]&lt;<i>engineID</i>&gt; EngineID used for Kul generation.</dt> 
<dd>&lt;<i>engineID</i>&gt; is interpreted as a hex string when preceded by 0x, otherwise it is treated as a text string. If no &lt;<i>engineID</i>&gt; is specified, it is constructed from the first IP address for the local host.</dd> 
<dt><b>-f</b></dt> 
<dd>Force passphrases to be read from standard input.</dd> 
<dt><b>-h</b></dt> 
<dd>Display the help message.</dd> 
<dt><b>-N</b> &quot;&lt;<i>new_passphrase</i>&gt;&quot;</dt> 
<dd>Passphrase used to generate the new Ku.</dd> 
<dt><b>-O</b> &quot;&lt;<i>old_passphrase</i>&gt;&quot;</dt> 
<dd>Passphrase used to generate the old Ku.</dd> 
<dt><b>-P</b></dt> 
<dd>Turn off the prompt for passphrases when getting data from standard input.</dd> 
<dt><b>-v</b></dt> 
<dd>Be verbose.</dd> 
<dt><b>-V</b></dt> 
<dd>Echo passphrases to terminal.</dd>
</dl> <h2>SEE ALSO</h2>
<p>The localized key method is defined in RFC 2274, Sections 2.6 and A.2, and originally documented in</p>
<dl> 
 
<dd>U. Blumenthal, N. C. Hien, B. Wijnen, &quot;Key Derivation for Network Management Applications&quot;, IEEE Network Magazine, April/May issue, 1997.</dd>
</dl>
