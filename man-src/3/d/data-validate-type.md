---
title: "Data::Validate::Type(3)"
name: "data-validate-type"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-validate-type/"
description: "Data::Validate::Type – Data type validation functions."
---

<p>Data::Validate::Type – Data type validation functions.</p> <h2>VERSION</h2>
<p>Version 1.6.0</p> <h2>SYNOPSIS</h2>
<pre><code>        # Call with explicit package name.
        use Data::Validate::Type;
        if ( Data::Validate::Type::is_string( 'test' ) )
        {
                # ...
        }
        # Import specific functions.
        use Data::Validate::Type qw( is_string );
        if ( is_string( 'test' ) )
        {
                # ...
        }
        # Import functions for a given paradigm.
        use Data::Validate::Type qw( :boolean_tests );
        if ( is_string( 'test' ) )
        {
                # ...
        }</code></pre><h2>DESCRIPTION</h2>
<p>Params::Util is a wonderful module, but suffers from a few drawbacks:</p>
<ul> <li>Function names start with an underscore, which is usually used to indicate private functions.</li> <li>Function names are uppercase, which is usually used to indicate file handles or constants.</li> <li>Function names don't pass PerlCritic's validation, making them problematic to import.</li> <li>Functions use by default the convention that collection that collections need to not be empty to be valid (see _ARRAY0/_ARRAY for example), which is counter-intuitive.</li> <li>In Pure Perl mode, the functions are created via eval, which causes issues for Devel::Cover in taint mode.</li>
</ul>
<p>Those drawbacks are purely cosmetic and don't affect the usefulness of the functions, except for the last one. This module used to encapsulate Params::Util, but I had to refactor it out to fix the issues with Devel::Cover.</p>
<p>Please note that I prefer long function names that are descriptive, to arcane short ones. This increases readability, and the bulk of the typing can be spared with the use of a good IDE like Padre.</p>
<p>Also, this is work in progress - There is more functions that should be added here, if you need one in particular feel free to contact me.</p> <h2>BOOLEAN TEST FUNCTIONS</h2>
<p>Functions in this group return a boolean to indicate whether the parameters passed match the test(s) specified by the functions or not.</p>
<p>All the boolean functions can be imported at once in your namespace with the following line:</p>

<pre>        use Data::Validate::Type qw( :boolean_tests );
</pre> <h3><b>is_string()</b></h3>
<p>Return a boolean indicating if the variable passed is a string.</p>

<pre>        my $is_string = Data::Validate::Type::is_string( $variable );
</pre>
<p>Note: 0 and '' (empty string) are valid strings.</p>
<p>Parameters:</p>
<dl> 
<dt>•</dt> 
<dd>allow_empty <p>Boolean, default 1. Allow the string to be empty or not.</p> </dd>
</dl> <h3><b>is_arrayref()</b></h3>
<p>Return a boolean indicating if the variable passed is an arrayref that can be dereferenced into an array.</p>

<pre>        my $is_arrayref = Data::Validate::Type::is_arrayref( $variable );
        my $is_arrayref = Data::Validate::Type::is_arrayref(
                $variable,
                allow_empty =&gt; 1,
                no_blessing =&gt; 0,
        );
        # Check if the variable is an arrayref of hashrefs.
        my $is_arrayref = Data::Validate::Type::is_arrayref(
                $variable,
                allow_empty           =&gt; 1,
                no_blessing           =&gt; 0,
                element_validate_type =&gt;
                        sub
                        {
                                return Data::Validate::Type::is_hashref( $_[0] );
                        },
        );
</pre>
<p>Parameters:</p>
<ul> <li>allow_empty <p>Boolean, default 1. Allow the array to be empty or not.</p> </li> <li>no_blessing <p>Boolean, default 0. Require that the variable is not blessed.</p> </li> <li>element_validate_type <p>None by default. Set it to a coderef to validate the elements in the array. The coderef will be passed the element to validate as first parameter, and it must return a boolean indicating whether the element was valid or not.</p> </li>
</ul> <h3><b>is_hashref()</b></h3>
<p>Return a boolean indicating if the variable passed is a hashref that can be dereferenced into a hash.</p>

<pre>        my $is_hashref = Data::Validate::Type::is_hashref( $variable );
        my $is_hashref = Data::Validate::Type::is_hashref(
                $variable,
                allow_empty =&gt; 1,
                no_blessing =&gt; 0,
        );
</pre>
<p>Parameters:</p>
<ul> <li>allow_empty <p>Boolean, default 1. Allow the array to be empty or not.</p> </li> <li>no_blessing <p>Boolean, default 0. Require that the variable is not blessed.</p> </li>
</ul> <h3><b>is_coderef()</b></h3>
<p>Return a boolean indicating if the variable passed is an coderef that can be dereferenced into a block of code.</p>

<pre>        my $is_coderef = Data::Validate::Type::is_coderef( $variable );
</pre> <h3><b>is_number()</b></h3>
<p>Return a boolean indicating if the variable passed is a number.</p>

<pre>        my $is_number = Data::Validate::Type::is_number( $variable );
        my $is_number = Data::Validate::Type::is_number(
                $variable,
                positive =&gt; 1,
        );
        my $is_number = Data::Validate::Type::is_number(
                $variable,
                strictly_positive =&gt; 1,
        );
</pre>
<p>Parameters:</p>
<ul> <li>strictly_positive <p>Boolean, default 0. Set to 1 to check for a strictly positive number.</p> </li> <li>positive <p>Boolean, default 0. Set to 1 to check for a positive number.</p> </li>
</ul> <h3><b>is_instance()</b></h3>
<p>Return a boolean indicating if the variable is an instance of the given class.</p>
<p>Note that this handles inheritance properly, so it will return true if the variable is an instance of a subclass of the class given.</p>

<pre>        my $is_instance = Data::Validate::Type::is_instance(
                $variable,
                class =&gt; $class,
        );
</pre>
<p>Parameters:</p>
<dl> 
<dt>•</dt> 
<dd>class <p>Required, the name of the class to check the variable against.</p> </dd>
</dl> <h3><b>is_regex()</b></h3>
<p>Return a boolean indicating if the variable is a regular expression.</p>

<pre>        my $is_regex = Data::Validate::Type::is_regex( $variable );
</pre> <h2>ASSERTION-BASED FUNCTIONS</h2>
<p>Functions in this group do not return anything, but will die when the parameters passed don't match the test(s) specified by the functions.</p>
<p>All the assertion test functions can be imported at once in your namespace with the following line:</p>

<pre>        use Data::Validate::Type qw( :assertions );
</pre> <h3><b>assert_string()</b></h3>
<p>Die unless the variable passed is a string.</p>

<pre>        Data::Validate::Type::assert_string( $variable );
</pre>
<p>Note: 0 and '' (empty string) are valid strings.</p>
<p>Parameters:</p>
<dl> 
<dt>•</dt> 
<dd>allow_empty <p>Boolean, default 1. Allow the string to be empty or not.</p> </dd>
</dl> <h3><b>assert_arrayref()</b></h3>
<p>Die unless the variable passed is an arrayref that can be dereferenced into an array.</p>

<pre>        Data::Validate::Type::assert_arrayref( $variable );
        Data::Validate::Type::assert_arrayref(
                $variable,
                allow_empty =&gt; 1,
                no_blessing =&gt; 0,
        );
        # Require the variable to be an arrayref of hashrefs.
        Data::Validate::Type::assert_arrayref(
                $variable,
                allow_empty           =&gt; 1,
                no_blessing           =&gt; 0,
                element_validate_type =&gt;
                        sub
                        {
                                return Data::Validate::Type::is_hashref( $_[0] );
                        },
        );
</pre>
<p>Parameters:</p>
<ul> <li>allow_empty <p>Boolean, default 1. Allow the array to be empty or not.</p> </li> <li>no_blessing <p>Boolean, default 0. Require that the variable is not blessed.</p> </li> <li>element_validate_type <p>None by default. Set it to a coderef to validate the elements in the array. The coderef will be passed the element to validate as first parameter, and it must return a boolean indicating whether the element was valid or not.</p> </li>
</ul> <h3><b>assert_hashref()</b></h3>
<p>Die unless the variable passed is a hashref that can be dereferenced into a hash.</p>

<pre>        Data::Validate::Type::assert_hashref( $variable );
        Data::Validate::Type::assert_hashref(
                $variable,
                allow_empty =&gt; 1,
                no_blessing =&gt; 0,
        );
</pre>
<p>Parameters:</p>
<ul> <li>allow_empty <p>Boolean, default 1. Allow the array to be empty or not.</p> </li> <li>no_blessing <p>Boolean, default 0. Require that the variable is not blessed.</p> </li>
</ul> <h3><b>assert_coderef()</b></h3>
<p>Die unless the variable passed is an coderef that can be dereferenced into a block of code.</p>

<pre>        Data::Validate::Type::assert_coderef( $variable );
</pre> <h3><b>assert_number()</b></h3>
<p>Die unless the variable passed is a number.</p>

<pre>        Data::Validate::Type::assert_number( $variable );
        Data::Validate::Type::assert_number(
                $variable,
                positive =&gt; 1,
        );
        Data::Validate::Type::assert_number(
                $variable,
                strictly_positive =&gt; 1,
        );
</pre>
<p>Parameters:</p>
<ul> <li>strictly_positive <p>Boolean, default 0. Set to 1 to check for a strictly positive number.</p> </li> <li>positive <p>Boolean, default 0. Set to 1 to check for a positive number.</p> </li>
</ul> <h3><b>assert_instance()</b></h3>
<p>Die unless the variable is an instance of the given class.</p>
<p>Note that this handles inheritance properly, so it will not die if the variable is an instance of a subclass of the class given.</p>

<pre>        Data::Validate::Type::assert_instance(
                $variable,
                class =&gt; $class,
        );
</pre>
<p>Parameters:</p>
<dl> 
<dt>•</dt> 
<dd>class <p>Required, the name of the class to check the variable against.</p> </dd>
</dl> <h3><b>assert_regex()</b></h3>
<p>Die unless the variable is a regular expression.</p>

<pre>        Data::Validate::Type::assert_regex( $variable );
</pre> <h2>FILTERING FUNCTIONS</h2>
<p>Functions in this group return the variable tested against when it matches the test(s) specified by the functions.</p>
<p>All the filtering functions can be imported at once in your namespace with the following line:</p>

<pre>        use Data::Validate::Type qw( :filters );
</pre> <h3><b>filter_string()</b></h3>
<p>Return the variable passed if it is a string, otherwise return undef.</p>

<pre>        Data::Validate::Type::filter_string( $variable );
</pre>
<p>Note: 0 and '' (empty string) are valid strings.</p>
<p>Parameters:</p>
<dl> 
<dt>•</dt> 
<dd>allow_empty <p>Boolean, default 1. Allow the string to be empty or not.</p> </dd>
</dl> <h3><b>filter_arrayref()</b></h3>
<p>Return the variable passed if it is an arrayref that can be dereferenced into an array, otherwise undef.</p>

<pre>        Data::Validate::Type::filter_arrayref( $variable );
        Data::Validate::Type::filter_arrayref(
                $variable,
                allow_empty =&gt; 1,
                no_blessing =&gt; 0,
        );
        # Only return the variable if it is an arrayref of hashrefs.
        Data::Validate::Type::filter_arrayref(
                $variable,
                allow_empty           =&gt; 1,
                no_blessing           =&gt; 0,
                element_validate_type =&gt;
                        sub
                        {
                                return Data::Validate::Type::is_hashref( $_[0] );
                        },
        );
</pre>
<p>Parameters:</p>
<ul> <li>allow_empty <p>Boolean, default 1. Allow the array to be empty or not.</p> </li> <li>no_blessing <p>Boolean, default 0. Require that the variable is not blessed.</p> </li> <li>element_validate_type <p>None by default. Set it to a coderef to validate the elements in the array. The coderef will be passed the element to validate as first parameter, and it must return a boolean indicating whether the element was valid or not.</p> </li>
</ul> <h3><b>filter_hashref()</b></h3>
<p>Return the variable passed if it is a hashref that can be dereferenced into a hash, otherwise return undef.</p>

<pre>        Data::Validate::Type::filter_hashref( $variable );
        Data::Validate::Type::filter_hashref(
                $variable,
                allow_empty =&gt; 1,
                no_blessing =&gt; 0,
        );
</pre>
<p>Parameters:</p>
<ul> <li>allow_empty <p>Boolean, default 1. Allow the array to be empty or not.</p> </li> <li>no_blessing <p>Boolean, default 0. Require that the variable is not blessed.</p> </li>
</ul> <h3><b>filter_coderef()</b></h3>
<p>Return the variable passed if it is a coderef that can be dereferenced into a block of code, otherwise return undef.</p>

<pre>        Data::Validate::Type::filter_coderef( $variable );
</pre> <h3><b>filter_number()</b></h3>
<p>Return the variable passed if it is a number, otherwise return undef.</p>

<pre>        Data::Validate::Type::filter_number( $variable );
        Data::Validate::Type::filter_number(
                $variable,
                positive =&gt; 1,
        );
        Data::Validate::Type::filter_number(
                $variable,
                strictly_positive =&gt; 1,
        );
</pre>
<p>Parameters:</p>
<ul> <li>strictly_positive <p>Boolean, default 0. Set to 1 to check for a strictly positive number.</p> </li> <li>positive <p>Boolean, default 0. Set to 1 to check for a positive number.</p> </li>
</ul> <h3><b>filter_instance()</b></h3>
<p>Return the variable passed if it is an instance of the given class.</p>
<p>Note that this handles inheritance properly, so it will return the variable if it is an instance of a subclass of the class given.</p>

<pre>        Data::Validate::Type::filter_instance(
                $variable,
                class =&gt; $class,
        );
</pre>
<p>Parameters:</p>
<dl> 
<dt>•</dt> 
<dd>class <p>Required, the name of the class to check the variable against.</p> </dd>
</dl> <h3><b>filter_regex()</b></h3>
<p>Return the variable passed if it is a regular expression.</p>

<pre>        Data::Validate::Type::filter_regex( $variable );
</pre> <h2>BUGS</h2>
<p>Please report any bugs or feature requests through the web interface at &lt;https://github.com/guillaumeaubert/Data-Validate-Type/issues&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>SUPPORT</h2>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>        perldoc Data::Validate::Type
</pre>
<p>You can also look for information at:</p>
<ul> <li>GitHub (report bugs there) <p>&lt;https://github.com/guillaumeaubert/Data-Validate-Type/issues&gt;</p> </li> <li>AnnoCPAN: Annotated CPAN documentation <p>&lt;http://annocpan.org/dist/Data-Validate-Type&gt;</p> </li> <li>CPAN Ratings <p>&lt;http://cpanratings.perl.org/d/Data-Validate-Type&gt;</p> </li> <li>MetaCPAN <p>&lt;https://metacpan.org/release/Data-Validate-Type&gt;</p> </li>
</ul> <h2>AUTHOR</h2>
<p>Guillaume Aubert &lt;https://metacpan.org/author/AUBERTG&gt;, &quot;&lt;aubertg at cpan.org&gt;&quot;.</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>Thanks to Adam Kennedy for writing Params::Util. This module started as an encapsulation for Params::Util and I learnt quite a bit from it.</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2012-2017 Guillaume Aubert.</p>
<p>This code is free software; you can redistribute it and/or modify it under the same terms as Perl 5 itself.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the LICENSE file for more details.</p>
