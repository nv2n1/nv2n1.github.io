---
title: "mad_get_card_publisher_sector(3)"
name: "mad_get_card_publisher_sector"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mad_get_card_publisher_sector/"
description: "mad_new, mad_read, mad_write, mad_get_version, mad_set_version, mad_get_card_publisher_sector, mad_set_card_publisher_sector, mad_get_aid, mad_set_aid, mad_free – Mifare Application Directory (MAD) Manipulation Functions"
---

<p><code>mad_new</code>, <code>mad_read</code>, <code>mad_write</code>, <code>mad_get_version</code>, <code>mad_set_version</code>, <code>mad_get_card_publisher_sector</code>, <code>mad_set_card_publisher_sector</code>, <code>mad_get_aid</code>, <code>mad_set_aid</code>, <code>mad_free</code>, – Mifare Application Directory (MAD) Manipulation Functions</p> <h2>LIBRARY</h2>
<p>Mifare card manipulation library (libfreefare, -lfreefare)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;freefare.h&gt;
Mad
mad_new(uint8_t version);
Mad
mad_read(MifareTag tag);
int
mad_write(MifareTag tag, Mad mad, MifareClassicKey key_b_sector_00, MifareClassicKey key_b_sector_10);
int
mad_get_version(Mad mad);
void
mad_set_version(Mad mad, uint8_t version);
MifareClassicSectorNumber
mad_get_card_publisher_sector(Mad mad);
int
mad_set_card_publisher_sector(Mad mad, MifareClassicSectorNumber cps);
int
mad_get_aid(Mad mad, MifareClassicSectorNumber sector, MadAid *aid);
int
mad_set_aid(Mad mad, MifareClassicSectorNumber sector, MadAid aid);
void
mad_free(Mad mad);</code></pre><h2>DESCRIPTION</h2>
<p>Mifare Application Directories (MAD) can be easily manipulated using the <code>mad_*</code>() set of functions.</p>
<p>A <var>mad</var> can be loaded form a Mifare Classic <var>tag</var> using <code>mad_read</code>() or generated from scratch using <code>mad_new</code>() and providing the <var>version</var> of the <var>mad</var> to generate. After using a <var>mad</var>, the memory can be reclaimed using <code>mad_free</code>().</p>
<p>A <var>mad</var> can be written to a Mifare Classic <var>tag</var> using <code>mad_write</code>() and providing the B keys required for writing to sectors 0, <var>key_b_sector_00,</var> and the one required for writing to sectors 10, <var>key_b_sector_10</var>. When writing a MAD version 1 <var>mad</var>, the <var>key_b_sector_10</var>.</p>
<p>The <var>version</var> of a MAD <var>mad</var> can be read using <code>mad_get_version</code>() and changed using <code>mad_set_version</code>().</p>
<p>The card publisher sector number <var>cps</var> can be read read using <code>mad_get_card_publisher_sector</code>() and writen using <code>mad_set_card_publisher_sector</code>().</p>
<p>Sectors allocation in the <var>mad</var> is handled by the <code>mad_get_aid</code>() and <code>mad_set_aid</code>() functions. These functions fill-in or read the Application Identifier, <var>aid</var> for the given <var>sector</var>.</p> <h2>RETURN VALUES</h2>
<p>The <code>mad_new</code>() function return <var>NULL</var> on failure and allocates memory that has to be freed using <code>mad_free</code>() on success. Unless stated otherwise, all other functions return a value greater than or equal to <var>0</var> on success or <var>-1</var> on failure.</p> <h2>SEE ALSO</h2>
<p>freefare(3), mifare_application(3), mifare_classic(3)</p> <h2>AUTHORS</h2>
<p>Romain Tartiere ⟨romain@blogreen.org⟩ <br/> Romuald Conty ⟨romuald@libnfc.org⟩</p>
