---
title: "Catmandu::Fix::i18n(3)"
name: "catmandu-fix-i18n"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-fix-i18n/"
description: "Catmandu::Fix::i18n – lookup value in I18N"
---

<p>Catmandu::Fix::i18n – lookup value in I18N</p> <h2>SYNOPSIS</h2>
<pre><code>    use Catmandu::Sane;
    use Catmandu;
    #In your catmandu config
    Catmandu-&gt;config-&gt;{i18n} = {
        en =&gt; [
          "Gettext",
          "/path/to/en.po"
        ],
        nl =&gt; [
          "Gettext",
          "/path/to/nl.po"
        ]
    };
    #In your fix
    #simple lookup
    i18n( "title", config =&gt; "i18n", lang =&gt; "en" )
    #lookup with arguments
    add_field("args.$append","Nicolas")
    i18n( "greeting", config =&gt; "i18n", lang =&gt; "en", args =&gt; "args" )</code></pre><h2>CONSTRUCTOR ARGUMENTS</h2>
<dl> 
<dt>path</dt> 
<dd>* path to i18n key <p>* specified as fix argument</p> <p>* required</p> </dd> 
<dt>config</dt> 
<dd>* path to i18n configuration in the Catmandu config <p>* specified as fix option</p> <p>* required</p> </dd> 
<dt>lang</dt> 
<dd>* language to use <p>* specified as fix option</p> <p>* required</p> </dd> 
<dt>args</dt> 
<dd>* path in current record where arguments are stored. Must be an array. <p>* specified as fix option</p> <p>* optional</p> </dd>
</dl> <h2>AUTHORS</h2>
<p>Nicolas Franck &quot;&lt;nicolas.franck at ugent.be&gt;&quot;</p> <h2>SEE ALSO</h2>
<p>Catmandu::I18N, Catmandu, Locale::Maketext</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either: the GNU General Public License as published by the Free Software Foundation; or the Artistic License.</p>
<p>See &lt;http://dev.perl.org/licenses/&gt; for more information.</p>
