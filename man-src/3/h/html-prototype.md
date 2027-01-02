---
title: "HTML::Prototype(3)"
name: "html-prototype"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-prototype/"
description: "HTML::Prototype – Generate HTML and Javascript for the Prototype library"
---

<p>HTML::Prototype – Generate HTML and Javascript for the Prototype library</p> <h2>SYNOPSIS</h2>
<pre><code>    use HTML::Prototype;
    my $prototype = HTML::Prototype-&gt;new;
    print $prototype-&gt;auto_complete_field(...);
    print $prototype-&gt;auto_complete_result(...);
    print $prototype-&gt;auto_complete_stylesheet(...);
    print $prototype-&gt;content_tag(...);
    print $prototype-&gt;define_javascript_functions;
    print $prototype-&gt;draggable_element(...);
    print $prototype-&gt;drop_receiving_element(...);
    print $prototype-&gt;evaluate_remote_response(...);
    print $prototype-&gt;form_remote_tag(...);
    print $prototype-&gt;in_place_editor(...);
    print $prototype-&gt;in_place_editor_field(...);
    print $prototype-&gt;in_place_editor_stylesheet(...);
    print $prototype-&gt;javascript_tag(...);
    print $prototype-&gt;link_to_function(...);
    print $prototype-&gt;link_to_remote(...);
    print $prototype-&gt;observe_field(...);
    print $prototype-&gt;observe_form(...);
    print $prototype-&gt;periodically_call_remote(...);
    print $prototype-&gt;sortable_element(...);
    print $prototype-&gt;submit_to_remote(...);
    print $prototype-&gt;tag(...);
    print $prototype-&gt;text_field_with_auto_complete(...);
    print $prototype-&gt;update_element_function(...);
    print $prototype-&gt;visual_effect(...);</code></pre><h2>DESCRIPTION</h2>
<p>The module contains some code generators for Prototype, the famous JavaScript OO library and the script.aculous extensions.</p>
<p>The Prototype library (http://prototype.conio.net/) is designed to make AJAX easy. Catalyst::Plugin::Prototype makes it easy to connect to the Prototype library.</p>
<p>This is mostly a port of the Ruby on Rails helper tags for JavaScript for use in Catalyst.</p> <h3>METHODS</h3>
<dl> 
<dt>$prototype-&gt;in_place_editor( $field_id, \%options )</dt> 
<dd>Makes an HTML element specified by the DOM ID $field_id become an in-place editor of a property. <p>A form is automatically created and displayed when the user clicks the element, something like this:</p>  <pre>        &lt;form id=&quot;myElement-in-place-edit-form&quot; target=&quot;specified url&quot;&gt;
                &lt;input name=&quot;value&quot; text=&quot;The content of myElement&quot;/&gt;
                &lt;input type=&quot;submit&quot; value=&quot;ok&quot;/&gt;
                &lt;a onClick=&quot;javascript to cancel the editing&quot;&gt;cancel&lt;/a&gt;
        &lt;/form&gt;
    </pre> <p>The form is serialized and sent to the server using an Ajax call, the action on the server should process the value and return the updated value in the body of the reponse. The element will automatically be updated with the changed value (as returned from the server).</p> <p>Required options are:</p> <p>&quot;url&quot;: Specifies the url where the updated value should be sent after the user presses &quot;ok&quot;.</p> <p>Addtional options are:</p> <p>&quot;rows&quot;: Number of rows (more than 1 will use a TEXTAREA)</p> <p>&quot;cols&quot;: The number of columns the text area should span (works for both single line or multi line).</p> <p>&quot;size&quot;: Synonym for XcolsX when using single-line (rows=1) input</p> <p>&quot;cancel_text&quot;: The text on the cancel link. (default: &quot;cancel&quot;)</p> <p>&quot;form_class_name&quot;: CSS class used for the in place edit form. (default: &quot;inplaceeditor-form&quot;)</p> <p>&quot;save_text&quot;: The text on the save link. (default: &quot;ok&quot;)</p> <p>&quot;saving_class_name&quot;: CSS class added to the element while displaying &quot;Saving...&quot; (removed when server responds). (default: &quot;inplaceeditor-saving&quot;)</p> <p>&quot;load_text_url&quot;: Will cause the text to be loaded from the server (useful if your text is actually textile and formatted on the server)</p> <p>&quot;loading_text&quot;: If the &quot;load_text_url&quot; option is specified then this text is displayed while the text is being loaded from the server. (default: &quot;Loading...&quot;)</p> <p>&quot;click_to_edit_text&quot;: The text on the click-to-edit link. (default: &quot;click to edit&quot;)</p> <p>&quot;external_control&quot;: The id of an external control used to enter edit mode.</p> <p>&quot;ajax_options&quot;: Pass through options to the AJAX call (see prototype's Ajax.Updater)</p> <p>&quot;with&quot;: JavaScript snippet that should return what is to be sent in the Ajax call, &quot;form&quot; and &quot;value&quot; are implicit parameters</p> </dd> 
<dt>$prototype-&gt;in_place_editor_field( $object, $method, \%tag_options, \%in_place_editor_options )</dt> 
<dd>Renders the value of the specified object and method with in-place editing capabilities.</dd> 
<dt>$prototype-&gt;in_place_editor_stylesheet</dt> 
<dd>Returns the in_place_editor stylesheet.</dd> 
<dt>$prototype-&gt;auto_complete_field( $field_id, \%options )</dt> 
<dd>Adds Ajax autocomplete functionality to the text input field with the DOM ID specified by $field_id. <p>This function expects that the called action returns a HTML &lt;ul&gt; list, or nothing if no entries should be displayed for autocompletion.</p> <p>Required options are:</p> <p>&quot;url&quot;: Specifies the URL to be used in the AJAX call.</p> <p>Addtional options are:</p> <p>&quot;update&quot;: Specifies the DOM ID of the element whose innerHTML should be updated with the autocomplete entries returned by the Ajax request. Defaults to field_id + '_auto_complete'.</p> <p>&quot;with&quot;: A Javascript expression specifying the parameters for the XMLHttpRequest. This defaults to 'value', which in the evaluated context refers to the new field value.</p> <p>&quot;indicator&quot;: Specifies the DOM ID of an elment which will be displayed Here's an example using Catalyst::View::Mason with an indicator against the auto_complete_result example below on the server side. Notice the 'style=&quot;display:none&quot;' in the indicator &lt;span&gt;.</p>  <pre>        &lt;% $c-&gt;prototype-&gt;define_javascript_functions %&gt;
        &lt;form action=&quot;/bar&quot; method=&quot;post&quot; id=&quot;baz&quot;&gt;
        &lt;fieldset&gt;
                &lt;legend&gt;Type search terms&lt;/legend&gt;
                &lt;label for=&quot;acomp&quot;&gt;&lt;span class=&quot;field&quot;&gt;Search:&lt;/span&gt;&lt;/label&gt;
                &lt;input type=&quot;text&quot; name=&quot;acomp&quot; id=&quot;acomp&quot;/&gt;
                &lt;span style=&quot;display:none&quot; id=&quot;acomp_stat&quot;&gt;Searching...&lt;/span&gt;&lt;br /&gt;
        &lt;/fieldset&gt;
        &lt;/form&gt;
        &lt;span id=&quot;acomp_auto_complete&quot;&gt;&lt;/span&gt;&lt;br/&gt;
        &lt;% $c-&gt;prototype-&gt;auto_complete_field( 'acomp', { url =&gt; '/autocomplete', indicator =&gt; 'acomp_stat' } ) %&gt;
    </pre> <p>while autocomplete is running.</p> <p>&quot;tokens&quot;: A string or an array of strings containing separator tokens for tokenized incremental autocompletion. Example: &quot;&lt;tokens =&quot; ','&gt;&gt; would allow multiple autocompletion entries, separated by commas.</p> <p>&quot;min_chars&quot;: The minimum number of characters that should be in the input field before an Ajax call is made to the server.</p> <p>&quot;on_hide&quot;: A Javascript expression that is called when the autocompletion div is hidden. The expression should take two variables: element and update. Element is a DOM element for the field, update is a DOM element for the div from which the innerHTML is replaced.</p> <p>&quot;on_show&quot;: Like on_hide, only now the expression is called then the div is shown.</p> <p>&quot;select&quot;: Pick the class of the element from which the value for insertion should be extracted. If this is not specified, the entire element is used</p> </dd> 
<dt>$prototype-&gt;auto_complete_result(\@items, $fieldname, [$phrase])</dt> 
<dd>Returns a list, to communcate with the Autocompleter. <p>Here's an example for Catalyst:</p>  <pre>    sub autocomplete : Global {
        my ( $self, $c ) = @_;
        my @items = qw/foo bar baz/;
        $c-&gt;res-&gt;body( $c-&gt;prototype-&gt;auto_complete_result(\@items) );
    }
    </pre> </dd> 
<dt>$prototype-&gt;text_field_with_auto_complete($method, [\%tag_options], [\%completion_options])</dt> 
<dd>Wrapper for text_field with added Ajax autocompletion functionality. <p>In your controller, you'll need to define an action called auto_complete_for_object_method to respond the AJAX calls,</p> </dd> 
<dt>$prototype-&gt;auto_complete_stylesheet</dt> 
<dd>Returns the auto_complete stylesheet.</dd> 
<dt>$prototype-&gt;content_tag( $name, $content, \%html_options )</dt> 
<dd>Returns a block with opening tag, content, and ending tag. Useful for autogenerating tags like <b>&lt;a href=&quot;http://catalyst.perl.org&quot;</b>Catalyst Homepage&lt;/a&gt;&gt;. The first parameter is the tag name, i.e. <b>'a'</b> or <b>'img'</b>.</dd> 
<dt>$prototype-&gt;text_field( $name, $method, $html_options )</dt> 
<dd>Returns an input tag of the &quot;text&quot; type tailored for accessing a specified attribute (identified by <i></i><i>$method</i><i></i>) on an object assigned to the template (identified by <i></i><i>$object</i><i></i>). Additional options on the input tag can be passed as a hash ref with <i></i><i>$html_options</i><i></i>.</dd> 
<dt>$prototype-&gt;define_javascript_functions</dt> 
<dd>Returns the library of JavaScript functions and objects, in a script block. <p>Notes for Catalyst users:</p> <p>You can use &quot;script/myapp_create.pl Prototype&quot; to generate a static JavaScript file which then can be included via remote &quot;script&quot; tag.</p> </dd> 
<dt>$prototype-&gt;draggable_element( $element_id, \%options )</dt> 
<dd>Makes the element with the DOM ID specified by &quot;element_id&quot; draggable. <p>Example:</p>  <pre>    $prototype-&gt;draggable_element( 'my_image', { revert =&gt; 'true' } );
    </pre> <p>The available options are:</p> </dd>
</dl> <dl> 
<dt>handle</dt> 
<dd>Default: none. Sets whether the element should only be draggable by an embedded handle. The value is a string referencing a CSS class. The first child/grandchild/etc. element found within the element that has this CSS class will be used as the handle.</dd> 
<dt>revert</dt> 
<dd>Default: false. If set to true, the element returns to its original position when the drags ends.</dd> 
<dt>constraint</dt> 
<dd>Default: none. If set to 'horizontal' or 'vertical' the drag will be constrained to take place only horizontally or vertically.</dd> 
<dt>change</dt> 
<dd>Javascript callback function called whenever the Draggable is moved by dragging. It should be a string whose contents is a valid JavaScript function definition. The called function gets the Draggable instance as its parameter. It might look something like this:  <pre>    'function (element) { // do something with dragged element }'
    </pre> </dd>
</dl> <p>See http://script.aculo.us for more documentation.</p> <dl> 
<dt>$prototype-&gt;drop_receiving_element( $element_id, \%options )</dt> 
<dd>Makes the element with the DOM ID specified by &quot;element_id&quot; receive dropped draggable elements (created by draggable_element). <p>And make an AJAX call.</p> <p>By default, the action called gets the DOM ID of the element as parameter.</p> <p>Example: <br/> $prototype-&gt;drop_receiving_element( <br/> 'my_cart', { url =&gt; 'http://foo.bar/add' } );</p> <p>Required options are:</p> </dd>
</dl> <dl> 
<dt>url</dt> 
<dd>The URL for the AJAX call.</dd>
</dl> <p>Additional options are:</p>
<dl> 
<dt>accept</dt> 
<dd>Default: none. Set accept to a string or an array of strings describing CSS classes. The Droppable will only accept Draggables that have one or more of these CSS classes.</dd> 
<dt>containment</dt> 
<dd>Default: none. The droppable will only accept the Draggable if the Draggable is contained in the given elements (or element ids). Can be a single element or an array of elements. This is option is used by Sortables to control Drag-and-Drop between Sortables.</dd> 
<dt>overlap</dt> 
<dd>Default: none. If set to 'horizontal' or 'vertical' the droppable will only react to a Draggable if it overlaps by more than 50% in the given direction. Used by Sortables. <p>Additionally, the following JavaScript callback functions can be used in the option parameter:</p> </dd> 
<dt>onHover</dt> 
<dd>Javascript function called whenever a Draggable is moved over the Droppable and the Droppable is affected (would accept it). The callback gets three parameters: the Draggable, the Droppable element, and the percentage of overlapping as defined by the overlap option. Used by Sortables. The function might look something like this:  <pre>    'function (draggable, droppable, pcnt) { // do something }'
    </pre> </dd>
</dl> <p>See http://script.aculo.us for more documentation.</p> <dl> 
<dt>$prototype-&gt;evaluate_remote_response</dt> 
<dd>Returns 'eval(request.responseText)' which is the Javascript function that form_remote_tag can call in :complete to evaluate a multiple update return document using update_element_function calls.</dd> 
<dt>$prototype-&gt;form_remote_tag(\%options)</dt> 
<dd>Returns a form tag that will submit in the background using XMLHttpRequest, instead of the regular reloading POST arrangement. <p>Even though it is using JavaScript to serialize the form elements, the form submission will work just like a regular submission as viewed by the receiving side.</p> <p>The options for specifying the target with &quot;url&quot; and defining callbacks are the same as &quot;link_to_remote&quot;.</p> </dd> 
<dt>$prototype-&gt;javascript_tag( $content, \%html_options )</dt> 
<dd>Returns a javascript block with opening tag, content and ending tag.</dd> 
<dt>$prototype-&gt;link_to_function( $name, $function, \%html_options )</dt> 
<dd>Returns a link that will trigger a JavaScript function using the onClick handler and return false after the fact. <p>Examples:</p>  <pre>    $prototype-&gt;link_to_function( &quot;Greeting&quot;, &quot;alert('Hello world!') )
    $prototype-&gt;link_to_function( '&lt;img src=&quot;really.png&quot;/&gt;', 'do_delete()', { entities =&gt; '' } )
    </pre> </dd> 
<dt>$prototype-&gt;link_to_remote( $content, \%options, \%html_options )</dt> 
<dd>Returns a link to a remote action defined by options &quot;url&quot; that's called in the background using XMLHttpRequest. <p>The result of that request can then be inserted into a DOM object whose id can be specified with options-&gt;{update}.</p> <p>Examples:</p>  <pre>    $prototype-&gt;link_to_remote( 'Delete', {
        update =&gt; 'posts',
        url    =&gt; 'http://localhost/posts/'
    } )
    $prototype-&gt;link_to_remote( '&lt;img src=&quot;refresh.png&quot;/&gt;', {
        update =&gt; 'emails',
        url    =&gt; 'http://localhost/refresh/'
    } )
    </pre> <p>By default, these remote requests are processed asynchronously, during which various callbacks can be triggered (e.g. for progress indicators and the like).</p> <p>Example:</p>  <pre>    $prototype-&gt;link_to_remote( 'count', {
        url =&gt; 'http://localhost/count/',
        complete =&gt; 'doStuff(request)'
    } )
    </pre> <p>The callbacks that may be specified are:</p> <p>&quot;loading&quot;: Called when the remote document is being loaded with data by the browser.</p> <p>&quot;loaded&quot;: Called when the browser has finished loading the remote document.</p> <p>&quot;interactive&quot;: Called when the user can interact with the remote document, even though it has not finished loading.</p> <p>&quot;complete&quot;: Called when the XMLHttpRequest is complete.</p> <p>If you do need synchronous processing (this will block the browser while the request is happening), you can specify $options-&gt;{type} = 'synchronous'.</p> <p>You can customize further browser side call logic by passing in Javascript code snippets via some optional parameters. In their order of use these are:</p> <p>&quot;confirm&quot;: Adds confirmation dialog.</p> <p>&quot;condition&quot;: Perform remote request conditionally by this expression. Use this to describe browser-side conditions when request should not be initiated.</p> <p>&quot;before&quot;: Called before request is initiated.</p> <p>&quot;after&quot;: Called immediately after request was initiated and before &quot;loading&quot;.</p> </dd> 
<dt>$prototype-&gt;observe_field( $id, \%options)</dt> 
<dd>Observes the field with the DOM ID specified by $id and makes an Ajax when its contents have changed. <p>Required options are:</p> <p>&quot;frequency&quot;: The frequency (in seconds) at which changes to this field will be detected.</p> <p>&quot;url&quot;: url to be called when field content has changed.</p> <p>Additional options are:</p> <p>&quot;update&quot;: Specifies the DOM ID of the element whose innerHTML should be updated with the XMLHttpRequest response text.</p> <p>&quot;with&quot;: A JavaScript expression specifying the parameters for the XMLHttpRequest. This defaults to value, which in the evaluated context refers to the new field value.</p> <p>Additionally, you may specify any of the options documented in &quot;link_to_remote&quot;.</p> <p>Example TT2 template in Catalyst:</p>  <pre>    [% c.prototype.define_javascript_functions %]
    &lt;h1&gt;[% page.title %]&lt;/h1&gt;
    &lt;div id=&quot;view&quot;&gt;&lt;/div&gt;
    &lt;textarea id=&quot;editor&quot; rows=&quot;24&quot; cols=&quot;80&quot;&gt;[% page.body %]&lt;/textarea&gt;
    [% url = base _ 'edit/' _ page.title %]
    [% c.prototype.observe_field( 'editor', {
        url    =&gt; url,
        with   =&gt; &quot;'body='+value&quot;,
        update =&gt; 'view'
    } ) %]
    </pre> </dd> 
<dt>$prototype-&gt;observe_form( $id, \%options )</dt> 
<dd>Like &quot;observe_field&quot;, but operates on an entire form identified by the DOM ID $id. <p>Options are the same as &quot;observe_field&quot;, except the default value of the &quot;with&quot; option evaluates to the serialized (request string) value of the form.</p> </dd> 
<dt>$prototype-&gt;periodically_call_remote( \%options )</dt> 
<dd>Periodically calls the specified url $options-&gt;{url} every $options-&gt;{frequency} seconds (default is 10). <p>Usually used to update a specified div $options-&gt;{update} with the results of the remote call.</p> <p>The options for specifying the target with &quot;url&quot; and defining callbacks is the same as &quot;link_to_remote&quot;.</p> </dd> 
<dt>$prototype-&gt;sortable_element( $element_id, \%options )</dt> 
<dd>Makes the element with the DOM ID specified by $element_id sortable by drag-and-drop and make an Ajax call whenever the sort order has changed. By default, the action called gets the serialized sortable element as parameters. <p>Example: <br/> $prototype-&gt;sortable_element( 'my_list', { url =&gt; 'http://foo.bar/baz' } );</p> <p>In the example, the action gets a &quot;my_list&quot; array parameter containing the values of the ids of elements the sortable consists of, in the current order.</p> <p>You can change the behaviour with various options, see http://script.aculo.us for more documentation.</p> </dd> 
<dt>$prototype-&gt;submit_to_remote( $name, $value, \%options )</dt> 
<dd>Returns a button input tag that will submit a form using XMLHttpRequest in the background instead of a typical reloading via POST. <p>&quot;options&quot; argument is the same as in &quot;form_remote_tag&quot;</p> </dd> 
<dt>$prototype-&gt;tag( $name, \%options, $starttag );</dt> 
<dd>Returns a opening tag.</dd> 
<dt>$prototype-&gt;update_element_function( $element_id, \%options, \&amp;code )</dt> 
<dd>Returns a Javascript function (or expression) that'll update a DOM element according to the options passed. <p>&quot;content&quot;: The content to use for updating. Can be left out if using block, see example.</p> <p>&quot;action&quot;: Valid options are &quot;update&quot; (assumed by default), :empty, :remove</p> <p>&quot;position&quot;: If the :action is :update, you can optionally specify one of the following positions: :before, :top, :bottom, :after.</p> <p>Example: <br/> $prototype-&gt;javascript_tag( $prototype-&gt;update_element_function( <br/> 'products', { position =&gt; 'bottom', content =&gt; '&lt;p&gt;New product!&lt;/p&gt;' <br/> ) );</p> <p>This method can also be used in combination with remote method call where the result is evaluated afterwards to cause multiple updates on a page.</p> <p>Example: <br/> # View <br/> $prototype-&gt;form_remote_tag( { <br/> url =&gt; { &quot;http://foo.bar/buy&quot; }, <br/> complete =&gt; $prototype-&gt;evaluate_remote_response <br/> } );</p>  <pre>    # Returning view
    $prototype-&gt;update_element_function( 'cart', {
        action   =&gt; 'update',
        position =&gt; 'bottom',
        content  =&gt; &quot;&lt;p&gt;New Product: $product_name&lt;/p&gt;&quot;
    } );
    $prototype-&gt;update_element_function( 'status',
        { binding =&gt; &quot;You've bought a new product!&quot; } );
    </pre> </dd> 
<dt>$prototype-&gt;visual_effect( $name, $element_id, \%js_options )</dt> 
<dd>Returns a JavaScript snippet to be used on the Ajax callbacks for starting visual effects.  <pre>    $prototype-&gt;link_to_remote( 'Reload', {
        update   =&gt; 'posts',
        url      =&gt; 'http://foo.bar/baz',
        complete =&gt; $prototype-&gt;visual_effect( 'highlight', 'posts', {
            duration =&gt; '0.5'
        } )
    } );
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<p>Catalyst::Plugin::Prototype, Catalyst. &lt;http://prototype.conio.net/&gt;</p> <h2>AUTHOR</h2>
<p>Sascha Kiefer, &quot;esskar@cpan.org&quot; Sebastian Riedel, &quot;sri@oook.de&quot; Marcus Ramberg, &quot;mramberg@cpan.org&quot;</p>
<p>Built around Prototype by Sam Stephenson. Much code is ported from Ruby on Rails javascript helpers.</p> <h2>THANK YOU</h2>
<p>Drew Taylor, Leon Brocard, Andreas Marienborg</p> <h2>LICENSE</h2>
<p>This library is free software. You can redistribute it and/or modify it under the same terms as perl itself.</p>
