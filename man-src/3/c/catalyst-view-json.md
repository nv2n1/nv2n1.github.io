---
title: "Catalyst::View::JSON(3)"
name: "catalyst-view-json"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalyst-view-json/"
description: "Catalyst::View::JSON – JSON view for your data"
---

<p>Catalyst::View::JSON – JSON view for your data</p> <h2>SYNOPSIS</h2>
<pre><code>  # lib/MyApp/View/JSON.pm
  package MyApp::View::JSON;
  use base qw( Catalyst::View::JSON );
  1;
  # configure in lib/MyApp.pm
  MyApp-&gt;config({
      ...
      'View::JSON' =&gt; {
          allow_callback  =&gt; 1,    # defaults to 0
          callback_param  =&gt; 'cb', # defaults to 'callback'
          expose_stash    =&gt; [ qw(foo bar) ], # defaults to everything
      },
  });
  sub hello : Local {
      my($self, $c) = @_;
      $c-&gt;stash-&gt;{message} = 'Hello World!';
      $c-&gt;forward('View::JSON');
  }</code></pre><h2>DESCRIPTION</h2>
<p>Catalyst::View::JSON is a Catalyst View handler that returns stash data in JSON format.</p> <h2>CONFIG VARIABLES</h2>
<dl> 
<dt>allow_callback</dt> 
<dd>Flag to allow callbacks by adding &quot;callback=function&quot;. Defaults to 0 (doesn't allow callbacks). See &quot;CALLBACKS&quot; for details.</dd> 
<dt>callback_param</dt> 
<dd>Name of URI parameter to specify JSON callback function name. Defaults to &quot;callback&quot;. Only effective when &quot;allow_callback&quot; is turned on.</dd> 
<dt>expose_stash</dt> 
<dd>Scalar, List or regular expression object, to specify which stash keys are exposed as a JSON response. Defaults to everything. Examples configuration:  <pre>  # use 'json_data' value as a data to return
  expose_stash =&gt; 'json_data',
  # only exposes keys 'foo' and 'bar'
  expose_stash =&gt; [ qw( foo bar ) ],
  # only exposes keys that matches with /^json_/
  expose_stash =&gt; qr/^json_/,
    </pre> <p>Suppose you have data structure of the following.</p>  <pre>  $c-&gt;stash-&gt;{foo} = [ 1, 2 ];
  $c-&gt;stash-&gt;{bar} = 2;
    </pre> <p>By default, this view will return:</p>  <pre>  {&quot;foo&quot;:[1,2],&quot;bar&quot;:2}
    </pre> <p>When you set &quot;expose_stash =&gt; [ 'foo' ]&quot;, it'll return</p>  <pre>  {&quot;foo&quot;:[1,2]}
    </pre> <p>and in the case of &quot;expose_stash =&gt; 'foo'&quot;, it'll just return</p>  <pre>  [1,2]
    </pre> <p>instead of the whole object (hashref in perl). This option will be useful when you share the method with different views (e.g. TT) and don't want to expose non-irrelevant stash variables as in JSON.</p> </dd> 
<dt>no_x_json_header</dt> 
<dd> <pre>  no_x_json_header: 1
    </pre> <p>By default this plugin sets X-JSON header if the requested client is a Prototype.js with X-JSON support. By setting 1, you can opt-out this behavior so that you can do <b>eval()</b> by your own. Defaults to 0.</p> </dd> 
<dt>json_encoder_args</dt> 
<dd>An optional hashref that supplies arguments to JSON::MaybeXS used when creating a new object.</dd> 
<dt>use_force_bom</dt> 
<dd>If versions of this view older than 0.36, there was some code that added a UTF-8 BOM marker to the end of the JSON string when the user agent was Safari. After looking at a lot of existing code I don't think this is needed anymore so we removed it by default. However if this turns out to be a problem you can re enable it by setting this attribute to true. Possible a breaking change so we offer this workaround. <p>You may also override the method 'user_agent_bom_test' which received the current request user agent string to try and better determine if this is needed. Patches for this welcomed.</p> </dd>
</dl> <h2>METHODS</h2> <h3>process</h3>
<p>Standard target of $c-&gt;forward used to prepare a response</p> <h3>render</h3>
<p>The methods accepts either of the following argument signatures in order to promote compatibility with the semi standard render method as define in numerous Catalyst views on CPAN:</p>

<pre>    my $json_string = $c-&gt;view('JSON')-&gt;render($c, undef, $data);
    my $json_string = $c-&gt;view('JSON')-&gt;render($c, $data);
</pre>
<p>Given '$data' returns the JSON serialized version, or throws and error.</p> <h2>OVERRIDING JSON ENCODER</h2>
<p>By default it uses JSON::MaybeXS::encode_json to serialize perl data structure into JSON data format. If you want to avoid this and encode with your own encoder (like passing different options to JSON::MaybeXS etc.), you can implement the &quot;encode_json&quot; method in your View class.</p>

<pre>  package MyApp::View::JSON;
  use base qw( Catalyst::View::JSON );
  use JSON::MaybeXS ();
  sub encode_json {
      my($self, $c, $data) = @_;
      my $encoder = JSON::MaybeXS-&gt;new-&gt;(ascii =&gt; 1, pretty =&gt; 1, allow_nonref =&gt; 1);
      $encoder-&gt;encode($data);
  }
  1;
</pre> <h2>ENCODINGS</h2>
<p><b>NOTE</b> Starting in release v5.90080 Catalyst encodes all text like body returns as UTF8. It however ignores content types like application/json and assumes that a correct JSON serializer is doing what it is supposed to do, which is encode UTF8 automatically. In general this is what this view does so you shoulding need to mess with the encoding flag here unless you have some odd case.</p>
<p>Also, the comment about regard 'browser gotcha's' was written a number of years ago and I can't say one way or another if those gotchas continue to be common in the wild.</p>
<p><b>NOTE</b> Setting this configuration has no bearing on how the actual serialized string is encoded. This ONLY sets the content type header in your response. By default we set the 'utf8' flag on JSON::MaybeXS so that the string generated and set to your response body is proper UTF8 octets that can be transmitted over HTTP. If you are planning to do some alternative encoding you should turn off this default via the &quot;json_encoder_args&quot;:</p>

<pre>    MyApp::View::JSON-&gt;config(
      json_encoder_args =&gt; +{utf8=&gt;0} );
</pre>
<p><b>NOTE</b> In 2015 the use of UTF8 as encoding is widely standard so it is very likely you should need to do nothing to get the correct encoding. The following documentation will remain for historical value and backcompat needs.</p>
<p>Due to the browser gotchas like those of Safari and Opera, sometimes you have to specify a valid charset value in the response's Content-Type header, e.g. &quot;text/javascript; charset=utf-8&quot;.</p>
<p>Catalyst::View::JSON comes with the configuration variable &quot;encoding&quot; which defaults to utf-8. You can change it via &quot;YourApp-&gt;config&quot; or even runtime, using &quot;component&quot;.</p>

<pre>  $c-&gt;component('View::JSON')-&gt;encoding('euc-jp');
</pre>
<p>This assumes you set your stash data in raw euc-jp bytes, or Unicode flagged variable. In case of Unicode flagged variable, Catalyst::View::JSON automatically encodes the data into your &quot;encoding&quot; value (euc-jp in this case) before emitting the data to the browser.</p>
<p>Another option would be to use <i>JavaScript-UCS</i> as an encoding (and pass Unicode flagged string to the stash). That way all non-ASCII characters in the output JSON will be automatically encoded to JavaScript Unicode encoding like <i>\uXXXX</i>. You have to install Encode::JavaScript::UCS to use the encoding.</p> <h2>CALLBACKS</h2>
<p>By default it returns raw JSON data so your JavaScript app can deal with using XMLHttpRequest calls. Adding callbacks (JSONP) to the API gives more flexibility to the end users of the API: overcome the cross-domain restrictions of XMLHttpRequest. It can be done by appending <i>script</i> node with dynamic DOM manipulation, and associate callback handler to the returned data.</p>
<p>For example, suppose you have the following code.</p>

<pre>  sub end : Private {
      my($self, $c) = @_;
      if ($c-&gt;req-&gt;param('output') eq 'json') {
          $c-&gt;forward('View::JSON');
      } else {
          ...
      }
  }
</pre>
<p>&quot;/foo/bar?output=json&quot; will just return the data set in &quot;$c-&gt;stash&quot; as JSON format, like:</p>

<pre>  { result: &quot;foo&quot;, message: &quot;Hello&quot; }
</pre>
<p>but &quot;/foo/bar?output=json&amp;callback=handle_result&quot; will give you:</p>

<pre>  handle_result({ result: &quot;foo&quot;, message: &quot;Hello&quot; });
</pre>
<p>and you can write a custom &quot;handle_result&quot; function to handle the returned data asynchronously.</p>
<p>The valid characters you can use in the callback function are</p>

<pre>  [a-zA-Z0-9\.\_\[\]]
</pre>
<p>but you can customize the behaviour by overriding the &quot;validate_callback_param&quot; method in your View::JSON class.</p>
<p>See &lt;http://developer.yahoo.net/common/json.html&gt; and &lt;http://ajaxian.com/archives/jsonp-json-with-padding&gt; for more about JSONP.</p>
<p><b>NOTE</b> For another way to enable JSONP in your application take a look at Plack::Middleware::JSONP</p> <h2>INTEROPERABILITY</h2>
<p>JSON use is still developing and has not been standardized. This section provides some notes on various libraries.</p>
<p>Dojo Toolkit: Setting dojo.io.bind's mimetype to 'text/json' in the JavaScript request will instruct dojo.io.bind to expect JSON data in the response body and auto-eval it. Dojo ignores the server response Content-Type. This works transparently with Catalyst::View::JSON.</p>
<p>Prototype.js: prototype.js will auto-eval JSON data that is returned in the custom X-JSON header. The reason given for this is to allow a separate HTML fragment in the response body, however this of limited use because IE 6 has a max header length that will cause the JSON evaluation to silently fail when reached. The recommend approach is to use Catalyst::View::JSON which will JSON format all the response data and return it in the response body.</p>
<p>In at least prototype 1.5.0 rc0 and above, prototype.js will send the X-Prototype-Version header. If this is encountered, a JavaScript eval will be returned in the X-JSON response header to automatically eval the response body, unless you set <i>no_x_json_header</i> to 1. If your version of prototype does not send this header, you can manually eval the response body using the following JavaScript:</p>

<pre>  evalJSON: function(request) {
    try {
      return eval('(' + request.responseText + ')');
    } catch (e) {}
  }
  // elsewhere
  var json = this.evalJSON(request);
</pre>
<p><b>NOTE</b> The above comments were written a number of years ago and I would take then with a grain of salt so to speak. For now I will leave them in place but not sure they are meaningful in 2015.</p> <h2>SECURITY CONSIDERATION</h2>
<p>Catalyst::View::JSON makes the data available as a (sort of) JavaScript to the client, so you might want to be careful about the security of your data.</p> <h3>Use callbacks only for public data</h3>
<p>When you enable callbacks (JSONP) by setting &quot;allow_callback&quot;, all your JSON data will be available cross-site. This means embedding private data of logged-in user to JSON is considered bad.</p>

<pre>  # MyApp.yaml
  View::JSON:
    allow_callback: 1
  sub foo : Local {
      my($self, $c) = @_;
      $c-&gt;stash-&gt;{address} = $c-&gt;user-&gt;street_address; # BAD
      $c-&gt;forward('View::JSON');
  }
</pre>
<p>If you want to enable callbacks in a controller (for public API) and disable in another, you need to create two different View classes, like MyApp::View::JSON and MyApp::View::JSONP, because &quot;allow_callback&quot; is a static configuration of the View::JSON class.</p>
<p>See &lt;http://ajaxian.com/archives/gmail-csrf-security-flaw&gt; for more.</p> <h3>Avoid valid cross-site JSON requests</h3>
<p>Even if you disable the callbacks, the nature of JavaScript still has a possibility to access private JSON data cross-site, by overriding Array constructor &quot;[]&quot;.</p>

<pre>  # MyApp.yaml
  View::JSON:
    expose_stash: json
  sub foo : Local {
      my($self, $c) = @_;
      $c-&gt;stash-&gt;{json} = [ $c-&gt;user-&gt;street_address ]; # BAD
      $c-&gt;forward('View::JSON');
  }
</pre>
<p>When you return logged-in user's private data to the response JSON, you might want to disable GET requests (because <i>script</i> tag invokes GET requests), or include a random digest string and validate it.</p>
<p>See &lt;http://jeremiahgrossman.blogspot.com/2006/01/advanced-web-attack-techniques-using.html&gt; for more.</p> <h2>AUTHOR</h2>
<p>Tatsuhiko Miyagawa &lt;miyagawa@bulknews.net&gt;</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>CONTRIBUTORS</h2>
<p>Following people has been contributing patches, bug reports and suggestions for the improvement of Catalyst::View::JSON.</p>

<pre>  John Wang
  kazeburo
  Daisuke Murase
  Jun Kuriyama
  Tomas Doran
</pre> <h2>SEE ALSO</h2>
<p>Catalyst, JSON::MaybeXS, Encode::JavaScript::UCS</p>
<p>&lt;http://www.prototypejs.org/learn/json&gt; &lt;http://docs.jquery.com/Ajax/jQuery.getJSON&gt; &lt;http://manual.dojotoolkit.org/json.html&gt; &lt;http://developer.yahoo.com/yui/json/&gt;</p>
