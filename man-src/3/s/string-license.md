---
title: "String::License(3)"
name: "string-license"
section: "3"
letter: "s"
url: "/docs/linux/man/3-string-license/"
description: "String::License – detect source code license statements in a text string"
---

<p>String::License – detect source code license statements in a text string</p> <h2>VERSION</h2>
<p>Version v0.0.11</p> <h2>SYNOPSIS</h2>
<pre><code>    use String::License;
    use String::License::Naming::Custom;
    my $string = 'Licensed under same terms as Perl itself';
    my $expressed  = String::License-&gt;new( string =&gt; $string );
    my $expression = $expressed-&gt;as_text;  # =&gt; "Perl"
    my $desc        = String::License::Naming::Custom-&gt;new;
    my $described   = String::License-&gt;new( string =&gt; $string, naming =&gt; $desc );
    my $description = $described-&gt;as_text;  # =&gt; "The Perl 5 License"</code></pre><h2>DESCRIPTION</h2>
<p>String::License identifies license statements in a string and serializes them in a normalized format.</p> <h2>CONSTRUCTOR</h2>
<dl> 
<dt>new</dt> 
<dd> <pre>    my $licensed = String::License-&gt;new( string =&gt; 'Licensed under GPLv2' );
    </pre> <p>Accepts named arguments, and constructs and returns a String::License object.</p> <p>The following options are recognized:</p> </dd>
</dl> <dl> 
<dt>string =&gt; STRING</dt> 
<dd>The scalar string to parse for licensing information.</dd> 
<dt>naming =&gt; OBJ</dt> 
<dd>A String::License::Naming object, used to define license naming conventions. <p>By default uses String::License::Naming::SPDX.</p> <p>Since instantiation of naming schemes is expensive, there can be a significant speed boost in passing a pre-initialized naming object when processing multiple strings.</p> </dd>
</dl>  <h2>METHODS</h2>
<dl> 
<dt>as_text</dt> 
<dd>Returns identified licensing patterns as a string, either structured as SPDX License Expressions, or with scheme-less naming as a short description.</dd>
</dl> <h2>AUTHOR</h2>
<p>Jonas Smedegaard &quot;&lt;dr@jones.dk&gt;&quot;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This program is based on the script &quot;licensecheck&quot; from the KDE SDK, originally introduced by Stefan Westerfeld &quot;&lt;stefan@space.twc.de&gt;&quot;.</p>

<pre>  Copyright © 2007, 2008 Adam D. Barratt
  Copyright © 2016-2023 Jonas Smedegaard
  Copyright © 2017-2022 Purism SPC
</pre>
<p>This program is free software: you can redistribute it and/or modify it under the terms of the GNU Affero General Public License as published by the Free Software Foundation, either version 3, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU Affero General Public License for more details.</p>
<p>You should have received a copy of the GNU Affero General Public License along with this program. If not, see &lt;https://www.gnu.org/licenses/&gt;.</p>
