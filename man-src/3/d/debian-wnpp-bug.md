---
title: "Debian::WNPP::Bug(3)"
name: "debian-wnpp-bug"
section: "3"
letter: "d"
url: "/docs/linux/man/3-debian-wnpp-bug/"
description: "Debian::WNPP::Bug – handy representation of Debian WNPP bug reports"
---

<p>Debian::WNPP::Bug – handy representation of Debian WNPP bug reports</p> <h2>SYNOPSIS</h2>
<pre><code>    my $b = Debian::WNPP::Bug-&gt;new(
        {   number            =&gt; 1234,
            title             =&gt; 'RFP: nice-package -- do nice things easier',
            type              =&gt; 'rfp',
            package           =&gt; 'nice-package',
            short_description =&gt; 'do nice things together',
            submitter         =&gt; "Joe Developer &lt;joe@developer.local&gt;"
        }
    );
    print "$b";     # 1234</code></pre><h2>CONSTRUCTOR</h2>
<dl> 
<dt>new</dt> 
<dd>Constructs new instance of the class. Initial values are to be given as a hash reference.</dd>
</dl> <h2>FIELDS</h2>
<dl> 
<dt>number</dt> 
<dd>The unique ID of the big in the BTS.</dd> 
<dt>title</dt> 
<dd>The title of the bug. Usually something like  <pre>    RFP: nice-package -- do nice things easier
    </pre> </dd> 
<dt>type</dt> 
<dd>The type of the WNPP bug. Either of:</dd>
</dl> <dl> 
<dt>RFP</dt> 
<dd>request for package</dd> 
<dt>ITP</dt> 
<dd>intent to package</dd> 
<dt>O</dt> 
<dd>orphaned package</dd> 
<dt>RFH</dt> 
<dd>request for help</dd> 
<dt>RFA</dt> 
<dd>request for adoption</dd> 
<dt>ITA</dt> 
<dd>intent to adopt</dd>
</dl> 
<dl> 
<dt>package</dt> 
<dd>Package name</dd> 
<dt>short_description</dt> 
<dd>The short description of the package</dd> 
<dt>submitter</dt> 
<dd>The bug submitter in the form &quot;Full Name &lt;email@address&gt;&quot;</dd>
</dl> <h2>OVERLOADS</h2>
<dl> 
<dt>&quot;&quot;</dt> 
<dd>&quot;Debian::WNPPBug&quot; object instances stringify via the method . The default &quot;as_string&quot; method returns the bug number.</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>type_and_number</dt> 
<dd>Returns a string representing the bug type and number in the form <i>TYPE</i> #<i>number</i>, e.g. &quot;ITP #1234&quot;.</dd> 
<dt>as_string</dt> 
<dd>Used for the &quot;&quot; overload. Returns the bug number.</dd>
</dl> <h2>AUTHOR</h2>
<dl> 
<dt>Damyan Ivanov &lt;dmn@debian.org&gt;</dt> 

</dl> <h2>COPYRIGHT &amp; LICENSE</h2>
<dl> 
<dt>Copyright (C) 2010 Damyan Ivanov &lt;dmn@debian.org&gt;</dt> 

</dl>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License version 2 as published by the Free Software Foundation.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA.</p>
