---
title: "CatalystX::SimpleLogin::TraitFor::Controller::Login::RenderAsTTTemplate(3)"
name: "catalystx-simplelogin-traitfor-controller-login-renderastttemplate"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalystx-simplelogin-traitfor-controller-login-renderastttemplate/"
description: "CatalystX::SimpleLogin::TraitFor::Controller::Login::RenderAsTTTemplate – render a login form with no template file"
---

<p>CatalystX::SimpleLogin::TraitFor::Controller::Login::RenderAsTTTemplate – render a login form with no template file</p> <h2>DESCRIPTION</h2>
<p>Simple controller role to allow rendering a login form with no template file. Sets the stash 'template' key to a string reference containing the rendered form.</p> <h2>METHODS</h2> <h3>after 'login'</h3>
<pre>  $ctx-&gt;stash( template =&gt; \$self-&gt;render_login_form($ctx, $result) );
</pre> <h2>SEE ALSO</h2>
<dl> 
<dt>CatalystX::SimpleLogin::Controller::Login</dt> 

</dl> <h2>AUTHORS</h2>
<p>See CatalystX::SimpleLogin for authors.</p> <h2>LICENSE</h2>
<p>See CatalystX::SimpleLogin for license.</p>
