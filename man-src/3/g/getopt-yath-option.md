---
title: "Getopt::Yath::Option(3)"
name: "getopt-yath-option"
section: "3"
letter: "g"
url: "/docs/linux/man/3-getopt-yath-option/"
description: "Getopt::Yath::Option – Base class for options."
---

<p>Getopt::Yath::Option – Base class for options.</p> <h2>DESCRIPTION</h2>
<p>This is the base class for option types used in Getopt::Yath.</p> <h2>SYNOPSIS</h2>
<p>To create a new type you want to start with this template:</p><pre><code>    package Getopt::Yath::Option::MyType;
    use strict;
    use warnings;
    # Become a subclass
    use parent 'Getopt::Yath::Option';
    # Bring in some useful constants;
    use Getopt::Yath::HashBase;
    # Must define these:
    #######
    # True if an arg is required
    # True means you can do '--flag value'
    # Without this you must do '--flag=value' to set a value, otherwise it can
    # act like a bool or a counter and not need a value.
    sub requires_arg { ... }
    sub add_value {
        my $self = shift;
        my ($ref, $val) = @_;
        # $ref contains a scalar ref to where the value is stored
        # $val is the value being assigned to the option
        # Most types can get away with this:
        ${$ref} = $val;
    }
    sub is_populated {
        my $self = shift;
        my ($ref) = @_;
        # $$ref contains the slot where the value would be stored if it was set.
        # Most types can get away with this:
        return defined(${$ref}) ? 1 : 0;
    }
    sub no_arg_value {
        my $self = shift;
        # This only happens if you do not require an arg, and do not require an
        # autofill. Only bool nd count types currently do this.
        # This is the value that will be used in such cases.
        # If you do not meet the conditions for this to be called you can simply remove this method.
        ...;
    }
    # May want to define these, otherwise remove them from this file
    #######
    sub notes             { ... }    # Return a list of notes to include in documentation
    sub allows_arg        { ... }    # True if an arg is allowed.
    sub allows_autofill   { ... }    # True if autofill is allowed
    sub allows_default    { ... }    # True if defaults are allowed
    sub requires_autofill { ... }    # True if an auto-fill is allowed
    # Change this to true if this option type can set an environment variable
    sub can_set_env { 0 }
    # You only need this if you can set an environment variable
    get_env_value {
        my $self = shift;
        my ($envname, $ref) = @_;
        # For simple scalar values this is usually good enough
        # This should be the value to assign to environment variables that are
        # set by this option.
        return $$ref;
    }
    sub default_long_examples {
        my $self = shift;
        ...;
        return [' ARG', '=ARG'];    # If you require an argument
        return [''];                # If do not allow arguments
        return ['', '=ARG'];        # If arguments are optional
    }
    sub default_short_examples {
        my $self = shift;
        ...;
        return [' ARG', '=ARG'];    # If you require an argument
        return [''];                # If do not allow arguments
        return ['', '=ARG'];        # If arguments are optional
    }
    # Run right after the initial value for this option is set. Other options
    # may not have their initial values yet.
    sub init_settings {
        my $self = shift;
        my ($state, $settings, $group, $ref) = @_;
        ...
    }
    # Run after all the options have been set, parsed, and post-blocks have
    # been run.
    # This is run before the environment variable for this option has been set,
    # but other options may have had theirs set.
    sub finalize_settings {
        my $self = shift;
        my ($state, $settings, $group, $ref) = @_;
        ...
    }
    # Probably should not define these, but here for reference.
    # Remove these if you do not plan to override them
    # The base class implementations work for most types.
    #######
    sub clear_field        { ... }    # Used to clear the field
    sub get_autofill_value { ... }    # Used to get the autofill value
    sub get_default_value  { ... }    # Used to get the default value
    1;</code></pre><h2>METHODS</h2> <h3>CONSTRUCTION</h3>
<dl> 
<dt>$option = Getopt::Yath::Option-&gt;create(type =&gt; $type, %spec)</dt> 
<dd>Factory method that creates an option of the appropriate subclass. $type can be a short name like 'Bool' (resolved to &quot;Getopt::Yath::Option::Bool&quot;), a fully qualified class name, or a &quot;+&quot;-prefixed class name for types outside the &quot;Getopt::Yath::Option::&quot; namespace.</dd>
</dl> <h3>INTROSPECTION</h3>
<dl> 
<dt>$string = $option-&gt;<b>trace_string()</b></dt> 
<dd>Returns a human-readable string like &quot;Foo.pm line 42&quot; for error messages.</dd> 
<dt>$forms = $option-&gt;<b>forms()</b></dt> 
<dd>Returns a hashref mapping all recognized command-line forms to their delta values. Positive delta (1) means the option sets a value, negative (-1) means it clears (the &quot;--no-&quot; prefix forms).</dd> 
<dt>@args = $option-&gt;<b>long_args()</b></dt> 
<dd>Returns the primary name and all alternate names for this option.</dd> 
<dt>$bool = $option-&gt;is_applicable($instance, $settings)</dt> 
<dd>Returns true if this option should be active given the current state. Calls the &quot;applicable&quot; coderef if one was provided, otherwise returns true.</dd>
</dl> <h3>VALUE HANDLING</h3>
<p>These methods are typically overridden by subclasses:</p>
<dl> 
<dt>$bool = $option-&gt;<b>requires_arg()</b></dt> 
<dd>Must return true if the option requires an argument (e.g., &quot;--opt VALUE&quot;).</dd> 
<dt>$option-&gt;add_value($ref, @values)</dt> 
<dd>Store the given values into the scalar reference $ref. How values are stored depends on the option type.</dd> 
<dt>$bool = $option-&gt;is_populated($ref)</dt> 
<dd>Return true if $$ref contains a meaningful value (i.e., the option has been set).</dd> 
<dt>@val = $option-&gt;no_arg_value($settings)</dt> 
<dd>Return the value to use when the option is specified without an argument and without autofill. Only relevant for types like Bool and Count.</dd> 
<dt>@val = $option-&gt;get_env_value($env_name, $ref)</dt> 
<dd>Return the value to write to the named environment variable. Only needed when &quot;can_set_env&quot; returns true.</dd> 
<dt>@val = $option-&gt;normalize_value(@input)</dt> 
<dd>Pass values through the &quot;normalize&quot; callback if one was provided.</dd> 
<dt>@bad = $option-&gt;check_value(\@values)</dt> 
<dd>Check values against &quot;allowed_values&quot; if defined. Returns a list of values that failed validation.</dd> 
<dt>$option-&gt;clear_field($ref)</dt> 
<dd>Reset the option to its cleared state via &quot;get_clear_value&quot;.</dd> 
<dt>$option-&gt;trigger(%params)</dt> 
<dd>Invoke the &quot;trigger&quot; callback if one was provided.</dd>
</dl> <h3>DEFAULTS AND INITIALIZATION</h3>
<dl> 
<dt>$val = $option-&gt;get_initial_value($settings)</dt> 
<dd>Returns the initial value for the option, checking &quot;from_env_vars&quot; first, then falling back to the &quot;initialize&quot; attribute.</dd> 
<dt>@val = $option-&gt;get_default_value($settings)</dt> 
<dd>Returns the default value from the &quot;default&quot; attribute.</dd> 
<dt>@val = $option-&gt;get_autofill_value($settings)</dt> 
<dd>Returns the autofill value from the &quot;autofill&quot; attribute.</dd> 
<dt>$val = $option-&gt;<b>get_clear_value()</b></dt> 
<dd>Returns the value to use when the option is cleared (via &quot;--no-opt&quot;).</dd>
</dl> <h3>DOCUMENTATION</h3>
<dl> 
<dt>($forms, $no_forms) = $option-&gt;doc_forms(%params)</dt> 
<dd>Returns two arrayrefs: one of the positive forms (e.g., &quot;--verbose&quot;, &quot;-v ARG&quot;) and one of the negative forms (e.g., &quot;--no-verbose&quot;). Used by the documentation generators.</dd> 
<dt>$text = $option-&gt;cli_docs(%params)</dt> 
<dd>Generate CLI help text for this option, including forms, description, environment variable notes, and allowed values.</dd> 
<dt>$text = $option-&gt;pod_docs(%params)</dt> 
<dd>Generate POD documentation for this option.</dd> 
<dt>@examples = $option-&gt;long_examples(%params)</dt> 
 
<dt>@examples = $option-&gt;short_examples(%params)</dt> 
<dd>Return the example suffixes used in documentation (e.g., ' ARG', '=ARG'). Uses custom examples if provided, otherwise falls back to &quot;default_long_examples&quot; or &quot;default_short_examples&quot;.</dd>
</dl> <h3>HOOKS</h3>
<dl> 
<dt>$option-&gt;init_settings($state, $settings, $group, $ref)</dt> 
<dd>Called right after the initial value is set for each option. Other options may not have their initial values yet. Override in subclasses for early setup.</dd> 
<dt>$option-&gt;finalize_settings($state, $settings, $group, $ref)</dt> 
<dd>Called after all options have been parsed and post-processors have run, but before environment variables are set. Override in subclasses for late adjustments.</dd>
</dl> <h2>EXAMPLES</h2>
<p>See the following modules source for examples:</p>
<dl> 
<dt>Getopt::Yath::Option::Scalar</dt> 
 
<dt>Getopt::Yath::Option::Bool</dt> 
 
<dt>Getopt::Yath::Option::Count</dt> 
 
<dt>Getopt::Yath::Option::List</dt> 
 
<dt>Getopt::Yath::Option::Map</dt> 
 
<dt>Getopt::Yath::Option::Auto</dt> 
 
<dt>Getopt::Yath::Option::AutoList</dt> 
 
<dt>Getopt::Yath::Option::AutoMap</dt> 
 
<dt>Getopt::Yath::Option::BoolMap</dt> 
 
<dt>Getopt::Yath::Option::PathList</dt> 
 
<dt>Getopt::Yath::Option::AutoPathList</dt> 

</dl> <h2>SOURCE</h2>
<p>The source code repository for Getopt-Yath can be found at &lt;http://github.com/Test-More/Getopt-Yath/&gt;.</p> <h2>MAINTAINERS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>AUTHORS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>COPYRIGHT</h2>
<p>Copyright Chad Granum &lt;exodist7@gmail.com&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See &lt;http://dev.perl.org/licenses/&gt;</p>
