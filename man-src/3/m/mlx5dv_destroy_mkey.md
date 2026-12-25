---

title: "mlx5dv_destroy_mkey(3)"
name: "mlx5dv_destroy_mkey"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mlx5dv_destroy_mkey/"
description: "mlx5dv_create_mkey – Creates an indirect mkey"
---

<p>mlx5dv_create_mkey – Creates an indirect mkey</p>
<p>mlx5dv_destroy_mkey - Destroys an indirect mkey</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include <b>&lt;infiniband/mlx5dv.h&gt;</b>
<b>struct</b> mlx5dv_mkey_init_attr {
    <b>struct</b> ibv_pd   *pd;
    uint32_t    create_flags;
    uint16_t    max_entries;
};
<b>struct</b> mlx5dv_mkey {
    uint32_t    lkey;
    uint32_t    rkey;
};
<b>struct</b> mlx5dv_mkey *
mlx5dv_create_mkey(<b>struct</b> mlx5dv_mkey_init_attr *mkey_init_attr);
int mlx5dv_destroy_mkey(<b>struct</b> mlx5dv_mkey *mkey);
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Create / destroy an indirect mkey.</p>
<p>Create an indirect mkey to enable application uses its specific device functionality.</p> <h2>ARGUMENTS</h2>
<p>##mkey_init_attr##</p>
<dl> 
<dt><i>pd</i></dt> 
<dd>ibv protection domain.</dd> 
<dt><i>create_flags</i></dt> 
<dd>MLX5DV_MKEY_INIT_ATTR_FLAGS_INDIRECT: Indirect mkey is being created. MLX5DV_MKEY_INIT_ATTR_FLAGS_BLOCK_SIGNATURE: Enable block signature offload support for mkey. MLX5DV_MKEY_INIT_ATTR_FLAGS_CRYPTO: Enable crypto offload support for mkey. Setting this flag means that crypto operations will be done and hence, must be configured. I.e. if this flag is set and the MKey was not configured for crypto properties using <b>mlx5dv_wr_set_mkey_crypto()</b>, then running traffic with the MKey will fail, generating a CQE with error. MLX5DV_MKEY_INIT_ATTR_FLAGS_UPDATE_TAG: Enable update tag support for mkey. Setting this flag allows an application to set the mkey tag post of creating the mkey. If the kernel does not support updating the mkey tag, mkey creation will fail. MLX5DV_MKEY_INIT_ATTR_FLAGS_REMOTE_INVALIDATE: Enable remote invalidation support for mkey.</dd> 
<dt><i>max_entries</i></dt> 
<dd>Requested max number of pointed entries by this indirect mkey. The function will update the <i>mkey_init_attr-&gt;max_entries</i> with the actual mkey value that was created; it will be greater than or equal to the value requested.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Upon success <i>mlx5dv_create_mkey</i> will return a new <i>struct</i> <i>mlx5dv_mkey</i> on error NULL will be returned and errno will be set.</p>
<p>Upon success destroy 0 is returned or the value of errno on a failure.</p> <h2>Notes</h2>
<p>To let this functionality works a DEVX context should be opened by using <i>mlx5dv_open_device</i>.</p>
<p>The created indirect mkey can`t work with scatter to CQE feature, consider <i>mlx5dv_create_qp()</i> with MLX5DV_QP_CREATE_DISABLE_SCATTER_TO_CQE for small messages.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-mlx5dv_open_device/">mlx5dv_open_device</a></b>(3), <b><a href="/docs/linux/man/3-mlx5dv_create_qp/">mlx5dv_create_qp</a></b>(3)</p>
<p>#AUTHOR</p>
<p>Yishai Hadas <a href="mailto:yishaih@mellanox.com">yishaih@mellanox.com</a></p>
