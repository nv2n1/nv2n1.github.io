---
title: "HTML::Form(3)"
name: "html-form"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-form/"
description: "HTML::Form – Class that represents an HTML form element"
---

<p>HTML::Form – Class that represents an HTML form element</p> <h2>VERSION</h2>
<p>version 6.13</p> <h2>SYNOPSIS</h2>
<pre><code> use HTML::Form;
 $form = HTML::Form-&gt;parse($html, $base_uri);
 $form-&gt;value(query =&gt; "Perl");
 use LWP::UserAgent;
 $ua = LWP::UserAgent-&gt;new;
 $response = $ua-&gt;request($form-&gt;click);</code></pre><h2>DESCRIPTION</h2>
<p>Objects of the &quot;HTML::Form&quot; class represents a single HTML &quot;&lt;form&gt; ... &lt;/form&gt;&quot; instance. A form consists of a sequence of inputs that usually have names, and which can take on various values. The state of a form can be tweaked and it can then be asked to provide HTTP::Request objects that can be passed to the <b>request()</b> method of LWP::UserAgent.</p>
<p>The following methods are available:</p>
<dl> 
<dt>@forms = HTML::Form-&gt;parse( $html_document, $base_uri )</dt> 
 
<dt>@forms = HTML::Form-&gt;parse( $html_document, base =&gt; $base_uri, %opt )</dt> 
 
<dt>@forms = HTML::Form-&gt;parse( $response, %opt )</dt> 
<dd>The <b>parse()</b> class method will parse an HTML document and build up &quot;HTML::Form&quot; objects for each &lt;form&gt; element found. If called in scalar context only returns the first &lt;form&gt;. Returns an empty list if there are no forms to be found. <p>The required arguments is the HTML document to parse ($html_document) and the URI used to retrieve the document ($base_uri). The base URI is needed to resolve relative action URIs. The provided HTML document should be a Unicode string (or US-ASCII).</p> <p>By default HTML::Form assumes that the original document was UTF-8 encoded and thus encode forms that don't specify an explicit <i>accept-charset</i> as UTF-8. The charset assumed can be overridden by providing the &quot;charset&quot; option to <b>parse()</b>. It's a good idea to be explicit about this parameter as well, thus the recommended simplest invocation becomes:</p>  <pre>    my @forms = HTML::Form-&gt;parse(
        Encode::decode($encoding, $html_document_bytes),
        base =&gt; $base_uri,
        charset =&gt; $encoding,
    );
    </pre> <p>If the document was retrieved with LWP then the response object provide methods to obtain a proper value for &quot;base&quot; and &quot;charset&quot;:</p>  <pre>    my $ua = LWP::UserAgent-&gt;new;
    my $response = $ua-&gt;get(&quot;http://www.example.com/form.html&quot;);
    my @forms = HTML::Form-&gt;parse($response-&gt;decoded_content,
        base =&gt; $response-&gt;base,
        charset =&gt; $response-&gt;content_charset,
    );
    </pre> <p>In fact, the <b>parse()</b> method can parse from an HTTP::Response object directly, so the example above can be more conveniently written as:</p>  <pre>    my $ua = LWP::UserAgent-&gt;new;
    my $response = $ua-&gt;get(&quot;http://www.example.com/form.html&quot;);
    my @forms = HTML::Form-&gt;parse($response);
    </pre> <p>Note that any object that implements a <b>decoded_content()</b>, <b>base()</b> and <b>content_charset()</b> method with similar behaviour as HTTP::Response will do.</p> <p>Additional options might be passed in to control how the parse method behaves. The following are all the options currently recognized:</p> </dd>
</dl> <dl> 
<dt>&quot;base =&gt; $uri&quot;</dt> 
<dd>This is the URI used to retrieve the original document. This option is not optional ;-)</dd> 
<dt>&quot;charset =&gt; $str&quot;</dt> 
<dd>Specify what charset the original document was encoded in. This is used as the default for accept_charset. If not provided this defaults to &quot;UTF-8&quot;.</dd> 
<dt>&quot;verbose =&gt; $bool&quot;</dt> 
<dd>Warn (print messages to STDERR) about any bad HTML form constructs found. You can trap these with $SIG{__WARN__}. The default is not to issue warnings.</dd> 
<dt>&quot;strict =&gt; $bool&quot;</dt> 
<dd>Initialize any form objects with the given strict attribute. If the strict is turned on the methods that change values of the form will croak if you try to set illegal values or modify readonly fields. The default is not to be strict.</dd>
</dl> 
<dl> 
<dt>$form-&gt;push_input( $type, \%attr, $verbose )</dt> 
<dd>This method adds additional inputs to the form. The first argument is the type of input (e.g. hidden, option, etc.). The second argument is a reference to a hash of the input attributes. The third argument is optional, and will issue warnings about unknown input types. <p>Example:</p>  <pre>    push_input( 'hidden', {
        name  =&gt; 'NewFormElement',
        id    =&gt; 'NewFormElementId',
        value =&gt; 'some value',
    });
    </pre> </dd> 
<dt>$method = $form-&gt;method</dt> 
 
<dt>$form-&gt;method( $new_method )</dt> 
<dd>This method is gets/sets the <i>method</i> name used for the HTTP::Request generated. It is a string like &quot;GET&quot; or &quot;POST&quot;.</dd> 
<dt>$action = $form-&gt;action</dt> 
 
<dt>$form-&gt;action( $new_action )</dt> 
<dd>This method gets/sets the URI which we want to apply the request <i>method</i> to.</dd> 
<dt>$enctype = $form-&gt;enctype</dt> 
 
<dt>$form-&gt;enctype( $new_enctype )</dt> 
<dd>This method gets/sets the encoding type for the form data. It is a string like &quot;application/x-www-form-urlencoded&quot; or &quot;multipart/form-data&quot;.</dd> 
<dt>$accept = $form-&gt;accept_charset</dt> 
 
<dt>$form-&gt;accept_charset( $new_accept )</dt> 
<dd>This method gets/sets the list of charset encodings that the server processing the form accepts. Current implementation supports only one-element lists. Default value is &quot;UNKNOWN&quot; which we interpret as a request to use document charset as specified by the 'charset' parameter of the <b>parse()</b> method.</dd> 
<dt>$value = $form-&gt;attr( $name )</dt> 
 
<dt>$form-&gt;attr( $name, $new_value )</dt> 
<dd>This method give access to the original HTML attributes of the &lt;form&gt; tag. The $name should always be passed in lower case. <p>Example:</p>  <pre>   @f = HTML::Form-&gt;parse( $html, $foo );
   @f = grep $_-&gt;attr(&quot;id&quot;) eq &quot;foo&quot;, @f;
   die &quot;No form named 'foo' found&quot; unless @f;
   $foo = shift @f;
    </pre> </dd> 
<dt>$bool = $form-&gt;strict</dt> 
 
<dt>$form-&gt;strict( $bool )</dt> 
<dd>Gets/sets the strict attribute of a form. If the strict is turned on the methods that change values of the form will croak if you try to set illegal values or modify readonly fields. The default is not to be strict.</dd> 
<dt>@inputs = $form-&gt;inputs</dt> 
<dd>This method returns the list of inputs in the form. If called in scalar context it returns the number of inputs contained in the form. See &quot;INPUTS&quot; for what methods are available for the input objects returned.</dd> 
<dt>$input = $form-&gt;find_input( $selector )</dt> 
 
<dt>$input = $form-&gt;find_input( $selector, $type )</dt> 
 
<dt>$input = $form-&gt;find_input( $selector, $type, $index )</dt> 
 
<dt>@inputs = $form-&gt;find_input( $selector )</dt> 
 
<dt>@inputs = $form-&gt;find_input( $selector, $type )</dt> 
<dd>This method is used to locate specific inputs within the form. All inputs that match the arguments given are returned. In scalar context only the first is returned, or &quot;undef&quot; if none match. <p>If $selector is not &quot;undef&quot;, then the input's <i>name</i>, <i>id</i> or <i>class</i> attribute must match. A selector prefixed with '#' must match the <i>id</i> attribute of the input. A selector prefixed with '.' matches the <i>class</i> attribute. A selector prefixed with '^' or with no prefix matches the <i>name</i> attribute.</p>  <pre>    my @by_id         = $form-&gt;find_input( '#some-id' );
    my @by_class      = $form-&gt;find_input( '.some-class' );
    my @by_name       = $form-&gt;find_input( '^some-name' );
    my @also_by_name  = $form-&gt;find_input( 'some-name' );
    </pre> <p>If you want to find an input that has no <i>name</i> at all, pass in a reference to &quot;undef&quot;.</p>  <pre>    my @nameless_inputs = $form-&gt;find_input( \undef );
    </pre> <p>If $type is not &quot;undef&quot;, then the input must have the specified type. The following type names are used: &quot;text&quot;, &quot;password&quot;, &quot;hidden&quot;, &quot;textarea&quot;, &quot;file&quot;, &quot;image&quot;, &quot;submit&quot;, &quot;radio&quot;, &quot;checkbox&quot; and &quot;option&quot;.</p> <p>The $index is the sequence number of the input matched where 1 is the first. If combined with $selector and/or $type, then it selects the <i>n</i>th input with the given <i>name</i> and/or type.</p> </dd> 
<dt>$value = $form-&gt;value( $selector )</dt> 
 
<dt>$form-&gt;value( $selector, $new_value )</dt> 
<dd>The <b>value()</b> method can be used to get/set the value of some input. If strict is enabled and no input has the indicated name, then this method will croak. <p>If multiple inputs have the same name, only the first one will be affected.</p> <p>The call:</p>  <pre>    $form-&gt;value('foo')
    </pre> <p>is basically a short-hand for:</p>  <pre>    $form-&gt;find_input('foo')-&gt;value;
    </pre> </dd> 
<dt>@names = $form-&gt;param</dt> 
 
<dt>@values = $form-&gt;param( $name )</dt> 
 
<dt>$form-&gt;param( $name, $value, ... )</dt> 
 
<dt>$form-&gt;param( $name, \@values )</dt> 
<dd>Alternative interface to examining and setting the values of the form. <p>If called without arguments then it returns the names of all the inputs in the form. The names will not repeat even if multiple inputs have the same name. In scalar context the number of different names is returned.</p> <p>If called with a single argument then it returns the value or values of inputs with the given name. If called in scalar context only the first value is returned. If no input exists with the given name, then &quot;undef&quot; is returned.</p> <p>If called with 2 or more arguments then it will set values of the named inputs. This form will croak if no inputs have the given name or if any of the values provided does not fit. Values can also be provided as a reference to an array. This form will allow unsetting all values with the given name as well.</p> <p>This interface resembles that of the <b>param()</b> function of the CGI module.</p> </dd> 
<dt>$form-&gt;try_others( \&amp;callback )</dt> 
<dd>This method will iterate over all permutations of unvisited enumerated values (&lt;select&gt;, &lt;radio&gt;, &lt;checkbox&gt;) and invoke the callback for each. The callback is passed the $form as argument. The return value from the callback is ignored and the <b>try_others()</b> method itself does not return anything.</dd> 
<dt>$request = $form-&gt;make_request</dt> 
<dd>Will return an HTTP::Request object that reflects the current setting of the form. You might want to use the <b>click()</b> method instead.</dd> 
<dt>$request = $form-&gt;click</dt> 
 
<dt>$request = $form-&gt;click( $selector )</dt> 
 
<dt>$request = $form-&gt;click( $x, $y )</dt> 
 
<dt>$request = $form-&gt;click( $selector, $x, $y )</dt> 
<dd>Will &quot;click&quot; on the first clickable input (which will be of type &quot;submit&quot; or &quot;image&quot;). The result of clicking is an HTTP::Request object that can then be passed to LWP::UserAgent if you want to obtain the server response. <p>If a $selector is specified, we will click on the first clickable input matching the selector, and the method will croak if no matching clickable input is found. If $selector is <i>not</i> specified, then it is ok if the form contains no clickable inputs. In this case the <b>click()</b> method returns the same request as the <b>make_request()</b> method would do. See description of the <b>find_input()</b> method above for how the $selector is specified.</p> <p>If there are multiple clickable inputs with the same name, then there is no way to get the <b>click()</b> method of the &quot;HTML::Form&quot; to click on any but the first. If you need this you would have to locate the input with <b>find_input()</b> and invoke the <b>click()</b> method on the given input yourself.</p> <p>A click coordinate pair can also be provided, but this only makes a difference if you clicked on an image. The default coordinate is (1,1). The upper-left corner of the image is (0,0), but some badly coded CGI scripts are known to not recognize this. Therefore (1,1) was selected as a safer default.</p> </dd> 
<dt>@kw = $form-&gt;form</dt> 
<dd>Returns the current setting as a sequence of key/value pairs. Note that keys might be repeated, which means that some values might be lost if the return values are assigned to a hash. <p>In scalar context this method returns the number of key/value pairs generated.</p> </dd> 
<dt>$form-&gt;dump</dt> 
<dd>Returns a textual representation of current state of the form. Mainly useful for debugging. If called in void context, then the dump is printed on STDERR.</dd>
</dl> <h2>NAME</h2>
<p>HTML::Form - Class that represents an HTML form element</p> <h2>INPUTS</h2>
<p>An &quot;HTML::Form&quot; object contains a sequence of <i>inputs</i>. References to the inputs can be obtained with the $form-&gt;inputs or $form-&gt;find_input methods.</p>
<p>Note that there is <i>not</i> a one-to-one correspondence between input <i>objects</i> and &lt;input&gt; <i>elements</i> in the HTML document. An input object basically represents a name/value pair, so when multiple HTML elements contribute to the same name/value pair in the submitted form they are combined.</p>
<p>The input elements that are mapped one-to-one are &quot;text&quot;, &quot;textarea&quot;, &quot;password&quot;, &quot;hidden&quot;, &quot;file&quot;, &quot;image&quot;, &quot;submit&quot; and &quot;checkbox&quot;. For the &quot;radio&quot; and &quot;option&quot; inputs the story is not as simple: All &lt;input type=&quot;radio&quot;&gt; elements with the same name will contribute to the same input radio object. The number of radio input objects will be the same as the number of distinct names used for the &lt;input type=&quot;radio&quot;&gt; elements. For a &lt;select&gt; element without the &quot;multiple&quot; attribute there will be one input object of type of &quot;option&quot;. For a &lt;select multiple&gt; element there will be one input object for each contained &lt;option&gt; element. Each one of these option objects will have the same name.</p>
<p>The following methods are available for the <i>input</i> objects:</p>
<dl> 
<dt>$input-&gt;type</dt> 
<dd>Returns the type of this input. The type is one of the following strings: &quot;text&quot;, &quot;password&quot;, &quot;hidden&quot;, &quot;textarea&quot;, &quot;file&quot;, &quot;image&quot;, &quot;submit&quot;, &quot;radio&quot;, &quot;checkbox&quot; or &quot;option&quot;.</dd> 
<dt>$name = $input-&gt;name</dt> 
 
<dt>$input-&gt;name( $new_name )</dt> 
<dd>This method can be used to get/set the current name of the input.</dd> 
<dt>$input-&gt;id</dt> 
 
<dt>$input-&gt;class</dt> 
<dd>These methods can be used to get/set the current id or class attribute for the input.</dd> 
<dt>$input-&gt;selected( $selector )</dt> 
<dd>Returns TRUE if the given selector matched the input. See the description of the <b>find_input()</b> method above for a description of the selector syntax.</dd> 
<dt>$value = $input-&gt;value</dt> 
 
<dt>$input-&gt;value( $new_value )</dt> 
<dd>This method can be used to get/set the current value of an input. <p>If strict is enabled and the input only can take an enumerated list of values, then it is an error to try to set it to something else and the method will croak if you try.</p> <p>You will also be able to set the value of read-only inputs, but a warning will be generated if running under &quot;perl -w&quot;.</p> </dd> 
<dt>$autocomplete = $input-&gt;autocomplete</dt> 
 
<dt>$input-&gt;autocomplete( $new_autocomplete )</dt> 
<dd>This method can be used to get/set the current value (if any) of &quot;autcomplete&quot; for the input.</dd> 
<dt>$input-&gt;possible_values</dt> 
<dd>Returns a list of all values that an input can take. For inputs that do not have discrete values, this returns an empty list.</dd> 
<dt>$input-&gt;other_possible_values</dt> 
<dd>Returns a list of all values not tried yet.</dd> 
<dt>$input-&gt;value_names</dt> 
<dd>For some inputs the values can have names that are different from the values themselves. The number of names returned by this method will match the number of values reported by $input-&gt;possible_values. <p>When setting values using the <b>value()</b> method it is also possible to use the value names in place of the value itself.</p> </dd> 
<dt>$bool = $input-&gt;readonly</dt> 
 
<dt>$input-&gt;readonly( $bool )</dt> 
<dd>This method is used to get/set the value of the readonly attribute. You are allowed to modify the value of readonly inputs, but setting the value will generate some noise when warnings are enabled. Hidden fields always start out readonly.</dd> 
<dt>$bool = $input-&gt;disabled</dt> 
 
<dt>$input-&gt;disabled( $bool )</dt> 
<dd>This method is used to get/set the value of the disabled attribute. Disabled inputs do not contribute any key/value pairs for the form value.</dd> 
<dt>$input-&gt;form_name_value</dt> 
<dd>Returns a (possible empty) list of key/value pairs that should be incorporated in the form value from this input.</dd> 
<dt>$input-&gt;check</dt> 
<dd>Some input types represent toggles that can be turned on/off. This includes &quot;checkbox&quot; and &quot;option&quot; inputs. Calling this method turns this input on without having to know the value name. If the input is already on, then nothing happens. <p>This has the same effect as:</p>  <pre>    $input-&gt;value($input-&gt;possible_values[1]);
    </pre> <p>The input can be turned off with:</p>  <pre>    $input-&gt;value(undef);
    </pre> </dd> 
<dt>$input-&gt;click($form, $x, $y)</dt> 
<dd>Some input types (currently &quot;submit&quot; buttons and &quot;images&quot;) can be clicked to submit the form. The <b>click()</b> method returns the corresponding HTTP::Request object.</dd>
</dl>
<p>If the input is of type &quot;file&quot;, then it has these additional methods:</p>
<dl> 
<dt>$input-&gt;file</dt> 
<dd>This is just an alias for the <b>value()</b> method. It sets the filename to read data from. <p>For security reasons this field will never be initialized from the parsing of a form. This prevents the server from triggering stealth uploads of arbitrary files from the client machine.</p> </dd> 
<dt>$filename = $input-&gt;filename</dt> 
 
<dt>$input-&gt;filename( $new_filename )</dt> 
<dd>This get/sets the filename reported to the server during file upload. This attribute defaults to the value reported by the <b>file()</b> method.</dd> 
<dt>$content = $input-&gt;content</dt> 
 
<dt>$input-&gt;content( $new_content )</dt> 
<dd>This get/sets the file content provided to the server during file upload. This method can be used if you do not want the content to be read from an actual file.</dd> 
<dt>@headers = $input-&gt;headers</dt> 
 
<dt>input-&gt;headers($key =&gt; $value, .... )</dt> 
<dd>This get/set additional header fields describing the file uploaded. This can for instance be used to set the &quot;Content-Type&quot; reported for the file.</dd>
</dl> <h2>SEE ALSO</h2>
<p>LWP, LWP::UserAgent, HTML::Parser</p> <h2>AUTHOR</h2>
<p>Gisle Aas &lt;gisle@activestate.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 1998 by Gisle Aas.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
