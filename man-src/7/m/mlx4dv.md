---
title: "mlx4dv(7)"
name: "mlx4dv"
section: "7"
letter: "m"
url: "/docs/linux/man/7-mlx4dv/"
description: "mlx4dv – Direct verbs for mlx4 devices This is low level access to mlx4 devices to perform data path operations, without general branching performed by ibv_post_send(3)."
---

<p>mlx4dv – Direct verbs for mlx4 devices <br/> This is low level access to mlx4 devices to perform data path operations, without general branching performed by <b><a href="/docs/linux/man/3-ibv_post_send/">ibv_post_send</a></b>(3).</p>
 <h2>DESCRIPTION</h2>
<p>The libibverbs API is an abstract one. It is agnostic to any underlying provider specific implementation. While this abstraction has the advantage of user applications portability it has a performance penalty. For some applications optimizing performance is more important than portability.</p>
<p>The mlx4 direct verbs API is intended for such applications. It exposes mlx4 specific low level data path (send/receive/completion) operations, allowing the application to bypass the libibverbs data path API.</p>
<p>This interface consists from one hardware specific header file with relevant inline functions and conversion logic from ibverbs structures to mlx4 specific structures.</p>
<p>The direct include of mlx4dv.h together with linkage to mlx4 library will allow usage of this new interface.</p>
<p>Once an application uses the direct flow the locking scheme is fully managed by itself. There is an expectation that no mixed flows in the data path for both direct/non-direct access will be by same application.</p>
  <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ibv_post_send/">ibv_post_send</a></b>(3), <b>verbs</b>(7)</p>
 <h2>AUTHORS</h2>
<dl> 
<dt>Maor Gottlieb &lt;maorg@mellanox.com&gt;</dt> 

</dl>
