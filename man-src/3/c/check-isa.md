---
title: "Check::ISA(3)"
name: "check-isa"
section: "3"
letter: "c"
url: "/docs/linux/man/3-check-isa/"
description: "Check::ISA – DWIM, correct checking of an object's class."
---

<p>Check::ISA – DWIM, correct checking of an object's class.</p> <h2>VERSION</h2>
<p>Version 0.09</p> <h2>SYNOPSIS</h2>
<pre><code>    use Check::ISA;
    if (obj($foo, "SomeClass")) {
        $foo-&gt;some_method;
    }
    # instead of one of these methods:
    UNIVERSAL::isa($foo, "SomeClass") # WRONG
    ref $obj eq "SomeClass"; # VERY WRONG
    $foo-&gt;isa("SomeClass") # May die
    local $@; eval { $foo-&gt;isa("SomeClass") } # too long</code></pre><h2>DESCRIPTION</h2>
<p>This module provides several functions to assist in testing whether a value is an object, and if so asking about its class.</p> <h2>FUNCTIONS</h2>
<dl> 
<dt>obj $thing, [ $class ]</dt> 
<dd>This function tests if $thing is an object. <p>If $class is provided, it also tests tests whether &quot;$thing-&gt;isa($class)&quot;.</p> <p>$thing is considered an object if it's blessed or a &quot;GLOB&quot; with a valid &quot;IO&quot; slot (the &quot;IO&quot; slot contains a FileHandle object which is the actual invocant). This corresponds directly to &quot;gv_fetchmethod&quot;.</p> </dd> 
<dt>obj_does $thing, [ $class_or_role ]</dt> 
<dd>Just like &quot;obj&quot; but uses &quot;DOES&quot; in UNIVERSAL instead of &quot;isa&quot; in UNIVERSAL. <p>&quot;DOES&quot; in UNIVERSAL is just like &quot;isa&quot; except it's use is encouraged to query about an interface, as opposed to the object structure. If &quot;DOES&quot; is not overridden by the ebject, calling it is semantically identical to calling &quot;isa&quot;.</p> <p>This is probably reccomended over &quot;obj&quot; for interoperability but can be slower on Perls before 5.10.</p> <p>Note that &quot;DOES&quot; in UNIVERSAL</p> </dd> 
<dt>inv $thing, [ $class_or_role ]</dt> 
<dd>Just like &quot;obj_does&quot;, but also returns true for classes. <p>Note that this method is slower, but is supposed to return true for any value you can call methods on (class, object, filehandle, etc).</p> <p>Look into autobox if you would like to be able to call methods on all values.</p> </dd> 
<dt>obj_can $thing, $method</dt> 
 
<dt>inv_can $thing, $method</dt> 
<dd>Checks if $thing is an object or class, and calls &quot;can&quot; on $thing if appropriate.</dd>
</dl> <h2>SEE ALSO</h2>
<p>UNIVERSAL, Params::Util, autobox, Moose, asa</p> <h2>REPOSITORY</h2>
<p>&lt;https://github.com/manwar/Check-ISA&gt;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-check-isa at rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=Check-ISA&gt;. I will be notified and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>SUPPORT</h2>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>    perldoc Check::ISA
</pre>
<p>You can also look for information at:</p>
<ul> <li>RT: CPAN's request tracker (report bugs here) <p>&lt;http://rt.cpan.org/NoAuth/Bugs.html?Dist=Check-ISA&gt;</p> </li> <li>AnnoCPAN: Annotated CPAN documentation <p>&lt;http://annocpan.org/dist/Check-ISA&gt;</p> </li> <li>CPAN Ratings <p>&lt;http://cpanratings.perl.org/d/Check-ISA&gt;</p> </li> <li>Search CPAN <p>&lt;http://search.cpan.org/dist/Check-ISA/&gt;</p> </li>
</ul> <h2>AUTHOR</h2>
<p>Yuval Kogman &lt;nothingmuch@woobling.org&gt;</p>
<p>Currently maintained by Mohammad S Anwar (MANWAR), &quot;&lt;mohammad.anwar at yahoo.com&gt;&quot;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright (c) 2008 Yuval Kogman.</p>
<p>Copyright (c) 2016 Mohammad S Anwar.</p>
<p>All rights reserved. This program is free software; you can redistribute it and / or modify it under the same terms as Perl itself.</p>
<p>Any use, modification, and distribution of the Standard or Modified Versions is governed by this License. By using, modifying or distributing the Package, you accept this license. Do not use, modify, or distribute the Package, if you do not accept this license.</p>
<p>If your Modified Version has been derived from a Modified Version made by someone other than you,you are nevertheless required to ensure that your Modified Version <br/> complies with the requirements of this license.</p>
<p>This license does not grant you the right to use any trademark, service mark, tradename, or logo of the Copyright Holder.</p>
<p>This license includes the non-exclusive, worldwide, free-of-charge patent license to make, have made, use, offer to sell, sell, import and otherwise transfer the Package with respect to any patent claims licensable by the Copyright Holder that are necessarily infringed by the Package. If you institute patent litigation (including a cross-claim or counterclaim) against any party alleging that the Package constitutes direct or contributory patent infringement, then this License to you shall terminate on the date that such litigation is filed.</p>
<p>Disclaimer of Warranty: THE PACKAGE IS PROVIDED BY THE COPYRIGHT HOLDER AND CONTRIBUTORS &quot;AS IS' AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES. THE IMPLIED WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE, OR NON-INFRINGEMENT ARE DISCLAIMED TO THE EXTENT PERMITTED BY YOUR LOCAL LAW. UNLESS REQUIRED BY LAW, NO COPYRIGHT HOLDER OR CONTRIBUTOR WILL BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, OR CONSEQUENTIAL DAMAGES ARISING IN ANY WAY OUT OF THE USE OF THE PACKAGE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.</p>
