---
title: "Perlbal::Manual::FailOver(3)"
name: "perlbal-manual-failover"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perlbal-manual-failover/"
description: "Perlbal::Manual::FailOver – Fail Over mechanism in Perlbal"
---

<p>Perlbal::Manual::FailOver – Fail Over mechanism in Perlbal</p> <h3>VERSION</h3>
<p>Perlbal 1.78.</p> <h3>DESCRIPTION</h3>
<p>How Perlbal's Fail Over mechanism works.</p> <h3>Fail Over</h3>
<p>Whenever Perlbal fails to open a connection to a machine, it assumes that machine is not available and spreads the load between the remaining servers. It keeps trying to open connections to that server according to &quot;error_retry_schedule&quot;.</p>
<p>If there are no available servers, Perlbal will keep trying to open connections to the servers until &quot;idle_timeout&quot; is reached, upon which it will close the connection to the user. Clients interpret that closing differently: most will assume a 500 HTTP code, a few assume a 200 OK with empty content.</p>
<p>For more information on parameters &quot;idle_timeout&quot; and &quot;error_retry_schedule&quot; see Perlbal::Manual::ReverseProxy.</p> <h3>SEE ALSO</h3>
<p>Perlbal::Manual::LoadBalancer, Perlbal::Manual::ReverseProxy.</p>
