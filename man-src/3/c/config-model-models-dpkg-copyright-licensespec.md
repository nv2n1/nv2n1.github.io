---
title: "Config::Model::models::Dpkg::Copyright::LicenseSpec(3)"
name: "config-model-models-dpkg-copyright-licensespec"
section: "3"
letter: "c"
url: "/docs/linux/man/3-config-model-models-dpkg-copyright-licensespec/"
description: "Config::Model::models::Dpkg::Copyright::LicenseSpec – Configuration class Dpkg::Copyright::LicenseSpec"
---

<p>Config::Model::models::Dpkg::Copyright::LicenseSpec – Configuration class Dpkg::Copyright::LicenseSpec</p> <h2>DESCRIPTION</h2>
<p>Configuration classes used by Config::Model</p>
<p>Stand-alone license paragraph. This paragraph is used to describe licenses which are used somewhere else in the Files paragraph.</p> <h2>Elements</h2> <h3>text</h3>
<p>Full license text. <i> Optional. Type string. </i></p>
<p>Note: text is computed with</p>

<pre> require Software::LicenseMoreUtils ;
 my $lic = &amp;index( - ) ;
 my $h = { short_name =&gt; $lic } ;
 my $text;
 
 if (defined $lic and $lic) {
    # no need to fail if short_name is unknown
    eval {
        $text = Software::LicenseMoreUtils-&gt;new_from_short_name($h)-&gt;summary_or_text ;
    } ;
    if ($text) {
        # need to cleanup text to mimic cleanup done when copyright
        # data is read from file
        chomp($text);
        # cleanup tabs, not allowed by copyright spec
        $text =~ s!\t!    !g;
        # cleanup empty lines (which are also cleaned up when writing file,
        # but this messes tests up)
        $text =~ s!\n +\n!\n\n!g;
    }
 # FIXME: find a way to warn user if a license is unknown only when
 # text is not set by another mean... may loop bad if not careful
 #   if ($@ and ! $self-&gt;value_object-&gt;{data}) {
 #       print &quot;Cannot find license text for $lic\n&quot; ;
 #   }
 }
 
 $text;
</pre>
<p>and with:</p>
<dl> 
<dt>•</dt> 

</dl> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd>cme</dd>
</dl> <h2>AUTHOR</h2>
<dl> 
<dt>Dominique Dumont</dt> 

</dl> <h2>COPYRIGHT</h2>
<dl> 
<dt>2010</dt> 
 
<dt>2011 Dominique Dumont</dt> 

</dl> <h2>LICENSE</h2>
<dl> 
<dt>LGPL2</dt> 

</dl>
