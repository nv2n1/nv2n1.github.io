---
title: "mlx5dv_wr_set_mkey_crypto(3)"
name: "mlx5dv_wr_set_mkey_crypto"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mlx5dv_wr_set_mkey_crypto/"
description: "mlx5dv_wr_set_mkey_crypto – Configure a MKey for crypto operation."
---

<p>mlx5dv_wr_set_mkey_crypto – Configure a MKey for crypto operation.</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include <b>&lt;infiniband/mlx5dv.h&gt;</b>
static <b>inline</b> void
mlx5dv_wr_set_mkey_crypto(<b>struct</b> mlx5dv_qp_ex *mqp,
              const <b>struct</b> mlx5dv_crypto_attr *attr);
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Configure a MKey with crypto properties. With this, the device will encrypt/decrypt data when transmitting data from memory to network and when receiving data from network to memory.</p>
<p>In order to configure MKey with crypto properties, the MKey should be created with <b>MLX5DV_MKEY_INIT_ATTR_FLAGS_CRYPTO</b>. MKey that was created with <b>MLX5DV_MKEY_INIT_ATTR_FLAGS_CRYPTO</b> must have crypto properties configured to it before it can be used, i.e. this setter must be called before the MKey can be used or else traffic will fail, generating a CQE with error. A call to this setter on a MKey that already has crypto properties configured to it will override existing crypto properties.</p>
<p>Configuring crypto properties to a MKey is done by specifying the crypto standard that should be used and its attributes, and also by providing the Data Encryption Key (DEK) to be used for the encryption/decryption itself.</p>
<p>The MKey represents a virtually contiguous memory, by configuring a layout to it. The crypto properties of the MKey describe whether data in this virtually contiguous memory is encrypted or in plaintext, and whether it should be encrypted/decrypted before transmitting it or after receiving it. Depending on the actual operation that happens (TX or RX), the device will do the “right thing” based on the crypto properties configured in the MKey.</p>
<p>MKeys can be configured with both crypto and signature properties at the same time by calling both <b>mlx5dv_wr_set_mkey_crypto()</b>(3) and <b>mlx5dv_wr_set_mkey_sig_block()</b>(3). In this case, both crypto and signature operations will be performed according to the crypto and signature properties configured in the MKey, and the order of operations will be determined by the <i>signature_crypto_order</i> property.</p> <h3>Example 1 (corresponds to row F in the table below):</h3>
<p>Memory signature domain is not configured, and memory data is encrypted.</p>
<p>Wire signature domain is not configured, and wire data is in plaintext.</p>
<p><i>encrypt_on_tx</i> is set to false, and because signature is not configured, <i>signature_crypto_order</i> value doesn’t matter.</p>
<p>A SEND is issued using the MKey as a local key.</p>
<p>Result: device will gather the encrypted data from the MKey (using whatever layout configured to the MKey to locate the actual memory), decrypt it using the supplied DEK and transmit the decrypted data to the wire.</p> <h3>Example 1.1:</h3>
<p>Same as above, but a RECV is issued with the same MKey, and RX happens.</p>
<p>Result: device will receive the data from the wire, encrypt it using the supplied DEK and scatter it to the MKey (using whatever layout configured to the MKey to locate the actual memory).</p> <h3>Example 2 (corresponds to row C in the table below):</h3>
<p>Memory signature domain is configured for no signature, and memory data is in plaintext.</p>
<p>Wire signature domain is configured for T10DIF every 512 Bytes block, and wire data (including the T10DIF) is encrypted.</p>
<p><i>encrypt_on_tx</i> is set to true and <i>signature_crypto_order</i> is set to be <b>MLX5DV_SIGNATURE_CRYPTO_ORDER_SIGNATURE_BEFORE_CRYPTO_ON_TX</b>. <i>data_unit_size</i> is set to <b>MLX5DV_BLOCK_SIZE_520</b>.</p>
<p>The MKey is sent to a remote node that issues a RDMA_READ to this MKey.</p>
<p>Result: device will gather the data from the MKey (using whatever layout configured to the MKey to locate the actual memory), generate an additional T10DIF field every 512B of data, encrypt the data and the newly generated T10DIF field using the supplied DEK, and transmit it to the wire.</p> <h3>Example 2.1:</h3>
<p>Same as above, but remote node issues a RDMA_WRITE to this MKey.</p>
<p>Result: device will receive the data from the wire, decrypt the data using the supplied DEK, validate each T10DIF field against the previous 512B of data, strip the T10DIF field, and scatter the data alone to the MKey (using whatever layout configured to the MKey to locate the actual memory).</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>mqp</i></dt> 
<dd>The QP where an MKey configuration work request was created by <b>mlx5dv_wr_mkey_configure()</b>.</dd> 
<dt><i>attr</i></dt> 
<dd>Crypto attributes to set for the MKey.</dd>
</dl> <h3>Crypto Attributes</h3>
<p>Crypto attributes describe the format (encrypted or plaintext) and layout of the input and output data in memory and wire domains, the crypto standard that should be used and its attributes.</p>
<dl> 
 
<dd> <pre><b>struct</b> mlx5dv_crypto_attr {
    <b>enum</b> mlx5dv_crypto_standard crypto_standard;
    bool encrypt_on_tx;
    <b>enum</b> mlx5dv_signature_crypto_order signature_crypto_order;
    <b>enum</b> mlx5dv_block_size data_unit_size;
    char initial_tweak[16];
    <b>struct</b> mlx5dv_dek *dek;
    char keytag[8];
    uint64_t comp_mask;
};
    </pre> </dd>
</dl>
<dl> 
<dt><i>crypto_standard</i></dt> 
<dd>The encryption standard that should be used, currently can only be the following value</dd>
</dl> <dl> 
<dt><b>MLX5DV_CRYPTO_STANDARD_AES_XTS</b></dt> 
<dd>The AES-XTS encryption standard defined in IEEE Std 1619-2007.</dd>
</dl> <dl> 
<dt><i>encrypt_on_tx</i></dt> 
<dd>If set, memory data will be encrypted during TX and wire data will be decrypted during RX. If not set, memory data will be decrypted during TX and wire data will be encrypted during RX.</dd> 
<dt><i>signature_crypto_order</i></dt> 
<dd>Controls the order between crypto and signature operations (Please see detailed table below). Relevant only if signature is configured. Can be one of the following values</dd>
</dl> <dl> 
<dt><b>MLX5DV_SIGNATURE_CRYPTO_ORDER_SIGNATURE_AFTER_CRYPTO_ON_TX</b></dt> 
<dd>During TX, first perform crypto operation (encrypt/decrypt based on <i>encrypt_on_tx</i>) and then signature operation on memory data. During RX, first perform signature operation and then crypto operation (encrypt/decrypt based on <i>encrypt_on_tx</i>) on wire data.</dd> 
<dt><b>MLX5DV_SIGNATURE_CRYPTO_ORDER_SIGNATURE_BEFORE_CRYPTO_ON_TX</b></dt> 
<dd>During TX, first perform signature operation and then crypto operation (encrypt/decrypt based on <i>encrypt_on_tx</i>) on memory data. During RX, first perform crypto operation (encrypt/decrypt based on <i>encrypt_on_tx</i>) and then signature operation on wire data.</dd>
</dl>
<p>Table: <i>signature_crypto_order</i> and <i>encrypt_on_tx</i> Meaning.</p>
<p>The table describes the possible data layouts in memory and wire domains, and the order in which crypto and signature operations are performed according to <i>signature_crypto_order</i>, <i>encrypt_on_tx</i> and signature configuration.</p>
<p>Memory column represents the data layout in the memory domain.</p>
<p>Wire column represents the data layout in the wire domain.</p>
<p>There are three possible operations that can be performed by the device on the data when processing it from memory to wire and from wire to memory:</p>
<dl> 
<dt>1.</dt> 
<dd>Crypto operation.</dd> 
<dt>2.</dt> 
<dd>Signature operation in memory domain.</dd> 
<dt>3.</dt> 
<dd>Signature operation in wire domain.</dd>
</dl>
<p>Op1, Op2 and Op3 columns represent these operations. On TX, Op1, Op2 and Op3 are performed on memory data to produce the data layout that is specified in Wire column. On RX, Op3, Op2 and Op1 are performed on wire data to produce the data layout specified in Memory column. “SIG.mem” and “SIG.wire” represent the signature operation that is performed in memory and wire domains respectively. None means no operation is performed. The exact signature operations are determined by the signature attributes configured by <b>mlx5dv_wr_set_mkey_sig_block()</b>.</p>
<p>encrypt_on_tx and signature_crypto_order columns represent the values that <i>encrypt_on_tx</i> and <i>signature_crypto_order</i> should have in order to achieve such behavior.</p>

<table> <tr style="border-bottom-style: solid;"> <td></td> <td>Memory</td> <td>Op1</td> <td>Op2</td> <td>Op3</td> <td>Wire</td> <td>encrypt_on_tx</td> <td>signature_crypto_order</td> </tr> <tr> <td>A</td> <td>data</td> <td>Encrypt on TX</td> <td>SIG.mem = none</td> <td>SIG.wire = none</td> <td>enc(data)</td> <td>True</td> <td>Doesn’t matter</td> </tr> <tr> <td></td> <td></td> <td></td> <td></td> <td></td> <td></td> <td></td> <td></td> </tr> <tr> <td>B</td> <td>data</td> <td>Encrypt On TX</td> <td>SIG.mem = none</td> <td>SIG.wire = SIG</td> <td>enc(data)+SIG</td> <td>True</td> <td>SIGNATURE_AFTER_CRYPTO_ON_TX</td> </tr> <tr> <td></td> <td></td> <td></td> <td></td> <td></td> <td></td> <td></td> <td></td> </tr> <tr> <td>C</td> <td>data</td> <td>SIG.mem = none</td> <td>SIG.wire = SIG</td> <td>Encrypt on TX</td> <td>enc(data+SIG)</td> <td>True</td> <td>SIGNATURE_BEFORE_CRYPTO_ON_TX</td> </tr> <tr> <td></td> <td></td> <td></td> <td></td> <td></td> <td></td> <td></td> <td></td> </tr> <tr> <td>D</td> <td>data+SIG</td> <td>SIG.mem = SIG</td> <td>SIG.wire = none</td> <td>Encrypt on TX</td> <td>enc(data)</td> <td>True</td> <td>SIGNATURE_BEFORE_CRYPTO_ON_TX</td> </tr> <tr> <td></td> <td></td> <td></td> <td></td> <td></td> <td></td> <td></td> <td></td> </tr> <tr> <td>E</td> <td>data+SIG1</td> <td>SIG.mem = SIG1</td> <td>SIG.wire = SIG2</td> <td>Encrypt on TX</td> <td>enc(data+SIG2)</td> <td>True</td> <td>SIGNATURE_BEFORE_CRYPTO_ON_TX</td> </tr> <tr> <td></td> <td></td> <td></td> <td></td> <td></td> <td></td> <td></td> <td></td> </tr> <tr> <td>F</td> <td>enc(data)</td> <td>Decrypt on TX</td> <td>SIG.mem = none</td> <td>SIG.wire = none</td> <td>data</td> <td>False</td> <td>Doesn’t matter</td> </tr> <tr> <td></td> <td></td> <td></td> <td></td> <td></td> <td></td> <td></td> <td></td> </tr> <tr> <td>G</td> <td>enc(data)</td> <td>Decrypt on TX</td> <td>SIG.mem = none</td> <td>SIG.wire = SIG</td> <td>data+SIG</td> <td>False</td> <td>SIGNATURE_AFTER_CRYPTO_ON_TX</td> </tr> <tr> <td></td> <td></td> <td></td> <td></td> <td></td> <td></td> <td></td> <td></td> </tr> <tr> <td>H</td> <td>enc(data+SIG)</td> <td>Decrypt on TX</td> <td>SIG.mem = SIG</td> <td>SIG.wire = none</td> <td>data</td> <td>False</td> <td>SIGNATURE_AFTER_CRYPTO_ON_TX</td> </tr> <tr> <td></td> <td></td> <td></td> <td></td> <td></td> <td></td> <td></td> <td></td> </tr> <tr> <td>I</td> <td>enc(data+SIG1)</td> <td>Decrypt on TX</td> <td>SIG.mem = SIG1</td> <td>SIG.wire = SIG2</td> <td>data+SIG2</td> <td>False</td> <td>SIGNATURE_AFTER_CRYPTO_ON_TX</td> </tr> <tr> <td></td> <td></td> <td></td> <td></td> <td></td> <td></td> <td></td> <td></td> </tr> <tr> <td>J</td> <td>enc(data)+SIG</td> <td>SIG.mem = SIG</td> <td>SIG.wire = none</td> <td>Decrypt on TX</td> <td>data</td> <td>False</td> <td>SIGNATURE_BEFORE_CRYPTO_ON_TX</td> </tr>
</table>
<p>Notes:</p>
<ul> <li>“Encrypt on TX” also means “Decrypt on RX”, and “Decrypt on TX” also means “Encrypt on RX”.</li> <li>When signature properties are not configured in the MKey, only crypto operations will be performed. Thus, <i>signature_crypto_order</i> has no meaning in this case (rows A and F), and it can be set to either one of its values.</li>
</ul> <dl> 
<dt><i>data_unit_size</i></dt> 
<dd>For storage, this will normally be the storage block size. The tweak is incremented after each <i>data_unit_size</i> during the encryption. can be one of <b>enum mlx5dv_block_size</b>.</dd> 
<dt><i>initial_tweak</i></dt> 
<dd>A value to be used during encryption of each data unit. Must be supplied in little endian. This value is incremented by the device for every data unit in the message. For storage encryption, this will normally be the LBA of the first block in the message, so that the increments represent the LBAs of the rest of the blocks in the message.</dd> 
<dt><i>dek</i></dt> 
<dd>The DEK to be used for the crypto operations. This DEK must be pre-loaded to the device using <b>mlx5dv_dek_create()</b>.</dd> 
<dt><i>key_tag</i></dt> 
<dd>A tag that verifies that the correct DEK is being used. <i>key_tag</i> is optional and is valid only if the DEK was created with <b>has_keytag</b> set to true. If so, it must match the key tag that was provided when the DEK was created. Supllied in plaintext.</dd> 
<dt><i>comp_mask</i></dt> 
<dd>Reserved for future extension, must be 0 now.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>This function does not return a value.</p>
<p>In case of error, user will be notified later when completing the DV WRs chain.</p> <h2>NOTES</h2>
<p>MKey must be created with <b>MLX5DV_MKEY_INIT_ATTR_FLAGS_CRYPTO</b> flag.</p>
<p>The last operation posted on the supplied QP should be <b>mlx5dv_wr_mkey_configure</b>(3), or one of its related setters, and the operation must still be open (no doorbell issued).</p>
<p>In case of <b>ibv_wr_complete()</b> failure or calling to <b>ibv_wr_abort()</b>, the MKey may be left in an unknown state. The next configuration of it should not assume any previous state of the MKey, i.e. signature/crypto should be re-configured or reset, as required. For example, assuming <b>mlx5dv_wr_set_mkey_sig_block()</b> and then <b>ibv_wr_abort()</b> were called, then on the next configuration of the MKey, if signature is not needed, it should be reset using <b>MLX5DV_MKEY_CONF_FLAG_RESET_SIG_ATTR</b>.</p>
<p>When configuring a MKey with AES-XTS crypto offload, and using the former for traffic (send/receive), the amount of data to send/receive must meet one of the following conditions for successful encryption/decryption process (per AES-XTS spec):</p>
<p>Let’s refer to the amount of data to send/receive as `job_size' 1.job_size % <i>data_unit_size</i> == 0 2.(job_size % 16 == 0) &amp;&amp; (job_size % <i>data_unit_size</i> &lt;= <i>data_unit_size</i> - 16)</p>
<p>For example: When <i>data_unit_size</i> = 512B: 1. job_size = 512B is valid (1 holds). 2. job_size = 128B is valid (2 holds). 3. job_size = 47B is invalid (neither 1 nor 2 holds).</p>
<p>When <i>data_unit_size</i> = 520B: 1. job_size = 520B is valid (1 holds). 2. job_size = 496B is valid (2 holds). 3. job_size = 512B is invalid (neither 1 nor 2 holds).</p> <h2>SEE ALSO</h2>
<p><b>mlx5dv_wr_mkey_configure</b>(3), <b>mlx5dv_wr_set_mkey_sig_block</b>(3), <b><a href="/docs/linux/man/3-mlx5dv_create_mkey/">mlx5dv_create_mkey</a></b>(3), <b><a href="/docs/linux/man/3-mlx5dv_destroy_mkey/">mlx5dv_destroy_mkey</a></b>(3), <b>mlx5dv_crypto_login</b>(3), <b>mlx5dv_crypto_login_create</b>(3), <b>mlx5dv_dek_create</b>(3)</p> <h2>AUTHORS</h2>
<p>Oren Duer <a href="mailto:oren@nvidia.com">oren@nvidia.com</a></p>
<p>Avihai Horon <a href="mailto:avihaih@nvidia.com">avihaih@nvidia.com</a></p>
<p>Maher Sanalla <a href="mailto:msanalla@nvidia.com">msanalla@nvidia.com</a></p>
