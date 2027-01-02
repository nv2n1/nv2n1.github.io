---
title: "mifare_classic_get_trailer_block_permission(3)"
name: "mifare_classic_get_trailer_block_permission"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mifare_classic_get_trailer_block_permission/"
description: "mifare_classic_get_trailer_block_permission – Mifare Classic Manipulation Functions"
---

<p><code>mifare_classic_connect</code>, <code>mifare_classic_disconnect</code>, <code>mifare_classic_authenticate</code>, <code>mifare_classic_read</code>, <code>mifare_classic_init_value</code>, <code>mifare_classic_read_value</code>, <code>mifare_classic_write</code>, <code>mifare_classic_increment</code>, <code>mifare_classic_decrement</code>, <code>mifare_classic_restore</code>, <code>mifare_classic_transfer</code>, <code>mifare_classic_get_trailer_block_permission</code>, <code>mifare_classic_get_data_block_permission</code>, <code>mifare_classic_format_sector</code>, <code>mifare_classic_trailer_block</code>, <code>mifare_classic_block_sector</code>, <code>mifare_classic_sector_first_block</code>, <code>mifare_classic_sector_block_count</code>, <code>mifare_classic_sector_last_block</code> – Mifare Classic Manipulation Functions</p> <h2>LIBRARY</h2>
<p>Mifare card manipulation library (libfreefare, -lfreefare)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;freefare.h&gt;
int
mifare_classic_connect(MifareTag tag);
int
mifare_classic_disconnect(MifareTag tag);
int
mifare_classic_authenticate(MifareTag tag, const MifareClassicBlockNumber block, const MifareClassicKey key, const MifareClassicKeyType key_type);
int
mifare_classic_read(MifareTag tag, const MifareClassicBlockNumber block, MifareClassicBlock *data);
int
mifare_classic_init_value(MifareTag tag, const MifareClassicBlockNumber block, const int32_t value, const MifareClassicBlockNumber adr);
int
mifare_classic_read_value(MifareTag tag, const MifareClassicBlockNumber block, int32_t *value, MifareClassicBlockNumber *adr);
int
mifare_classic_write(MifareTag tag, const MifareClassicBlockNumber block, const MifareClassicBlock data);
int
mifare_classic_increment(MifareTag tag, const MifareClassicBlockNumber block, const uint32_t amount);
int
mifare_classic_decrement(MifareTag tag, const MifareClassicBlockNumber block, const uint32_t amount);
int
mifare_classic_restore(MifareTag tag, const MifareClassicBlockNumber block);
int
mifare_classic_transfer(MifareTag tag, const MifareClassicBlockNumber block);
int
mifare_classic_get_trailer_block_permission(MifareTag tag, const MifareClassicBlockNumber block, const uint16_t permission, const MifareClassicKeyType key_type);
int
mifare_classic_get_data_block_permission(MifareTag tag, const MifareClassicBlockNumber block, const unsigned char permission, const MifareClassicKeyType key_type);
int
mifare_classic_format_sector(MifareTag tag, const MifareClassicSectorNumber sector);
void
mifare_classic_trailer_block(MifareClassicBlock *block, const MifareClassicKey key_a, const uint8_t ab_0, const uint8_t ab_1, const uint8_t ab_2, const uint8_t ab_tb, const uint8_t gpb, const MifareClassicKey key_b);
MifareClassicSectorNumber
mifare_classic_block_sector(MifareClassicBlockNumber block);
MifareClassicBlockNumber
mifare_classic_sector_first_block(MifareClassicSectorNumber sector);
size_t
mifare_classic_sector_block_count(MifareClassicSectorNumber sector);
MifareClassicBlockNumber
mifare_classic_sector_last_block(MifareClassicSectorNumber sector);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>mifare_classic_*</code>() set of functions allow manipulation of both Mifare Classic 1k and Mifare Classic 4k cards.</p>
<p>A given <var>tag</var> is activated using <code>mifare_classic_connect</code>(), deactivation is performed with <code>mifare_classic_disconnect</code>().</p>
<p>After a successful connection, an authentication for a <var>block</var> using a <var>key</var> of type <var>key_type</var> (either <var>MFC_KEY_A</var> or <var>MFC_KEY_B</var>) using <code>mifare_classic_authenticate</code>() is required for further operation.</p>
<p>Once successfuly authenticated, <var>data</var> of a <var>block</var> can be read using <code>mifare_classic_read</code>() and written using <code>mifare_classic_write</code>().</p>
<p>Value-blocks can be easily accessed using the <code>mifare_classic_read_value</code>() and <code>mifare_classic_init_value</code>() functions. Additional functions are available for such <var>blocks</var>: <code>mifare_classic_increment</code>() and <code>mifare_classic_decrement</code>() increment or decrement the value of the provided <var>block</var> by <var>amount</var> and store the result in the target's internal data register. The value in this register can also be loaded with the value from another <var>block</var> using <code>mifare_classic_restore</code>(). Writing back the value of the target's internal data register to a <var>block</var> is requested using <code>mifare_classic_transfer</code>().</p>
<p>Permissions for a data <var>block</var> can be fetched using <code>mifare_classic_get_data_block_permission</code>(). The access <var>permission</var> to be checkf for key <var>key_type</var> is one of <var>MCAB_R</var>, <var>MCAB_W</var>, <var>MCAB_I or</var> <var>MCAB_D</var>; respectively for read, write, increment and decrement permissions.</p>
<p><code>mifare_classic_get_trailer_block_permission</code>() acts like <code>mifare_classic_get_data_block_permission</code>() but the available <var>permissions</var> are <var>MCAB_READ_KEYA</var>, <var>MCAB_READ_KEYB</var>, <var>MCAB_READ_ACCESS_BITS</var>, <var>MCAB_WRITE_ACCESS_BITS</var>, <var>MCAB_READ_KEYB and</var> <var>MCAB_WRITE_KEYB</var>.</p>
<p>A whole sector can be reset to factory defaults using <code>mifare_classic_format_sector</code>().</p>
<p>The <code>mifare_classic_trailer_block</code>() is a convenience function for building a trailer block <var>block</var> given a A key <var>key_a</var>; access bits for the blocks of the sector <var>ab_0</var>, <var>ab_1 and</var> <var>ab_2</var>; and a B key <var>key_b</var>.</p>
<p>The <code>mifare_classic_block_sector</code>(), function returns the number of the sector holding <var>block</var>.</p>
<p>The <code>mifare_classic_sector_first_block</code>(), <code>mifare_classic_sector_block_count</code>(), <code>mifare_classic_sector_last_block</code>() or the complement of the <code>mifare_classic_block_sector</code>() function and return various block-level information about the provided <var>sector</var>.</p> <h2>RETURN VALUES</h2>
<p>Unless stated otherwise, all functions return a value greater than or equal to <var>0</var> on success or <var>-1</var> on failure.</p> <h2>SEE ALSO</h2>
<p>freefare(3), <a href="/docs/linux/man/3-mad/">mad</a>(3)</p> <h2>AUTHORS</h2>
<p>Romain Tartiere ⟨romain@blogreen.org⟩ <br/> Romuald Conty ⟨romuald@libnfc.org⟩</p>
