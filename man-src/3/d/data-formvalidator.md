---
title: "Data::FormValidator(3)"
name: "data-formvalidator"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-formvalidator/"
description: "Data::FormValidator – Validates user input (usually from an HTML form) based on input profile."
---

<p>Data::FormValidator – Validates user input (usually from an HTML form) based on input profile.</p> <h2>SYNOPSIS</h2>
<pre><code> use Data::FormValidator;
 my $results = Data::FormValidator-&gt;check(\%input_hash, \%dfv_profile);
 if ($results-&gt;has_invalid or $results-&gt;has_missing) {
     # do something with $results-&gt;invalid, $results-&gt;missing
     # or  $results-&gt;msgs
 }
 else {
     # do something with $results-&gt;valid
 }</code></pre><h2>DESCRIPTION</h2>
<p>Data::FormValidator's main aim is to make input validation expressible in a simple format.</p>
<p>Data::FormValidator lets you define profiles which declare the required and optional fields and any constraints they might have.</p>
<p>The results are provided as an object, which makes it easy to handle missing and invalid results, return error messages about which constraints failed, or process the resulting valid data.</p> <h2>VALIDATING INPUT</h2> <h3><b>check()</b></h3>
<pre> my $results = Data::FormValidator-&gt;check(\%input_hash, \%dfv_profile);
</pre>
<p>&quot;check&quot; is the recommended method to use to validate forms. It returns its results as a Data::FormValidator::Results object. A deprecated method &quot;validate&quot; described below is also available, returning its results as an array.</p>

<pre> use Data::FormValidator;
 my $results = Data::FormValidator-&gt;check(\%input_hash, \%dfv_profile);
</pre>
<p>Here, &quot;check()&quot; is used as a class method, and takes two required parameters.</p>
<p>The first a reference to the data to be be validated. This can either be a hash reference, or a CGI.pm-like object. In particular, the object must have a <b>param()</b> method that works like the one in CGI.pm does. CGI::Simple and Apache::Request objects are known to work in particular. Note that if you use a hash reference, multiple values for a single key should be presented as an array reference.</p>
<p>The second argument is a reference to the profile you are validating.</p> <h3><b>validate()</b></h3>
<pre>    my( $valids, $missings, $invalids, $unknowns ) =
        Data::FormValidator-&gt;validate( \%input_hash, \%dfv_profile);
</pre>
<p>&quot;validate()&quot; provides a deprecated alternative to &quot;check()&quot;. It has the same input syntax, but returns a four element array, described as follows</p>
<dl> 
<dt>valids</dt> 
<dd>This is a hash reference to the valid fields which were submitted in the data. The data may have been modified by the various filters specified.</dd> 
<dt>missings</dt> 
<dd>This is a reference to an array which contains the name of the missing fields. Those are the fields that the user forget to fill or filled with spaces. These fields may comes from the <i>required</i> list or the <i>dependencies</i> list.</dd> 
<dt>invalids</dt> 
<dd>This is a reference to an array which contains the name of the fields which failed one or more of their constraint checks. If there are no invalid fields, an empty arrayref will be returned. <p>Fields defined with multiple constraints will have an array ref returned in the @invalids array instead of a string. The first element in this array is the name of the field, and the remaining fields are the names of the failed constraints.</p> </dd> 
<dt>unknowns</dt> 
<dd>This is a list of fields which are unknown to the profile. Whether or not this indicates an error in the user input is application dependent.</dd>
</dl> <h3><b>new()</b></h3>
<p>Using &quot;new()&quot; is only needed for advanced usage, including these cases:</p>
<dl> 
<dt>o</dt> 
<dd>Loading more than one profile at a time. Then you can select the profile you want by name later with &quot;check()&quot;. Here's an example:  <pre> my $dfv = Data::FormValidator-&gt;new({
    profile_1 =&gt; { # usual profile definition here },
    profile_2 =&gt; { # another profile definition },
 });
    </pre> <p>As illustrated, multiple profiles are defined through a hash ref whose keys point to profile definitions.</p> <p>You can also load several profiles from a file, by defining several profiles as shown above in an external file. Then just pass in the name of the file:</p>  <pre> my $dfv = Data::FormValidator-&gt;new('/path/to/profiles.pl');
    </pre> <p>If the input profile is specified as a file name, the profiles will be reread each time that the disk copy is modified.</p> <p>Now when calling &quot;check()&quot;, you just need to supply the profile name:</p>  <pre> my $results = $dfv-&gt;check(\%input_hash,'profile_1');
    </pre> </dd> 
<dt>o</dt> 
<dd>Applying defaults to more than one input profile. There are some parts of the validation profile that you might like to re-use for many form validations. <p>To facilitate this, &quot;new()&quot; takes a second argument, a hash reference. Here the usual input profile definitions can be made. These will act as defaults for any subsequent calls to &quot;check()&quot; on this object.</p> <p>Currently the logic for this is very simple. Any definition of a key in your validation profile will completely overwrite your default value.</p> <p>This means you can't define two keys for &quot;constraint_regexp_map&quot; and expect they will always be there. This kind of feature may be added in the future.</p> <p>The exception here is definitions for your &quot;msgs&quot; key. You will safely be able to define some defaults for the top level keys within &quot;msgs&quot; and not have them clobbered just because &quot;msgs&quot; was defined in a validation profile.</p> <p>One way to use this feature is to create your own sub-class that always provides your defaults to &quot;new()&quot;.</p> <p>Another option is to create your own wrapper routine which provides these defaults to &quot;new()&quot;. Here's an example of a routine you might put in a CGI::Application super-class to make use of this feature:</p>  <pre> # Always use the built-in CGI object as the form data
 # and provide some defaults to new constructor
 sub check_form {
     my $self = shift;
     my $profile = shift
        || die 'check_form: missing required profile';
     require Data::FormValidator;
     my $dfv = Data::FormValidator-&gt;new({},{
        # your defaults here
     });
     return $dfv-&gt;check($self-&gt;query,$profile);
 }
    </pre> </dd>
</dl> <h2>INPUT PROFILE SPECIFICATION</h2>
<p>An input profile is a hash reference containing one or more of the following keys.</p>
<p>Here is a very simple input profile. Examples of more advanced options are described below.</p>

<pre>    use Data::FormValidator::Constraints qw(:closures);
    my $profile = {
        optional =&gt; [qw( company
                         fax
                         country )],
        required =&gt; [qw( fullname
                         phone
                         email
                         address )],
        constraint_methods =&gt; {
            email =&gt; email(),
        }
    };
</pre>
<p>That defines some fields as optional, some as required, and defines that the field named 'email' must pass the constraint named 'email'.</p>
<p>Here is a complete list of the keys available in the input profile, with examples of each.</p> <h3>required</h3>
<p>This is an array reference which contains the name of the fields which are required. Any fields in this list which are not present or contain only spaces will be reported as missing.</p> <h3>required_regexp</h3>
<pre> required_regexp =&gt; qr/city|state|zipcode/,
</pre>
<p>This is a regular expression used to specify additional field names for which values will be required.</p> <h3>require_some</h3>
<pre> require_some =&gt; {
    # require any two fields from this group
    city_or_state_or_zipcode =&gt; [ 2, qw/city state zipcode/ ],
 }
</pre>
<p>This is a reference to a hash which defines groups of fields where 1 or more fields from the group should be required, but exactly which fields doesn't matter. The keys in the hash are the group names. These are returned as &quot;missing&quot; unless the required number of fields from the group has been filled in. The values in this hash are array references. The first element in this array should be the number of fields in the group that is required. If the first field in the array is not an a digit, a default of &quot;1&quot; will be used.</p> <h3>optional</h3>
<pre> optional =&gt; [qw/meat coffee chocolate/],
</pre>
<p>This is an array reference which contains the name of optional fields. These are fields which MAY be present and if they are, they will be checked for valid input. Any fields not in optional or required list will be reported as unknown.</p> <h3>optional_regexp</h3>
<pre> optional_regexp =&gt; qr/_province$/,
</pre>
<p>This is a regular expression used to specify additional fields which are optional. For example, if you wanted all fields names that begin with <i>user_</i> to be optional, you could use the regular expression, /^user_/</p> <h3>dependencies</h3>
<pre> dependencies   =&gt; {
    # If cc_no is entered, make cc_type and cc_exp required
    &quot;cc_no&quot; =&gt; [ qw( cc_type cc_exp ) ],
    # if pay_type eq 'check', require check_no
    &quot;pay_type&quot; =&gt; {
        check =&gt; [ qw( check_no ) ],
     }
    # if cc_type is VISA or MASTERCARD require CVV
    &quot;cc_type&quot; =&gt; sub {
        my $dfv  = shift;
        my $type = shift;
        return [ 'cc_cvv' ] if ($type eq &quot;VISA&quot; || $type eq &quot;MASTERCARD&quot;);
        return [ ];
    },
 },
</pre>
<p>This is for the case where an optional field has other requirements. The dependent fields can be specified with an array reference.</p>
<p>If the dependencies are specified with a hash reference then the additional constraint is added that the optional field must equal a key for the dependencies to be added.</p>
<p>If the dependencies are specified as a code reference then the code will be executed to determine the dependent fields. It is passed two parameters, the object and the value of the field, and it should return an array reference containing the list of dependent fields.</p>
<p>Any fields in the dependencies list that are missing when the target is present will be reported as missing.</p> <h3>dependency_groups</h3>
<pre> dependency_groups  =&gt; {
     # if either field is filled in, they all become required
     password_group =&gt; [qw/password password_confirmation/],
 }
</pre>
<p>This is a hash reference which contains information about groups of interdependent fields. The keys are arbitrary names that you create and the values are references to arrays of the field names in each group.</p> <h3>dependencies_regexp</h3>
<pre> dependencies_regexp =&gt; {
    qr/Line\d+\_ItemType$/ =&gt; sub {
       my $dfv = shift;
       my $itemtype = shift;
       my $field = shift;
       if ($type eq 'NeedsBatteries') {
          my ($prefix, $suffix) = split(/\_/, $field);
          return([$prefix . '_add_batteries]);
       } else {
          return([]);
       }
    },
 },
</pre>
<p>This is a regular expression used to specify additional fields which are dependent. For example, if you wanted to add dependencies for all fields which meet a certain criteria (such as multiple items in a shopping cart) where you do not know before hand how many of such fields you may have.</p> <h3>dependent_optionals</h3>
<pre> dependent_optionals =&gt; {
    # If delivery_address is specified then delivery_notes becomes optional
    &quot;delivery_address&quot; =&gt; [ qw( delivery_notes ) ],
    # if delivery_type eq 'collection', collection_notes becomes optional
    &quot;delivery_type&quot; =&gt; {
       collection =&gt; [ qw( collection_notes ) ],
    }
    # if callback_type is &quot;phone&quot; or &quot;email&quot; then additional_notes becomes optional
    &quot;callback_type&quot; =&gt; sub {
       my $dfv = shift;
       my $type = shift;
       if ($type eq 'phone' || $type eq 'email') {
          return(['additional_notes']);
       } else {
          return([]);
       }
    },
 },
</pre>
<p>This is for the case where an optional field can trigger other optional fields. The dependent optional fields can be specified with an array reference.</p>
<p>If the dependent optional fields are specified with a hash reference, then an additional constraint is added that the optional field must equal a key for the additional optional fields to be added.</p>
<p>If the dependent optional fields are specified as a code reference then the code will be executed to determine the additional optional fields. It is passed two parameters, the object and the value of the field, and it should return an array reference containing the list of additional optional fields.</p> <h3>dependent_require_some</h3>
<pre> dependent_require_some =&gt; {
    # require any fields from this group if AddressID is &quot;new&quot;
    AddressID =&gt; sub {
       my $dfv = shift;
       my $value = shift;
       if ($value eq 'new') {
          return({
             house_name_or_number =&gt; [ 1, 'HouseName', 'HouseNumber' ],
          });
       } else {
          return;
       }
    },
 }
</pre>
<p>Sometimes a field will need to trigger additional dependencies but you only require some of the fields. You cannot set them all to be dependent as you might only have some of them, and you cannot set them all to be optional as you must have some of them. This method allows you to specify this in a similar way to the equire_some method but dependent upon other values. In the example above if the AddressID submitted is &quot;new&quot; then at least 1 of HouseName and HouseNumber must also be supplied. See require_some for the valid options for the return.</p> <h3>defaults</h3>
<pre> defaults =&gt; {
     country =&gt; &quot;USA&quot;,
 },
</pre>
<p>This is a hash reference where keys are field names and values are defaults to use if input for the field is missing.</p>
<p>The values can be code refs which will be used to calculate the value if needed. These code refs will be passed in the DFV::Results object as the only parameter.</p>
<p>The defaults are set shortly before the constraints are applied, and will be returned with the other valid data.</p> <h3>defaults_regexp_map</h3>
<pre>  defaults_regexp_map =&gt; {
      qr/^opt_/ =&gt; 1,
  },
</pre>
<p>This is a hash reference that maps regular expressions to default values to use for matching optional or required fields.</p>
<p>It's useful if you have generated many checkbox fields with the similar names. Since checkbox fields submit nothing at all when they are not checked, it's useful to set defaults for them.</p>
<p>Note that it doesn't make sense to use a default for a field handled by &quot;optional_regexp&quot; or &quot;required_regexp&quot;. When the field is not submitted, there is no way to know that it should be optional or required, and thus there's no way to know that a default should be set for it.</p> <h3>filters</h3>
<pre> # trim leading and trailing whitespace on all fields
 filters       =&gt; ['trim'],
</pre>
<p>This is a reference to an array of filters that will be applied to ALL optional and required fields, <b>before</b> any constraints are applied.</p>
<p>This can be the name of a built-in filter (trim,digit,etc) or an anonymous subroutine which should take one parameter, the field value and return the (possibly) modified value.</p>
<p>Filters modify the data returned through the results object, so use them carefully.</p>
<p>See Data::FormValidator::Filters for details on the built-in filters.</p> <h3>field_filters</h3>
<pre> field_filters =&gt; {
     cc_no =&gt; ['digit'],
 },
</pre>
<p>A hash ref with field names as keys. Values are array references of built-in filters to apply (trim,digit,etc) or an anonymous subroutine which should take one parameter, the field value and return the (possibly) modified value.</p>
<p>Filters are applied <b>before</b> any constraints are applied.</p>
<p>See Data::FormValidator::Filters for details on the built-in filters.</p> <h3>field_filter_regexp_map</h3>
<pre> field_filter_regexp_map =&gt; {
     # Upper-case the first letter of all fields that end in &quot;_name&quot;
     qr/_name$/    =&gt; ['ucfirst'],
 },
</pre>
<p>'field_filter_regexp_map' is used to apply filters to fields that match a regular expression. This is a hash reference where the keys are the regular expressions to use and the values are references to arrays of filters which will be applied to specific input fields. Just as with 'field_filters', you can you use a built-in filter or use a coderef to supply your own.</p> <h3>constraint_methods</h3>
<pre> use Data::FormValidator::Constraints qw(:closures);
 constraint_methods =&gt; {
    cc_no      =&gt; cc_number({fields =&gt; ['cc_type']}),
    cc_type    =&gt; cc_type(),
    cc_exp     =&gt; cc_exp(),
  },
</pre>
<p>A hash ref which contains the constraints that will be used to check whether or not the field contains valid data.</p>
<p><b>Note:</b> To use the built-in constraints, they need to first be loaded into your name space using the syntax above. (Unless you are using the old &quot;constraints&quot; key, documented in &quot;BACKWARDS COMPATIBILITY&quot;).</p>
<p>The keys in this hash are field names. The values can be any of the following:</p>
<dl> 
<dt>o</dt> 
<dd>A named constraint. <p><b>Example</b>:</p>  <pre> my_zipcode_field     =&gt; zip(),
    </pre> <p>See Data::FormValidator::Constraints for the details of which built-in constraints that are available.</p> </dd> 
<dt>o</dt> 
<dd>A perl regular expression <p><b>Example</b>:</p>  <pre> my_zipcode_field   =&gt; qr/^\d{5}$/, # match exactly 5 digits
    </pre> <p>If this field is named in &quot;untaint_constraint_fields&quot; or &quot;untaint_regexp_map&quot;, or &quot;untaint_all_constraints&quot; is effective, be aware of the following: If you write your own regular expressions and only match part of the string then you'll only get part of the string in the valid hash. It is a good idea to write you own constraints like /^regex$/. That way you match the whole string.</p> </dd> 
<dt>o</dt> 
<dd>a subroutine reference, to supply custom code <p>This will check the input and return true or false depending on the input's validity. By default, the constraint function receives a Data::FormValidator::Results object as its first argument, and the value to be validated as the second. To validate a field based on more inputs than just the field itself, see &quot;VALIDATING INPUT BASED ON MULTIPLE FIELDS&quot;.</p> <p><b>Examples</b>:</p>  <pre> # Notice the use of 'pop'--
 # the object is the first arg passed to the method
 # while the value is the second, and last arg.
 my_zipcode_field =&gt; sub { my $val = pop;  return $val =~ '/^\d{5}$/' },
 # OR you can reference a subroutine, which should work like the one above
 my_zipcode_field =&gt; \&amp;my_validation_routine,
 # An example of setting the constraint name.
 my_zipcode_field =&gt; sub {
    my ($dfv, $val) = @_;
    $dfv-&gt;set_current_constraint_name('my_constraint_name');
    return $val =~ '/^\d{5}$/'
 },
    </pre> </dd> 
<dt>o</dt> 
<dd>an array reference <p>An array reference is used to apply multiple constraints to a single field. Any of the above options are valid entries the array. See &quot;MULTIPLE CONSTRAINTS&quot; below.</p> <p>For more details see &quot;VALIDATING INPUT BASED ON MULTIPLE FIELDS&quot;.</p> </dd>
</dl> <h3>constraint_method_regexp_map</h3>
<pre> use Data::FormValidator::Constraints qw(:closures);
 # In your profile.
 constraint_method_regexp_map =&gt; {
     # All fields that end in _postcode have the 'postcode' constraint applied.
     qr/_postcode$/    =&gt; postcode(),
 },
</pre>
<p>A hash ref where the keys are the regular expressions to use and the values are the constraints to apply.</p>
<p>If one or more constraints have already been defined for a given field using &quot;constraint_methods&quot;, &quot;constraint_method_regexp_map&quot; will add an additional constraint for that field for each regular expression that matches.</p> <h3>untaint_all_constraints</h3>
<pre> untaint_all_constraints =&gt; 1,
</pre>
<p>If this field is set, all form data that passes a constraint will be untainted. The untainted data will be returned in the valid hash. Untainting is based on the pattern match used by the constraint. Note that some constraint routines may not provide untainting.</p>
<p>See Writing your own constraint routines for more information.</p>
<p>This is overridden by &quot;untaint_constraint_fields&quot; and &quot;untaint_regexp_map&quot;.</p> <h3>untaint_constraint_fields</h3>
<pre> untaint_constraint_fields =&gt; [qw(zipcode state)],
</pre>
<p>Specifies that one or more fields will be untainted if they pass their constraint(s). This can be set to a single field name or an array reference of field names. The untainted data will be returned in the valid hash.</p>
<p>This overrides the untaint_all_constraints flag.</p> <h3>untaint_regexp_map</h3>
<pre> untaint_regexp_map =&gt; [qr/some_field_\d/],
</pre>
<p>Specifies that certain fields will be untainted if they pass their constraints and match one of the regular expressions supplied. This can be set to a single regex, or an array reference of regexes. The untainted data will be returned in the valid hash.</p>
<p>The above example would untaint the fields named &quot;some_field_1&quot;, and &quot;some_field_2&quot; but not &quot;some_field&quot;.</p>
<p>This overrides the untaint_all_constraints flag.</p> <h3>missing_optional_valid</h3>
<pre> missing_optional_valid =&gt; 1
</pre>
<p>This can be set to a true value to cause optional fields with empty values to be included in the valid hash. By default they are not included-- this is the historical behavior.</p>
<p>This is an important flag if you are using the contents of an &quot;update&quot; form to update a record in a database. Without using the option, fields that have been set back to &quot;blank&quot; may fail to get updated.</p> <h3>validator_packages</h3>
<pre> # load all the constraints and filters from these modules
 validator_packages =&gt; [qw(Data::FormValidator::Constraints::Upload)],
</pre>
<p>This key is used to define other packages which contain constraint routines or filters. Set this key to a single package name, or an arrayref of several. All of its constraint and filter routines beginning with 'match_', 'valid_' and 'filter_' will be imported into Data::FormValidator. This lets you reference them in a constraint with just their name, just like built-in routines. You can even override the provided validators.</p>
<p>See Writing your own constraint routines documentation for more information</p> <h3>msgs</h3>
<p>This key is used to define parameters related to formatting error messages returned to the user.</p>
<p>By default, invalid fields have the message &quot;Invalid&quot; associated with them while missing fields have the message &quot;Missing&quot; associated with them.</p>
<p>In the simplest case, nothing needs to be defined here, and the default values will be used.</p>
<p>The default formatting applied is designed for display in an XHTML web page. That formatting is as followings:</p>

<pre>    &lt;span style=&quot;color:red;font-weight:bold&quot; class=&quot;dfv_errors&quot;&gt;* %s&lt;/span&gt;
</pre>
<p>The %s will be replaced with the message. The effect is that the message will appear in bold red with an asterisk before it. This style can be overridden by simply defining &quot;dfv_errors&quot; appropriately in a style sheet, or by providing a new format string.</p>
<p>Here's a more complex example that shows how to provide your own default message strings, as well as providing custom messages per field, and handling multiple constraints:</p>

<pre> msgs =&gt; {
     # set a custom error prefix, defaults to none
     prefix=&gt; 'error_',
     # Set your own &quot;Missing&quot; message, defaults to &quot;Missing&quot;
     missing =&gt; 'Not Here!',
     # Default invalid message, default's to &quot;Invalid&quot;
     invalid =&gt; 'Problematic!',
     # message separator for multiple messages
     # Defaults to ' '
     invalid_separator =&gt; ' &lt;br /&gt; ',
     # formatting string, default given above.
     format =&gt; 'ERROR: %s',
     # Error messages, keyed by constraint name
     # Your constraints must be named to use this.
     constraints =&gt; {
                     'date_and_time' =&gt; 'Not a valid time format',
                     # ...
     },
     # This token will be included in the hash if there are
     # any errors returned. This can be useful with templating
     # systems like HTML::Template
     # The 'prefix' setting does not apply here.
     # defaults to undefined
     any_errors =&gt; 'some_errors',
 }
</pre>
<p>The hash that's prepared can be retrieved through the &quot;msgs&quot; method described in the Data::FormValidator::Results documentation.</p> <h3>msgs - callback</h3>
<p><i>This is a new feature. While it expected to be forward-compatible, it hasn't</i> <i>yet received the testing the rest of the API has.</i></p>
<p>If the built-in message generation doesn't suit you, it is also possible to provide your own by specifying a code reference:</p>

<pre> msgs  =&gt;  \&amp;my_msgs_callback
</pre>
<p>This will be called as a Data::FormValidator::Results method. It may receive as arguments an additional hash reference of control parameters, corresponding to the key names usually used in the &quot;msgs&quot; area of the profile. You can ignore this information if you'd like.</p>
<p>If you have an alternative error message handler you'd like to share, stick in the &quot;Data::FormValidator::ErrMsgs&quot; name space and upload it to CPAN.</p> <h3>debug</h3>
<p>This method is used to print details about what is going on to STDERR.</p>
<p>Currently only level '1' is used. It provides information about which fields matched constraint_regexp_map.</p> <h3>A shortcut for array refs</h3>
<p>A number of parts of the input profile specification include array references as their values. In any of these places, you can simply use a string if you only need to specify one value. For example, instead of</p>

<pre> filters =&gt; [ 'trim' ]
</pre>
<p>you can simply say</p>

<pre> filters =&gt; 'trim'
</pre> <h3>A note on regular expression formats</h3>
<p>In addition to using the preferred method of defining regular expressions using &quot;qr&quot;, a deprecated style of defining them as strings is also supported.</p>
<p>Preferred:</p>

<pre> qr/this is great/
</pre>
<p>Deprecated, but supported</p>

<pre> 'm/this still works/'
</pre> <h2>VALIDATING INPUT BASED ON MULTIPLE FIELDS</h2>
<p>You can pass more than one value into a constraint routine. For that, the value of the constraint should be a hash reference. If you are creating your own routines, be sure to read the section labeled &quot;WRITING YOUR OWN CONSTRAINT ROUTINES&quot;, in the Data::FormValidator::Constraints documentation. It describes a newer and more flexible syntax.</p>
<p>Using the original syntax, one key should be named &quot;constraint&quot; and should have a value set to the reference of the subroutine or the name of a built-in validator. Another required key is &quot;params&quot;. The value of the &quot;params&quot; key is a reference to an array of the other elements to use in the validation. If the element is a scalar, it is assumed to be a field name. The field is known to Data::FormValidator, the value will be filtered through any defined filters before it is passed in. If the value is a reference, the reference is passed directly to the routine. Don't forget to include the name of the field to check in that list, if you are using this syntax.</p>
<p><b>Example</b>:</p>

<pre> cc_no  =&gt; {
     constraint  =&gt; &quot;cc_number&quot;,
     params         =&gt; [ qw( cc_no cc_type ) ],
 },
</pre> <h2>MULTIPLE CONSTRAINTS</h2>
<p>Multiple constraints can be applied to a single field by defining the value of the constraint to be an array reference. Each of the values in this array can be any of the constraint types defined above.</p>
<p>When using multiple constraints it is important to return the name of the constraint that failed so you can distinguish between them. To do that, either use a named constraint, or use the hash ref method of defining a constraint and include a &quot;name&quot; key with a value set to the name of your constraint. Here's an example:</p>

<pre>  my_zipcode_field =&gt; [
      'zip',
      {
        constraint_method =&gt;  '/^406/',
        name              =&gt;  'starts_with_406',
      }
  ],
</pre>
<p>You can use an array reference with a single constraint in it if you just want to have the name of your failed constraint returned in the above fashion.</p>
<p>Read about the &quot;validate()&quot; function above to see how multiple constraints are returned differently with that method.</p> <h2>ADVANCED VALIDATION</h2>
<p>For even more advanced validation, you will likely want to read the documentation for other modules in this distribution, linked below. Also keep in mind that the Data::FormValidator profile structure is just another data structure. There is no reason why it needs to be defined statically. The profile could also be built on the fly with custom Perl code.</p> <h2>BACKWARDS COMPATIBILITY</h2> <h3><b>validate()</b></h3>
<pre>    my( $valids, $missings, $invalids, $unknowns ) =
        Data::FormValidator-&gt;validate( \%input_hash, \%dfv_profile);
</pre>
<p>&quot;validate()&quot; provides a deprecated alternative to &quot;check()&quot;. It has the same input syntax, but returns a four element array, described as follows</p>
<dl> 
<dt>valids</dt> 
<dd>This is a hash reference to the valid fields which were submitted in the data. The data may have been modified by the various filters specified.</dd> 
<dt>missings</dt> 
<dd>This is a reference to an array which contains the name of the missing fields. Those are the fields that the user forget to fill or filled with spaces. These fields may comes from the <i>required</i> list or the <i>dependencies</i> list.</dd> 
<dt>invalids</dt> 
<dd>This is a reference to an array which contains the name of the fields which failed one or more of their constraint checks. <p>Fields defined with multiple constraints will have an array ref returned in the @invalids array instead of a string. The first element in this array is the name of the field, and the remaining fields are the names of the failed constraints.</p> </dd> 
<dt>unknowns</dt> 
<dd>This is a list of fields which are unknown to the profile. Whether or not this indicates an error in the user input is application dependent.</dd>
</dl> <h3>constraints (profile key)</h3>
<p>This is a supported but deprecated profile key. Using &quot;constraint_methods&quot; is recommended instead, which provides a simpler, more versatile interface.</p>

<pre> constraints =&gt; {
    cc_no      =&gt; {
        constraint  =&gt; &quot;cc_number&quot;,
        params        =&gt; [ qw( cc_no cc_type ) ],
    },
    cc_type    =&gt; &quot;cc_type&quot;,
    cc_exp    =&gt; &quot;cc_exp&quot;,
  },
</pre>
<p>A hash ref which contains the constraints that will be used to check whether or not the field contains valid data.</p>
<p>The keys in this hash are field names. The values can be any of the following:</p>
<dl> 
<dt>o</dt> 
<dd>A named constraint. <p><b>Example</b>:</p>  <pre> my_zipcode_field     =&gt; 'zip',
    </pre> <p>See Data::FormValidator::Constraints for the details of which built-in constraints that are available.</p> </dd>
</dl> <h3>hashref style of specifying constraints</h3>
<p>Using a hash reference to specify a constraint is an older technique used to name a constraint or supply multiple parameters.</p>
<p>Both of these interface issues are now better addressed with &quot;constraint_methods&quot; and &quot;$self-\&quot;name_this('foo')&gt;.</p>

<pre> # supply multiple parameters
 cc_no  =&gt; {
     constraint  =&gt; &quot;cc_number&quot;,
     params      =&gt; [ qw( cc_no cc_type ) ],
 },
 # name a constraint, useful for returning error messages
 last_name =&gt; {
     name =&gt; &quot;ends_in_name&quot;,
     constraint =&gt; qr/_name$/,
 },
</pre>
<p>Using a hash reference for a constraint permits the passing of multiple arguments. Required arguments are &quot;constraint&quot; or &quot;constraint_method&quot;. Optional arguments are &quot;name&quot; and &quot;params&quot;.</p>
<p>A &quot;name&quot; on a constraints 'glues' the constraint to its error message in the validator profile (refer &quot;msgs&quot; section below). If no &quot;name&quot; is given then it will default to the value of &quot;constraint&quot; or &quot;constraint_method&quot; IF they are NOT a CODE ref or a RegExp ref.</p>
<p>The &quot;params&quot; value is a reference to an array of the parameters to pass to the constraint method. If an element of the &quot;params&quot; list is a scalar, it is assumed to be naming a key of the %input_hash and that value is passed to the routine. If the parameter is a reference, then it is treated literally and passed unchanged to the routine.</p>
<p>If you are using the older &quot;constraint&quot; over the new &quot;constraint_method&quot; then don't forget to include the name of the field to check in the &quot;params&quot; list. &quot;constraint_method&quot; provides access to this value via the &quot;get_current_*&quot; methods (refer Data::FormValidator::Constraints)</p>
<p>For more details see &quot;VALIDATING INPUT BASED ON MULTIPLE FIELDS&quot;.</p> <h3>constraint_regexp_map (profile key)</h3>
<p>This is a supported but deprecated profile key. Using &quot;constraint_methods_regexp_map&quot; is recommended instead.</p>

<pre> constraint_regexp_map =&gt; {
     # All fields that end in _postcode have the 'postcode' constraint applied.
     qr/_postcode$/    =&gt; 'postcode',
 },
</pre>
<p>A hash ref where the keys are the regular expressions to use and the values are the constraints to apply.</p>
<p>If one or more constraints have already been defined for a given field using &quot;constraints&quot;, constraint_regexp_map will add an additional constraint for that field for each regular expression that matches.</p> <h2>SEE ALSO</h2>
<p><b>Other modules in this distribution:</b></p>
<p>Data::FormValidator::Constraints</p>
<p>Data::FormValidator::Constraints::Dates</p>
<p>Data::FormValidator::Constraints::Upload</p>
<p>Data::FormValidator::ConstraintsFactory</p>
<p>Data::FormValidator::Filters</p>
<p>Data::FormValidator::Results</p>
<p><b>A sample application by the maintainer:</b></p>
<p>Validating Web Forms with Perl, &lt;http://mark.stosberg.com/Tech/perl/form-validation/&gt;</p>
<p><b>Related modules:</b></p>
<p>Data::FormValidator::Tutorial</p>
<p>Data::FormValidator::Util::HTML</p>
<p>CGI::Application::ValidateRM, a CGI::Application &amp; Data::FormValidator glue module</p>
<p>HTML::Template::Associate::FormValidator is designed to make some kinds of integration with HTML::Template easier.</p>
<p>Params::Validate is useful for validating function parameters.</p>
<p>Regexp::Common, Data::Types, Data::Verify, Email::Valid, String::Checker, CGI::ArgChecker, CGI::FormMagick::Validator, CGI::Validate</p>
<p><b>Document Translations:</b></p>
<p>Japanese: &lt;http://perldoc.jp/docs/modules/&gt;</p>
<p><b>Distributions which include Data::FormValidator</b></p>
<p>FreeBSD includes a port named <b>p5-Data-FormValidator</b></p>
<p>Debian GNU/Linux includes a port named <b>libdata-formvalidator-perl</b></p> <h2>CREDITS</h2>
<p>Some of these input validation functions have been taken from MiniVend by Michael J. Heins.</p>
<p>The credit card checksum validation was taken from contribution by Bruce Albrecht to the MiniVend program.</p> <h2>BUGS</h2>
<p>Bug reports and patches are welcome. Reports which include a failing Test::More style test are helpful and will receive priority.</p>
<p>&lt;http://rt.cpan.org/NoAuth/Bugs.html?Dist=Data-FormValidator&gt;</p> <h2>CONTRIBUTING</h2>
<p>This project is maintained on Github &lt;https://github.com/dnmfarrell/Data-FormValidator&gt;.</p> <h2>AUTHOR</h2>
<p>Currently maintained by David Farrell &lt;dfarrell@cpan.org&gt;</p>
<p>Parts Copyright 2001-2006 by Mark Stosberg &lt;mark at summersault.com&gt;, (previous maintainer)</p>
<p>Copyright (c) 1999 Francis J. Lacoste and iNsu Innovations Inc. All rights reserved. (Original Author)</p>
<p>Parts Copyright 1996-1999 by Michael J. Heins &lt;mike@heins.net&gt;</p>
<p>Parts Copyright 1996-1999 by Bruce Albrecht &lt;bruce.albrecht@seag.fingerhut.com&gt;</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the terms as perl itself.</p>
