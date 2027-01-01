---
title: "Mojolicious::Plugin::TagHelpers(3)"
name: "mojolicious-plugin-taghelpers"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mojolicious-plugin-taghelpers/"
description: "Mojolicious::Plugin::TagHelpers – Tag helpers plugin"
---

<p>Mojolicious::Plugin::TagHelpers – Tag helpers plugin</p> <h2>SYNOPSIS</h2>
<pre><code>  # Mojolicious
  $app-&gt;plugin('TagHelpers');
  # Mojolicious::Lite
  plugin 'TagHelpers';</code></pre><h2>DESCRIPTION</h2>
<p>Mojolicious::Plugin::TagHelpers is a collection of HTML tag helpers for Mojolicious, based on the HTML Living Standard &lt;https://html.spec.whatwg.org&gt;.</p>
<p>Most form helpers can automatically pick up previous input values and will show them as default. You can also use &quot;param&quot; in Mojolicious::Plugin::DefaultHelpers to set them manually and let necessary attributes always be generated automatically.</p>

<pre>  % param country =&gt; 'germany' unless param 'country';
  &lt;%= radio_button country =&gt; 'germany' %&gt; Germany
  &lt;%= radio_button country =&gt; 'france'  %&gt; France
  &lt;%= radio_button country =&gt; 'uk'      %&gt; UK
</pre>
<p>For fields that failed validation with &quot;validation&quot; in Mojolicious::Plugin::DefaultHelpers the &quot;field-with-error&quot; class will be automatically added through &quot;tag_with_error&quot;, to make styling with CSS easier.</p>

<pre>  &lt;input class=&quot;field-with-error&quot; name=&quot;age&quot; type=&quot;text&quot; value=&quot;250&quot;&gt;
</pre>
<p>This is a core plugin, that means it is always enabled and its code a good example for learning how to build new plugins, you're welcome to fork it.</p>
<p>See &quot;PLUGINS&quot; in Mojolicious::Plugins for a list of plugins that are available by default.</p> <h2>HELPERS</h2>
<p>Mojolicious::Plugin::TagHelpers implements the following helpers.</p> <h3>asset_tag</h3>
<pre>  %= asset_tag '/app.js'
  %= asset_tag '/app.js', async =&gt; 'async'
</pre>
<p>Generate &quot;script&quot;, &quot;link&quot; or &quot;img&quot; tag for static asset.</p> <h3>button_to</h3>
<pre>  %= button_to Test =&gt; 'some_get_route'
  %= button_to Test =&gt; some_get_route =&gt; {id =&gt; 23} =&gt; (class =&gt; 'menu')
  %= button_to Test =&gt; 'http://example.com/test' =&gt; (class =&gt; 'menu')
  %= button_to Remove =&gt; 'some_delete_route'
</pre>
<p>Generate portable &quot;form&quot; tag with &quot;form_for&quot;, containing a single button.</p>

<pre>  &lt;form action=&quot;/path/to/get/route&quot;&gt;
    &lt;input type=&quot;submit&quot; value=&quot;Test&quot;&gt;
  &lt;/form&gt;
  &lt;form action=&quot;/path/to/get/route/23&quot; class=&quot;menu&quot;&gt;
    &lt;input type=&quot;submit&quot; value=&quot;Test&quot;&gt;
  &lt;/form&gt;
  &lt;form action=&quot;http://example.com/test&quot; class=&quot;menu&quot;&gt;
    &lt;input type=&quot;submit&quot; value=&quot;Test&quot;&gt;
  &lt;/form&gt;
  &lt;form action=&quot;/path/to/delete/route?_method=DELETE&quot; method=&quot;POST&quot;&gt;
    &lt;input type=&quot;submit&quot; value=&quot;Remove&quot;&gt;
  &lt;/form&gt;
</pre> <h3>check_box</h3>
<pre>  %= check_box 'employed'
  %= check_box employed =&gt; 1
  %= check_box employed =&gt; 1, checked =&gt; undef, id =&gt; 'foo'
</pre>
<p>Generate &quot;input&quot; tag of type &quot;checkbox&quot;. Previous input values will automatically get picked up and shown as default.</p>

<pre>  &lt;input name=&quot;employed&quot; type=&quot;checkbox&quot;&gt;
  &lt;input name=&quot;employed&quot; type=&quot;checkbox&quot; value=&quot;1&quot;&gt;
  &lt;input checked id=&quot;foo&quot; name=&quot;employed&quot; type=&quot;checkbox&quot; value=&quot;1&quot;&gt;
</pre> <h3>color_field</h3>
<pre>  %= color_field 'background'
  %= color_field background =&gt; '#ffffff'
  %= color_field background =&gt; '#ffffff', id =&gt; 'foo'
</pre>
<p>Generate &quot;input&quot; tag of type &quot;color&quot;. Previous input values will automatically get picked up and shown as default.</p>

<pre>  &lt;input name=&quot;background&quot; type=&quot;color&quot;&gt;
  &lt;input name=&quot;background&quot; type=&quot;color&quot; value=&quot;#ffffff&quot;&gt;
  &lt;input id=&quot;foo&quot; name=&quot;background&quot; type=&quot;color&quot; value=&quot;#ffffff&quot;&gt;
</pre> <h3>csrf_button_to</h3>
<pre>  %= csrf_button_to Remove =&gt; 'some_delete_route'
</pre>
<p>Same as &quot;button_to&quot;, but also includes a &quot;csrf_field&quot;.</p>

<pre>  &lt;form action=&quot;/path/to/delete/route?_method=DELETE&quot; method=&quot;POST&quot;&gt;
    &lt;input name=&quot;csrf_token&quot; type=&quot;hidden&quot; value=&quot;fa6a08...&quot;&gt;
    &lt;input type=&quot;submit&quot; value=&quot;Remove&quot;&gt;
  &lt;/form&gt;
</pre> <h3>csrf_field</h3>
<pre>  %= csrf_field
</pre>
<p>Generate &quot;input&quot; tag of type &quot;hidden&quot; with &quot;csrf_token&quot; in Mojolicious::Plugin::DefaultHelpers.</p>

<pre>  &lt;input name=&quot;csrf_token&quot; type=&quot;hidden&quot; value=&quot;fa6a08...&quot;&gt;
</pre> <h3>date_field</h3>
<pre>  %= date_field 'end'
  %= date_field end =&gt; '2012-12-21'
  %= date_field end =&gt; '2012-12-21', id =&gt; 'foo'
</pre>
<p>Generate &quot;input&quot; tag of type &quot;date&quot;. Previous input values will automatically get picked up and shown as default.</p>

<pre>  &lt;input name=&quot;end&quot; type=&quot;date&quot;&gt;
  &lt;input name=&quot;end&quot; type=&quot;date&quot; value=&quot;2012-12-21&quot;&gt;
  &lt;input id=&quot;foo&quot; name=&quot;end&quot; type=&quot;date&quot; value=&quot;2012-12-21&quot;&gt;
</pre> <h3>datetime_field</h3>
<pre>  %= datetime_field 'end'
  %= datetime_field end =&gt; '2012-12-21T23:59:59'
  %= datetime_field end =&gt; '2012-12-21T23:59:59', id =&gt; 'foo'
</pre>
<p>Generate &quot;input&quot; tag of type &quot;datetime-local&quot;. Previous input values will automatically get picked up and shown as default.</p>

<pre>  &lt;input name=&quot;end&quot; type=&quot;datetime-local&quot;&gt;
  &lt;input name=&quot;end&quot; type=&quot;datetime-local&quot; value=&quot;2012-12-21T23:59:59&quot;&gt;
  &lt;input id=&quot;foo&quot; name=&quot;end&quot; type=&quot;datetime-local&quot; value=&quot;2012-12-21T23:59:59&quot;&gt;
</pre> <h3>email_field</h3>
<pre>  %= email_field 'notify'
  %= email_field notify =&gt; 'nospam@example.com'
  %= email_field notify =&gt; 'nospam@example.com', id =&gt; 'foo'
</pre>
<p>Generate &quot;input&quot; tag of type &quot;email&quot;. Previous input values will automatically get picked up and shown as default.</p>

<pre>  &lt;input name=&quot;notify&quot; type=&quot;email&quot;&gt;
  &lt;input name=&quot;notify&quot; type=&quot;email&quot; value=&quot;nospam@example.com&quot;&gt;
  &lt;input id=&quot;foo&quot; name=&quot;notify&quot; type=&quot;email&quot; value=&quot;nospam@example.com&quot;&gt;
</pre> <h3>favicon</h3>
<pre>  %= favicon
  %= favicon '/favicon.ico';
</pre>
<p>Generate &quot;link&quot; tag for favicon, defaulting to the one that comes bundled with Mojolicious.</p>

<pre>  &lt;link rel=&quot;icon&quot; href=&quot;/mojo/favicon.ico&quot;&gt;
  &lt;link rel=&quot;icon&quot; href=&quot;/favicon.ico&quot;&gt;
</pre> <h3>file_field</h3>
<pre>  %= file_field 'avatar'
  %= file_field 'avatar', id =&gt; 'foo'
</pre>
<p>Generate &quot;input&quot; tag of type &quot;file&quot;.</p>

<pre>  &lt;input name=&quot;avatar&quot; type=&quot;file&quot;&gt;
  &lt;input id=&quot;foo&quot; name=&quot;avatar&quot; type=&quot;file&quot;&gt;
</pre> <h3>form_for</h3>
<pre>  %= form_for login =&gt; begin
    %= text_field 'first_name'
    %= submit_button
  % end
  %= form_for login =&gt; {format =&gt; 'txt'} =&gt; (method =&gt; 'POST') =&gt; begin
    %= text_field 'first_name'
    %= submit_button
  % end
  %= form_for '/login' =&gt; (enctype =&gt; 'multipart/form-data') =&gt; begin
    %= text_field 'first_name', disabled =&gt; 'disabled'
    %= submit_button
  % end
  %= form_for 'http://example.com/login' =&gt; (method =&gt; 'POST') =&gt; begin
    %= text_field 'first_name'
    %= submit_button
  % end
  %= form_for some_delete_route =&gt; begin
    %= submit_button 'Remove'
  % end
</pre>
<p>Generate portable &quot;form&quot; tag with &quot;url_for&quot; in Mojolicious::Controller. For routes that do not allow &quot;GET&quot;, a &quot;method&quot; attribute with the value &quot;POST&quot; will be automatically added. And for methods other than &quot;GET&quot; or &quot;POST&quot;, an &quot;_method&quot; query parameter will be added as well.</p>

<pre>  &lt;form action=&quot;/path/to/login&quot;&gt;
    &lt;input name=&quot;first_name&quot; type=&quot;text&quot;&gt;
    &lt;input type=&quot;submit&quot; value=&quot;Ok&quot;&gt;
  &lt;/form&gt;
  &lt;form action=&quot;/path/to/login.txt&quot; method=&quot;POST&quot;&gt;
    &lt;input name=&quot;first_name&quot; type=&quot;text&quot;&gt;
    &lt;input type=&quot;submit&quot; value=&quot;Ok&quot;&gt;
  &lt;/form&gt;
  &lt;form action=&quot;/path/to/login&quot; enctype=&quot;multipart/form-data&quot;&gt;
    &lt;input disabled=&quot;disabled&quot; name=&quot;first_name&quot; type=&quot;text&quot;&gt;
    &lt;input type=&quot;submit&quot; value=&quot;Ok&quot;&gt;
  &lt;/form&gt;
  &lt;form action=&quot;http://example.com/login&quot; method=&quot;POST&quot;&gt;
    &lt;input name=&quot;first_name&quot; type=&quot;text&quot;&gt;
    &lt;input type=&quot;submit&quot; value=&quot;Ok&quot;&gt;
  &lt;/form&gt;
  &lt;form action=&quot;/path/to/delete/route?_method=DELETE&quot; method=&quot;POST&quot;&gt;
    &lt;input type=&quot;submit&quot; value=&quot;Remove&quot;&gt;
  &lt;/form&gt;
</pre> <h3>hidden_field</h3>
<pre>  %= hidden_field foo =&gt; 'bar'
  %= hidden_field foo =&gt; 'bar', id =&gt; 'bar'
</pre>
<p>Generate &quot;input&quot; tag of type &quot;hidden&quot;.</p>

<pre>  &lt;input name=&quot;foo&quot; type=&quot;hidden&quot; value=&quot;bar&quot;&gt;
  &lt;input id=&quot;bar&quot; name=&quot;foo&quot; type=&quot;hidden&quot; value=&quot;bar&quot;&gt;
</pre> <h3>image</h3>
<pre>  %= image '/images/foo.png'
  %= image '/images/foo.png', alt =&gt; 'Foo'
</pre>
<p>Generate portable &quot;img&quot; tag.</p>

<pre>  &lt;img src=&quot;/path/to/images/foo.png&quot;&gt;
  &lt;img alt=&quot;Foo&quot; src=&quot;/path/to/images/foo.png&quot;&gt;
</pre> <h3>input_tag</h3>
<pre>  %= input_tag 'first_name'
  %= input_tag first_name =&gt; 'Default'
  %= input_tag 'employed', type =&gt; 'checkbox'
</pre>
<p>Generate &quot;input&quot; tag. Previous input values will automatically get picked up and shown as default.</p>

<pre>  &lt;input name=&quot;first_name&quot;&gt;
  &lt;input name=&quot;first_name&quot; value=&quot;Default&quot;&gt;
  &lt;input name=&quot;employed&quot; type=&quot;checkbox&quot;&gt;
</pre> <h3>javascript</h3>
<pre>  %= javascript '/script.js'
  %= javascript '/script.js', defer =&gt; undef
  %= javascript begin
    const a = 'b';
  % end
</pre>
<p>Generate portable &quot;script&quot; tag for JavaScript asset.</p>

<pre>  &lt;script src=&quot;/path/to/script.js&quot;&gt;&lt;/script&gt;
  &lt;script defer src=&quot;/path/to/script.js&quot;&gt;&lt;/script&gt;
  &lt;script&gt;&lt;![CDATA[
    const a = 'b';
  ]]&gt;&lt;/script&gt;
</pre> <h3>label_for</h3>
<pre>  %= label_for first_name =&gt; 'First name'
  %= label_for first_name =&gt; 'First name', class =&gt; 'user'
  %= label_for first_name =&gt; begin
    First name
  % end
  %= label_for first_name =&gt; (class =&gt; 'user') =&gt; begin
    First name
  % end
</pre>
<p>Generate &quot;label&quot; tag.</p>

<pre>  &lt;label for=&quot;first_name&quot;&gt;First name&lt;/label&gt;
  &lt;label class=&quot;user&quot; for=&quot;first_name&quot;&gt;First name&lt;/label&gt;
  &lt;label for=&quot;first_name&quot;&gt;
    First name
  &lt;/label&gt;
  &lt;label class=&quot;user&quot; for=&quot;first_name&quot;&gt;
    First name
  &lt;/label&gt;
</pre> <h3>link_to</h3>
<pre>  %= link_to Home =&gt; 'index'
  %= link_to Home =&gt; 'index' =&gt; {format =&gt; 'txt'} =&gt; (class =&gt; 'menu')
  %= link_to index =&gt; {format =&gt; 'txt'} =&gt; (class =&gt; 'menu') =&gt; begin
    Home
  % end
  %= link_to Contact =&gt; 'mailto:sri@example.com'
  &lt;%= link_to index =&gt; begin %&gt;Home&lt;% end %&gt;
  &lt;%= link_to '/file.txt' =&gt; begin %&gt;File&lt;% end %&gt;
  &lt;%= link_to 'https://mojolicious.org' =&gt; begin %&gt;Mojolicious&lt;% end %&gt;
  &lt;%= link_to url_for-&gt;query(foo =&gt; 'bar')-&gt;to_abs =&gt; begin %&gt;Retry&lt;% end %&gt;
</pre>
<p>Generate portable &quot;a&quot; tag with &quot;url_for&quot; in Mojolicious::Controller, defaults to using the capitalized link target as content.</p>

<pre>  &lt;a href=&quot;/path/to/index&quot;&gt;Home&lt;/a&gt;
  &lt;a class=&quot;menu&quot; href=&quot;/path/to/index.txt&quot;&gt;Home&lt;/a&gt;
  &lt;a class=&quot;menu&quot; href=&quot;/path/to/index.txt&quot;&gt;
    Home
  &lt;/a&gt;
  &lt;a href=&quot;mailto:sri@example.com&quot;&gt;Contact&lt;/a&gt;
  &lt;a href=&quot;/path/to/index&quot;&gt;Home&lt;/a&gt;
  &lt;a href=&quot;/path/to/file.txt&quot;&gt;File&lt;/a&gt;
  &lt;a href=&quot;https://mojolicious.org&quot;&gt;Mojolicious&lt;/a&gt;
  &lt;a href=&quot;http://127.0.0.1:3000/current/path?foo=bar&quot;&gt;Retry&lt;/a&gt;
</pre>
<p>The first argument to &quot;link_to&quot; is the link content, except when the final argument is Perl code such as a template block (created with the &quot;begin&quot; and &quot;end&quot; keywords); in that case, the link content is omitted at the start of the argument list, and the block will become the link content.</p> <h3>month_field</h3>
<pre>  %= month_field 'vacation'
  %= month_field vacation =&gt; '2012-12'
  %= month_field vacation =&gt; '2012-12', id =&gt; 'foo'
</pre>
<p>Generate &quot;input&quot; tag of type &quot;month&quot;. Previous input values will automatically get picked up and shown as default.</p>

<pre>  &lt;input name=&quot;vacation&quot; type=&quot;month&quot;&gt;
  &lt;input name=&quot;vacation&quot; type=&quot;month&quot; value=&quot;2012-12&quot;&gt;
  &lt;input id=&quot;foo&quot; name=&quot;vacation&quot; type=&quot;month&quot; value=&quot;2012-12&quot;&gt;
</pre> <h3>number_field</h3>
<pre>  %= number_field 'age'
  %= number_field age =&gt; 25
  %= number_field age =&gt; 25, id =&gt; 'foo', min =&gt; 0, max =&gt; 200
</pre>
<p>Generate &quot;input&quot; tag of type &quot;number&quot;. Previous input values will automatically get picked up and shown as default.</p>

<pre>  &lt;input name=&quot;age&quot; type=&quot;number&quot;&gt;
  &lt;input name=&quot;age&quot; type=&quot;number&quot; value=&quot;25&quot;&gt;
  &lt;input id=&quot;foo&quot; max=&quot;200&quot; min=&quot;0&quot; name=&quot;age&quot; type=&quot;number&quot; value=&quot;25&quot;&gt;
</pre> <h3>password_field</h3>
<pre>  %= password_field 'pass'
  %= password_field 'pass', id =&gt; 'foo'
</pre>
<p>Generate &quot;input&quot; tag of type &quot;password&quot;.</p>

<pre>  &lt;input name=&quot;pass&quot; type=&quot;password&quot;&gt;
  &lt;input id=&quot;foo&quot; name=&quot;pass&quot; type=&quot;password&quot;&gt;
</pre> <h3>radio_button</h3>
<pre>  %= radio_button 'test'
  %= radio_button country =&gt; 'germany'
  %= radio_button country =&gt; 'germany', checked =&gt; undef, id =&gt; 'foo'
</pre>
<p>Generate &quot;input&quot; tag of type &quot;radio&quot;. Previous input values will automatically get picked up and shown as default.</p>

<pre>  &lt;input name=&quot;test&quot; type=&quot;radio&quot;&gt;
  &lt;input name=&quot;country&quot; type=&quot;radio&quot; value=&quot;germany&quot;&gt;
  &lt;input checked id=&quot;foo&quot; name=&quot;country&quot; type=&quot;radio&quot; value=&quot;germany&quot;&gt;
</pre> <h3>range_field</h3>
<pre>  %= range_field 'age'
  %= range_field age =&gt; 25
  %= range_field age =&gt; 25, id =&gt; 'foo', min =&gt; 0, max =&gt; 200
</pre>
<p>Generate &quot;input&quot; tag of type &quot;range&quot;. Previous input values will automatically get picked up and shown as default.</p>

<pre>  &lt;input name=&quot;age&quot; type=&quot;range&quot;&gt;
  &lt;input name=&quot;age&quot; type=&quot;range&quot; value=&quot;25&quot;&gt;
  &lt;input id=&quot;foo&quot; max=&quot;200&quot; min=&quot;200&quot; name=&quot;age&quot; type=&quot;range&quot; value=&quot;25&quot;&gt;
</pre> <h3>search_field</h3>
<pre>  %= search_field 'q'
  %= search_field q =&gt; 'perl'
  %= search_field q =&gt; 'perl', id =&gt; 'foo'
</pre>
<p>Generate &quot;input&quot; tag of type &quot;search&quot;. Previous input values will automatically get picked up and shown as default.</p>

<pre>  &lt;input name=&quot;q&quot; type=&quot;search&quot;&gt;
  &lt;input name=&quot;q&quot; type=&quot;search&quot; value=&quot;perl&quot;&gt;
  &lt;input id=&quot;foo&quot; name=&quot;q&quot; type=&quot;search&quot; value=&quot;perl&quot;&gt;
</pre> <h3>select_field</h3>
<pre>  %= select_field country =&gt; ['de', 'en']
  %= select_field country =&gt; [[Germany =&gt; 'de'], 'en'], id =&gt; 'eu'
  %= select_field country =&gt; [[Germany =&gt; 'de', selected =&gt; 'selected'], 'en']
  %= select_field country =&gt; [c(EU =&gt; [[Germany =&gt; 'de'], 'en'], id =&gt; 'eu')]
  %= select_field country =&gt; [c(EU =&gt; ['de', 'en']), c(Asia =&gt; ['cn', 'jp'])]
</pre>
<p>Generate &quot;select&quot; and &quot;option&quot; tags from array references and &quot;optgroup&quot; tags from Mojo::Collection objects. Previous input values will automatically get picked up and shown as default.</p>

<pre>  &lt;select name=&quot;country&quot;&gt;
    &lt;option value=&quot;de&quot;&gt;de&lt;/option&gt;
    &lt;option value=&quot;en&quot;&gt;en&lt;/option&gt;
  &lt;/select&gt;
  &lt;select id=&quot;eu&quot; name=&quot;country&quot;&gt;
    &lt;option value=&quot;de&quot;&gt;Germany&lt;/option&gt;
    &lt;option value=&quot;en&quot;&gt;en&lt;/option&gt;
  &lt;/select&gt;
  &lt;select name=&quot;country&quot;&gt;
    &lt;option selected=&quot;selected&quot; value=&quot;de&quot;&gt;Germany&lt;/option&gt;
    &lt;option value=&quot;en&quot;&gt;en&lt;/option&gt;
  &lt;/select&gt;
  &lt;select name=&quot;country&quot;&gt;
    &lt;optgroup id=&quot;eu&quot; label=&quot;EU&quot;&gt;
      &lt;option value=&quot;de&quot;&gt;Germany&lt;/option&gt;
      &lt;option value=&quot;en&quot;&gt;en&lt;/option&gt;
    &lt;/optgroup&gt;
  &lt;/select&gt;
  &lt;select name=&quot;country&quot;&gt;
    &lt;optgroup label=&quot;EU&quot;&gt;
      &lt;option value=&quot;de&quot;&gt;de&lt;/option&gt;
      &lt;option value=&quot;en&quot;&gt;en&lt;/option&gt;
    &lt;/optgroup&gt;
    &lt;optgroup label=&quot;Asia&quot;&gt;
      &lt;option value=&quot;cn&quot;&gt;cn&lt;/option&gt;
      &lt;option value=&quot;jp&quot;&gt;jp&lt;/option&gt;
    &lt;/optgroup&gt;
  &lt;/select&gt;
</pre> <h3>stylesheet</h3>
<pre>  %= stylesheet '/foo.css'
  %= stylesheet '/foo.css', title =&gt; 'Foo style'
  %= stylesheet begin
    body {color: #000}
  % end
</pre>
<p>Generate portable &quot;style&quot; or &quot;link&quot; tag for CSS asset.</p>

<pre>  &lt;link href=&quot;/path/to/foo.css&quot; rel=&quot;stylesheet&quot;&gt;
  &lt;link href=&quot;/path/to/foo.css&quot; rel=&quot;stylesheet&quot; title=&quot;Foo style&quot;&gt;
  &lt;style&gt;&lt;![CDATA[
    body {color: #000}
  ]]&gt;&lt;/style&gt;
</pre> <h3>submit_button</h3>
<pre>  %= submit_button
  %= submit_button 'Ok!', id =&gt; 'foo'
</pre>
<p>Generate &quot;input&quot; tag of type &quot;submit&quot;.</p>

<pre>  &lt;input type=&quot;submit&quot; value=&quot;Ok&quot;&gt;
  &lt;input id=&quot;foo&quot; type=&quot;submit&quot; value=&quot;Ok!&quot;&gt;
</pre> <h3>t</h3>
<pre>  %= t div =&gt; 'test &amp; 123'
</pre>
<p>Alias for &quot;tag&quot;.</p>

<pre>  &lt;div&gt;test &amp;amp; 123&lt;/div&gt;
</pre> <h3>tag</h3>
<pre>  %= tag 'br'
  %= tag 'div'
  %= tag 'div', id =&gt; 'foo', hidden =&gt; undef
  %= tag 'div', 'test &amp; 123'
  %= tag 'div', id =&gt; 'foo', 'test &amp; 123'
  %= tag 'div', data =&gt; {my_id =&gt; 1, Name =&gt; 'test'}, 'test &amp; 123'
  %= tag div =&gt; begin
    test &amp; 123
  % end
  &lt;%= tag div =&gt; (id =&gt; 'foo') =&gt; begin %&gt;test &amp; 123&lt;% end %&gt;
</pre>
<p>Alias for &quot;new_tag&quot; in Mojo::DOM.</p>

<pre>  &lt;br&gt;
  &lt;div&gt;&lt;/div&gt;
  &lt;div id=&quot;foo&quot; hidden&gt;&lt;/div&gt;
  &lt;div&gt;test &amp;amp; 123&lt;/div&gt;
  &lt;div id=&quot;foo&quot;&gt;test &amp;amp; 123&lt;/div&gt;
  &lt;div data-my-id=&quot;1&quot; data-name=&quot;test&quot;&gt;test &amp;amp; 123&lt;/div&gt;
  &lt;div&gt;
    test &amp; 123
  &lt;/div&gt;
  &lt;div id=&quot;foo&quot;&gt;test &amp; 123&lt;/div&gt;
</pre>
<p>Very useful for reuse in more specific tag helpers.</p>

<pre>  my $output = $c-&gt;tag('meta');
  my $output = $c-&gt;tag('meta', charset =&gt; 'UTF-8');
  my $output = $c-&gt;tag('div', '&lt;p&gt;This will be escaped&lt;/p&gt;');
  my $output = $c-&gt;tag('div', sub { '&lt;p&gt;This will not be escaped&lt;/p&gt;' });
</pre>
<p>Results are automatically wrapped in Mojo::ByteStream objects to prevent accidental double escaping in &quot;ep&quot; templates.</p> <h3>tag_with_error</h3>
<pre>  %= tag_with_error 'input', class =&gt; 'foo'
</pre>
<p>Same as &quot;tag&quot;, but adds the class &quot;field-with-error&quot;.</p>

<pre>  &lt;input class=&quot;foo field-with-error&quot;&gt;
</pre> <h3>tel_field</h3>
<pre>  %= tel_field 'work'
  %= tel_field work =&gt; '123456789'
  %= tel_field work =&gt; '123456789', id =&gt; 'foo'
</pre>
<p>Generate &quot;input&quot; tag of type &quot;tel&quot;. Previous input values will automatically get picked up and shown as default.</p>

<pre>  &lt;input name=&quot;work&quot; type=&quot;tel&quot;&gt;
  &lt;input name=&quot;work&quot; type=&quot;tel&quot; value=&quot;123456789&quot;&gt;
  &lt;input id=&quot;foo&quot; name=&quot;work&quot; type=&quot;tel&quot; value=&quot;123456789&quot;&gt;
</pre> <h3>text_area</h3>
<pre>  %= text_area 'story'
  %= text_area 'story', cols =&gt; 40
  %= text_area story =&gt; 'Default', cols =&gt; 40
  %= text_area story =&gt; (cols =&gt; 40) =&gt; begin
    Default
  % end
</pre>
<p>Generate &quot;textarea&quot; tag. Previous input values will automatically get picked up and shown as default.</p>

<pre>  &lt;textarea name=&quot;story&quot;&gt;&lt;/textarea&gt;
  &lt;textarea cols=&quot;40&quot; name=&quot;story&quot;&gt;&lt;/textarea&gt;
  &lt;textarea cols=&quot;40&quot; name=&quot;story&quot;&gt;Default&lt;/textarea&gt;
  &lt;textarea cols=&quot;40&quot; name=&quot;story&quot;&gt;
    Default
  &lt;/textarea&gt;
</pre> <h3>text_field</h3>
<pre>  %= text_field 'first_name'
  %= text_field first_name =&gt; 'Default'
  %= text_field first_name =&gt; 'Default', class =&gt; 'user'
</pre>
<p>Generate &quot;input&quot; tag of type &quot;text&quot;. Previous input values will automatically get picked up and shown as default.</p>

<pre>  &lt;input name=&quot;first_name&quot; type=&quot;text&quot;&gt;
  &lt;input name=&quot;first_name&quot; type=&quot;text&quot; value=&quot;Default&quot;&gt;
  &lt;input class=&quot;user&quot; name=&quot;first_name&quot; type=&quot;text&quot; value=&quot;Default&quot;&gt;
</pre> <h3>time_field</h3>
<pre>  %= time_field 'start'
  %= time_field start =&gt; '23:59:59'
  %= time_field start =&gt; '23:59:59', id =&gt; 'foo'
</pre>
<p>Generate &quot;input&quot; tag of type &quot;time&quot;. Previous input values will automatically get picked up and shown as default.</p>

<pre>  &lt;input name=&quot;start&quot; type=&quot;time&quot;&gt;
  &lt;input name=&quot;start&quot; type=&quot;time&quot; value=&quot;23:59:59&quot;&gt;
  &lt;input id=&quot;foo&quot; name=&quot;start&quot; type=&quot;time&quot; value=&quot;23:59:59&quot;&gt;
</pre> <h3>url_field</h3>
<pre>  %= url_field 'address'
  %= url_field address =&gt; 'https://mojolicious.org'
  %= url_field address =&gt; 'https://mojolicious.org', id =&gt; 'foo'
</pre>
<p>Generate &quot;input&quot; tag of type &quot;url&quot;. Previous input values will automatically get picked up and shown as default.</p>

<pre>  &lt;input name=&quot;address&quot; type=&quot;url&quot;&gt;
  &lt;input name=&quot;address&quot; type=&quot;url&quot; value=&quot;https://mojolicious.org&quot;&gt;
  &lt;input id=&quot;foo&quot; name=&quot;address&quot; type=&quot;url&quot; value=&quot;https://mojolicious.org&quot;&gt;
</pre> <h3>week_field</h3>
<pre>  %= week_field 'vacation'
  %= week_field vacation =&gt; '2012-W17'
  %= week_field vacation =&gt; '2012-W17', id =&gt; 'foo'
</pre>
<p>Generate &quot;input&quot; tag of type &quot;week&quot;. Previous input values will automatically get picked up and shown as default.</p>

<pre>  &lt;input name=&quot;vacation&quot; type=&quot;week&quot;&gt;
  &lt;input name=&quot;vacation&quot; type=&quot;week&quot; value=&quot;2012-W17&quot;&gt;
  &lt;input id=&quot;foo&quot; name=&quot;vacation&quot; type=&quot;week&quot; value=&quot;2012-W17&quot;&gt;
</pre> <h2>METHODS</h2>
<p>Mojolicious::Plugin::TagHelpers inherits all methods from Mojolicious::Plugin and implements the following new ones.</p> <h3>register</h3>
<pre>  $plugin-&gt;register(Mojolicious-&gt;new);
</pre>
<p>Register helpers in Mojolicious application.</p> <h2>SEE ALSO</h2>
<p>Mojolicious, Mojolicious::Guides, &lt;https://mojolicious.org&gt;.</p>
