---
title: "HTML::FormHandler::Field::Submit(3)"
name: "html-formhandler-field-submit"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-formhandler-field-submit/"
description: "HTML::FormHandler::Field::Submit – submit field"
---

<p>HTML::FormHandler::Field::Submit – submit field</p> <h2>VERSION</h2>
<p>version 0.40068</p> <h2>SYNOPSIS</h2>
<p>Use this field to declare a submit field in your form.</p><pre><code>   has_field 'submit' =&gt; ( type =&gt; 'Submit', value =&gt; 'Save' );</code></pre><p>It will be used by HTML::FormHandler::Render::Simple to construct a form with "$form-&gt;render".</p><p>Uses the 'submit' widget.</p><p>If you have multiple submit buttons, currently the only way to test which one has been clicked is with "$field-&gt;input". The 'value' attribute is used for the HTML input field 'value'.</p><h2>AUTHOR</h2>
<p>FormHandler Contributors - see HTML::FormHandler</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017 by Gerda Shank.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
