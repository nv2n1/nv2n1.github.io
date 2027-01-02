---
title: "XML::Smart::Shared(3)"
name: "xml-smart-shared"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-smart-shared/"
description: "XML::Smart::Shared – Shared functions and variables for XML::Smart."
---

<p>XML::Smart::Shared – Shared functions and variables for XML::Smart.</p> <h2>VERSION</h2>
<p>Version 0.01</p> <h2>SYNOPSIS</h2>
<pre><code>Shared functions and variables for XML::Smart.</code></pre><h2>EXPORT</h2>
<p>All functions are exported through export_ok</p> <h2>GLOBAL VARIABLES</h2>
<p>our ( $SIG_WARN , $SIG_DIE ) ;</p> <h2>SUBROUTINES/METHODS</h2> <h3>_unset_sig_warn</h3>
<p>This function saves current __WARN__ and sets it to none.</p> <h3>_reset_sig_warn</h3>
<p>This function replaces __WARN__ with value saved by _unset_sig_warn</p> <h3>_unset_sig_die</h3>
<p>This function saves current __DIE__ and sets it to none.</p> <h3>_reset_sig_die</h3>
<p>This function replaces __DIE__ with value saved by _unset_sig_warn</p> <h2>AUTHOR</h2>
<p>Harish Madabushi, &quot;&lt;harish.tmh at gmail.com&gt;&quot;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-xml-smart at rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=XML-Smart&gt;. Both the author and the maintainer will be notified, and then you'll automatically be notified of progress on your bug as changes are made.</p> <h2>SUPPORT</h2>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>    perldoc XML::Smart
</pre>
<p>You can also look for information at:</p>
<ul> <li>RT: CPAN's request tracker (report bugs here) <p>&lt;http://rt.cpan.org/NoAuth/Bugs.html?Dist=XML-Smart&gt;</p> </li> <li>AnnoCPAN: Annotated CPAN documentation <p>&lt;http://annocpan.org/dist/XML-Smart&gt;</p> </li> <li>CPAN Ratings <p>&lt;http://cpanratings.perl.org/d/XML-Smart&gt;</p> </li> <li>Search CPAN <p>&lt;http://search.cpan.org/dist/XML-Smart/&gt;</p> </li> <li>GitHub CPAN <p>&lt;https://github.com/harishmadabushi/XML-Smart&gt;</p> </li>
</ul> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2013 Harish Madabushi.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the the Artistic License (2.0). You may obtain a copy of the full license at:</p>
<p>&lt;http://www.perlfoundation.org/artistic_license_2_0&gt;</p>
<p>Any use, modification, and distribution of the Standard or Modified Versions is governed by this Artistic License. By using, modifying or distributing the Package, you accept this license. Do not use, modify, or distribute the Package, if you do not accept this license.</p>
<p>If your Modified Version has been derived from a Modified Version made by someone other than you, you are nevertheless required to ensure that your Modified Version complies with the requirements of this license.</p>
<p>This license does not grant you the right to use any trademark, service mark, tradename, or logo of the Copyright Holder.</p>
<p>This license includes the non-exclusive, worldwide, free-of-charge patent license to make, have made, use, offer to sell, sell, import and otherwise transfer the Package with respect to any patent claims licensable by the Copyright Holder that are necessarily infringed by the Package. If you institute patent litigation (including a cross-claim or counterclaim) against any party alleging that the Package constitutes direct or contributory patent infringement, then this Artistic License to you shall terminate on the date that such litigation is filed.</p>
<p>Disclaimer of Warranty: THE PACKAGE IS PROVIDED BY THE COPYRIGHT HOLDER AND CONTRIBUTORS &quot;AS IS' AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES. THE IMPLIED WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE, OR NON-INFRINGEMENT ARE DISCLAIMED TO THE EXTENT PERMITTED BY YOUR LOCAL LAW. UNLESS REQUIRED BY LAW, NO COPYRIGHT HOLDER OR CONTRIBUTOR WILL BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, OR CONSEQUENTIAL DAMAGES ARISING IN ANY WAY OUT OF THE USE OF THE PACKAGE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.</p>
