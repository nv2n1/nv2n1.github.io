---
title: "Gearman::Util(3)"
name: "gearman-util"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gearman-util/"
description: "Gearman::Util – Utility functions for gearman distributed job system"
---

<p>Gearman::Util – Utility functions for gearman distributed job system</p> <h2>METHODS</h2> <h3>cmd_name($num)</h3>
<p><b>return</b> cmd</p> <h3>pack_req_command($key, $arg)</h3>
<p><b>return</b> request string</p> <h3>pack_res_command($cmd, $arg)</h3>
<p><b>return</b> response string</p> <h3>read_res_packet($sock, $err_ref, $timeout)</h3>
<p><b>return</b> undef on closed socket or malformed packet</p> <h3>read_text_status($sock, $err_ref)</h3> <h3>send_req($sock, $reqref)</h3> <h3>wait_for_readability($fileno, $timeout)</h3>
<p>given a file descriptor number and a timeout,</p>
<p>wait for that descriptor to become readable</p>
<p><b>return</b> 0 or 1 on if it did or not</p>
