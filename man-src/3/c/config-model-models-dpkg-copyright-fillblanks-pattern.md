---
title: "Config::Model::models::Dpkg::Copyright::FillBlanks::Pattern(3)"
name: "config-model-models-dpkg-copyright-fillblanks-pattern"
section: "3"
letter: "c"
url: "/docs/linux/man/3-config-model-models-dpkg-copyright-fillblanks-pattern/"
description: "Config::Model::models::Dpkg::Copyright::FillBlanks::Pattern – Configuration class Dpkg::Copyright::FillBlanks::Pattern"
---

<p>Config::Model::models::Dpkg::Copyright::FillBlanks::Pattern – Configuration class Dpkg::Copyright::FillBlanks::Pattern</p> <h2>DESCRIPTION</h2>
<p>Configuration classes used by Config::Model</p> <h2>Elements</h2> <h3>copyright</h3>
<p><i> Optional. Type string. </i></p> <h3>override-copyright</h3>
<p>&quot;override-copyright&quot; key is used to ignore the copyright information coming from the source and provide the correct information. Use this as last resort for instance when the encoding of the owner is not ascii or utf-8. Note that a warning will be shown each time a copyright is overridden. <i> Optional. Type string. </i></p> <h3>license</h3>
<p>license keyword, either similar to the one provided by licensecheck or license short name as required by Debian copyright specification. <i> Optional. Type uniline. </i></p> <h3>override-license</h3>
<p>&quot;override-license&quot; key is used to ignore the license information coming from the source and provide the correct information. Use this as last resort when extracted license is corrupted and fill a bug against libconfig-model-dpkg-perl to get this issue fixed. Note that a warning will be shown each time a license is overridden. <i> Optional. Type string. </i></p> <h3>skip</h3>
<p>skip the files like a file without any information. <i> Optional. Type boolean. </i></p>
<dl> 
<dt>upstream_default value :</dt> 
<dd>0</dd>
</dl> <h3>comment</h3>
<p>This field is provided for bookkeeping and is not used by &quot;cme update dpkg-copyright&quot; <i> Optional. Type string. </i></p> <h3>forwarded-comment</h3>
<p>This field is copied verbatim in the target copyright entry. <i> Optional. Type string. </i></p> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd>cme</dd>
</dl>
