---
title: "Software::License::LGPL_2_1::or_later(3)"
name: "software-license-lgpl_2_1-or_later"
section: "3"
letter: "s"
url: "/docs/linux/man/3-software-license-lgpl_2_1-or_later/"
description: "Software::License::LGPL_2_1::or_later – LGPLv2.1+ license for Software::License infrastructure"
---

<p>Software::License::LGPL_2_1::or_later – LGPLv2.1+ license for Software::License infrastructure</p> <h2>VERSION</h2>
<p>Version v0.10.2, released on 2016-10-10 22:17 UTC.</p> <h2>WHAT?</h2>
<p>&quot;Software-License-OrLaterPack&quot; (or just &quot;OrLaterPack&quot; for brevity) is an add-on for &quot;Software-License&quot;, a set of licenses with &quot;or later&quot; clause (like &quot;GPL_3::or_later&quot;). It allows Perl developers (who use &quot;Dist-Zilla&quot;) to release their work under the terms of a <i>License</i> version <i>N</i> or (at user option) any later version.</p>
<p>This is &quot;Software::License::LGPL_2_1::or_later&quot; module documentation. Read this if you are going to hack or extend the module, or use the module directly.</p>
<p>If you want to use GNU license with &quot;or later&quot; clause read the user manual. General topics like getting source, building, installing, bug reporting and some others are covered in the <i>README</i> file.</p> <h2>SYNOPSIS</h2>
<pre><code>    my $lic = Software::License::LGPL_2_1::or_later-&gt;new( {
        holder  =&gt; 'John Doe',
        year    =&gt; '2010',
        program =&gt; 'Assa'
    } );
    $lic-&gt;_abbr;    # 'LGPL'
    $lic-&gt;abbr;     # 'LGPLv2.1+'
    $lic-&gt;_name;    # 'GNU Lesser General Public License'
    $lic-&gt;name;     # 'The GNU Lesser General Public License version 2.1 or later'
    $lic-&gt;notice;
        # Copyright statement and
        # standard GNU 3-paragraph license notice.
    $lic-&gt;notice( 'short' );
        # Copyright statement, license name and
        # two sentences about free software and warranties.
    # Xand other methods inherited from Software::License::LGPL_2_1
    # and Software::License.</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Software::License::LGPL_2_1::or_later&quot; is a subclass of &quot;Software::License::LGPL_2_1&quot;. It overrides few parent methods and introduces few own methods.</p>
<p>See documentation on Software::License for a general description of the class interface.</p> <h2>OBJECT ATTRIBUTES</h2> <h3>_abbr</h3>
<p>Bare abbreviated license name, &quot;LGPL&quot;.</p>
<p>Note: this attribute is <i>not</i> inherited from the base class.</p> <h3>abbr</h3>
<p>Abbreviated license name: concatenated bare abbreviated license name, 'v' character, and license version (with trailing plus sign).</p>
<p>Note: this attribute is <i>not</i> inherited from the base class.</p> <h3>base</h3>
<p>A reference to base license object, i. e. license without &quot;or later&quot; clause.</p>
<p>Note: this attribute is <i>not</i> inherited from the base class.</p> <h3>_name</h3>
<p>Bare name of the license, which is also bare name of the base license, because it does include neither definitive article (&quot;The&quot;), nor license version nor &quot;or later&quot; clause: &quot;GNU Lesser General Public License&quot;.</p>
<p>Note: this attribute is <i>not</i> inherited from the base class.</p> <h3>name</h3>
<p>This attribute meets &quot;Software::License&quot; specification: returned name starts with definitive capitalized article (&quot;The&quot;). Returned name also includes the base license version (like other &quot;Software::License&quot; classes do) (without trailing plus sign) and &quot;or later&quot; clause.</p> <h3>program</h3>
<p>A program name as specified by the &quot;program&quot; option in constructor, or the &quot;Program&quot; option in constructor, or &quot;this program&quot;. This form of program name is intended to be used in the middle of sentence.</p>
<p>Note: this attribute is <i>not</i> inherited from the base class.</p> <h3>Program</h3>
<p>A program name as specified by the &quot;Program&quot; option in constructor, or the &quot;program&quot; option in constructor, or &quot;This program&quot;. This form of program name is intended to be used in the beginning of sentence.</p>
<p>Note: this attribute is <i>not</i> inherited from the base class.</p> <h3>version</h3>
<p>License version (base license version with appended plus sign to denote &quot;or later&quot; clause).</p> <h2>OBJECT METHODS</h2> <h3>notice</h3>
<p>This method overrides Software::License's &quot;notice&quot;. Differences are:</p>
<ul> <li>If the license object was created with &quot;program&quot; or &quot;Program&quot; or both options, notice will include real program name instead of generic &quot;this program&quot;.</li> <li>It returns copyright statement followed by standard GNU 3-paragraph license notice.</li> <li>Result is formatted with Text::Wrap::fill.</li>
</ul>
<p>The method can be called with 'short' argument to get short version of notice. Short version includes: copyright statement, license name, and two sentences about free software and warranties. Note: This is experimental feature.</p> <h2>AUTHOR</h2>
<p>Van de Bugger &lt;van.de.bugger@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2015 Van de Bugger</p>
<p>License GPLv3+: The GNU General Public License version 3 or later &lt;http://www.gnu.org/licenses/gpl-3.0.txt&gt;.</p>
<p>This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p>
