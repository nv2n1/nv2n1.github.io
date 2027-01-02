---
title: "Gearman::ResponseParser(3)"
name: "gearman-responseparser"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gearman-responseparser/"
description: "Gearman::ResponseParser – gearmand abstract response parser implementation"
---

<p>Gearman::ResponseParser – gearmand abstract response parser implementation</p> <h2>DESCRIPTION</h2>
<p><i>Gearman::ResponseParser</i> is an abstract base class.</p>
<p>See: Gearman::ResponseParser::Taskset</p>
<p>Subclasses should call this first, then add their own data in underscore members</p> <h2>METHODS</h2> <h3><b>source()</b></h3>
<p><b>return</b> source. The source is object/socket</p> <h3>on_packet($packet, $parser)</h3>
<p>subclasses should override this</p> <h3>on_error($msg, $parser)</h3>
<p>subclasses should override this</p> <h3><b>reset()</b></h3> <h3>parse_data($data)</h3>
<p>don't override: FUTURE OPTIMIZATION: let caller say &quot;you can own this scalarref&quot;, and then we can keep it on the initial setting of $self-&gt;{data} and avoid copying into our own. overkill for now.</p> <h3><b>eof()</b></h3>
<p>don't override</p> <h3>parse_sock($sock)</h3>
<p>don't override</p>
<p>$sock is readable, we should sysread it and feed it to parse_data($data)</p>
