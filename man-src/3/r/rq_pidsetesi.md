---
title: "rq_pidsetesi(3)"
name: "rq_pidsetesi"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rq_pidsetesi/"
description: "rq_pid2sbn, rq_pid2esi, rq_pidsetsbn, rq_pidsetesi – get/set SBN,ESI in rq_pid_t"
---

<p>rq_pid2sbn, rq_pid2esi, rq_pidsetsbn, rq_pidsetesi – get/set SBN,ESI in rq_pid_t</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;lcrq.h&gt;
uint8_t rq_pid2sbn(rq_pid_t pid);
uint32_t rq_pid2esi(rq_pid_t pid);
rq_pid_t rq_pidset(uint8_t sbn, uint32_t esi);
rq_pid_t rq_pidsetsbn(rq_pid_t pid, uint8_t sbn);
rq_pid_t rq_pidsetesi(rq_pid_t pid, uint32_t esi);</code></pre><p>Compile and link with -llcrq.</p><h2>DESCRIPTION</h2>
<p>Bitshifting macros for getting and setting the SBN and ESI bits of rq_pid_t.</p>

<pre>0                   1                   2                   3
0 1 2 3 4 5 6 7 8 9 0 1 2 3 4 5 6 7 8 9 0 1 2 3 4 5 6 7 8 9 0 1
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|     SBN       |               Encoding Symbol ID              |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
</pre>
<p>SBN (Source Block Number) is an 8 bit unsigned integer. The Encoding Symbol ID (ESI) is a 24 bit unsigned integer in network byte order.</p> <h2>RETURN VALUE</h2>
<p><b>rq_pid2sbn()</b> and <b>rq_pid2esi()</b> return the uint8_t SBN and uint32_t ESI numbers respectively. <b>rq_pidsetsbn()</b> and <b>rq_pidsetesi()</b> both return rq_pid_t with the appropriate bits set.</p> <h2>ERRORS</h2>
<p>These macros do not return errors.</p> <h2>EXAMPLE</h2> <h3>Program source</h3>

<pre>#include &lt;assert.h&gt;
#include &lt;lcrq.h&gt;
int main(void)
{
	rq_pid_t pid = 0;
	uint32_t esi = 19;
	uint8_t sbn = 42;
	/* set SBN and ESI bits */
	pid = rq_pidsetsbn(pid, sbn);
	pid = rq_pidsetesi(pid, esi);
	/* or set both at once */
	pid = rq_pidset(sbn, esi);
	/* make sure we can read them back */
	assert(sbn == rq_pid2sbn(pid));
	assert(esi == rq_pid2esi(pid));
	return 0;
}
</pre> <h2>SEE ALSO</h2>
<p><b>rq_init</b>(3), <b>rq_free</b>(3), <b>rq_decode</b>(3), <b>rq_encode</b>(3), <b>rq_symbol</b>(3), <b>lcrq</b>(7)</p>
