---
title: "Catmandu::Validator(3)"
name: "catmandu-validator"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-validator/"
description: "Catmandu::Validator – Namespace for packages that can validate items in Catmandu"
---

<p>Catmandu::Validator – Namespace for packages that can validate items in Catmandu</p> <h2>SYNOPSIS</h2>
<pre><code>    use Catmandu::Validator::Simple;
    my $validator = Catmandu::Validator::Simple-&gt;new(
        handler =&gt; sub {
            $data = shift;
            return "error" unless $data-&gt;{title} =~ m/good title/;
            return;
        }
    );
    if ( $validator-&gt;is_valid($hashref) ) {
        save_record_in_database($hashref);
    } else {
        reject_form($validator-&gt;last_errors);
    }
    my $validator = Catmandu::Validator::Simple-&gt;new(
        handler =&gt; sub { ...},
        error_callback =&gt; sub {
            my ($data, $errors) = @_;
            print "Validation errors for record $data-&gt;{_id}:\n";
            print "$_\n" for @{$errors};
        }
    };
    my $validated_arrayref = $validator-&gt;validate($arrayref);
    $validator-&gt;validate($iterator, {
        after_callback =&gt; sub {
            my ($record, $errors) = @_;
            if ($errors) {
                add_to_failure_report($rec, $errors);
                #omit the invalid record from the result
                return undef;
            }
            return $rec;
        }
    })-&gt;each( sub {
        my $record = shift;
        publish_record($record);
    });</code></pre><p>See Catmandu::Fix::validate and Catmandu::Fix::Condition::valid to use validators in fixes (Catmandu::Fix).</p><h2>DESCRIPTION</h2>
<p>A Catmandu::Validator is a base class for Perl packages that can validate data.</p> <h2>METHODS</h2> <h3><b>new()</b></h3>
<p>Create a new Catmandu::Validator.</p> <h3>new( after_callback =&gt; \&amp;callback )</h3>
<p>The after_callback is called after each record has been validated. The callback function should take $hashref to each data record, and $arrayref to list of validation errors for the record as arguments.</p> <h3>new( error_field =&gt; $field_name )</h3>
<p>If the error_field parameter is set, then during validation each record that fails validation will get an extra field added containing an arrayref to the validation errors. The name of the key will be the value passed or '_validation_errors' if 1 is passed. By default it is not set.</p> <h3>is_valid( \%hash )</h3>
<p>Validates a single record. Returns 1 success and 0 on failure. Information about the validation errors can be retrieved with the &quot;<b>last_errors()</b>&quot; method.</p> <h3>validate( \%hash )</h3> <h3>validate( $iterator )</h3> <h3>validate( \@array )</h3>
<p>Validates a single record or multiple records in an iterator or an array. Returns validated records in the same type of container for multiple records or the record itself for a single record. The default behaviour is to return the records that passed validation unchanged and omit the invalid records. This behaviour can be changed by setting the <i>after_callback</i> or the <i>error_field</i> in the constructor. Returns undef on validation failure for single records.</p> <h3><b>last_errors()</b></h3>
<p>Returns arrayref of errors from the record that was last validated if that record failed validation or undef if there were no errors.</p> <h3><b>valid_count()</b></h3>
<p>Returns the number of valid records from last validate operation.</p> <h3><b>invalid_count()</b></h3>
<p>Returns the number of invalid records from the last validate operation.</p> <h2>SEE ALSO</h2>
<p>Catmandu::Validator::Env and Catmandu::Validator::Simple.</p>
<p>Catmandu::Iterable</p>
