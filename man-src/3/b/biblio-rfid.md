---
title: "Biblio::RFID(3)"
name: "biblio-rfid"
section: "3"
letter: "b"
url: "/docs/linux/man/3-biblio-rfid/"
description: "Biblio::RFID – perl tools to use different RFID readers for library use"
---

<p>Biblio::RFID – perl tools to use different RFID readers for library use</p> <h2>DESCRIPTION</h2>
<p>Main idea is to develop simple API to reader, and than provide useful abstractions on top of it to quickly write applications to respond on tags which come in range of RFID reader using Biblio::RFID::Reader.</p>
<p>Writing support for new RFID readers should be easy. Biblio::RFID::Reader::API provides documentation on writing support for different readers.</p>
<p>Currently, two serial RFID readers based on Biblio::RFID::Reader::Serial are implemented:</p>
<ul> <li>Biblio::RFID::Reader::3M810</li> <li>Biblio::RFID::Reader::CPRM02</li>
</ul>
<p>There is also simple read-only reader using shell commands in Biblio::RFID::Reader::librfid.</p>
<p>For implementing application take a look at Biblio::RFID::Reader</p>
<p>&quot;scripts/RFID-JSONP-server.pl&quot; is example of such application. It's local interface to RFID reader and JSONP REST server.</p>
<p>&quot;examples/koha-rfid.js&quot; is jQuery based JavaScript code which can be inserted in Koha Library System to provide overlay with tags in range and check-in/check-out form-fill functionality.</p>
<p>Applications can use Biblio::RFID::RFID501 which is some kind of semi-standard 3M layout or blocks on RFID tags.</p> <h2>EXPORT</h2>
<p>Formatting functions are exported</p> <h3>hex2bytes</h3>
<pre>  my $bytes = hex2bytes($hex);
</pre> <h3>as_hex</h3>
<pre>  print as_hex( $bytes );
</pre> <h3>hex_tag</h3>
<pre>  print hex_tag $8bytes;
</pre> <h2>WARN</h2>
<p>We are installing &quot;warn&quot; in perldoc handler to control debug output based on $Biblio::RFID::debug level</p> <h2>HARDWARE SUPPORT</h2> <h3>3M 810</h3>
<p>Biblio::RFID::Reader::3M810</p> <h3>CPR-M02</h3>
<p>Biblio::RFID::Reader::CPRM02</p> <h3>librfid</h3>
<p>Biblio::RFID::Reader::librfid</p> <h2>AUTHOR</h2>
<p>Dobrica Pavlinusic, &quot;&lt;dpavlin at rot13.org&gt;&quot;</p>
<p>&lt;http://blog.rot13.org/&gt;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-rfid-biblio at rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=Biblio-RFID&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>SUPPORT</h2>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>    perldoc Biblio::RFID
    perldoc Biblio::RFID::Reader
    perldoc Biblio::RFID::Reader::API
</pre>
<p>You can also look for information at:</p>
<ul> <li>RT: CPAN's request tracker <p>&lt;http://rt.cpan.org/NoAuth/Bugs.html?Dist=Biblio-RFID&gt;</p> </li> <li>AnnoCPAN: Annotated CPAN documentation <p>&lt;http://annocpan.org/dist/Biblio-RFID&gt;</p> </li> <li>CPAN Ratings <p>&lt;http://cpanratings.perl.org/d/Biblio-RFID&gt;</p> </li> <li>Search CPAN <p>&lt;http://search.cpan.org/dist/Biblio-RFID/&gt;</p> </li>
</ul>  <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2010 Dobrica Pavlinusic.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; version 2 dated June, 1991 or at your option any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>A copy of the GNU General Public License is available in the source tree; if not, write to the Free Software Foundation, Inc., 59 Temple Place - Suite 330, Boston, MA 02111-1307, USA.</p>
