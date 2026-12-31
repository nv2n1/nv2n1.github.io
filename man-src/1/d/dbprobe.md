---

title: "dbprobe(1)"
name: "dbprobe"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dbprobe/"
description: "dbprobe – database response time and availability information"
---

<p><b>dbprobe</b> - database response time and availability information</p> <h2>SYNOPSIS</h2>
<pre><code>dbprobe.pl [delay]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>dbprobe</b> utility is used by <b><a href="/docs/linux/man/1-pmdadbping/">pmdadbping</a></b>(1) to measure response time from a database. A given query is executed on the database at the requested interval (<i>delay</i>, which defaults to 60 seconds). This response time measure can be exported via the Performance Co-Pilot framework for live and historical monitoring using <i><a href="/docs/linux/man/1-pmdadbping/">pmdadbping</a></i>(1).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1), <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1), <b><a href="/docs/linux/man/1-pmdadbping/">pmdadbping</a></b>(1) and <b><a href="/docs/linux/man/3-dbi/">DBI</a></b>(3).</p>
