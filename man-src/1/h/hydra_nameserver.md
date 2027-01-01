---
title: "hydra_nameserver(1)"
name: "hydra_nameserver"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hydra_nameserver/"
description: "hydra_nameserver – program to support MPI s name publishing features with hydra"
---

<p>hydra_nameserver – program to support MPI <i>s name publishing features with hydra</i></p> <h2>DESCRIPTION</h2>
<p>Hydra is the default name service for MPI\ s name publishing features (MPI_PUBLISH_NAME/MPI_LOOKUP_NAME). For programs launched by separate hydra instances, a separate nameserver mechanism need be launched in order for the name publishing to work across multiple process managers.</p>
<p>This can be achieved with hydra_nameserver. For example:</p>
<pre>shell@myhost1$ hydra_nameserver &amp;
shell@myhost1$ mpiexec -hosts myhost1,myhost2 -n 4 -nameserver myhost1 ./a.out</pre>
 <h2>LOCATION</h2>
<p>/var/tmp/vc8XKeIJUJ/mpich-5.0.1/src/pm/hydra/mansrc/hydra_nameserver.txt</p>
