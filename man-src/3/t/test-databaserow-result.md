---
title: "Test::DatabaseRow::Result(3)"
name: "test-databaserow-result"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-databaserow-result/"
description: "Test::DatabaseRow::Result – represent the result of some db testing"
---

<p>Test::DatabaseRow::Result – represent the result of some db testing</p> <h2>SYNOPSIS</h2>
<pre><code>  use Test::More tests =&gt; 1;
  use Test::DatabaseRow::Result;
        # create a test results
  my $result_object = Test::DatabaseRow::Result-&gt;new(
        is_error =&gt; 1,
        diag =&gt; [ "The WHAM overheaded!" ]
        );
  # have those results render to Test::Builder
  $result_object-&gt;pass_to_test_builder("fire main gun");</code></pre><h2>DESCRIPTION</h2>
<p>This module is used by Test::DatabaseRow::Object to represent the result of a test.</p> <h3>Accessors</h3>
<p>These are the read only accessors of the object. They may be (optionally) set at object creation time by passing their name and value to the constructor.</p>
<p>Each accessor may be queried by prefixing its name with the &quot;has_&quot; to determine</p>
<dl> 
<dt>is_error</dt> 
<dd>Boolean representing if this is an error or not.</dd> 
<dt>diag</dt> 
<dd>An arrayref containing diagnostic error strings that can help explain any error.</dd>
</dl> <h3>Methods</h3>
<dl> 
<dt>new(...)</dt> 
<dd>Simple constructor. Passing arguments to the constructor sets the values of the accessors.</dd> 
<dt>add_diag( @diagnostics )</dt> 
<dd>Adds extra diagnostics to the &quot;diag&quot; array.</dd> 
<dt>pass_to_test_builder( $description )</dt> 
<dd>Causes this test to render itself out using &quot;Test::Builder&quot;</dd> 
<dt>is_success</dt> 
<dd>Returns true if and only if &quot;is_error&quot; is false.</dd>
</dl> <h2>BUGS</h2>
<p>Bugs (and requests for new features) can be reported though the CPAN RT system: &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=Test-DatabaseRow&gt;</p>
<p>Alternatively, you can simply fork this project on github and send me pull requests. Please see &lt;http://github.com/2shortplanks/Test-DatabaseRow&gt;</p> <h2>AUTHOR</h2>
<p>Written by Mark Fowler <b>mark@twoshortplanks.com</b></p>
<p>Copyright Mark Fowler 2011.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Test::DatabaseRow::Object, Test::DatabaseRow, Test::Builder, DBI</p>
