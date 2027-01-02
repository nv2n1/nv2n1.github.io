---
title: "HTML::Widget(3)"
name: "html-widget"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-widget/"
description: "HTML::Widget – HTML Widget And Validation Framework"
---

<p>HTML::Widget – HTML Widget And Validation Framework</p> <h2>NOTE</h2>
<p>HTML::Widget is no longer under active development and the current maintainers are instead pursuing an intended replacement (see the mailing-list for details).</p>
<p>Volunteer maintainers / developers for HTML::Widget, please contact the mailing-list.</p> <h2>SYNOPSIS</h2>
<pre><code>    use HTML::Widget;
    # Create a widget
    my $w = HTML::Widget-&gt;new('widget')-&gt;method('get')-&gt;action('/');
    # Add a fieldset to contain the elements
    my $fs = $w-&gt;element( 'Fieldset', 'user' )-&gt;legend('User Details');
    # Add some elements
    $fs-&gt;element( 'Textfield', 'age' )-&gt;label('Age')-&gt;size(3);
    $fs-&gt;element( 'Textfield', 'name' )-&gt;label('Name')-&gt;size(60);
    $fs-&gt;element( 'Submit', 'ok' )-&gt;value('OK');
    # Add some constraints
    $w-&gt;constraint( 'Integer', 'age' )-&gt;message('No integer.');
    $w-&gt;constraint( 'Not_Integer', 'name' )-&gt;message('Integer.');
    $w-&gt;constraint( 'All', 'age', 'name' )-&gt;message('Missing value.');
    # Add some filters
    $w-&gt;filter('Whitespace');
    # Process
    my $result = $w-&gt;process;
    my $result = $w-&gt;process($query);
    # Check validation results
    my @valid_fields   = $result-&gt;valid;
    my $is_valid       = $result-&gt;valid('foo');
    my @invalid_fields = $result-&gt;have_errors;
    my $is_invalid     = $result-&gt;has_errors('foo');;
    # CGI.pm-compatible! (read-only)
    my $value  = $result-&gt;param('foo');
    my @params = $result-&gt;param;
    # Catalyst::Request-compatible
    my $value = $result-&gt;params-&gt;{foo};
    my @params = keys %{ $result-&gt;params };
    # Merge widgets (constraints and elements will be appended)
    $widget-&gt;merge($other_widget);
    # Embed widgets (as fieldset)
    $widget-&gt;embed($other_widget);
    # Get list of elements
    my @elements = $widget-&gt;get_elements;
    # Get list of constraints
    my @constraints = $widget-&gt;get_constraints;
    # Get list of filters
    my @filters = $widget-&gt;get_filters;
    # Complete xml result
    [% result %]
    [% result.as_xml %]
    # Iterate over elements
    &lt;form action="/foo" method="get"&gt;
    [% FOREACH element = result.elements %]
        [% element.field_xml %]
        [% element.error_xml %]
    [% END %]
    &lt;/form&gt;
    # Iterate over validation errors
    [% FOREACH element = result.have_errors %]
        &lt;p&gt;
        [% element %]:&lt;br/&gt;
        &lt;ul&gt;
        [% FOREACH error = result.errors(element) %]
            &lt;li&gt;
                [% error.name %]: [% error.message %] ([% error.type %])
            &lt;/li&gt;
        [% END %]
        &lt;/ul&gt;
        &lt;/p&gt;
    [% END %]
    &lt;p&gt;&lt;ul&gt;
    [% FOREACH element = result.have_errors %]
        [% IF result.error( element, 'Integer' ) %]
            &lt;li&gt;[% element %] has to be an integer.&lt;/li&gt;
        [% END %]
    [% END %]
    &lt;/ul&gt;&lt;/p&gt;
    [% FOREACH error = result.errors %]
        &lt;li&gt;[% error.name %]: [% error.message %] ([% error.type %])&lt;/li&gt;
    [% END %]
    # XML output looks like this (easy to theme with css)
    &lt;form action="/foo/bar" id="widget" method="post"&gt;
        &lt;fieldset&gt;
            &lt;label for="widget_age" id="widget_age_label"
              class="labels_with_errors"&gt;
                Age
                &lt;span class="label_comments" id="widget_age_comment"&gt;
                    (Required)
                &lt;/span&gt;
                &lt;span class="fields_with_errors"&gt;
                    &lt;input id="widget_age" name="age" size="3" type="text"
                      value="24" class="Textfield" /&gt;
                &lt;/span&gt;
            &lt;/label&gt;
            &lt;span class="error_messages" id="widget_age_errors"&gt;
                &lt;span class="Regex_errors" id="widget_age_error_Regex"&gt;
                    Contains digit characters.
                &lt;/span&gt;
            &lt;/span&gt;
            &lt;label for="widget_name" id="widget_name_label"&gt;
                Name
                &lt;input id="widget_name" name="name" size="60" type="text"
                  value="sri" class="Textfield" /&gt;
                &lt;span class="error_messages" id="widget_name_errors"&gt;&lt;/span&gt;
            &lt;/label&gt;
            &lt;input id="widget_ok" name="ok" type="submit" value="OK" /&gt;
        &lt;/fieldset&gt;
    &lt;/form&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Create easy to maintain HTML widgets!</p>
<p>Everything is optional, use validation only or just generate forms, you can embed and merge them later.</p>
<p>The API was designed similar to other popular modules like Data::FormValidator and FormValidator::Simple, HTML::FillInForm is also built in (and much faster).</p>
<p>This Module is very powerful, don't misuse it as a template system!</p> <h2>METHODS</h2> <h3>new</h3>
<p>Arguments: $name, \%attributes</p>
<p>Return Value: $widget</p>
<p>Create a new HTML::Widget object. The name parameter will be used as the id of the form created by the to_xml method.</p>
<p>The &quot;attributes&quot; argument is equivalent to using the &quot;attributes&quot; method.</p> <h3>action</h3>
<p>Arguments: $uri</p>
<p>Return Value: $uri</p>
<p>Get/Set the action associated with the form. The default is no action, which causes most browsers to submit to the current URI.</p> <h3>attributes</h3> <h3>attrs</h3>
<p>Arguments: %attributes</p>
<p>Arguments: \%attributes</p>
<p>Return Value: $widget</p>
<p>Arguments: none</p>
<p>Return Value: \%attributes</p>
<p>Accepts either a list of key/value pairs, or a hash-ref.</p>

<pre>    $w-&gt;attributes( $key =&gt; $value );
    $w-&gt;attributes( { $key =&gt; $value } );
</pre>
<p>Returns the $widget object, to allow method chaining.</p>
<p>As of v1.10, passing a hash-ref no longer deletes current attributes, instead the attributes are added to the current attributes hash.</p>
<p>This means the attributes hash-ref can no longer be emptied using &quot;$w-&gt;attributes( { } );&quot;. Instead, you may use &quot;%{ $w-&gt;attributes } = ();&quot;.</p>
<p>As a special case, if no arguments are passed, the return value is a hash-ref of attributes instead of the object reference. This provides backwards compatibility to support:</p>

<pre>    $w-&gt;attributes-&gt;{key} = $value;
</pre>
<p>&quot;attrs&quot; is an alias for &quot;attributes&quot;.</p> <h3>container</h3>
<p>Arguments: $tag</p>
<p>Return Value: $tag</p>
<p>Get/Set the tag used to contain the XML output when as_xml is called on the HTML::Widget object. Defaults to &quot;form&quot;.</p> <h3>element_container_class</h3>
<p>Arguments: $class_name</p>
<p>Return Value: $class_name</p>
<p>Get/Set the container_class override for all elements in this widget. If set to non-zero value, process will call $element-&gt;container_class($class_name) for each element. Defaults to not set.</p>
<p>See &quot;container_class&quot; in HTML::Widget::Element.</p> <h3>elem</h3> <h3>element</h3>
<p>Arguments: $type, $name, \%attributes</p>
<p>Return Value: $element</p>
<p>Add a new element to the Widget. Each element must be given at least a type. The name is used to generate an id attribute on the tag created for the element, and for form-specific elements is used as the name attribute. The returned element object can be used to set further attributes, please see the individual element classes for the methods specific to each one.</p>
<p>The &quot;attributes&quot; argument is equivalent to using the attributes method.</p>
<p>If the element starts with a name other than &quot;HTML::Widget::Element::&quot;, you can fully qualify the name by using a unary plus:</p>

<pre>    $self-&gt;element( &quot;+Fully::Qualified::Name&quot;, $name );
</pre>
<p>The type can be one of the following:</p>
<dl> 
<dt>HTML::Widget::Element::Block</dt> 
<dd> <pre>    my $e = $widget-&gt;element('Block');
    </pre> <p>Add a Block element, which by default will be rendered as a &quot;DIV&quot;.</p>  <pre>    my $e = $widget-&gt;element('Block');
    $e-&gt;type('img');
    </pre> </dd> 
<dt>HTML::Widget::Element::Button</dt> 
<dd> <pre>    my $e = $widget-&gt;element( 'Button', 'foo' );
    $e-&gt;value('bar');
    </pre> <p>Add a button element.</p>  <pre>    my $e = $widget-&gt;element( 'Button', 'foo' );
    $e-&gt;value('bar');
    $e-&gt;content('&lt;b&gt;arbitrary markup&lt;/b&gt;');
    $e-&gt;type('submit');
    </pre> <p>Add a button element which uses a &quot;button&quot; html tag rather than an &quot;input&quot; tag. The value of &quot;content&quot; is not html-escaped, so may contain html markup.</p> </dd> 
<dt>HTML::Widget::Element::Checkbox</dt> 
<dd> <pre>    my $e = $widget-&gt;element( 'Checkbox', 'foo' );
    $e-&gt;comment('(Required)');
    $e-&gt;label('Foo');
    $e-&gt;checked('checked');
    $e-&gt;value('bar');
    </pre> <p>Add a standard checkbox element.</p> </dd> 
<dt>HTML::Widget::Element::Fieldset</dt> 
<dd> <pre>    my $e = $widget-&gt;element( 'Fieldset', 'foo' );
    $e-&gt;legend('Personal details');
    $e-&gt;element('Textfield', 'name');
    $e-&gt;element('Textarea', 'address');
    </pre> <p>Adds a nested fieldset element, which can contain further elements.</p> </dd> 
<dt>HTML::Widget::Element::Hidden</dt> 
<dd> <pre>    my $e = $widget-&gt;element( 'Hidden', 'foo' );
    $e-&gt;value('bar');
    </pre> <p>Add a hidden field. This field is mainly used for passing previously gathered data between multiple page forms.</p> </dd> 
<dt>HTML::Widget::Element::Password</dt> 
<dd> <pre>    my $e = $widget-&gt;element( 'Password', 'foo' );
    $e-&gt;comment('(Required)');
    $e-&gt;fill(1);
    $e-&gt;label('Foo');
    $e-&gt;size(23);
    $e-&gt;value('bar');
    </pre> <p>Add a password field. This is a text field that will not show the user what they are typing, but show asterisks instead.</p> </dd> 
<dt>HTML::Widget::Element::Radio</dt> 
<dd> <pre>    my $e = $widget-&gt;element( 'Radio', 'foo' );
    $e-&gt;comment('(Required)');
    $e-&gt;label('Foo');
    $e-&gt;checked('checked');
    $e-&gt;value('bar');
    </pre> <p>Add a radio button to a group. Radio buttons with the same name will work as a group. That is, only one item in the group will be &quot;on&quot; at a time.</p> </dd> 
<dt>HTML::Widget::Element::RadioGroup</dt> 
<dd> <pre>    my $e = $widget-&gt;element( 'RadioGroup', 'name' );
    $e-&gt;comment('(Required)');
    $e-&gt;label('Foo'); # Label for whole radio group
    $e-&gt;value('bar'); # Currently selected value
    $e-&gt;labels([qw/Fu Bur Garch/]); # default to ucfirst of values
    </pre> <p>This is a shortcut to add multiple radio buttons with the same name at the same time. See above.</p> </dd> 
<dt>HTML::Widget::Element::Reset</dt> 
<dd> <pre>    $e = $widget-&gt;element( 'Reset', 'foo' );
    $e-&gt;value('bar');
    </pre> <p>Create a reset button. The text on the button will default to &quot;Reset&quot;, unless you call the <b>value()</b> method. This button resets the form to its original values.</p> </dd> 
<dt>HTML::Widget::Element::Select</dt> 
<dd> <pre>    my $e = $widget-&gt;element( 'Select', 'foo' );
    $e-&gt;comment('(Required)');
    $e-&gt;label('Foo');
    $e-&gt;size(23);
    $e-&gt;options( foo =&gt; 'Foo', bar =&gt; 'Bar' );
    $e-&gt;selected(qw/foo bar/);
    </pre> <p>Create a dropdown or multi-select list element with multiple options. Options are supplied in a key =&gt; value list, in which the keys are the actual selected IDs, and the values are the strings displayed in the dropdown.</p> </dd> 
<dt>HTML::Widget::Element::Span</dt> 
<dd> <pre>    my $e = $widget-&gt;element( 'Span' );
    $e-&gt;content('bar');
    </pre> <p>Create a simple span tag, containing the given content. Spans cannot be constrained as they are not entry fields.</p> <p>The content may be a string, an HTML::Element object, or an array-ref of HTML::Element objects.</p> </dd> 
<dt>HTML::Widget::Element::Submit</dt> 
<dd> <pre>    $e = $widget-&gt;element( 'Submit', 'foo' );
    $e-&gt;value('bar');
    </pre> <p>Create a submit button. The text on the button will default to &quot;Submit&quot;, unless you call the <b>value()</b> method.</p>  <pre>    $e = $widget-&gt;element( 'Submit', 'foo' );
    $e-&gt;value('bar');
    $e-&gt;src('image.png');
    $e-&gt;width(100);
    $e-&gt;height(35);
    </pre> <p>Create an image submit button. The button will be displayed as an image, using the file at url &quot;src&quot;.</p> </dd> 
<dt>HTML::Widget::Element::Textarea</dt> 
<dd> <pre>    my $e = $widget-&gt;element( 'Textarea', 'foo' );
    $e-&gt;comment('(Required)');
    $e-&gt;label('Foo');
    $e-&gt;cols(30);
    $e-&gt;rows(40);
    $e-&gt;value('bar');
    $e-&gt;wrap('wrap');
    </pre> <p>Create a textarea field. This is a multi-line input field for text.</p> </dd> 
<dt>HTML::Widget::Element::Textfield</dt> 
<dd> <pre>    my $e = $widget-&gt;element( 'Textfield', 'foo' );
    $e-&gt;comment('(Required)');
    $e-&gt;label('Foo');
    $e-&gt;size(23);
    $e-&gt;maxlength(42);
    $e-&gt;value('bar');
    </pre> <p>Create a single line text field.</p> </dd> 
<dt>HTML::Widget::Element::Upload</dt> 
<dd> <pre>    my $e = $widget-&gt;element( 'Upload', 'foo' );
    $e-&gt;comment('(Required)');
    $e-&gt;label('Foo');
    $e-&gt;accept('text/html');
    $e-&gt;maxlength(1000);
    $e-&gt;size(23);
    </pre> <p>Create a field for uploading files. This will probably be rendered as a textfield, with a button for choosing a file.</p> <p>Adding an Upload element automatically calls &quot;$widget-&gt;enctype('multipart/form-data')&quot; for you.</p> </dd>
</dl> <h3>id</h3> <h3>name</h3>
<p>Arguments: $name</p>
<p>Return Value: $name</p>
<p>Get or set the widget id.</p>
<p>&quot;name&quot; is an alias for &quot;id&quot;.</p> <h3>get_elements</h3>
<p>Arguments: %options</p>
<p>Return Value: @elements</p>

<pre>    my @elements = $self-&gt;get_elements;
    
    my @elements = $self-&gt;get_elements( type =&gt; 'Textfield' );
    
    my @elements = $self-&gt;get_elements( name =&gt; 'username' );
</pre>
<p>Returns a list of all elements added to the widget.</p>
<p>If a 'type' argument is given, only returns the elements of that type.</p>
<p>If a 'name' argument is given, only returns the elements with that name.</p> <h3>get_elements_ref</h3>
<p>Arguments: %options</p>
<p>Return Value: \@elements</p>
<p>Accepts the same arguments as &quot;get_elements&quot;, but returns an arrayref of results instead of a list.</p> <h3>get_element</h3>
<p>Arguments: %options</p>
<p>Return Value: $element</p>

<pre>    my $element = $self-&gt;get_element;
    
    my $element = $self-&gt;get_element( type =&gt; 'Textfield' );
    
    my $element = $self-&gt;get_element( name =&gt; 'username' );
</pre>
<p>Similar to <b>get_elements()</b>, but only returns the first element in the list.</p>
<p>Accepts the same arguments as <b>get_elements()</b>.</p> <h3>find_elements</h3>
<p>Arguments: %options</p>
<p>Return Value: @elements</p>
<p>Similar to &quot;get_elements&quot;, and accepts the same arguments, but performs a recursive search through block-level elements.</p> <h3>const</h3> <h3>constraint</h3>
<p>Arguments: $type, @field_names</p>
<p>Return Value: $constraint</p>
<p>Set up a constraint on one or more elements. When <b>process()</b> is called on the Widget object, with a $query object, the parameters of the query are checked against the specified constraints. The HTML::Widget::Constraint object is returned to allow setting of further attributes to be set. The string 'Not_' can be prepended to each type name to negate the effects. Thus checking for a non-integer becomes 'Not_Integer'.</p>
<p>If the constraint package name starts with something other than &quot;HTML::Widget::Constraint::&quot;, you can fully qualify the name by using a unary plus:</p>

<pre>    $self-&gt;constraint( &quot;+Fully::Qualified::Name&quot;, @names );
</pre>
<p>Constraint checking is done after all HTML::Widget::Filter have been applied.</p>
<p>@names should contain a list of element names that the constraint applies to. The type of constraint can be one of:</p>
<dl> 
<dt>HTML::Widget::Constraint::All</dt> 
<dd> <pre>    my $c = $widget-&gt;constraint( 'All', 'foo', 'bar' );
    </pre> <p>The fields passed to the &quot;All&quot; constraint are those which are required fields in the form.</p> </dd> 
<dt>HTML::Widget::Constraint::AllOrNone</dt> 
<dd> <pre>    my $c = $widget-&gt;constraint( 'AllOrNone', 'foo', 'bar' );
    </pre> <p>If any of the fields passed to the &quot;AllOrNone&quot; constraint are filled in, then they all must be filled in.</p> </dd> 
<dt>HTML::Widget::Constraint::Any</dt> 
<dd> <pre>    my $c = $widget-&gt;constraint( 'Any', 'foo', 'bar' );
    </pre> <p>At least one or more of the fields passed to this constraint must be filled.</p> </dd> 
<dt>HTML::Widget::Constraint::ASCII</dt> 
<dd> <pre>    my $c = $widget-&gt;constraint( 'ASCII', 'foo' );
    </pre> <p>The fields passed to this constraint will be checked to make sure their contents contain ASCII characters.</p> </dd> 
<dt>HTML::Widget::Constraint::Bool</dt> 
<dd> <pre>    my $c = $widget-&gt;constraint( 'Bool', 'foo' );
    </pre> <p>The fields passed to this constraint will be checked to make sure their contents contain a 1 or 0.</p> </dd> 
<dt>HTML::Widget::Constraint::Callback</dt> 
<dd> <pre>    my $c = $widget-&gt;constraint( 'Callback', 'foo' )-&gt;callback(sub { 
        my $value=shift;
        return 1;
    });
    </pre> <p>This constraint allows you to provide your own callback sub for validation. The callback sub is called once for each submitted value of each named field.</p> </dd> 
<dt>HTML::Widget::Constraint::CallbackOnce</dt> 
<dd> <pre>    my $c = $widget-&gt;constraint( 'CallbackOnce', 'foo' )-&gt;callback(sub { 
        my $value=shift;
        return 1;
    });
    </pre> <p>This constraint allows you to provide your own callback sub for validation. The callback sub is called once per call of &quot;process&quot;.</p> </dd> 
<dt>HTML::Widget::Constraint::Date</dt> 
<dd> <pre>    my $c = $widget-&gt;constraint( 'Date', 'year', 'month', 'day' );
    </pre> <p>This constraint ensures that the three fields passed in are a valid date.</p> </dd> 
<dt>HTML::Widget::Constraint::DateTime</dt> 
<dd> <pre>    my $c =
      $widget-&gt;constraint( 'DateTime', 'year', 'month', 'day', 'hour',
        'minute', 'second' );
    </pre> <p>This constraint ensures that the six fields passed in are a valid date and time.</p> </dd> 
<dt>HTML::Widget::Constraint::DependOn</dt> 
<dd> <pre>    my $c =
      $widget-&gt;constraint( 'DependOn', 'foo', 'bar' );
    </pre> <p>If the first field listed is filled in, all of the others are required.</p> </dd> 
<dt>HTML::Widget::Constraint::Email</dt> 
<dd> <pre>    my $c = $widget-&gt;constraint( 'Email', 'foo' );
    </pre> <p>Check that the field given contains a valid email address, according to RFC 2822, using the Email::Valid module.</p> </dd> 
<dt>HTML::Widget::Constraint::Equal</dt> 
<dd> <pre>    my $c = $widget-&gt;constraint( 'Equal', 'foo', 'bar' );
    $c-&gt;render_errors( 'foo' );
    </pre> <p>The fields passed to this constraint must contain the same information, or be empty.</p> </dd> 
<dt>HTML::Widget::Constraint::HTTP</dt> 
<dd> <pre>    my $c = $widget-&gt;constraint( 'HTTP', 'foo' );
    </pre> <p>This constraint checks that the field(s) passed in are valid URLs. The regex used to test this can be set manually using the -&gt;regex method.</p> </dd> 
<dt>HTML::Widget::Constraint::In</dt> 
<dd> <pre>    my $c = $widget-&gt;constraint( 'In', 'foo' );
    $c-&gt;in( 'possible', 'values' );
    </pre> <p>Check that a value is one of a specified set.</p> </dd> 
<dt>HTML::Widget::Constraint::Integer</dt> 
<dd> <pre>    my $c = $widget-&gt;constraint( 'Integer', 'foo' );
    </pre> <p>Check that the field contents are an integer.</p> </dd> 
<dt>HTML::Widget::Constraint::Length</dt> 
<dd> <pre>    my $c = $widget-&gt;constraint( 'Length', 'foo' );
    $c-&gt;min(23);
    $c-&gt;max(50);
    </pre> <p>Ensure that the contents of the field are at least $min long, and no longer than $max.</p> </dd> 
<dt>HTML::Widget::Constraint::Number</dt> 
<dd> <pre>    my $c = $widget-&gt;constraint( 'Number', 'foo' );
    </pre> <p>Ensure that the content of the field is a number.</p> </dd> 
<dt>HTML::Widget::Constraint::Printable</dt> 
<dd> <pre>    my $c = $widget-&gt;constraint( 'Printable', 'foo' );
    </pre> <p>The contents of the given field must only be printable characters. The regex used to test this can be set manually using the -&gt;regex method.</p> </dd> 
<dt>HTML::Widget::Constraint::Range</dt> 
<dd> <pre>    my $c = $widget-&gt;constraint( 'Range', 'foo' );
    $c-&gt;min(23);
    $c-&gt;max(30);
    </pre> <p>The contents of the field must be numerically within the given range.</p> </dd> 
<dt>HTML::Widget::Constraint::Regex</dt> 
<dd> <pre>    my $c = $widget-&gt;constraint( 'Regex', 'foo' );
    $c-&gt;regex(qr/^\w+$/);
    </pre> <p>Tests the contents of the given field(s) against a user supplied regex.</p> </dd> 
<dt>HTML::Widget::Constraint::String</dt> 
<dd> <pre>    my $c = $widget-&gt;constraint( 'String', 'foo' );
    </pre> <p>The field must only contain characters in \w. i.e. [a-zaZ0-9_]</p> </dd> 
<dt>HTML::Widget::Constraint::Time</dt> 
<dd> <pre>    my $c = $widget-&gt;constraint( 'Time', 'hour', 'minute', 'second' );
    </pre> <p>The three fields passed to this constraint must constitute a valid time.</p> </dd>
</dl> <h3>constraint_all</h3> <h3>constrain_all</h3>
<p>Arguments: @constraint_types</p>
<p>Return Value: @constraints</p>

<pre>    $w-&gt;element( Textfield =&gt; 'name' );
    $w-&gt;element( Textfield =&gt; 'password' );
    $w-&gt;constraint_all( 'All' );
</pre>
<p>For each named type, add a constraint to all elements currently defined.</p>
<p>Does not add a constraint for elements which return false for &quot;allow_constraint&quot; in HTML::Widget::Element; this includes HTML::Widget::Element::Span and any element that inherits from HTML::Widget::Element::Block.</p> <h3>get_constraints</h3>
<p>Arguments: %options</p>
<p>Return Value: @constraints</p>

<pre>    my @constraints = $self-&gt;get_constraints;
    
    my @constraints = $self-&gt;get_constraints( type =&gt; 'Integer' );
</pre>
<p>Returns a list of all constraints added to the widget.</p>
<p>If a 'type' argument is given, only returns the constraints of that type.</p> <h3>get_constraints_ref</h3>
<p>Arguments: %options</p>
<p>Return Value: \@constraints</p>
<p>Accepts the same arguments as &quot;get_constraints&quot;, but returns an arrayref of results instead of a list.</p> <h3>get_constraint</h3>
<p>Arguments: %options</p>
<p>Return Value: $constraint</p>

<pre>    my $constraint = $self-&gt;get_constraint;
    
    my $constraint = $self-&gt;get_constraint( type =&gt; 'Integer' );
</pre>
<p>Similar to &quot;get_constraints&quot;, but only returns the first constraint in the list.</p>
<p>Accepts the same arguments as &quot;get_constraints&quot;.</p> <h3>embed</h3>
<p>Arguments: @widgets</p>
<p>Arguments: $element, @widgets</p>
<p>Insert the contents of another widget object into this one. Each embedded object will be represented as another set of fields (surrounded by a fieldset tag), inside the created form. No copy is made of the widgets to embed, thus calling as_xml on the resulting object will change data in the widget objects.</p>
<p>With an element argument, the widgets are embedded into the provided element. No checks are made on whether the provided element belongs to $self.</p>
<p>Note that without an element argument, embed embeds into the top level of the widget, and NOT into any subcontainer (whether created by you or implicitly created). If this is not what you need, you can choose one of:</p>

<pre>    # while building $self:
    $in_here = $self-&gt;element('Fieldset', 'my_fieldset');
    # later:
    $self-&gt;embed($in_here, @widgets);
    # these are equivalent: 
    $self-&gt;embed(($self-&gt;find_elements)[0], @widgets);
    $self-&gt;embed_into_first(@widgets); # but this is faster!
</pre>
<p>If you are just building a widget and do not need to import constraints and filters from another widget, do not use embed at all, simply assemble using the methods provided by HTML::Widget::Element::Fieldset.</p> <h3>embed_into_first</h3>
<p>Arguments: @widgets</p>
<p>As for &quot;embed&quot;, but embed into the first subcontainer (fieldset) rather than into the top level form.</p> <h3>empty_errors</h3>
<p>Arguments: $bool</p>
<p>Return Value: $bool</p>
<p>After validation, if errors are found, a span tag is created with the id &quot;fields_with_errors&quot;. Set this value to cause the span tag to always be generated.</p> <h3>enctype</h3>
<p>Arguments: $enctype</p>
<p>Return Value: $enctype</p>
<p>Set/Get the encoding type of the form. This can be either &quot;application/x-www-form-urlencoded&quot; which is the default, or &quot;multipart/form-data&quot;. See &lt;http://www.w3.org/TR/html4/interact/forms.html#h-17.13.4&gt;.</p>
<p>If the widget contains an Upload element, the enctype is automatically set to 'multipart/form-data'.</p> <h3>explicit_ids</h3>
<p>Argument: $bool</p>
<p>Return Value: $bool</p>
<p>When true; elements, fieldsets and blocks will not be given DOM id's, unless explicitly set with attributes.</p>

<pre>    $w-&gt;element( 'Textfield', 'foo', {id =&gt; 'my_id'} )
</pre>
<p>The form itself will always be given an &quot;id&quot;, which is &quot;widget&quot; by default.</p> <h3>filter</h3>
<p>Arguments: $type, @field_names</p>
<p>Return Value: $filter</p>
<p>Add a filter. Like constraints, filters can be applied to one or more elements. These are applied to actually change the contents of the fields, supplied by the user before checking the constraints. It only makes sense to apply filters to fields that can contain text - Password, Textfield, Textarea, Upload.</p>
<p>If the filter starts with a name other than &quot;HTML::Widget::Filter::&quot;, you can fully qualify the name by using a unary plus:</p>

<pre>    $self-&gt;filter( &quot;+Fully::Qualified::Name&quot;, @names );
</pre>
<p>There are currently two types of filter:</p>
<dl> 
<dt>HTML::Widget::Filter::Callback</dt> 
<dd> <pre>    my $f = $widget-&gt;filter( 'Callback', 'foo' );
    $f-&gt;callback( \&amp;my_callback );
    </pre> <p>Filter given field(s) using a user-defined subroutine.</p> </dd> 
<dt>HTML::Widget::Filter::HTMLEscape</dt> 
<dd> <pre>    my $f = $widget-&gt;filter( 'HTMLEscape', 'foo' );
    </pre> <p>Escapes HTML entities in the given field(s).</p> </dd> 
<dt>HTML::Widget::Filter::HTMLStrip</dt> 
<dd> <pre>    my $f = $widget-&gt;filter( 'HTMLStrip', 'foo' );
    </pre> <p>Strips HTML tags from the given field(s).</p>  <pre>    my $f = $widget-&gt;filter( 'HTMLStrip', 'foo' );
    $f-&gt;allow( 'p', 'br' );
    </pre> <p>Specify a list of HTML tags which shouldn't be stripped.</p> </dd> 
<dt>HTML::Widget::Filter::LowerCase</dt> 
<dd> <pre>    my $f = $widget-&gt;filter( 'LowerCase', 'foo' );
    </pre> <p>Make given field(s) all lowercase.</p> </dd> 
<dt>HTML::Widget::Filter::TrimEdges</dt> 
<dd> <pre>    my $f = $widget-&gt;filter( 'TrimEdges', 'foo' );
    </pre> <p>Removes whitespace from the beginning and end of the given field(s).</p> </dd> 
<dt>HTML::Widget::Filter::UpperCase</dt> 
<dd> <pre>    my $f = $widget-&gt;filter( 'UpperCase', 'foo' );
    </pre> <p>Make given field(s) all uppercase.</p> </dd> 
<dt>HTML::Widget::Filter::Whitespace</dt> 
<dd> <pre>    my $f = $widget-&gt;filter( 'Whitespace', 'foo' );
    </pre> <p>Removes all whitespace from the given field(s).</p> </dd>
</dl> <h3>filter_all</h3>
<p>Arguments: @filter_types</p>
<p>Return Value: @filters</p>

<pre>    $w-&gt;element( Textfield =&gt; 'name' );
    $w-&gt;element( Textfield =&gt; 'age' );
    $w-&gt;filter_all( 'Whitespace' );
</pre>
<p>For each named type, add a filter to all elements currently defined.</p>
<p>Does not add a filter for elements which return false for &quot;HTML::Widget::Element/allow_filter&quot;; this includes HTML::Widget::Element::Span and any element that inherits from HTML::Widget::Element::Block.</p> <h3>get_filters</h3>
<p>Arguments: %options</p>
<p>Return Value: @filters</p>

<pre>    my @filters = $self-&gt;get_filters;
    
    my @filters = $self-&gt;get_filters( type =&gt; 'Integer' );
</pre>
<p>Returns a list of all filters added to the widget.</p>
<p>If a 'type' argument is given, only returns the filters of that type.</p> <h3>get_filters_ref</h3>
<p>Arguments: %options</p>
<p>Return Value: \@filters</p>
<p>Accepts the same arguments as &quot;get_filters&quot;, but returns an arrayref of results instead of a list.</p> <h3>get_filter</h3>
<p>Arguments: %options</p>
<p>Return Value: $filter</p>

<pre>    my @filters = $self-&gt;get_filter;
    
    my @filters = $self-&gt;get_filter( type =&gt; 'Integer' );
</pre>
<p>Similar to &quot;get_filters&quot;, but only returns the first filter in the list.</p>
<p>Accepts the same arguments as &quot;get_filters&quot;.</p> <h3>indi</h3> <h3>indicator</h3>
<p>Arguments: $field_name</p>
<p>Return Value: $field_name</p>
<p>Set/Get a boolean field. This is a convenience method for the user, so they can keep track of which of many Widget objects were submitted. It is also used by Catalyst::Plugin::HTML::Widget</p> <h3>legend</h3>
<p>Arguments: $legend</p>
<p>Return Value: $legend</p>
<p>Set/Get a legend for this widget. This tag is used to label the fieldset.</p> <h3>merge</h3>
<p>Arguments: @widgets</p>
<p>Arguments: $element, @widgets</p>
<p>Merge elements, constraints and filters from other widgets, into this one. The elements will be added to the end of the list of elements that have been set already.</p>
<p>Without an element argument, and with standard widgets, the contents of the first top-level element of each widget will be merged into the first top-level element of this widget. This emulates the previous behaviour.</p>
<p>With an element argument, the widgets are merged into the named element. No checks are made on whether the provided element belongs to $self.</p> <h3>method</h3>
<p>Arguments: $method</p>
<p>Return Value: $method</p>
<p>Set/Get the method used to submit the form. Can be set to either &quot;post&quot; or &quot;get&quot;. The default is &quot;post&quot;.</p> <h3>result</h3> <h3>process</h3>
<p>Arguments: $query, \@uploads</p>
<p>Return Value: $result</p>
<p>After finishing setting up the widget and all its elements, call to create an HTML::Widget::Result. If passed a $query it will run filters and validation on the parameters. The Result object can then be used to produce the HTML.</p>
<p>&quot;result&quot; is an alias for &quot;process&quot;.</p> <h3>query</h3>
<p>Arguments: $query</p>
<p>Return Value: $query</p>
<p>Set/Get the query object to use for validation input. The query object can also be passed to the process method directly.</p> <h3>strict</h3>
<p>Arguments: $bool</p>
<p>Return Value: $bool</p>
<p>Only consider parameters that pass at least one constraint valid.</p> <h3>subcontainer</h3>
<p>Arguments: $tag</p>
<p>Return Value: $tag</p>
<p>Set/Get the subcontainer tag to use. Defaults to &quot;fieldset&quot;.</p> <h3>uploads</h3>
<p>Arguments: \@uploads</p>
<p>Return Value: \@uploads</p>
<p>Contains an arrayref of Apache2::Upload compatible objects.</p> <h3>xhtml_strict</h3>
<p>Arguments: $bool</p>
<p>Return Value: $bool</p>
<p>When &quot;true&quot;, it is an error to have any element at the top-level of the widget which is not derived from HTML::Widget::Element::Block. Currently, the only valid element supplied is the HTML::Widget::Element::Fieldset.</p>
<p>When &quot;true&quot;, the top-level widget may not have a L/legend&gt;.</p> <h2>Frequently Asked Questions (FAQ)</h2> <h3>How do I add an onSubmit handler to my form?</h3>
<pre>    $widget-&gt;attributes( onsubmit =&gt; $javascript );
</pre>
<p>See &quot;attributes&quot; in HTML::Widget.</p> <h3>How do I add an onChange handler to my form field?</h3>
<pre>    $element-&gt;attributes( onchange =&gt; $javascript );
</pre>
<p>See &quot;attributes&quot; in HTML::Widget::Element.</p> <h3>Element X does not have an accessor for Y!</h3>
<p>You can add any arbitrary attributes with &quot;attributes&quot; in HTML::Widget::Element.</p> <h3>How can I add a tag which isn't included?</h3>
<p>You can either create your own element module files, and use them as you would a standard element, or alternatively...</p>
<p>You can call type on a HTML::Widget::Element::Block element to change the rendered tag.</p>

<pre>    $w-&gt;element('Block')-&gt;type('br');
    # will render as
    &lt;br /&gt;
</pre> <h3>How can I render some elements in a HTML list?</h3>
<pre>    my $ul = $w-&gt;element('Block')-&gt;type('ul');
    $ul-&gt;element('Block')-&gt;type('li')
        -&gt;element( Textfield =&gt; foo' );
    $ul-&gt;element('Block')-&gt;type('li')
        -&gt;element( Textfield =&gt; 'bar' );
    
    # will render as
    &lt;ul&gt;
    &lt;li&gt;
    &lt;input class=&quot;textfield&quot; id=&quot;widget_foo&quot; name=&quot;foo&quot; type=&quot;text&quot; /&gt;
    &lt;/li&gt;
    &lt;li&gt;
    &lt;input class=&quot;textfield&quot; id=&quot;widget_bar&quot; name=&quot;bar&quot; type=&quot;text&quot; /&gt;
    &lt;/li&gt;
    &lt;/ul&gt;
</pre> <h2>SUPPORT</h2>
<p>Mailing list:</p>
<p>&lt;http://lists.rawmode.org/cgi-bin/mailman/listinfo/html-widget&gt;</p> <h2>SUBVERSION REPOSITORY</h2>
<p>The publicly viewable subversion code repository is at &lt;http://dev.catalyst.perl.org/repos/Catalyst/trunk/HTML-Widget/&gt;.</p> <h2>SEE ALSO</h2>
<p>Catalyst Catalyst::Plugin::HTML::Widget HTML::Element</p> <h2>AUTHOR</h2>
<p>Sebastian Riedel, &quot;sri@oook.de&quot;</p> <h2>LICENSE</h2>
<p>This library is free software, you can redistribute it and/or modify it under the same terms as Perl itself.</p>
