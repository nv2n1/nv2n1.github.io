---
title: "Config::Model::models::Dpkg::Copyright(3)"
name: "config-model-models-dpkg-copyright"
section: "3"
letter: "c"
url: "/docs/linux/man/3-config-model-models-dpkg-copyright/"
description: "Config::Model::models::Dpkg::Copyright – Configuration class Dpkg::Copyright"
---

<p>Config::Model::models::Dpkg::Copyright – Configuration class Dpkg::Copyright</p> <h2>DESCRIPTION</h2>
<p>Configuration classes used by Config::Model</p>
<p>Machine-readable debian/copyright. Parameters from former version of DEP-5 are flagged as deprecated. The idea is to enable migration from older specs to CANDIDATE spec.</p>
<p>To edit a copyright file, go into your package development directory and run:</p>

<pre>  cme edit dpkg-copyright
</pre>
<p>To check you file run:</p>

<pre>  cme check dpkg-copyright
</pre>
<p>To upgrade your file from an old spec, run:</p>

<pre>  cme migrate dpkg-copyright
</pre> <h2>Elements</h2> <h3>Format</h3>
<p>URI of the format specification. <i> Mandatory. Type uniline. </i></p>
<dl> 
<dt>default value :</dt> 
<dd>https://www.debian.org/doc/packaging-manuals/copyright-format/1.0/</dd>
</dl> <h3>Source</h3>
<p>An explanation from where the upstream source came from. Typically this would be a URL, but it might be a free-form explanation. The Debian Policy, 12.5 requires this information unless there are no upstream sources, which is mainly the case for native Debian packages. If the upstream source has been modified to remove non-free parts, that should be explained in this field. <i> Optional. Type string. </i></p>
<p>Note: Source is migrated with '&quot;$old || $older ;&quot;' and with:</p>
<ul> <li>$old =&gt; &quot;- Upstream-Source&quot;</li> <li>$older =&gt; &quot;- Original-Source-Location&quot;</li>
</ul> <h3>Upstream-Name</h3>
<p>The name upstream uses for the software. <i> Optional. Type uniline. </i></p>
<p>Note: Upstream-Name is migrated with '$name' and with:</p>
<dl> 
<dt>•</dt> 
<dd>$name =&gt; &quot;- Name&quot;</dd>
</dl> <h3>Upstream-Contact</h3>
<p>The preferred address(es) to reach the upstream project. May be free-form text, but by convention will usually be written as a list of RFC5822 addresses or URIs. <i> Optional. Type list of uniline. </i></p>
<p>Note: Upstream-Contact values are migrated from '- Upstream-Maintainer'</p> <h3>Disclaimer</h3>
<p>This field can be used in the case of non-free and contrib packages (see [Policy 12.5]( http://www.debian.org/doc/debian-policy/ch-docs.html#s-copyrightfile)) <i> Optional. Type string. </i></p> <h3>Comment</h3>
<p>This field can provide additional information. For example, it might quote an e-mail from upstream justifying why the license is acceptable to the main archive, or an explanation of how this version of the package has been forked from a version known to be DFSG-free, even though the current upstream version is not. <i> Optional. Type string. </i></p>
<p>Note: Comment is migrated with '$old' and with:</p>
<dl> 
<dt>•</dt> 
<dd>$old =&gt; &quot;- X-Comment&quot;</dd>
</dl> <h3>Copyright</h3>
<p>Copyright information for the package as a whole, which may be different or simplified from a combination of all the per-file copyright information. See also Copyright below in the Files paragraph section. <i> Optional. Type string. </i></p> <h3>Files</h3>
<p>Patterns indicating files having the same license and sharing copyright holders. See files pattern documentation &lt;https://www.debian.org/doc/packaging-manuals/copyright-format/1.0/#files-field&gt; for details. <i> Optional. Type hash of node of class Dpkg::Copyright::Content . </i></p> <h3>Files-Excluded</h3>
<p>White space separated list of file patterns to exclude from the package. This field is only used by uscan. Example: &quot;*/Makefile.in aclocal.m4&quot;. See also UscanEnhancements &lt;https://wiki.debian.org/UscanEnhancements&gt; and the files pattern documentation &lt;https://www.debian.org/doc/packaging-manuals/copyright-format/1.0/#files-field&gt;. <i> Optional. Type string. </i></p> <h3>Global-License</h3>
<p><i> Optional. Type node of class Dpkg::Copyright::GlobalLicense . </i></p> <h3>Format-Specification</h3>
<p><b>Deprecated</b> <i> Optional. Type uniline. </i></p> <h3>Name</h3>
<p><b>Deprecated</b> <i> Optional. Type uniline. </i></p> <h3>Maintainer</h3>
<p>Line(s) containing the preferred address(es) to reach current upstream maintainer(s). May be free-form text, but by convention will usually be written as a list of RFC2822 addresses or URIs. <b>Deprecated</b> <i> Optional. Type list of uniline. </i></p> <h3>Upstream-Maintainer</h3>
<p><b>Deprecated</b> <i> Optional. Type list of uniline. </i></p>
<p>Note: Upstream-Maintainer values are migrated from '- Maintainer'</p> <h3>Upstream-Source</h3>
<p><b>Deprecated</b> <i> Optional. Type string. </i></p> <h3>Original-Source-Location</h3>
<p><b>Deprecated</b> <i> Optional. Type string. </i></p> <h3>License</h3>
<p><i> Optional. Type hash of node of class Dpkg::Copyright::LicenseSpec . </i></p> <h3>X-Comment</h3>
<p><b>Deprecated</b> <i> Optional. Type string. </i></p> <h2>SEE ALSO</h2>
<ul> <li>cme</li> <li>Config::Model::models::Dpkg::Copyright::Content</li> <li>Config::Model::models::Dpkg::Copyright::GlobalLicense</li> <li>Config::Model::models::Dpkg::Copyright::LicenseSpec</li>
</ul> <h2>AUTHOR</h2>
<dl> 
<dt>Dominique Dumont</dt> 

</dl> <h2>COPYRIGHT</h2>
<dl> 
<dt>2010,2011 Dominique Dumont</dt> 

</dl> <h2>LICENSE</h2>
<dl> 
<dt>LGPL2</dt> 

</dl>
