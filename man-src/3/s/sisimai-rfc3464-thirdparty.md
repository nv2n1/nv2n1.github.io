---
title: "Sisimai::RFC3464::ThirdParty(3)"
name: "sisimai-rfc3464-thirdparty"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sisimai-rfc3464-thirdparty/"
description: "Sisimai::RFC3464::ThirdParty – bounce mail decoder class for a bounce mail which have fields defined in RFC3464 and some fields begin with \"X-\""
---

<p>Sisimai::RFC3464::ThirdParty – bounce mail decoder class for a bounce mail which have fields defined in RFC3464 and some fields begin with &quot;X-&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>    use Sisimai::RFC3464::ThirdParty;</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Sisimai::RFC3464::ThirdParty&quot; is a class which called from called from only &quot;Sisimai::RFC3464&quot; when the bounce message have a field which begins with &quot;X-&quot; such as &quot;X-PowerMTA-BounceCategory:&quot;</p> <h2>CLASS METHODS</h2> <h3>&quot;<b>is3rdparty()</b>&quot;</h3>
<p>is3rdparty() method returns true when the argument is a supported &quot;X-&quot; field</p>

<pre>    print Sisimai::RFC3464-&gt;is3rdparty();
</pre> <h3>&quot;<b>inquire(header data, reference to body string)</b>&quot;</h3>
<p>inquire() method method decodes a bounced email and return results as an array reference. See &quot;Sisimai::Message&quot; for more details.</p> <h2>AUTHOR</h2>
<p>azumakuniyuki</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2024,2025 azumakuniyuki, All rights reserved.</p> <h2>LICENSE</h2>
<p>This software is distributed under The BSD 2-Clause License.</p>
