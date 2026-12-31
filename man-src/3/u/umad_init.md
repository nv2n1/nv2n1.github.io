---
title: "umad_init(3)"
name: "umad_init"
section: "3"
letter: "u"
url: "/docs/linux/man/3-umad_init/"
description: "umad_init, umad_done – perform library initialization and finalization"
---

<p>umad_init, umad_done – perform library initialization and finalization</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include <b>&lt;infiniband/umad.h&gt;</b>
int umad_init(void);
int umad_done(void);
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p><b>umad_init()</b> and <b>umad_done()</b> do nothing.</p> <h2>RETURN VALUE</h2>
<p>Always 0.</p> <h2>COMPATIBILITY</h2>
<p>Versions prior to release 18 of the library require <b>umad_init()</b> to be called prior to using any other library functions. Old versions could return a failure code of -1 from <b>umad_init()</b>.</p>
<p>For compatibility, applications should continue to call <b>umad_init()</b>, and check the return code, prior to calling other <b>umad_</b> functions. If <b>umad_init()</b> returns an error, then no further use of the umad library should be attempted.</p> <h2>AUTHORS</h2>
<p>Dotan Barak <a href="mailto:dotanb@mellanox.co.il">dotanb@mellanox.co.il</a>, Hal Rosenstock <a href="mailto:halr@voltaire.com">halr@voltaire.com</a></p>
