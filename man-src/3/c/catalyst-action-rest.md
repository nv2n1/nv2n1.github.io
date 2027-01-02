---
title: "Catalyst::Action::REST(3)"
name: "catalyst-action-rest"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalyst-action-rest/"
description: "Catalyst::Action::REST – Automated REST Method Dispatching"
---

<p>Catalyst::Action::REST – Automated REST Method Dispatching</p> <h2>SYNOPSIS</h2>
<pre><code>    sub foo :Local :ActionClass('REST') {
      ... do setup for HTTP method specific handlers ...
    }
    sub foo_GET {
      ... do something for GET requests ...
    }
    # alternatively use an Action
    sub foo_PUT : Action {
      ... do something for PUT requests ...
    }</code></pre><h2>DESCRIPTION</h2>
<p>This Action handles doing automatic method dispatching for REST requests. It takes a normal Catalyst action, and changes the dispatch to append an underscore and method name. First it will try dispatching to an action with the generated name, and failing that it will try to dispatch to a regular method.</p>
<p>For example, in the synopsis above, calling GET on &quot;/foo&quot; would result in the foo_GET method being dispatched.</p>
<p>If a method is requested that is not implemented, this action will return a status 405 (Method Not Found). It will populate the &quot;Allow&quot; header with the list of implemented request methods. You can override this behavior by implementing a custom 405 handler like so:</p>

<pre>   sub foo_not_implemented {
      ... handle not implemented methods ...
   }
</pre>
<p>If you do not provide an _OPTIONS subroutine, we will automatically respond with a 200 OK. The &quot;Allow&quot; header will be populated with the list of implemented request methods. If you do not provide an _HEAD either, we will auto dispatch to the _GET one in case it exists.</p>
<p>It is likely that you really want to look at Catalyst::Controller::REST, which brings this class together with automatic Serialization of requests and responses.</p>
<p>When you use this module, it adds the Catalyst::TraitFor::Request::REST role to your request class.</p> <h2>METHODS</h2>
<dl> 
<dt>dispatch</dt> 
<dd>This method overrides the default dispatch mechanism to the re-dispatching mechanism described above.</dd>
</dl> <h2>SEE ALSO</h2>
<p>You likely want to look at Catalyst::Controller::REST, which implements a sensible set of defaults for a controller doing REST.</p>
<p>This class automatically adds the Catalyst::TraitFor::Request::REST role to your request class. If you're writing a web application which provides RESTful responses and still needs to accommodate web browsers, you may prefer to use Catalyst::TraitFor::Request::REST::ForBrowsers instead.</p>
<p>Catalyst::Action::Serialize, Catalyst::Action::Deserialize</p> <h2>TROUBLESHOOTING</h2>
<dl> 
<dt>Q: I'm getting a &quot;415 Unsupported Media Type&quot; error. What gives?!</dt> 
<dd>A: Most likely, you haven't set Content-type equal to &quot;application/json&quot;, or one of the accepted return formats. You can do this by setting it in your query accepted return formats. You can do this by setting it in your query string thusly: &quot;?content-type=application%2Fjson (where %2F == / uri escaped).&quot; <p><b>NOTE</b> Apache will refuse %2F unless configured otherwise. Make sure &quot;AllowEncodedSlashes On&quot; is in your httpd.conf file in order for this to run smoothly.</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>Adam Jacob &lt;adam@stalecoffee.org&gt;, with lots of help from mst and jrockway</p>
<p>Marchex, Inc. paid me while I developed this module. (&lt;http://www.marchex.com&gt;)</p> <h2>CONTRIBUTORS</h2>
<p>Tomas Doran (t0m) &lt;bobtfish@bobtfish.net&gt;</p>
<p>John Goulah</p>
<p>Christopher Laco</p>
<p>Daisuke Maki &lt;daisuke@endeworks.jp&gt;</p>
<p>Hans Dieter Pearcey</p>
<p>Brian Phillips &lt;bphillips@cpan.org&gt;</p>
<p>Dave Rolsky &lt;autarch@urth.org&gt;</p>
<p>Luke Saunders</p>
<p>Arthur Axel &quot;fREW&quot; Schmidt &lt;frioux@gmail.com&gt;</p>
<p>J. Shirley &lt;jshirley@gmail.com&gt;</p>
<p>Gavin Henry &lt;ghenry@surevoip.co.uk&gt;</p>
<p>Gerv http://www.gerv.net/</p>
<p>Colin Newell &lt;colin@opusvl.com&gt;</p>
<p>Wallace Reis &lt;wreis@cpan.org&gt;</p>
<p>André Walker (andrewalker) &lt;andre@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2006-2015 the above named AUTHOR and CONTRIBUTORS</p> <h2>LICENSE</h2>
<p>You may distribute this code under the same terms as Perl itself.</p>
