---
title: "mlx5dv_wr_set_mkey_sig_block(3)"
name: "mlx5dv_wr_set_mkey_sig_block"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mlx5dv_wr_set_mkey_sig_block/"
description: "mlx5dv_wr_set_mkey_sig_block – Configure a MKEY for block signature (data integrity) operation."
---

<p>mlx5dv_wr_set_mkey_sig_block – Configure a MKEY for block signature (data integrity) operation.</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include <b>&lt;infiniband/mlx5dv.h&gt;</b>
static <b>inline</b> void mlx5dv_wr_set_mkey_sig_block(<b>struct</b> mlx5dv_qp_ex *mqp,
                                                const <b>struct</b> mlx5dv_sig_block_attr *attr)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Configure a MKEY with block-level data protection properties. With this, the device can add/modify/strip/validate integrity fields per block when transmitting data from memory to network and when receiving data from network to memory.</p>
<p>This setter can be optionally called after a MKEY configuration work request posting has started using <b>mlx5dv_wr_mkey_configure</b>(3). Configuring block signature properties to a MKEY is done by describing what kind of signature is required (or expected) in two domains: the wire domain and the memory domain.</p>
<p>The MKEY represents a virtually contiguous memory, by configuring a layout to it. The memory signature domain describes whether data in this virtually contiguous memory includes integrity fields, and if so, what kind(<b>enum mlx5dv_sig_type</b>) and what block size(<b>enum</b> <b>mlx5dv_block_size</b>).</p>
<p>The wire signature domain describes the same kind of properties for the data as it is seen on the wire. Now, depending on the actual operation that happens (TX or RX), the device will do the “right thing” based on the signature configurations of the two domains.</p> <h3>Example 1:</h3>
<p>Memory signature domain is configured for CRC32 every 512B block.</p>
<p>Wire signature domain is configured for no signature.</p>
<p>A SEND is issued using the MKEY as a local key.</p>
<p>Result: device will gather the data with the CRC32 fields from the MKEY (using whatever layout configured to the MKEY to locate the actual memory), validate each CRC32 against the previous 512 bytes of data, strip the CRC32 field, and transmit only 512 bytes of data to the wire.</p> <h3>Example 1.1:</h3>
<p>Same as above, but a RECV is issued with the same key, and RX happens.</p>
<p>Result: device will receive the data from the wire, scatter it to the MKEY (using whatever layout configured to the MKEY to locate the actual memory), generating and scattering additional CRC32 field after every 512 bytes that are scattered.</p> <h3>Example 2:</h3>
<p>Memory signature domain is configured for no signature.</p>
<p>Wire signature domain is configured for T10DIF every 4K block.</p>
<p>The MKEY is sent to a remote node that issues a RDMA_READ to this MKEY.</p>
<p>Result: device will gather the data from the MKEY (using whatever layout configured to the MKEY to locate the actual memory), transmit it to the wire while generating an additional T10DIF field every 4K of data.</p> <h3>Example 2.1:</h3>
<p>Same as above, but remote node issues a RDMA_WRITE to this MKEY.</p>
<p>Result: Device will receive the data from the wire, validate each T10DIF field against the previous 4K of data, strip the T10DIF field, and scatter the data alone to the MKEY (using whatever layout configured to the MKEY to locate the actual memory).</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>mqp</i></dt> 

<dd> <pre>  The QP where an MKEY configuration work request was created by
    </pre> </dd></dl> <p><b>mlx5dv_wr_mkey_configure()</b>.</p> <dl> 
<dt><i>attr</i></dt> 
<dd>Block signature attributes to set for the MKEY.</dd>
</dl> <h3>Block signature attributes</h3>
<p>Block signature attributes describe the input and output data structures in memory and wire domains.</p>
<dl> 
 
<dd> <pre><b>struct</b> mlx5dv_sig_block_attr {
    const <b>struct</b> mlx5dv_sig_block_domain *mem;
    const <b>struct</b> mlx5dv_sig_block_domain *wire;
    uint32_t flags;
    uint8_t check_mask;
    uint8_t copy_mask;
    uint64_t comp_mask;
};
    </pre> </dd>
</dl>
<dl> 
<dt><i>mem</i></dt> 
<dd>A pointer to the signature configuration for the memory domain or NULL if the domain does not have a signature.</dd> 
<dt><i>wire</i></dt> 
<dd>A pointer to the signature configuration for the wire domain or NULL if the domain does not have a signature.</dd> 
<dt><i>flags</i></dt> 
<dd>A bitwise OR of the various values described below.</dd>
</dl> <dl> 
<dt><b>MLX5DV_SIG_BLOCK_ATTR_FLAG_COPY_MASK</b></dt> 
<dd>If the bit is not set, then <i>copy_mask</i> is ignored. See details in the <i>copy_mask</i> description.</dd>
</dl> <dl> 
<dt><i>check_mask</i></dt> 
<dd>Each bit of <i>check_mask</i> corresponds to a byte of the signature field in input domain. Byte of the input signature is checked if corresponding bit in <i>check_mask</i> is set. Bits not relevant to the signature type are ignored.</dd>
</dl> <p>Layout of <i>check_mask</i>.</p>
<table> <tr style="border-bottom-style: solid;"> <td>check_mask (bits)</td> <td>7</td> <td>6</td> <td>5</td> <td>4</td> <td>3</td> <td>2</td> <td>1</td> <td>0</td> </tr> <tr> <td>T10-DIF (bytes)</td> <td>GUARD[1]</td> <td>GUARD[0]</td> <td>APP[1]</td> <td>APP[0]</td> <td>REF[3]</td> <td>REF[2]</td> <td>REF[1]</td> <td>REF[0]</td> </tr> <tr> <td>CRC32C/CRC32 (bytes)</td> <td>3</td> <td>2</td> <td>1</td> <td>0</td> <td></td> <td></td> <td></td> <td></td> </tr> <tr> <td>CRC64_XP10 (bytes)</td> <td>7</td> <td>6</td> <td>5</td> <td>4</td> <td>3</td> <td>2</td> <td>1</td> <td>0</td> </tr>
</table>
<p>Common used masks are defined in <b>enum mlx5dv_sig_mask</b>. Other masks are also supported. Follow the above table to define a custom mask. For example, this can be useful for the application tag field of the T10DIF signature. Using the application tag is out of the scope of the T10DIF specification and depends on the implementation. <i>check_mask</i> allows validating a part of the application tag if needed.</p> <dl> 
<dt><i>copy_mask</i></dt> 
<dd>A mask to specify what part of the signature is copied from the source domain to the destination domain. The copy mask is usually calculated automatically. The signature is copied if the same signature type is configurted on both domains. The parts of the T10-DIF are compared and handled independetly.</dd>
</dl> <p>If <b>MLX5DV_SIG_BLOCK_ATTR_FLAG_COPY_MASK</b> is set, the <i>copy_mask</i> attribute overrides the calculated value of the copy mask. Otherwise, <i>copy_mask</i> is ignored.</p>
<p>Each bit of <i>copy_mask</i> corresponds to a byte of the signature field. If corresponding bit in <i>copy_mask</i> is set, byte of the signature field is copied from the input domain to the output domain. Calculation according to the output domain configuration is not performed in this case. Bits not relevant to the signature type are ignored. <i>copy_mask</i> may be used only if input and output domains have the same structure, i.e. same block size and signature type. The MKEY configuration will fail if <b>MLX5DV_SIG_BLOCK_ATTR_FLAG_COPY_MASK</b> is set but the domains have different signature structures.</p>
<p>The predefined masks are available in <b>enum mlx5dv_sig_mask</b>. It is also supported to specify a user-defined mask. Follow the table in <i>check_mask</i> description to define a custom mask.</p>
<p><i>copy_mask</i> can be useful when some bytes of the signature are not known in advance, hence can’t be checked, but shall be preserved. In this case corresponding bits should be cleared in <i>check_mask</i> and set in <i>copy_mask</i>.</p> <dl> 
<dt><i>comp_mask</i></dt> 
<dd>Reserved for future extension, must be 0 now.</dd>
</dl> <h3>Block signature domain</h3>
<dl> 
 
<dd> <pre><b>struct</b> mlx5dv_sig_block_domain {
    <b>enum</b> mlx5dv_sig_type sig_type;
    <b>union</b> {
        const <b>struct</b> mlx5dv_sig_t10dif *dif;
        const <b>struct</b> mlx5dv_sig_crc *crc;
    } sig;
    <b>enum</b> mlx5dv_block_size block_size;
    uint64_t comp_mask;
};
    </pre> </dd>
</dl>
<dl> 
<dt><i>sig_type</i></dt> 
<dd>The signature type for this domain, one of the following</dd>
</dl> <dl> 
<dt><b>MLX5DV_SIG_TYPE_T10DIF</b></dt> 
<dd>The block-level data protection defined in the T10 specifications (T10 SBC-3).</dd> 
<dt><b>MLX5DV_SIG_TYPE_CRC</b></dt> 
<dd>The block-level data protection based on cyclic redundancy check (CRC). The specific type of CRC is defined in <i>sig</i>.</dd>
</dl> <dl> 
<dt><i>sig</i></dt> 
<dd>Depending on <i>sig_type</i>, this is the per signature type specific configuration.</dd> 
<dt><i>block_size</i></dt> 
<dd>The block size for this domain, one of <b>enum mlx5dv_block_size</b>.</dd> 
<dt><i>comp_mask</i></dt> 
<dd>Reserved for future extension, must be 0 now.</dd>
</dl> <h3>CRC signature</h3>
<dl> 
 
<dd> <pre><b>struct</b> mlx5dv_sig_crc {
    <b>enum</b> mlx5dv_sig_crc_type type;
    uint64_t seed;
};
    </pre> </dd>
</dl>
<dl> 
<dt><i>type</i></dt> 
<dd>The specific CRC type, one of the following.</dd>
</dl> <dl> 
<dt><b>MLX5DV_SIG_CRC_TYPE_CRC32</b></dt> 
<dd>CRC32 signature is created by calculating a 32-bit CRC defined in Fibre Channel Physical and Signaling Interface (FC-PH), ANSI X3.230:1994.</dd> 
<dt><b>MLX5DV_SIG_CRC_TYPE_CRC32C</b></dt> 
<dd>CRC32C signature is created by calculating a 32-bit CRC called the Castagnoli CRC, defined in the Internet Small Computer Systems Interface (iSCSI) rfc3720.</dd> 
<dt><b>MLX5DV_SIG_CRC_TYPE_CRC64_XP10</b></dt> 
<dd>CRC64_XP10 signature is created by calculating a 64-bit CRC defined in Microsoft XP10 compression standard.</dd>
</dl> <dl> 
<dt><i>seed</i></dt> 
<dd>A seed for the CRC calculation per block. Bits not relevant to the CRC type are ignored. For example, all bits are used for CRC64_XP10, but only the 32 least significant bits are used for CRC32/CRC32C.</dd>
</dl> <p>Only the following values are supported as a seed: CRC32/CRC32C - 0, 0xFFFFFFFF(UINT32_MAX); CRC64_XP10 - 0, 0xFFFFFFFFFFFFFFFF(UINT64_MAX).</p> <h3>T10DIF signature</h3>
<p>T10DIF signature is defined in the T10 specifications (T10 SBC-3) for block-level data protection. The size of data block protected by T10DIF must be modulo 8bytes as required in the T10DIF specifications. Note that when setting the initial LBA value to <i>ref_tag</i>, it should be the value of the first block to be transmitted.</p>
<dl> 
 
<dd> <pre><b>struct</b> mlx5dv_sig_t10dif {
    <b>enum</b> mlx5dv_sig_t10dif_bg_type bg_type;
    uint16_t bg;
    uint16_t app_tag;
    uint32_t ref_tag;
    uint16_t flags;
};
    </pre> </dd>
</dl>
<dl> 
<dt><i>bg_type</i></dt> 
<dd>The block guard type to be used, one of the following.</dd>
</dl> <dl> 
<dt><b>MLX5DV_SIG_T10DIF_CRC</b></dt> 
<dd>Use CRC in the block guard field as required in the T10DIF specifications.</dd> 
<dt><b>MLX5DV_SIG_T10DIF_CSUM</b></dt> 
<dd>Use IP checksum instead of CRC in the block guard field.</dd>
</dl> <dl> 
<dt><i>bg</i></dt> 
<dd>A seed for the block guard calculation per block.</dd>
</dl> <p>The following values are supported as a seed: 0, 0xFFFF(UINT16_MAX).</p> <dl> 
<dt><i>app_tag</i></dt> 
<dd>An application tag to generate or validate.</dd> 
<dt><i>ref_tag</i></dt> 
<dd>A reference tag to generate or validate.</dd> 
<dt><i>flags</i></dt> 
<dd>Flags for the T10DIF attributes, one of the following.</dd>
</dl> <dl> 
<dt><b>MLX5DV_SIG_T10DIF_FLAG_REF_REMAP</b></dt> 
<dd>Increment reference tag per block.</dd> 
<dt><b>MLX5DV_SIG_T10DIF_FLAG_APP_ESCAPE</b></dt> 
<dd>Do not check block guard if application tag is 0xFFFF.</dd> 
<dt><b>MLX5DV_SIG_T10DIF_FLAG_APP_REF_ESCAPE</b></dt> 
<dd>Do not check block guard if application tag is 0xFFFF and reference tag is 0xFFFFFFFF.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>This function does not return a value.</p>
<p>In case of error, user will be notified later when completing the DV WRs chain.</p> <h2>Notes</h2>
<p>A DEVX context should be opened by using <b><a href="/docs/linux/man/3-mlx5dv_open_device/">mlx5dv_open_device</a></b>(3).</p>
<p>MKEY must be created with <b>MLX5DV_MKEY_INIT_ATTR_FLAGS_BLOCK_SIGNATURE</b> flag.</p>
<p>The last operation posted on the supplied QP should be <b>mlx5dv_wr_mkey_configure</b>(3), or one of its related setters, and the operation must still be open (no doorbell issued).</p>
<p>In case of <b>ibv_wr_complete()</b> failure or calling to <b>ibv_wr_abort()</b>, the MKey may be left in an unknown state. The next configuration of it should not assume any previous state of the MKey, i.e. signature/crypto should be re-configured or reset, as required. For example, assuming <b>mlx5dv_wr_set_mkey_sig_block()</b> and then <b>ibv_wr_abort()</b> were called, then on the next configuration of the MKey, if signature is not needed, it should be reset using <b>MLX5DV_MKEY_CONF_FLAG_RESET_SIG_ATTR</b>.</p> <h2>SEE ALSO</h2>
<p><b>mlx5dv_wr_mkey_configure</b>(3), <b><a href="/docs/linux/man/3-mlx5dv_create_mkey/">mlx5dv_create_mkey</a></b>(3), <b><a href="/docs/linux/man/3-mlx5dv_destroy_mkey/">mlx5dv_destroy_mkey</a></b>(3)</p> <h2>AUTHORS</h2>
<p>Oren Duer <a href="mailto:oren@nvidia.com">oren@nvidia.com</a></p>
<p>Sergey Gorenko <a href="mailto:sergeygo@nvidia.com">sergeygo@nvidia.com</a></p>
