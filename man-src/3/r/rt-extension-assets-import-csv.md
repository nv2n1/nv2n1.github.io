---
title: "RT::Extension::Assets::Import::CSV(3)"
name: "rt-extension-assets-import-csv"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rt-extension-assets-import-csv/"
description: "RT-Extension-Assets-Import-CSV – RT Assets Import from CSV"
---

<p>RT-Extension-Assets-Import-CSV – RT Assets Import from CSV</p> <h2>PREREQUISITES</h2>
<p>This version of RT::Extension::Assets::Import::CSV requires RT 4.4, as that version of RT has Assets built in.</p>
<p>If you're running RT 4.2 with the Assets extension, you should seek an older version of this extension; specifically, version 1.4.</p> <h2>INSTALLATION</h2>
<dl> 
<dt>&quot;perl Makefile.PL&quot;</dt> 
 
<dt>&quot;make&quot;</dt> 
 
<dt>&quot;make install&quot;</dt> 
<dd>May need root permissions</dd> 
<dt>Edit your <i>/opt/rt5/etc/RT_SiteConfig.pm</i></dt> 
<dd>Add this line:  <pre>    Plugin('RT::Extension::Assets::Import::CSV');
    </pre> <p>See &quot;CONFIGURATION&quot;, below, for the remainder of the required configuration.</p> </dd> 
<dt>Restart your webserver</dt> 
 
<dt>Run &quot;bin/rt-assets-import-csv&quot;</dt> 
<dd>See &quot;bin/rt-assets-import-csv --help&quot; for more information.</dd>
</dl> <h2>CONFIGURATION</h2>
<p>The following configuration would be used to import a three-column CSV of assets, where the column titled &quot;serviceTag&quot; is unique:</p>

<pre>    Set( $AssetsImportUniqueCF, 'Service Tag' );
    Set( %AssetsImportFieldMapping,
        'Name'           =&gt; 'description',
        'CF.Service Tag' =&gt; 'serviceTag',
        'CF.Location'    =&gt; 'building',
        'CF.Serial #'    =&gt; 'serialNo',
    );
</pre> <h3>Constant values</h3>
<p>If you want to set an RT column or custom field to a static value for all imported assets, precede the &quot;CSV field name&quot; (right hand side of the mapping) with a slash, like so:</p>

<pre>    Set( $AssetsImportUniqueCF, 'Service Tag' );
    Set( %AssetsImportFieldMapping,
        'Name'           =&gt; 'description',
        'Catalog'        =&gt; \'Hardware',
        'CF.Service Tag' =&gt; 'serviceTag',
        'CF.Location'    =&gt; 'building',
        'CF.Serial #'    =&gt; 'serialNo',
    );
</pre>
<p>Every imported asset will now be added to the Hardware catalog in RT. This feature is particularly useful for setting the asset catalog, but may also be useful when importing assets from CSV sources you don't control (and don't want to modify each time).</p> <h3>Computed values</h3>
<p>You may also compute values during import, by passing a subroutine reference as the value in the %AssetsImportFieldMapping. This subroutine will be called with a hash reference of the parsed CSV row.</p>

<pre>    Set( $AssetsImportUniqueCF, 'Service Tag' );
    Set( %AssetsImportFieldMapping,
        'Name'           =&gt; 'description',
        'CF.Service Tag' =&gt; 'serviceTag',
        'CF.Location'    =&gt; 'building',
        'CF.Weight'      =&gt; sub { $_[0]-&gt;{&quot;Weight (kg)&quot;} || &quot;(unknown)&quot; },
    );
</pre>
<p>Using computed columns may cause false-positive &quot;unused column&quot; warnings; these can be ignored.</p> <h3>Numeric identifiers</h3>
<p>If you are already using a numeric identifier to uniquely track your assets, and wish RT to take over handling of that identifier, you can choose to leave $AssetsImportUniqueCF unset, and assign to &quot;id&quot; in the %AssetsImportFieldMapping:</p>

<pre>    Set( %AssetsImportFieldMapping,
        'id'             =&gt; 'serviceTag',
        'Name'           =&gt; 'description',
        'CF.Service Tag' =&gt; 'serviceTag',
        'CF.Serial #'    =&gt; 'serialNo',
    );
</pre>
<p>This requires that, after the import, RT becomes the generator of all asset ids. Otherwise, asset id conflicts may occur.</p> <h3>Configuring Text::CSV_XS</h3>
<p>This extension is built upon Text::CSV_XS, which takes a number of options for controlling its behavior. You may have a different field delimiter, or byte-order-marking (BOM), for example, and need to enable configuration to support it. Options set in %AssetsImportParserOptions will be passed directly to new() in Text::CSV_XS:</p>

<pre>    Set( $AssetsImportParserOptions, {
        binary     =&gt; 1,
        detect_bom =&gt; 1,
        sep_char   =&gt; '|',
    });
</pre>
<p>The only default option is &quot;binary =&gt; 1&quot;. More information is available in the Text::CSV_XS documentation.</p> <h2>AUTHOR</h2>
<p>Best Practical Solutions, LLC &lt;modules@bestpractical.com&gt;</p> <h2>BUGS</h2>
<p>All bugs should be reported via email to</p>

<pre>    L&lt;bug-RT-Extension-Assets-Import-CSV@rt.cpan.org|mailto:bug-RT-Extension-Assets-Import-CSV@rt.cpan.org&gt;
</pre>
<p>or via the web at</p>

<pre>    L&lt;rt.cpan.org|http://rt.cpan.org/Public/Dist/Display.html?Name=RT-Extension-Assets-Import-CSV&gt;.
</pre> <h2>COPYRIGHT</h2>
<p>This extension is Copyright (C) 2014-2026 Best Practical Solutions, LLC.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU General Public License, Version 2, June 1991
</pre>
