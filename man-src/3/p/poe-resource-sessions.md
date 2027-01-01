---
title: "POE::Resource::Sessions(3)"
name: "poe-resource-sessions"
section: "3"
letter: "p"
url: "/docs/linux/man/3-poe-resource-sessions/"
description: "POE::Resource::Sessions – internal session manager for POE::Kernel"
---

<p>POE::Resource::Sessions – internal session manager for POE::Kernel</p> <h2>SYNOPSIS</h2>
<pre><code>There is no public API.</code></pre><h2>DESCRIPTION</h2>
<p>POE::Resource::Sessions is a mix-in class for POE::Kernel. It provides the internal features that manage sessions, regardless of the session type. It is used internally by POE::Kernel. so it has no public interface.</p> <h2>SEE ALSO</h2>
<p>See POE::Session and POE::NFA for one type of session. CPAN also have others.</p>
<p>See &quot;Sessions&quot; in POE::Kernel for a discussion about POE::Kernel sessions.</p>
<p>See &quot;Session Lifespans&quot; in POE::Kernel to learn why sessions run, and how to stop them.</p>
<p>See &quot;Session Management&quot; in POE::Kernel for information about managing sessions in your applications, and the events that occur when sessions come and go.</p>
<p>See &quot;Session Helper Methods&quot; in POE::Kernel for friend methods between POE::Kernel and POE::Session classes.</p>
<p>See &quot;Resources&quot; in POE::Kernel for public information about POE resources.</p>
<p>See POE::Resource for general discussion about resources and the classes that manage them.</p> <h2>BUGS</h2>
<p>None known.</p> <h2>AUTHORS &amp; COPYRIGHTS</h2>
<p>Please see POE for more information about authors and contributors.</p>
