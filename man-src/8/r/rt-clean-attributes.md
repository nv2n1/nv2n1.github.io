---
title: "rt-clean-attributes(8)"
name: "rt-clean-attributes"
section: "8"
letter: "r"
url: "/docs/linux/man/8-rt-clean-attributes/"
description: "rt-clean-attributes – clean obsolete RT attributes"
---

<p>rt-clean-attributes – clean obsolete RT attributes</p> <h2>SYNOPSIS</h2>
<pre><code>     rt-clean-attributes
     rt-clean-attributes --older 1M</code></pre><h2>DESCRIPTION</h2>
<p>This script deletes obsolete &quot;DeferredRecipients&quot; attributes.</p>
<p>&quot;DeferredRecipients&quot; attributes are used by rt-email-digest to store email to be sent at a later time, either daily or weekly. Since rt-email-digest processes transactions created at most one week in the past, it's safe to delete &quot;DeferredRecipients&quot; attributes older than one week since they will never be accessed.</p> <h2>OPTIONS</h2>
<dl> 
<dt>&quot;--older&quot;</dt> 
<dd>Date interval in the &quot;&lt;NUM&gt;[&lt;unit&gt;]&quot; format. Default unit is D(ays), H(our), M(onth) and Y(ear) are also supported.</dd> 
<dt>&quot;--verbose&quot;</dt> 
<dd>Show additional output on the command line when running.</dd>
</dl>
