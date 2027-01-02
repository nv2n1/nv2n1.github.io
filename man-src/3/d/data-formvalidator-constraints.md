---
title: "Data::FormValidator::Constraints(3)"
name: "data-formvalidator-constraints"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-formvalidator-constraints/"
description: "Data::FormValidator::Constraints – Basic sets of constraints on input profile."
---

<p>Data::FormValidator::Constraints – Basic sets of constraints on input profile.</p> <h2>SYNOPSIS</h2>
<pre><code> use Data::FormValidator::Constraints qw(:closures);</code></pre><p>In an Data::FormValidator profile:</p><pre><code>    constraint_methods =&gt; {
        email   =&gt; email(),
        phone   =&gt; american_phone(),
        first_names =&gt;  {
           constraint_method =&gt; FV_max_length(3),
           name =&gt; 'my_custom_name',
       },
    },
    msgs =&gt; {
       constraints =&gt; {
            my_custom_name =&gt; 'My message',
       },
    },</code></pre><h2>DESCRIPTION</h2>
<p>These are the builtin constraints that can be specified by name in the input profiles.</p>
<p>Be sure to check out the SEE ALSO section for even more pre-packaged constraints you can use.</p> <h3>FV_length_between(1,23)</h3> <h3>FV_max_length(23)</h3> <h3><b>FV_min_length</b>(1)</h3>
<pre>  use Data::FormValidator::Constraints qw(
    FV_length_between
    FV_min_length
    FV_max_length
  );
  constraint_methods =&gt; {
    # specify a min and max, inclusive
    last_name        =&gt; FV_length_between(1,23),
  }
</pre>
<p>Specify a length constraint for a field.</p>
<p>These constraints have a different naming convention because they are higher-order functions. They take input and return a code reference to a standard constraint method. A constraint name of &quot;length_between&quot;, &quot;min_length&quot;, or &quot;max_length&quot; will be set, corresponding to the function name you choose.</p>
<p>The checks are all inclusive, so a max length of '100' will allow the length 100.</p>
<p>Length is measured in perl characters as opposed to bytes or anything else.</p>
<p>This constraint <i>will</i> untaint your data if you have untainting turned on. However, a length check alone may not be enough to insure the safety of the data you are receiving. Using additional constraints to check the data is encouraged.</p> <h3>FV_eq_with</h3>
<pre>  use Data::FormValidator::Constraints qw( FV_eq_with );
  constraint_methods =&gt; {
    password  =&gt; FV_eq_with('password_confirm'),
  }
</pre>
<p>Compares the current field to another field. A constraint name of &quot;eq_with&quot; will be set.</p> <h3>FV_num_values</h3>
<pre>    use Data::FormValidator::Constraints qw ( FV_num_values );
    constraint_methods =&gt; {
        attachments =&gt; FV_num_values(4),
    }
</pre>
<p>Checks the number of values in the array named by this param. Note that this is useful for making sure that only one value was passed for a given param (by supplying a size argument of 1). A constraint name of &quot;num_values&quot; will be set.</p> <h3>FV_num_values_between</h3>
<pre>    use Data::FormValidator::Constraints qw ( FV_num_values_between );
    constraint_methods =&gt; {
        attachments =&gt; FV_num_values_between(1,4),
    }
</pre>
<p>Checks that the number of values in the array named by this param is between the supplied bounds (inclusively). A constraint name of &quot;num_values_between&quot; will be set.</p> <h3>email</h3>
<p>Checks if the email LOOKS LIKE an email address. This should be sufficient 99% of the time.</p>
<p>Look elsewhere if you want something super fancy that matches every possible variation that is valid in the RFC, or runs out and checks some MX records.</p> <h3>state_or_province</h3>
<p>This one checks if the input correspond to an american state or a canadian province.</p> <h3>state</h3>
<p>This one checks if the input is a valid two letter abbreviation of an American state.</p> <h3>province</h3>
<p>This checks if the input is a two letter Canadian province abbreviation.</p> <h3>zip_or_postcode</h3>
<p>This constraints checks if the input is an American zipcode or a Canadian postal code.</p> <h3>postcode</h3>
<p>This constraints checks if the input is a valid Canadian postal code.</p> <h3>zip</h3>
<p>This input validator checks if the input is a valid american zipcode : 5 digits followed by an optional mailbox number.</p> <h3>phone</h3>
<p>This one checks if the input looks like a phone number, (if it contains at least 6 digits.)</p> <h3>american_phone</h3>
<p>This constraints checks if the number is a possible North American style of phone number : (XXX) XXX-XXXX. It has to contains 7 or more digits.</p> <h3>cc_number</h3>
<p>This constraint references the value of a credit card type field.</p>

<pre> constraint_methods =&gt; {
    cc_no      =&gt; cc_number({fields =&gt; ['cc_type']}),
  }
</pre>
<p>The number is checked only for plausibility, it checks if the number could be valid for a type of card by checking the checksum and looking at the number of digits and the number of digits of the number.</p>
<p>This functions is only good at catching typos. IT DOESN'T CHECK IF THERE IS AN ACCOUNT ASSOCIATED WITH THE NUMBER.</p> <h3>cc_exp</h3>
<p>This one checks if the input is in the format MM/YY or MM/YYYY and if the MM part is a valid month (1-12) and if that date is not in the past.</p> <h3>cc_type</h3>
<p>This one checks if the input field starts by M(asterCard), V(isa), A(merican express) or D(iscovery).</p> <h3>ip_address</h3>
<p>This checks if the input is formatted like a dotted decimal IP address (v4). For other kinds of IP address method, See Regexp::Common::net which provides several more options. &quot;REGEXP::COMMON SUPPORT&quot; explains how we easily integrate with Regexp::Common.</p> <h2>RENAMING BUILT-IN CONSTAINTS</h2>
<p>If you'd like, you can rename any of the built-in constraints. Just define the constraint_method and name in a hashref, like this:</p>

<pre>        constraint_methods =&gt; {
            first_names =&gt;  {
                constraint_method =&gt; FV_max_length(3),
                name =&gt; 'custom_length',
            }
        },
</pre> <h2>REGEXP::COMMON SUPPORT</h2>
<p>Data::FormValidator also includes built-in support for using any of regular expressions in Regexp::Common as named constraints. Simply use the name of regular expression you want. This works whether you want to untaint the data or not. For example:</p>

<pre> use Data::FormValidator::Constraints qw(:regexp_common);
 constraint_methods =&gt; {
    my_ip_address =&gt; FV_net_IPv4(),
    # An example with parameters
    other_ip      =&gt; FV_net_IPv4(-sep=&gt;' '),
 }
</pre>
<p>Notice that the routines are named with the prefix &quot;FV_&quot; instead of &quot;RE_&quot; now. This is simply a visual cue that these are slightly modified versions. We've made a wrapper for each Regexp::Common routine so that it can be used as a named constraint like this.</p>
<p>Be sure to check out the Regexp::Common syntax for how its syntax works. It will make more sense to add future regular expressions to Regexp::Common rather than to Data::FormValidator.</p> <h2>PROCEDURAL INTERFACE</h2>
<p>You may also call these functions directly through the procedural interface by either importing them directly or importing the whole <i>:validators</i> group. This is useful if you want to use the built-in validators out of the usual profile specification interface.</p>
<p>For example, if you want to access the <i>email</i> validator directly, you could either do:</p>

<pre>    use Data::FormValidator::Constraints (qw/valid_email/);
    or
    use Data::FormValidator::Constraints (:validators);
    if (valid_email($email)) {
      # do something with the email address
    }
</pre>
<p>Notice that when you call validators directly, you'll need to prefix the validator name with &quot;valid_&quot;</p>
<p>Each validator also has a version that returns the untainted value if the validation succeeded. You may call these functions directly through the procedural interface by either importing them directly or importing the <i>:matchers</i> group. For example if you want to untaint a value with the <i>email</i> validator directly you may:</p>

<pre>    if ($email = match_email($email)) {
        system(&quot;echo $email&quot;);
    }
    else {
        die &quot;Unable to validate email&quot;;
    }
</pre>
<p>Notice that when you call validators directly and want them to return an untainted value, you'll need to prefix the validator name with &quot;match_&quot;</p> <h2>WRITING YOUR OWN CONSTRAINT ROUTINES</h2> <h3>New School Constraints Overview</h3>
<p>This is the current recommended way to write constraints. See also &quot;Old School Constraints&quot;.</p>
<p>The most flexible way to create constraints to use closures-- a normal seeming outer subroutine which returns a customized DFV method subroutine as a result. It's easy to do. These &quot;constraint methods&quot; can be named whatever you like, and imported normally into the name space where the profile is located.</p>
<p>Let's look at an example.</p>

<pre>  # Near your profile
  # Of course, you don't have to export/import if your constraints are in the same
  # package as the profile.
  use My::Constraints 'coolness';
  # In your profile
  constraint_methods =&gt; {
    email            =&gt; email(),
    prospective_date =&gt; coolness( 40, 60,
        {fields =&gt; [qw/personality smarts good_looks/]}
    ),
  }
</pre>
<p>Let's look at how this complex &quot;coolness&quot; constraint method works. The interface asks for users to define minimum and maximum coolness values, as well as declaring three data field names that we should peek into to look their values.</p>
<p>Here's what the code might look like:</p>

<pre>  sub coolness {
    my ($min_cool,$max_cool, $attrs) = @_;
    my ($personality,$smarts,$looks) = @{ $attrs-&gt;{fields} } if $attrs-&gt;{fields};
    return sub {
        my $dfv = shift;
        # Name it to refer to in the 'msgs' system.
        $dfv-&gt;name_this('coolness');
        # value of 'prospective_date' parameter
        my $val = $dfv-&gt;get_current_constraint_value();
        # get other data to refer to
        my $data = $dfv-&gt;get_filtered_data;
        my $has_all_three = ($data-&gt;{$personality} &amp;&amp; $data-&gt;{$smarts} &amp;&amp; $data-&gt;{$looks});
        return ( ($val &gt;= $min_cool) &amp;&amp; ($val &lt;= $max_cool) &amp;&amp; $has_all_three );
    }
  }
</pre> <h3>Old School Constraints</h3>
<p>Here is documentation on how old school constraints are created. These are supported, but the new school style documented above is recommended.</p>
<p>See also the &quot;validator_packages&quot; option in the input profile, for loading sets of old school constraints from other packages.</p>
<p>Old school constraint routines are named two ways. Some are named with the prefix &quot;match_&quot; while others start with &quot;valid_&quot;. The difference is that the &quot;match_&quot; routines are built to untaint the data and return a safe version of it if it validates, while &quot;valid_&quot; routines simply return a true value if the validation succeeds and false otherwise.</p>
<p>It is preferable to write &quot;match_&quot; routines that untaint data for the extra security benefits. Plus, Data::FormValidator will AUTOLOAD a &quot;valid_&quot; version if anyone tries to use it, so you only need to write one routine to cover both cases.</p>
<p>Usually constraint routines only need one input, the value being specified. However, sometimes more than one value is needed.</p>
<p><b>Example</b>:</p>

<pre>        image_field  =&gt; {
            constraint_method  =&gt; 'max_image_dimensions',
            params =&gt; [\100,\200],
        },
</pre>
<p>Using that syntax, the first parameter that will be passed to the routine is the Data::FormValidator object. The remaining parameters will come from the &quot;params&quot; array. Strings will be replaced by the values of fields with the same names, and references will be passed directly.</p>
<p>In addition to &quot;constraint_method&quot;, there is also an even older technique using the name &quot;constraint&quot; instead. Routines that are designed to work with &quot;constraint&quot; <i>don't</i> have access to Data::FormValidator object, which means users need to pass in the name of the field being validated. Besides adding unnecessary syntax to the user interface, it won't work in conjunction with &quot;constraint_regexp_map&quot;.</p> <h3>Methods available for use inside of constraints</h3>
<p>A few useful methods to use on the Data::FormValidator::Results object are available to you to use inside of your routine.</p>
<p><i></i><b><i>get_input_data()</i></b><i></i></p>
<p>Returns the raw input data. This may be a CGI object if that's what was used in the constraint routine.</p>
<p><b>Examples:</b></p>

<pre> # Raw and uncensored
 my $data = $self-&gt;get_input_data;
 # tamed to be a hashref, if it wasn't already
 my $data = $self-&gt;get_input_data( as_hashref =&gt; 1 );
</pre>
<p><i></i><b><i>get_filtered_data()</i></b><i></i></p>

<pre> my $data = $self-&gt;get_filtered_data;
</pre>
<p>Returns the valid filtered data as a hashref, regardless of whether it started out as a CGI.pm compatible object. Multiple values are expressed as array references.</p>
<p><i></i><b><i>get_current_constraint_field()</i></b><i></i></p>
<p>Returns the name of the current field being tested in the constraint.</p>
<p><b>Example</b>:</p>

<pre> my $field = $self-&gt;get_current_constraint_field;
</pre>
<p>This reduces the number of parameters that need to be passed into the routine and allows multi-valued constraints to be used with &quot;constraint_regexp_map&quot;.</p>
<p>For complete examples of multi-valued constraints, see Data::FormValidator::Constraints::Upload</p>
<p><i></i><b><i>get_current_constraint_value()</i></b><i></i></p>
<p>Returns the name of the current value being tested in the constraint.</p>
<p><b>Example</b>:</p>

<pre> my $value = $self-&gt;get_current_constraint_value;
</pre>
<p>This reduces the number of parameters that need to be passed into the routine and allows multi-valued constraints to be used with &quot;constraint_regexp_map&quot;.</p>
<p><i></i><b><i>get_current_constraint_name()</i></b><i></i></p>
<p>Returns the name of the current constraint being applied</p>
<p><b>Example</b>:</p>

<pre> my $value = $self-&gt;get_current_constraint_name;
</pre>
<p>This is useful for building a constraint on the fly based on its name. It's used internally as part of the interface to the Regexp::Commmon regular expressions.</p>
<p><i></i><b><i>untainted_constraint_value()</i></b><i></i></p>

<pre>   return $dfv-&gt;untainted_constraint_value($match);
</pre>
<p>If you have written a constraint which untaints, use this method to return the untainted result. It will prepare the right result whether the user has requested untainting or not.</p>
<p><i></i><b><i>name_this()</i></b><i></i></p>
<p><i></i><b><i>set_current_constraint_name()</i></b><i></i></p>
<p>Sets the name of the current constraint being applied.</p>
<p><b>Example</b>:</p>

<pre> sub my_constraint {
    my @outer_params = @_;
    return sub {
        my $dfv = shift;
        $dfv-&gt;set_current_constraint_name('my_constraint');
        my @params = @outer_params;
        # do something constraining here...
    }
 }
</pre>
<p>By returning a closure which uses this method, you can build an advanced named constraint in your profile, before you actually have access to the DFV object that will be used later. See Data::FormValidator::Constraints::Upload for an example.</p>
<p>&quot;name_this&quot; is a provided as a shorter synonym.</p>
<p>The &quot;meta()&quot; method may also be useful to communicate meta data that may have been found. See Data::FormValidator::Results for documentation of that method.</p> <h2>BACKWARDS COMPATIBILITY</h2>
<p>Prior to Data::FormValidator 4.00, constraints were specified a bit differently. This older style is still supported.</p>
<p>It was not necessary to explicitly load some constraints into your name space, and the names were given as strings, like this:</p>

<pre>    constraints  =&gt; {
        email         =&gt; 'email',
        fax           =&gt; 'american_phone',
        phone         =&gt; 'american_phone',
        state         =&gt; 'state',
        my_ip_address =&gt; 'RE_net_IPv4',
        other_ip =&gt; {
            constraint =&gt; 'RE_net_IPv4',
            params =&gt; [ \'-sep'=&gt; \' ' ],
        },
        my_cc_no      =&gt; {
            constraint =&gt; 'cc_number',
            params =&gt; [qw/cc_no cc_type/],
        }
    },
</pre> <h2>SEE ALSO</h2> <h3>Constraints available in other modules</h3>
<dl> 
<dt>Data::FormValidator::Constraints::Upload - validate the bytes, format and dimensions of file uploads</dt> 
 
<dt>Data::FormValidator::Constraints::DateTime - A newer DateTime constraint module. May save you a step of transforming the date into a more useful format after it's validated.</dt> 
 
<dt>Data::FormValidator::Constraints::Dates - the original DFV date constraint module. Try the newer one first!</dt> 
 
<dt>Data::FormValidator::Constraints::Japanese - Japan-specific constraints</dt> 
 
<dt>Data::FormValidator::Constraints::MethodsFactory - a useful collection of tools generate more complex constraints. Recommended!</dt> 

</dl> <h3>Related modules in this package</h3>
<dl> 
<dt>Data::FormValidator::Filters - transform data before constraints are applied</dt> 
 
<dt>Data::FormValidator::ConstraintsFactory - This is a historical collection of constraints that suffer from cumbersome names. They are worth reviewing though-- &quot;make_and_constraint&quot; will allow one to validate against a list of constraints and shortcircuit if the first one fails. That's perfect if the second constraint depends on the first one having passed. For a modern version of this toolkit, see Data::FormValidator::Constraints::MethodsFactory.</dt> 
 
<dt>Data::FormValidator</dt> 

</dl> <h2>CREDITS</h2>
<p>Some of those input validation functions have been taken from MiniVend by Michael J. Heins</p>
<p>The credit card checksum validation was taken from contribution by Bruce Albrecht to the MiniVend program.</p> <h2>AUTHORS</h2>
<pre>    Francis J. Lacoste
    Michael J. Heins
    Bruce Albrecht
    Mark Stosberg
</pre> <h2>COPYRIGHT</h2>
<p>Copyright (c) 1999 iNsu Innovations Inc. All rights reserved.</p>
<p>Parts Copyright 1996-1999 by Michael J. Heins Parts Copyright 1996-1999 by Bruce Albrecht Parts Copyright 2005-2009 by Mark Stosberg</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms as perl itself.</p>
