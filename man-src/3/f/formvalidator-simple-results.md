---
title: "FormValidator::Simple::Results(3)"
name: "formvalidator-simple-results"
section: "3"
letter: "f"
url: "/docs/linux/man/3-formvalidator-simple-results/"
description: "FormValidator::Simple::Results – results of validation"
---

<p>FormValidator::Simple::Results – results of validation</p> <h2>SYNOPSIS</h2>
<pre><code>    my $results = FormValidator::Simple-&gt;check( $req =&gt; [
        name  =&gt; [qw/NOT_BLANK ASCII/, [qw/LENGTH 0 10/] ],
        email =&gt; [qw/NOT_BLANK EMAIL_LOOSE/, [qw/LENGTH 0 30/] ],
    ] );
    if ( $results-&gt;has_error ) {
        foreach my $key ( @{ $results-&gt;error() } ) {
            foreach my $type ( @{ $results-&gt;erorr($key) } ) {
                print "invalid: $key - $type \n";
            }
        }
    }</code></pre><h2>DESCRIPTION</h2>
<p>This is for handling resuls of FormValidator::Simple's check.</p>
<p>This object behaves like Data::FormValidator's results object, but has some specific methods.</p> <h2>CHECK RESULT</h2>
<dl> 
<dt>has_missing</dt> 
<dd>If there are missing values ( failed in validation 'NOT_BLANK' ), this method returns true.  <pre>    if ( $results-&gt;has_missing ) {
        ...
    }
    </pre> </dd> 
<dt>has_invalid</dt> 
<dd>If there are invalid values ( failed in some validations except 'NOT_BLANK' ), this method returns true.  <pre>    if ( $results-&gt;has_invalid ) {
        ...
    }
    </pre> </dd> 
<dt>has_error</dt> 
<dd>If there are missing or invalid values, this method returns true.  <pre>    if ( $results-&gt;has_error ) {
        ...
    }
    </pre> </dd> 
<dt>success</dt> 
<dd>inverse of has_error  <pre>    unless ( $resuls-&gt;success ) {
        ...
    }
    </pre> </dd>
</dl> <h2>ANALYZING RESULTS</h2> <h3>missing</h3>
<dl> 
<dt>no argument</dt> 
<dd>When you call this method with no argument, it returns keys failed 'NOT_BLANK' validation.  <pre>    my $missings = $results-&gt;missing;
    foreach my $missing_data ( @$missings ) {
        print $missing_data, &quot;\n&quot;;
    }
    # -- print out, for example --
    # name
    # email
    </pre> </dd> 
<dt>key</dt> 
<dd>When you call this method with key-name, it returnes true if the value of the key is missing.  <pre>    if ( $results-&gt;missing('name') ) {
        print &quot;name is empty! \n&quot;;
    }
    </pre> </dd>
</dl> <h3>invalid</h3>
<dl> 
<dt>no argument</dt> 
<dd>When you call this method with no argument, it returns keys that failed some validation except 'NOT_BLANK'.  <pre>    my $invalids = $results-&gt;invalid;
    foreach my $invalid_data ( @$invalids ) {
        print $invalid_data, &quot;\n&quot;;
    }
    # -- print out, for example --
    # name
    # email
    </pre> </dd> 
<dt>key</dt> 
<dd>When you call this method with key-name, it returns names of failed validation.  <pre>    my $failed_validations = $results-&gt;invalid('name');
    foreach my $validation ( @$failed_validations ) {
        print $validation, &quot;\n&quot;;
    }
    # -- print out, for example --
    # ASCII
    # LENGTH
    </pre> </dd> 
<dt>key and validation-name</dt> 
<dd>When you call this method with key-name, it returns false if the value has passed the validation.  <pre>    if ( $results-&gt;invalid( name =&gt; 'LENGTH' ) ) {
        print &quot;name is wrong length! \n&quot;;
    }
    </pre> </dd>
</dl> <h3>error</h3>
<p>This doesn't distinguish 'missing' and 'invalid'. You can use this like 'invalid' method, but this consider 'NOT_BLANK' same as other validations.</p>

<pre>    my $error_keys = $results-&gt;error;
    my $failed_validation = $resuls-&gt;error('name');
    # this includes 'NOT_BLANK'
    if ( $results-&gt;error( name =&gt; 'NOT_BLANK' ) ) {
        print &quot;name is missing! \n&quot;;
    }
    if ( $results-&gt;error( name =&gt; 'ASCII' ) ) {
        print &quot;name should be ascii code! \n&quot;;
    }
</pre> <h2>SEE ALSO</h2>
<p>FormValidator::Simple</p> <h2>AUTHOR</h2>
<p>Lyo Kato &lt;lyo.kato@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This library is free software. You can redistribute it and/or modify it under the same terms as perl itself.</p>
