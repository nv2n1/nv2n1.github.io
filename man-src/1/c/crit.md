---
title: "crit(1)"
name: "crit"
section: "1"
letter: "c"
url: "/docs/linux/man/1-crit/"
description: "NAME crit – CRiu Image Tool"
---

<p> <br/> <br/> <b>NAME</b> <br/> crit - CRiu Image Tool</p>
<p> <br/> <br/> <b>SYNOPSIS</b></p>
<p><b>crit</b> <i>decode</i> [-h] [-i IN] [-o OUT] [--pretty]</p>
<p><b>crit</b> <i>encode</i> [-h] [-i IN] [-o OUT]</p>
<p><b>crit</b> <i>info</i> [-h] in</p>
<p><b>crit</b> <i>x</i> [-h] dir {ps,fds,mems}</p>
<p><b>crit</b> <i>show</i> [-h] in</p>
<p> <br/> <br/> <b>DESCRIPTION</b></p>
<p><b>crit</b> is a feature-rich replacement for existing <b>criu</b> show.</p>
<p> <br/> <br/> <b>ARGUMENTS</b></p>
<p> <br/> <br/> <b>Positional Arguments</b> <br/>
</p>
<p><b>decode</b></p>
<p>convert <b>criu</b> image from binary type JSON</p>
<p><b>encode</b></p>
<p>convert <b>criu</b> image from JSON type to binary</p>
<p><b>info</b></p>
<p>show info about image</p>
<p><b>x</b></p>
<p>explore image directory</p>
<p><b>show</b></p>
<p>convert <b>criu</b> image from binary to human-readable JSON</p>
<p> <br/> <br/> <b>Optional Arguments</b> <br/>
</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Print some help and exit</p>
<p> <br/> <br/> <b>SEE ALSO</b></p>
<p><a href="/docs/linux/man/8-criu/">criu</a>(8)</p>
<p> <br/> <br/> <b>AUTHOR</b></p>
<p>The CRIU team</p>
