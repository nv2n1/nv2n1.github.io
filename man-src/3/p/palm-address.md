---
title: "Palm::Address(3)"
name: "palm-address"
section: "3"
letter: "p"
url: "/docs/linux/man/3-palm-address/"
description: "Palm::Address – Handler for Palm OS AddressBook databases"
---

<p>Palm::Address – Handler for Palm OS AddressBook databases</p> <h2>VERSION</h2>
<p>This document describes version 1.400 of Palm::Address, released March 14, 2015 as part of Palm version 1.400.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Palm::Address;</code></pre><h2>DESCRIPTION</h2>
<p>The Address PDB handler is a helper class for the Palm::PDB package. It parses AddressBook databases.</p> <h3>AppInfo block</h3>
<p>The AppInfo block begins with standard category support. See Palm::StdAppInfo for details.</p>
<p>Other fields include:</p>

<pre>    $pdb-&gt;{appinfo}{lastUniqueID}
    $pdb-&gt;{appinfo}{dirtyFields}
</pre>
<p>I don't know what these are.</p>

<pre>    $pdb-&gt;{appinfo}{fieldLabels}{name}
    $pdb-&gt;{appinfo}{fieldLabels}{firstName}
    $pdb-&gt;{appinfo}{fieldLabels}{company}
    $pdb-&gt;{appinfo}{fieldLabels}{phone1}
    $pdb-&gt;{appinfo}{fieldLabels}{phone2}
    $pdb-&gt;{appinfo}{fieldLabels}{phone3}
    $pdb-&gt;{appinfo}{fieldLabels}{phone4}
    $pdb-&gt;{appinfo}{fieldLabels}{phone5}
    $pdb-&gt;{appinfo}{fieldLabels}{phone6}
    $pdb-&gt;{appinfo}{fieldLabels}{phone7}
    $pdb-&gt;{appinfo}{fieldLabels}{phone8}
    $pdb-&gt;{appinfo}{fieldLabels}{address}
    $pdb-&gt;{appinfo}{fieldLabels}{city}
    $pdb-&gt;{appinfo}{fieldLabels}{state}
    $pdb-&gt;{appinfo}{fieldLabels}{zipCode}
    $pdb-&gt;{appinfo}{fieldLabels}{country}
    $pdb-&gt;{appinfo}{fieldLabels}{title}
    $pdb-&gt;{appinfo}{fieldLabels}{custom1}
    $pdb-&gt;{appinfo}{fieldLabels}{custom2}
    $pdb-&gt;{appinfo}{fieldLabels}{custom3}
    $pdb-&gt;{appinfo}{fieldLabels}{custom4}
    $pdb-&gt;{appinfo}{fieldLabels}{note}
</pre>
<p>These are the names of the various fields in the address record.</p>

<pre>    $pdb-&gt;{appinfo}{country}
</pre>
<p>An integer: the code for the country for which these labels were designed. The country name is available as</p>

<pre>        $Palm::Address::countries[$pdb-&gt;{appinfo}{country}];
    $pdb-&gt;{appinfo}{misc}
</pre>
<p>An integer. The least-significant bit is a flag that indicates whether the database should be sorted by company. The other bits are reserved.</p> <h3>Sort block</h3>
<pre>    $pdb-&gt;{sort}
</pre>
<p>This is a scalar, the raw data of the sort block.</p> <h3>Records</h3>
<pre>    $record = $pdb-&gt;{records}[N];
    $record-&gt;{fields}{name}
    $record-&gt;{fields}{firstName}
    $record-&gt;{fields}{company}
    $record-&gt;{fields}{phone1}
    $record-&gt;{fields}{phone2}
    $record-&gt;{fields}{phone3}
    $record-&gt;{fields}{phone4}
    $record-&gt;{fields}{phone5}
    $record-&gt;{fields}{address}
    $record-&gt;{fields}{city}
    $record-&gt;{fields}{state}
    $record-&gt;{fields}{zipCode}
    $record-&gt;{fields}{country}
    $record-&gt;{fields}{title}
    $record-&gt;{fields}{custom1}
    $record-&gt;{fields}{custom2}
    $record-&gt;{fields}{custom3}
    $record-&gt;{fields}{custom4}
    $record-&gt;{fields}{note}
</pre>
<p>These are scalars, the values of the various address book fields.</p>

<pre>    $record-&gt;{phoneLabel}{phone1}
    $record-&gt;{phoneLabel}{phone2}
    $record-&gt;{phoneLabel}{phone3}
    $record-&gt;{phoneLabel}{phone4}
    $record-&gt;{phoneLabel}{phone5}
</pre>
<p>Most fields in an AddressBook record are straightforward: the &quot;name&quot; field always gives the person's last name.</p>
<p>The &quot;phone<i>N</i>&quot; fields, on the other hand, can mean different things in different records. There are five such fields in each record, each of which can take on one of eight different values: &quot;Work&quot;, &quot;Home&quot;, &quot;Fax&quot;, &quot;Other&quot;, &quot;E-mail&quot;, &quot;Main&quot;, &quot;Pager&quot; and &quot;Mobile&quot;.</p>
<p>The $record-&gt;{phoneLabel}{phone*} fields are integers. Each one is an index into @Palm::Address::phoneLabels, and indicates which particular type of phone number each of the $record-&gt;{phone*} fields represents.</p>

<pre>    $record-&gt;{phoneLabel}{display}
</pre>
<p>Like the phone* fields above, this is an index into @Palm::Address::phoneLabels. It indicates which of the phone* fields to display in the list view.</p>

<pre>    $record-&gt;{phoneLabel}{reserved}
</pre>
<p>I don't know what this is.</p> <h2>METHODS</h2> <h3>new</h3>
<pre>  $pdb = new Palm::Address;
</pre>
<p>Create a new PDB, initialized with the various Palm::Address fields and an empty record list.</p>
<p>Use this method if you're creating an Address PDB from scratch.</p> <h3>new_Record</h3>
<pre>  $record = $pdb-&gt;new_Record;
</pre>
<p>Creates a new Address record, with blank values for all of the fields. The AppInfo block will contain only an &quot;Unfiled&quot; category, with ID 0.</p>
<p>&quot;new_Record&quot; does <b>not</b> add the new record to $pdb. For that, you want &quot;$pdb-&gt;append_Record&quot;.</p> <h2>SEE ALSO</h2>
<p>Palm::PDB</p>
<p>Palm::StdAppInfo</p> <h2>CONFIGURATION AND ENVIRONMENT</h2>
<p>Palm::Address requires no configuration files or environment variables.</p> <h2>INCOMPATIBILITIES</h2>
<p>None reported.</p> <h2>BUGS AND LIMITATIONS</h2>
<p>The &quot;new()&quot; method initializes the AppInfo block with English labels and &quot;United States&quot; as the country.</p> <h2>AUTHORS</h2>
<p>Andrew Arensburger &quot;&lt;arensb AT ooblick.com&gt;&quot;</p>
<p>Currently maintained by Christopher J. Madsen &quot;&lt;perl AT cjmweb.net&gt;&quot;</p>
<p>Please report any bugs or feature requests to &quot;&lt;bug-Palm AT rt.cpan.org&gt;&quot; or through the web interface at &lt;http://rt.cpan.org/Public/Bug/Report.html?Queue=Palm&gt;.</p>
<p>You can follow or contribute to p5-Palm's development at &lt;https://github.com/madsen/p5-Palm&gt;.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2003 by Andrew Arensburger &amp; Alessandro Zummo.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTY</h2>
<p>BECAUSE THIS SOFTWARE IS LICENSED FREE OF CHARGE, THERE IS NO WARRANTY FOR THE SOFTWARE, TO THE EXTENT PERMITTED BY APPLICABLE LAW. EXCEPT WHEN OTHERWISE STATED IN WRITING THE COPYRIGHT HOLDERS AND/OR OTHER PARTIES PROVIDE THE SOFTWARE &quot;AS IS&quot; WITHOUT WARRANTY OF ANY KIND, EITHER EXPRESSED OR IMPLIED, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE. THE ENTIRE RISK AS TO THE QUALITY AND PERFORMANCE OF THE SOFTWARE IS WITH YOU. SHOULD THE SOFTWARE PROVE DEFECTIVE, YOU ASSUME THE COST OF ALL NECESSARY SERVICING, REPAIR, OR CORRECTION.</p>
<p>IN NO EVENT UNLESS REQUIRED BY APPLICABLE LAW OR AGREED TO IN WRITING WILL ANY COPYRIGHT HOLDER, OR ANY OTHER PARTY WHO MAY MODIFY AND/OR REDISTRIBUTE THE SOFTWARE AS PERMITTED BY THE ABOVE LICENSE, BE LIABLE TO YOU FOR DAMAGES, INCLUDING ANY GENERAL, SPECIAL, INCIDENTAL, OR CONSEQUENTIAL DAMAGES ARISING OUT OF THE USE OR INABILITY TO USE THE SOFTWARE (INCLUDING BUT NOT LIMITED TO LOSS OF DATA OR DATA BEING RENDERED INACCURATE OR LOSSES SUSTAINED BY YOU OR THIRD PARTIES OR A FAILURE OF THE SOFTWARE TO OPERATE WITH ANY OTHER SOFTWARE), EVEN IF SUCH HOLDER OR OTHER PARTY HAS BEEN ADVISED OF THE POSSIBILITY OF SUCH DAMAGES.</p>
