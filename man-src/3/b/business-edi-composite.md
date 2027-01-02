---
title: "Business::EDI::Composite(3)"
name: "business-edi-composite"
section: "3"
letter: "b"
url: "/docs/linux/man/3-business-edi-composite/"
description: "Business::EDI::Composite – EDI Composite class."
---

<p>Business::EDI::Composite – EDI Composite class.</p> <h3>-&gt;new($body)</h3>
<p>$body is a hashref like:</p>

<pre>  { 'C002' =&gt; {
       '1001' =&gt; '231'
    }
  }
</pre>
<p>The top level should have only one composite &quot;Cxxx&quot; key.</p>
