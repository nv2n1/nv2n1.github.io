---
title: "Software::License::OrLaterPack(3)"
name: "software-license-orlaterpack"
section: "3"
letter: "s"
url: "/docs/linux/man/3-software-license-orlaterpack/"
description: "Software::License::OrLaterPack – Use GNU license with \"or later\" clause"
---

<p>Software::License::OrLaterPack – Use GNU license with &quot;or later&quot; clause</p> <h2>VERSION</h2>
<p>Version v0.10.2, released on 2016-10-10 22:17 UTC.</p> <h2>WHAT?</h2>
<p>&quot;Software-License-OrLaterPack&quot; (or just &quot;OrLaterPack&quot; for brevity) is an add-on for &quot;Software-License&quot;, a set of licenses with &quot;or later&quot; clause (like &quot;GPL_3::or_later&quot;). It allows Perl developers (who use &quot;Dist-Zilla&quot;) to release their work under the terms of a <i>License</i> version <i>N</i> or (at user option) any later version.</p>
<p>This is &quot;OrLaterPack&quot; user manual. Read this if you want to use GNU license with &quot;or later&quot; clause.</p>
<p>If you are going to hack or extend &quot;OrLaterPack&quot; read module documentation, e. g. Software::License::GPL_3::or_later. General topics like getting source, building, installing, bug reporting and some others are covered in the <i>README</i> file.</p>  <h2>DESCRIPTION</h2>
<p>All &quot;or later&quot; are just subclasses of corresponding base license classes. For example, &quot;Software::License::GPL_3::or_later&quot; is a subclass of &quot;Software::License::GPL_3&quot;, so any &quot;or later&quot; license can be used like any other license. For example, in your <i>dist.ini</i> file:</p>

<pre>    license = GPL_3::or_later
</pre>
<p>However, licenses in the pack introduce few features not found in base classes.</p> <h3>Program Name</h3>
<p>&quot;Software::License&quot; constructor accepts hashref as the only argument:</p>

<pre>    $lic = Software::License::GPL_3::or_later-&gt;new( {
        holder  =&gt; 'John Doe',
        year    =&gt; '2010',
    } );
</pre>
<p>&quot;Software::License&quot; documents two keys &quot;holder&quot; and &quot;year&quot; shown in example. However, &quot;Software::License&quot; constructor just (re)blesses passed hashref to the package, keeping all the hash keys and values intact, so you can pass more arguments to the constructor.</p>
<p>&quot;OrLaterPack&quot; licenses use two more keys &quot;program&quot; and &quot;Program&quot;:</p>

<pre>    $lic = Software::License::GPL_3::or_later-&gt;new( {
        holder  =&gt; 'John Doe',
        year    =&gt; '2010',
        program =&gt; 'assa',
        Program =&gt; 'Assa',
    } );
</pre>
<p>These values are used as program name instead of generic &quot;this program&quot; in license notice, for example:</p>

<pre>    Assa is free software: you can redistribute it and/or modify itX
</pre>
<p>&quot;program&quot; key is used in the middle of sentence, &quot;Program&quot; is used if program name starts a sentence. You may specify either one or both keys. If only one key specified, it is used in all the occurrences regardless of its position within a sentence.</p>
<p>Note: At time of writing, these keys are used only by licenses from &quot;OrLaterPack&quot;. You can safely pass them to constructor of any license, it does not hurt but keys will not be used.</p>
<p>When using &quot;Dist::Zilla&quot; you just specify few options, and &quot;Dist::Zilla&quot; does all the work on behalf of you:</p>

<pre>    name                = Assa
    license             = GPL_3::or_later
    copyright_holder    = John Doe
    copyright_year      = 2010
</pre>
<p>Program name is specified, but &quot;Dist::Zilla&quot; does not pass it to license object constructor. Patch for &quot;Dist::Zilla&quot; submitted but not yet applied. Meanwhile, you can hack it with little help from &quot;Hook&quot; plugin:</p>

<pre>    name                = Assa
    license             = GPL_3::or_later
    copyright_holder    = John Doe
    copyright_year      = 2010
    [Hook::Init]
        . = $dist-&gt;license-&gt;{ program } = $dist-&gt;name;
            ; Voila: license has `program` key now.
    ...
</pre>
<p>For accessing these keys, &quot;OrLaterPack&quot; introduced two methods: &quot;program&quot; and &quot;Program&quot;. They are convenient because you should not worry if the key was specified or not: a method returns best available variant of program name. For example, if &quot;program&quot; key was not passed to the constructor, &quot;$self-&gt;{ program }&quot; will return &quot;undef&quot;, while &quot;$self-&gt;program&quot; will return value of &quot;Program&quot; key, if it was specified, or &quot;this program&quot; as the last resort. However, these methods are not defined in base class and can be invoked only on a license from &quot;OrLaterPack&quot;.</p> <h3>Short License Notice</h3>
<p>Standard GNU license notice consists of 3 paragraphs (more than 100 words and 600 characters). It is ok for the program documentation, but it far too long to be printed in the beginning of interactive session. For latter purpose FSF recommends to use short notice like this one:</p>

<pre>    Copyright (C) 2010 John Doe
    License GPLv3+: GNU General Public License version 3 or later.
    This is free software: you are free to change and redistribute it.
    There is NO WARRANTY, to the extent permitted by law.
</pre>
<p>To get short license notice, pass 'short' argument to the &quot;notice&quot; method:</p>

<pre>    $lic-&gt;notice( 'short' );
</pre>
<p>At time of writing, 'short' argument is respected only by licenses in &quot;orLaterPack&quot;. Other licenses ignore the arguments and return ordinary license note.</p>
<p>Note: This feature is considered experimental now.</p> <h2>WHY?</h2>
<p>&quot;Dist-Zilla&quot; is a popular tool for building CPAN distributions. Build process is controlled by <i>dist.ini</i>, &quot;Dist-Zilla&quot; configuration file. A distribution author can specify license covering his work by using &quot;license&quot; option in <i>dist.ini</i> file:</p>

<pre>    license = NAME
</pre>
<p>where <i>NAME</i> is a name of module from Software::License hierarchy.</p>
<p>&quot;Software-License&quot; is shipped with a set of popular licenses, from &quot;Apache_1_1&quot; to &quot;Zlib&quot;, including GNU licenses (GPL), including their &quot;Affero&quot; and &quot;Lesser&quot; variants.</p>
<p>So, if a developer wants to release his work under the terms of the GPL version 3, he should write in his <i>dist.ini</i>:</p>

<pre>    license = GPL_3
</pre>
<p>However, Free Software Foundation recommends using clause &quot;license version <i>N</i> or (at your option) any later version&quot; &lt;https://www.gnu.org/licenses/gpl-faq.html#VersionThreeOrLater&gt;. Unfortunately, &quot;Software-License&quot; distribution does not supply (out of the box) a way to express such clause.</p>
<p>&quot;OrLaterPack&quot; fulfills the lack. If &quot;OrLaterPack&quot; is installed, a developer can specify in his <i>dist.ini</i>:</p>

<pre>    license = GPL_3::or_later
</pre>
<p>In &quot;dist.ini&quot;:</p>

<pre>    name             = Foo-Bar
    version          = 0.001
    author           = John Doe &lt;john.doe@example.com&gt;
    license          = GPL_3::or_later
        ; or another license, see the list of provided licenses
    copyright_holder = John Doe
    copyright_year   = 2015
    X
</pre>
<p>Direct usage:</p>

<pre>    use Software::License::GPL_3::or_later;
        # or another license, see the list of provided licenses
    my $lic = Software::License::GPL_3::or_later-&gt;new( {
        holder  =&gt; 'John Doe',
        year    =&gt; '2010',
        program =&gt; 'Assa',
    } );
    $lic-&gt;abbr;     # returns 'GPLv3+'
    $lic-&gt;notice;   # Copyright statement and 3-paragraph GNU license notice
    X
</pre> <h2>LIST OF PROVIDED LICENSES</h2>
<dl> 
<dt>Software::License::AGPL_3::or_later</dt> 
 
<dt>Software::License::GPL_1::or_later</dt> 
 
<dt>Software::License::GPL_2::or_later</dt> 
 
<dt>Software::License::GPL_3::or_later</dt> 
 
<dt>Software::License::LGPL_2_1::or_later</dt> 
 
<dt>Software::License::LGPL_3_0::or_later</dt> 

</dl> <h2>CAVEATS</h2>
<p>CPAN::Meta::Spec hardcodes the list of &quot;valid&quot; licenses. In version 2.150001 of the module there are no &quot;upgradable&quot; GNU licenses, so in CPAN the GPLv3+ will look as ordinal GPLv3 (&quot;gpl_3&quot;), and so on.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>Dist::Zilla</dt> 
 
<dt>Dist::Zilla::Plugin::Hook</dt> 
 
<dt>Software::License</dt> 
 
<dt>Why should programs say XVersion 3 of the GPL or any later versionX? &lt;https://www.gnu.org/licenses/gpl-faq.html#VersionThreeOrLater&gt;</dt> 

</dl> <h2>AUTHOR</h2>
<p>Van de Bugger &lt;van.de.bugger@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2015 Van de Bugger</p>
<p>License GPLv3+: The GNU General Public License version 3 or later &lt;http://www.gnu.org/licenses/gpl-3.0.txt&gt;.</p>
<p>This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p>
