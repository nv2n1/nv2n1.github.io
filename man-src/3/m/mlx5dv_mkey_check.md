---
title: "mlx5dv_mkey_check(3)"
name: "mlx5dv_mkey_check"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mlx5dv_mkey_check/"
description: "mlx5dv_mkey_check – Check a MKEY for errors"
---

<p>mlx5dv_mkey_check – Check a MKEY for errors</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include <b>&lt;infiniband/mlx5dv.h&gt;</b>
int mlx5dv_mkey_check(<b>struct</b> mlx5dv_mkey *mkey,
              <b>struct</b> mlx5dv_mkey_err *err_info);
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Checks <i>mkey</i> for errors and provides the result in <i>err_info</i> on success.</p>
<p>This should be called after using a MKEY configured with signature validation in a transfer operation. While the transfer operation itself may be completed successfully (i.e. no transport related errors occurred), there still may be errors related to the integrity of the data. The first of these errors is reported to the MKEY and kept there until application software queries it by calling this API.</p>
<p>The type of error indicates which part of the signature was bad (guard, reftag or apptag). Also provided is the actual calculated value based on the transferred data, and the expected value based on the signature fields. Last part provided is the offset in the transfer that caused the error.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>mkey</i></dt> 
<dd>The MKEY to check for errors.</dd> 
<dt><i>err_info</i></dt> 
<dd>The result of the MKEY check, information about the errors detected, if any.</dd>
<dd> <pre><b>struct</b> mlx5dv_mkey_err {
    <b>enum</b> mlx5dv_mkey_err_type err_type;
    <b>union</b> {
        <b>struct</b> mlx5dv_sig_err sig;
    } err;
};
    </pre> </dd></dl>
<dl> 
<dt><i>err_type</i></dt> 
<dd>What kind of error happened. If several errors exist in one block verified by the device, only the first of them is reported, according to the order specified in T10DIF specification, which is: <b>MLX5DV_MKEY_SIG_BLOCK_BAD_GUARD</b>, <b>MLX5DV_MKEY_SIG_BLOCK_BAD_APPTAG</b>, <b>MLX5DV_MKEY_SIG_BLOCK_BAD_REFTAG</b>.</dd>
</dl> <dl> 
<dt><b>MLX5DV_MKEY_NO_ERR</b></dt> 
<dd>No error is detected for the MKEY.</dd> 
<dt><b>MLX5DV_MKEY_SIG_BLOCK_BAD_GUARD</b></dt> 
<dd>A signature error was detected in CRC/CHECKSUM for T10-DIF or CRC32/CRC32C/CRC64_XP10 (depends on the configured signature type). Additional information about the error is provided in <b>struct</b> <b>mlx5dv_sig_err</b> of <i>err</i>.</dd> 
<dt><b>MLX5DV_MKEY_SIG_BLOCK_BAD_REFTAG</b></dt> 
<dd>A signature error was detected in the reference tag. This kind of signature error is relevant for T10-DIF only. Additional information about the error is provided in <b>struct</b> <b>mlx5dv_sig_err</b> of <i>err</i>.</dd> 
<dt><b>MLX5DV_MKEY_SIG_BLOCK_BAD_APPTAG</b></dt> 
<dd>A signature error was detected in the application tag. This kind of signature error is relevant for T10-DIF only. Additional information about the error is provided in <b>struct</b> <b>mlx5dv_sig_err</b> of <i>err</i>.</dd>
</dl> <dl> 
<dt><i>err</i></dt> 
<dd>Information about the detected error if <i>err_type</i> is not <b>MLX5DV_MKEY_NO_ERR</b>. Otherwise, its value is not defined.</dd>
</dl> <h3>Signature error</h3>
<dl> 
 
<dd> <pre><b>struct</b> mlx5dv_sig_err {
    uint64_t actual_value;
    uint64_t expected_value;
    uint64_t offset;
};
    </pre> </dd>
</dl>
<dl> 
<dt><i>actual_value</i></dt> 
<dd>The actual value that was calculated from the transferred data.</dd> 
<dt><i>expected_value</i></dt> 
<dd>The expected value based on what appears in the signature respected field.</dd> 
<dt><i>offset</i></dt> 
<dd>The offset within the transfer where the error happened. In block signature, this is guaranteed to be a block boundary offset.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>0 on success or the value of errno on failure (which indicates the failure reason).</p> <h2>NOTES</h2>
<p>A DEVX context should be opened by using <b><a href="/docs/linux/man/3-mlx5dv_open_device/">mlx5dv_open_device</a></b>(3).</p>
<p>Checking the MKEY for errors should be done after the application knows the data transfer that was using the MKEY has finished. Application should wait for the respected completion (if this was a local MKEY) or wait for a received message from a peer (if this was a remote MKEY).</p> <h2>SEE ALSO</h2>
<p><b>mlx5dv_wr_mkey_configure</b>(3), <b>mlx5dv_wr_set_mkey_sig_block</b>(3), <b><a href="/docs/linux/man/3-mlx5dv_create_mkey/">mlx5dv_create_mkey</a></b>(3), <b><a href="/docs/linux/man/3-mlx5dv_destroy_mkey/">mlx5dv_destroy_mkey</a></b>(3)</p> <h2>AUTHORS</h2>
<p>Oren Duer <a href="mailto:oren@nvidia.com">oren@nvidia.com</a></p>
<p>Sergey Gorenko <a href="mailto:sergeygo@nvidia.com">sergeygo@nvidia.com</a></p>
