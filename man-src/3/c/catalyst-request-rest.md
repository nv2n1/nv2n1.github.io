---
title: "Catalyst::Request::REST(3)"
name: "catalyst-request-rest"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalyst-request-rest/"
description: "Catalyst::Request::REST – A REST-y subclass of Catalyst::Request"
---

<p>Catalyst::Request::REST – A REST-y subclass of Catalyst::Request</p> <h2>SYNOPSIS</h2>
<pre><code>     if ( $c-&gt;request-&gt;accepts('application/json') ) {
         ...
     }
     my $types = $c-&gt;request-&gt;accepted_content_types();</code></pre><h2>DESCRIPTION</h2>
<p>This is a subclass of &quot;Catalyst::Request&quot; that applies the Catalyst::TraitFor::Request::REST role to your request class. That trait adds a few methods to the request object to facilitate writing REST-y code.</p>
<p>This class is only here for backwards compatibility with applications already subclassing this class. New code should use Catalyst::TraitFor::Request::REST directly.</p>
<p>Catalyst::Action::REST and Catalyst::Controller::REST will arrange for the request trait to be applied if needed.</p> <h2>SEE ALSO</h2>
<p>Catalyst::TraitFor::Request::REST.</p> <h2>AUTHORS</h2>
<p>See Catalyst::Action::REST for authors.</p> <h2>LICENSE</h2>
<p>You may distribute this code under the same terms as Perl itself.</p>
