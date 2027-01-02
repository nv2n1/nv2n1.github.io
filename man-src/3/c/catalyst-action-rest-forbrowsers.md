---
title: "Catalyst::Action::REST::ForBrowsers(3)"
name: "catalyst-action-rest-forbrowsers"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalyst-action-rest-forbrowsers/"
description: "Catalyst::Action::REST::ForBrowsers – Automated REST Method Dispatching that Accommodates Browsers"
---

<p>Catalyst::Action::REST::ForBrowsers – Automated REST Method Dispatching that Accommodates Browsers</p> <h2>SYNOPSIS</h2>
<pre><code>    sub foo :Local :ActionClass('REST::ForBrowsers') {
      ... do setup for HTTP method specific handlers ...
    }
    sub foo_GET : Private {
      ... do something for GET requests ...
    }
    sub foo_GET_html : Private {
      ... do something for GET requests from browsers ...
    }
    sub foo_PUT : Private {
      ... do something for PUT requests ...
    }</code></pre><h2>DESCRIPTION</h2>
<p>This class subclasses Catalyst::Action::REST to add an additional dispatching hook. If the request is a GET request <i>and</i> the request looks like it comes from a browser, it tries to dispatch to a &quot;GET_html&quot; method before trying to the &quot;GET&quot; method instead. All other HTTP methods are dispatched in the same way.</p>
<p>For example, in the synopsis above, calling GET on &quot;/foo&quot; from a browser will end up calling the &quot;foo_GET_html&quot; method. If the request is <i>not</i> from a browser, it will call &quot;foo_GET&quot;.</p>
<p>See Catalyst::Action::REST for more details on dispatching details.</p> <h2>METHODS</h2>
<dl> 
<dt>dispatch</dt> 
<dd>This method overrides the default dispatch mechanism to the re-dispatching mechanism described above.</dd>
</dl> <h2>SEE ALSO</h2>
<p>You likely want to look at Catalyst::Controller::REST, which implements a sensible set of defaults for a controller doing REST.</p>
<p>This class automatically adds the Catalyst::TraitFor::Request::REST::ForBrowsers role to your request class.</p> <h2>CONTRIBUTORS</h2>
<p>Dave Rolsky &lt;autarch@urth.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright the above named AUTHOR and CONTRIBUTORS</p> <h2>LICENSE</h2>
<p>You may distribute this code under the same terms as Perl itself.</p>
