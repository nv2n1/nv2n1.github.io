---
title: "MsOffice::Word::Template::Engine::TT2::Provider(3)"
name: "msoffice-word-template-engine-tt2-provider"
section: "3"
letter: "m"
url: "/docs/linux/man/3-msoffice-word-template-engine-tt2-provider/"
description: "MsOffice::Word::Template::Engine::TT2::Provider – subclass of Template::Provider for loading .docx templates"
---

<p>MsOffice::Word::Template::Engine::TT2::Provider -- subclass of Template::Provider for loading .docx templates</p> <h2>DESCRIPTION</h2>
<p>This subclass of Template::Provider is called whenever a &quot;MsOffice::Word::Template&quot; document requires a &quot;.docx&quot; subtemplate through the &quot;INSERT&quot;, &quot;INCLUDE&quot; or &quot;PROCESS&quot; directives.</p>
<p>The subtemplate is parsed as usual, but only the inner document body is returned to the caller, so that it can be inserted in a parent document.</p> <h2>AUTHOR</h2>
<p>Laurent Dami, &lt;dami AT cpan DOT org&lt;gt&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2024 by Laurent Dami.</p>
<p>This program is free software, you can redistribute it and/or modify it under the terms of the Artistic License version 2.0.</p>
