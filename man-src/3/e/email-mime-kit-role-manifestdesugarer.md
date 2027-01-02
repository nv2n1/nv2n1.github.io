---
title: "Email::MIME::Kit::Role::ManifestDesugarer(3)"
name: "email-mime-kit-role-manifestdesugarer"
section: "3"
letter: "e"
url: "/docs/linux/man/3-email-mime-kit-role-manifestdesugarer/"
description: "Email::MIME::Kit::Role::ManifestDesugarer – helper for desugaring manifests"
---

<p>Email::MIME::Kit::Role::ManifestDesugarer – helper for desugaring manifests</p> <h2>VERSION</h2>
<p>version 3.000008</p> <h2>PERL VERSION</h2>
<p>This library should run on perls released even a long time ago. It should work on any version of perl released in the last five years.</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>IMPLEMENTING</h2>
<p>This role also performs Email::MIME::Kit::Role::Component.</p>
<p>This is a role more likely to be consumed than implemented. It wraps &quot;around&quot; the &quot;read_manifest&quot; method in the consuming class, and &quot;desugars&quot; the contents of the loaded manifest before returning it.</p>
<p>At present, desugaring is what allows the &quot;type&quot; attribute in attachments and alternatives to be given instead of a &quot;content_type&quot; entry in the &quot;attributes&quot; entry. In other words, desugaring turns:</p>

<pre>  {
    header =&gt; [ ... ],
    type   =&gt; 'text/plain',
  }
</pre>
<p>Into:</p>

<pre>  {
    header =&gt; [ ... ],
    attributes =&gt; { content_type =&gt; 'text/plain' },
  }
</pre>
<p>More behavior may be added to the desugarer later.</p> <h2>AUTHOR</h2>
<p>Ricardo Signes &lt;cpan@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2023 by Ricardo Signes.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
