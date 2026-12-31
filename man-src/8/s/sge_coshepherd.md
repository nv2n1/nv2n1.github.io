---
title: "sge_coshepherd(8)"
name: "sge_coshepherd"
section: "8"
letter: "s"
url: "/docs/linux/man/8-sge_coshepherd/"
description: "sge_coshepherd – Grid Engine single job-controlling agent"
---

<p>sge_coshepherd – Grid Engine single job-controlling agent</p> <h2>SYNOPSIS</h2>
<pre><code>sge_coshepherd</code></pre><h2>DESCRIPTION</h2>
<p><i>sge_coshepherd</i> is needed to run the token manipulation executables if Grid Engine is run in an AFS environment. It is started by the shepherd process and belongs to the same PAG (process authentication group) as the shepherd and the user's job, babysitting AFS tokens as specified by <b>set_token_cmd</b> and <b>token_extend_time</b> of <i><a href="/docs/linux/man/5-sge_conf/">sge_conf</a></i>(5).</p> <h2>SEE ALSO</h2>
<p><i>sge_shepherd</i>(5), <i>sge_conf</i>(1).</p> <h2>COPYRIGHT</h2>
<p>See <i><a href="/docs/linux/man/1-sge_intro/">sge_intro</a></i>(1) for a full statement of rights and permissions.</p>
