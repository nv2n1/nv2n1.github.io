---
title: "Sisimai::Reason(3)"
name: "sisimai-reason"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sisimai-reason/"
description: "Sisimai::Reason – Detect the bounce reason"
---

<p>Sisimai::Reason – Detect the bounce reason</p> <h2>SYNOPSIS</h2>
<pre><code>    use Sisimai::Reason;</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Sisimai::Reason&quot; detects the bounce reason from the content of &quot;Sisimai::Fact&quot; object as an argument of find() method. This class is called only &quot;Sisimai::Fact&quot; class.</p> <h2>CLASS METHODS</h2> <h3>&quot;<b>find(Sisimai::Fact Object)</b>&quot;</h3>
<p>find() method detects the bounce reason.</p> <h3>&quot;<b>anotherone(Sisimai::Fact object)</b>&quot;</h3>
<p>anotherone() method is a method for detecting the bounce reason, it works as a fall back method of find() and called only from find() method.</p>
<p>match() detects the bounce reason from given text as a error message.</p> <h3>&quot;<b>match(String)</b>&quot;</h3>
<p>match() method is a method for detecting the bounce reason from the string given as an argument of the method. However, this method is low analytical precision.</p> <h2>LIST OF BOUNCE REASONS</h2>
<p>&quot;Sisimai::Reason-&quot;<b>find()</b>&gt; method detects the reason of bounce with decoding the bounced messages. The following reasons will be set in the value of &quot;reason&quot; property of &quot;Sisimai::Fact&quot; instance. The list of all the bounce reasons is available at &lt;https://libsisimai.org/en/reason/&gt;.</p> <h2>SEE ALSO</h2>
<p>Sisimai::ARF &lt;http://tools.ietf.org/html/rfc5965&gt; &lt;https://libsisimai.org/en/reason/&gt;</p> <h2>AUTHOR</h2>
<p>azumakuniyuki</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2014-2026 azumakuniyuki, All rights reserved.</p> <h2>LICENSE</h2>
<p>This software is distributed under The BSD 2-Clause License.</p>
