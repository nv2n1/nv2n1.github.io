---
title: "Data::Censor(3)"
name: "data-censor"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-censor/"
description: "Data::Censor – censor sensitive stuff in a data structure"
---

<p>Data::Censor – censor sensitive stuff in a data structure</p> <h2>VERSION</h2>
<p>Version 0.04</p> <h2>SYNOPSIS</h2>
<pre><code>    # OO way, letting you specify your own list of sensitive-looking fields, and
    # what they should be replaced by (all options here are optional)
    my $censor = Data::Censor-&gt;new(
        # Specify which fields to censor:
        sensitive_fields =&gt; [ qw(card_number password) ],
        # Specify text to replace their values with:
        replacement =&gt; '(Sensitive data hidden)',
        # Or specify callbacks for each field name which return the "censored"
        # value - in this case, masking a card number (PAN) to show only the
        # last four digits:
        replacement_callbacks =&gt; {
            card_number =&gt; sub {
                my $pan = shift;
                return "x" x (length($pan) - 4) . substr($pan, -4, 4);
            },
        },
    );
    
    # Censor the data in-place (changes the data structure, returns the number
    # of keys censored)
    my $censor_count = $censor-&gt;censor(\%data);
    # Alternate non-OO interface, using default settings and returning a cloned
    # version of the data after censoring:
    my $censored_data = Data::Censor-&gt;clone_and_censor(\%data);</code></pre><h2>new (CONSTRUCTOR)</h2>
<p>Accepts the following arguments:</p>
<dl> 
<dt>sensitive_fields</dt> 
<dd>Either an arrayref of sensitive fields, checked for equality, or a regex to test against each key to see if it's considered sensitive.</dd> 
<dt>replacement</dt> 
<dd>The string to replace each value with. Any censoring callback provided in &quot;replacement_callbacks&quot; which matches this key will take precedence over this straightforward value.</dd> 
<dt>replacement_callbacks</dt> 
<dd>A hashref of key =&gt; sub {...}, where each key is a column name to match, and the coderef takes the uncensored value and returns the censored value, letting you for instance mask a card number but leave the last 4 digits visible. <p>If you provide both &quot;replacement&quot; and &quot;replacement_callbacks&quot;, any callback defined which matches the key being considered takes precedence.</p> </dd>
</dl> <h2>METHODS</h2> <h3>censor</h3>
<p>Given a data structure (hashref), clones it and returns the cloned version after censoring potentially sensitive data within.</p> <h3>clone_and_censor</h3>
<p>Clones the provided hashref (using Clone - will die if not installed), then censors the cloned data and returns it.</p>
<p>Can be used both as a class or object method - the former for a quick way to use it without having to instantiate an object, the latter if you want to apply custom settings to the object before using it.</p>

<pre>  # As a class method
  my $censored_data = Data::Censor-&gt;clone_and_censor($data);
  # or as an object method
  my $censor = Data::Censor-&gt;new( replacement =&gt; &quot;SECRET!&quot; );
  my $censored_data = $censor-&gt;clone_and_censor($data);
</pre> <h2>AUTHOR</h2>
<p>David Precious (BIGPRESH), &quot;&lt;davidp at preshweb.co.uk&gt;&quot;</p>
<p>This code was originally written for the Dancer project by myself; I've pulled it out into a seperate distribution as I was using it for code at work.</p> <h2>SUPPORT</h2>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>    perldoc Data::Censor
</pre> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2018 David Precious.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the the Artistic License (2.0). You may obtain a copy of the full license at:</p>
<p>&lt;http://www.perlfoundation.org/artistic_license_2_0&gt;</p>
<p>Any use, modification, and distribution of the Standard or Modified Versions is governed by this Artistic License. By using, modifying or distributing the Package, you accept this license. Do not use, modify, or distribute the Package, if you do not accept this license.</p>
<p>If your Modified Version has been derived from a Modified Version made by someone other than you, you are nevertheless required to ensure that your Modified Version complies with the requirements of this license.</p>
<p>This license does not grant you the right to use any trademark, service mark, tradename, or logo of the Copyright Holder.</p>
<p>This license includes the non-exclusive, worldwide, free-of-charge patent license to make, have made, use, offer to sell, sell, import and otherwise transfer the Package with respect to any patent claims licensable by the Copyright Holder that are necessarily infringed by the Package. If you institute patent litigation (including a cross-claim or counterclaim) against any party alleging that the Package constitutes direct or contributory patent infringement, then this Artistic License to you shall terminate on the date that such litigation is filed.</p>
<p>Disclaimer of Warranty: THE PACKAGE IS PROVIDED BY THE COPYRIGHT HOLDER AND CONTRIBUTORS &quot;AS IS' AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES. THE IMPLIED WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE, OR NON-INFRINGEMENT ARE DISCLAIMED TO THE EXTENT PERMITTED BY YOUR LOCAL LAW. UNLESS REQUIRED BY LAW, NO COPYRIGHT HOLDER OR CONTRIBUTOR WILL BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, OR CONSEQUENTIAL DAMAGES ARISING IN ANY WAY OUT OF THE USE OF THE PACKAGE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.</p>
