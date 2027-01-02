---
title: "Parse::ErrorString::Perl(3)"
name: "parse-errorstring-perl"
section: "3"
letter: "p"
url: "/docs/linux/man/3-parse-errorstring-perl/"
description: "Parse::ErrorString::Perl – Parse error messages from the perl interpreter"
---

<p>Parse::ErrorString::Perl – Parse error messages from the perl interpreter</p> <h2>SYNOPSIS</h2>
<pre><code>    use Parse::ErrorString::Perl;
    my $parser = Parse::ErrorString::Perl-&gt;new;
    # or: my $parser = Parse::ErrorString::Perl-&gt;new(lang =&gt; 'FR')
    # to get localized explanations
    my @errors = $parser-&gt;parse_string($string_containing_stderr_output);
    foreach my $error(@errors) {
    print 'Captured error message "' .
        $error-&gt;message .
        '" in file ' . $error-&gt;file .
        ' on line ' . $error-&gt;line . "\n";
    }</code></pre><h2>METHODS</h2>
<dl> 
<dt>new(lang =&gt; $lang)</dt> 
<dd>Constructor. Receives an optional &quot;lang&quot; parameter, specifying that error explanations need to be delivered in a language different from the default (i.e. English). Will try to load &quot;POD2::$lang::perldiag&quot;.</dd> 
<dt>parse_string($string)</dt> 
<dd>Receives an error string generated from the perl interpreter and attempts to parse it into a list of &quot;Parse::ErrorString::Perl::ErrorItem&quot; objects providing information for each error.</dd>
</dl> <h2>SEE ALSO</h2>
<p>splain &lt;http://perldoc.perl.org/splain.html&gt;</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>Part of this module is based on code from splain &lt;http://perldoc.perl.org/splain.html&gt;.</p> <h2>SUPPORT</h2>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>    perldoc Parse::ErrorString::Perl
</pre> <h2>AUTHOR</h2>
<p>Petar Shangov, &lt;pshangov at yahoo.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2008-2013 The Padre development team as listed in Padre.pm. &lt;http://padre.perlide.org/&gt;</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl 5 itself.</p> <h2>DISCLAIMER OF WARRANTY</h2>
<p>BECAUSE THIS SOFTWARE IS LICENSED FREE OF CHARGE, THERE IS NO WARRANTY FOR THE SOFTWARE, TO THE EXTENT PERMITTED BY APPLICABLE LAW. EXCEPT WHEN OTHERWISE STATED IN WRITING THE COPYRIGHT HOLDERS AND/OR OTHER PARTIES PROVIDE THE SOFTWARE &quot;AS IS&quot; WITHOUT WARRANTY OF ANY KIND, EITHER EXPRESSED OR IMPLIED, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE. THE ENTIRE RISK AS TO THE QUALITY AND PERFORMANCE OF THE SOFTWARE IS WITH YOU. SHOULD THE SOFTWARE PROVE DEFECTIVE, YOU ASSUME THE COST OF ALL NECESSARY SERVICING, REPAIR, OR CORRECTION.</p>
<p>IN NO EVENT UNLESS REQUIRED BY APPLICABLE LAW OR AGREED TO IN WRITING WILL ANY COPYRIGHT HOLDER, OR ANY OTHER PARTY WHO MAY MODIFY AND/OR REDISTRIBUTE THE SOFTWARE AS PERMITTED BY THE ABOVE LICENCE, BE LIABLE TO YOU FOR DAMAGES, INCLUDING ANY GENERAL, SPECIAL, INCIDENTAL, OR CONSEQUENTIAL DAMAGES ARISING OUT OF THE USE OR INABILITY TO USE THE SOFTWARE (INCLUDING BUT NOT LIMITED TO LOSS OF DATA OR DATA BEING RENDERED INACCURATE OR LOSSES SUSTAINED BY YOU OR THIRD PARTIES OR A FAILURE OF THE SOFTWARE TO OPERATE WITH ANY OTHER SOFTWARE), EVEN IF SUCH HOLDER OR OTHER PARTY HAS BEEN ADVISED OF THE POSSIBILITY OF SUCH DAMAGES.</p>
