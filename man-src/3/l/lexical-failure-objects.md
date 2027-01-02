---
title: "Lexical::Failure::Objects(3)"
name: "lexical-failure-objects"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lexical-failure-objects/"
description: "Lexical::Failure::Objects – Special failure objects for Lexical::Failure"
---

<p>Lexical::Failure::Objects – Special failure objects for Lexical::Failure</p> <h2>VERSION</h2>
<p>This document describes Lexical::Failure::Objects version 0.000001</p> <h2>DESCRIPTION</h2>
<p>This module implements the &quot;failure objects&quot; returned by the optional 'failobj' mechanism of the &quot;Lexical::Failure&quot; module.</p>
<p>When &quot;ON_FAILURE 'failobj'&quot; is in effect, any call to &quot;fail&quot; will return one of these objects, which simulates a special out-of-band value that you can either explicitly test for failure or else simply ignore and automatically get an exception.</p>
<p>For example, given the subroutine:</p>

<pre>    package Math;
    use Lexical::Failure;
    sub inverse_square {
        my ($n) = @_;
        if ($n == 0) {
            fail &quot;Can't invert zero&quot;;
        }
        return 1/$n**2;
    }
</pre>
<p>when 'failobj' is the selected failure signalling strategy:</p>

<pre>    use Math (fail =&gt; 'failobj')
</pre>
<p>then failure can either be tested for explicitly:</p>

<pre>    # This block skipped if $n == 0...
    if (my $inv_sq = Math::inverse_square($n) {
        print $inv_sq;
    }
</pre>
<p>or else simply ignored, in which case an exception will automatically be thrown:</p>

<pre>    print inverse_square($n);    # ...throw exception if $n == 0
</pre> <h2>INTERFACE</h2>
<p>If it is used as a boolean, a failure object evaluates false (i.e. it acts as if &quot;ON_FAILURE 'undef'&quot; had been in effect).</p>
<p>If it is used as a value in <i>any</i> other way (as a string, as a reference, as a regex, as a filehandle, etc., etc.), or if it's ignored and allowed to go out of scope without being evaluated at all, then a failure object throws an exception (i.e. it acts as if &quot;ON_FAILURE 'croak'&quot; had been in effect).</p> <h3>Constructor (&quot;new()&quot;)</h3>
<p>The class's constructor expects two named arguments:</p>

<pre>    $failure_obj = Lexical::Failure::Objects-&gt;new(
                       msg     =&gt; $MESSAGE_STR_OR_OBJ,
                       context =&gt; [$PACKAGE, $FILE, $LINE, $SUBNAME],
                   );
</pre>
<p>You should never normally need to construct failure objects directly; it's better to let &quot;Lexical::Failure&quot; craete them automatically via its 'failobj' mechanism.</p> <h3>Methods</h3>
<p>&quot;Lexical::Failure::Objects&quot; also provides four methods with which you can query the location of the failure that they represent. None of these methods takes any arguments.</p>
<dl> 
<dt>&quot;$failobj-&gt;subname()&quot;</dt> 
<dd>Returns the name of the subroutine in which the failure was signaled. That is, the equivalent of &quot;(caller 0)[3]&quot;.</dd> 
<dt>&quot;$failobj-&gt;file()&quot;</dt> 
<dd>Returns the name of the file containing the subroutine call from which failure was signaled. That is, the equivalent of &quot;(caller 0)[1]&quot;.</dd> 
<dt>&quot;$failobj-&gt;line()&quot;</dt> 
<dd>Returns the line number of the subroutine call from which failure was signaled. That is, the equivalent of &quot;(caller 0)[2]&quot;.</dd> 
<dt>&quot;$failobj-&gt;context()&quot;</dt> 
<dd>Returns a string summarizing the information provided by the previous three methods, in the form:  <pre>    &quot;call to &lt;subname&gt; at &lt;file&gt; line &lt;line&gt;&quot;
    </pre> </dd>
</dl> <h2>DIAGNOSTICS</h2>
<p>None of their own.</p>
<p>If they throw an exception (when misused or ignored), it will be the exception that &quot;fail&quot; would otherwise have thrown.</p> <h2>CONFIGURATION AND ENVIRONMENT</h2>
<p>Lexical::Failure::Objects requires no configuration files or environment variables.</p> <h2>DEPENDENCIES</h2>
<p>Requires the Hash::Util::FieldHash module.</p> <h2>INCOMPATIBILITIES</h2>
<p>None reported.</p> <h2>BUGS AND LIMITATIONS</h2>
<p>No bugs have been reported.</p>
<p>Please report any bugs or feature requests to &quot;bug-lexical-failure@rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org&gt;.</p> <h2>AUTHOR</h2>
<p>Damian Conway &quot;&lt;DCONWAY@cpan.org&gt;&quot;</p> <h2>LICENCE AND COPYRIGHT</h2>
<p>Copyright (c) 2013, Damian Conway &quot;&lt;DCONWAY@cpan.org&gt;&quot;. All rights reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See perlartistic.</p> <h2>DISCLAIMER OF WARRANTY</h2>
<p>BECAUSE THIS SOFTWARE IS LICENSED FREE OF CHARGE, THERE IS NO WARRANTY FOR THE SOFTWARE, TO THE EXTENT PERMITTED BY APPLICABLE LAW. EXCEPT WHEN OTHERWISE STATED IN WRITING THE COPYRIGHT HOLDERS AND/OR OTHER PARTIES PROVIDE THE SOFTWARE &quot;AS IS&quot; WITHOUT WARRANTY OF ANY KIND, EITHER EXPRESSED OR IMPLIED, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE. THE ENTIRE RISK AS TO THE QUALITY AND PERFORMANCE OF THE SOFTWARE IS WITH YOU. SHOULD THE SOFTWARE PROVE DEFECTIVE, YOU ASSUME THE COST OF ALL NECESSARY SERVICING, REPAIR, OR CORRECTION.</p>
<p>IN NO EVENT UNLESS REQUIRED BY APPLICABLE LAW OR AGREED TO IN WRITING WILL ANY COPYRIGHT HOLDER, OR ANY OTHER PARTY WHO MAY MODIFY AND/OR REDISTRIBUTE THE SOFTWARE AS PERMITTED BY THE ABOVE LICENCE, BE LIABLE TO YOU FOR DAMAGES, INCLUDING ANY GENERAL, SPECIAL, INCIDENTAL, OR CONSEQUENTIAL DAMAGES ARISING OUT OF THE USE OR INABILITY TO USE THE SOFTWARE (INCLUDING BUT NOT LIMITED TO LOSS OF DATA OR DATA BEING RENDERED INACCURATE OR LOSSES SUSTAINED BY YOU OR THIRD PARTIES OR A FAILURE OF THE SOFTWARE TO OPERATE WITH ANY OTHER SOFTWARE), EVEN IF SUCH HOLDER OR OTHER PARTY HAS BEEN ADVISED OF THE POSSIBILITY OF SUCH DAMAGES.</p>
