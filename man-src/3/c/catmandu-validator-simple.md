---
title: "Catmandu::Validator::Simple(3)"
name: "catmandu-validator-simple"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-validator-simple/"
description: "Catmandu::Validator::Simple – Simple Validator for Catmandu"
---

<p>Catmandu::Validator::Simple – Simple Validator for Catmandu</p> <h2>SYNOPSIS</h2>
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
    }</code></pre><h2>DESCRIPTION</h2>
<p>Catmandu::Validator::Simple can be used for doing simple data validation in Catmandu.</p> <h2>CONFIGURATION</h2>
<dl> 
<dt>handler</dt> 
<dd>A function that takes a hash reference item as argument. Should return undef if the record passes validation otherwise return an error or an arrayref of errors. Each error can be either a simple message string or a hashref to a more detailed error information.</dd>
</dl> <h2>SEE ALSO</h2>
<p>See Catmandu::Validator for inherited methods, common configuration options, and usage.</p>
