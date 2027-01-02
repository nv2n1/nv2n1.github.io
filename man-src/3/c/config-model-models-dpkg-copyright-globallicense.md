---
title: "Config::Model::models::Dpkg::Copyright::GlobalLicense(3)"
name: "config-model-models-dpkg-copyright-globallicense"
section: "3"
letter: "c"
url: "/docs/linux/man/3-config-model-models-dpkg-copyright-globallicense/"
description: "Config::Model::models::Dpkg::Copyright::GlobalLicense – Configuration class Dpkg::Copyright::GlobalLicense"
---

<p>Config::Model::models::Dpkg::Copyright::GlobalLicense – Configuration class Dpkg::Copyright::GlobalLicense</p> <h2>DESCRIPTION</h2>
<p>Configuration classes used by Config::Model</p>
<p>Represents a license that can be applied to the whole package. This element can be omitted.</p> <h2>Elements</h2> <h3>short_name</h3>
<p>The Copyright and License fields in the header paragraph may complement but do not replace the files paragraphs. They can be used to summarise the contributions and redistribution terms for the whole package, for instance when a work combines a permissive and a copyleft license, or to document a compilation copyright and license. It is possible to use only License in the header paragraph, but Copyright alone makes no sense. <i> Optional. Type uniline. </i></p>
<p>Here are some explanations on the possible values:</p>
<dl> 
<dt>'Apache'</dt> 
<dd>Apache license. For versions, consult the Apache_Software_Foundation.</dd> 
<dt>'Artistic'</dt> 
<dd>Artistic license. For versions, consult the Perl_Foundation</dd> 
<dt>'BSD-2-clause'</dt> 
<dd>Berkeley software distribution license, 2-clause version</dd> 
<dt>'BSD-3-clause'</dt> 
<dd>Berkeley software distribution license, 3-clause version</dd> 
<dt>'BSD-4-clause'</dt> 
<dd>Berkeley software distribution license, 4-clause version</dd> 
<dt>'CC-BY'</dt> 
<dd>Creative Commons Attribution license</dd> 
<dt>'CC-BY-NC'</dt> 
<dd>Creative Commons Attribution Non-Commercial</dd> 
<dt>'CC-BY-NC-ND'</dt> 
<dd>Creative Commons Attribution Non-Commercial No Derivatives</dd> 
<dt>'CC-BY-NC-SA'</dt> 
<dd>Creative Commons Attribution Non-Commercial Share Alike</dd> 
<dt>'CC-BY-ND'</dt> 
<dd>Creative Commons Attribution No Derivatives</dd> 
<dt>'CC-BY-SA'</dt> 
<dd>Creative Commons Attribution Share Alike license</dd> 
<dt>'CC0'</dt> 
<dd>Creative Commons Universal waiver</dd> 
<dt>'CDDL'</dt> 
<dd>Common Development and Distribution License. For versions, consult Sun Microsystems.</dd> 
<dt>'CPL'</dt> 
<dd>IBM Common Public License. For versions, consult the IBM_Common_Public License_(CPL)_Frequently_asked_questions.</dd> 
<dt>'EFL'</dt> 
<dd>The Eiffel Forum License. For versions, consult the Open_Source_Initiative</dd> 
<dt>'Expat'</dt> 
<dd>The Expat license</dd> 
<dt>'FreeBSD'</dt> 
<dd>FreeBSD Project license</dd> 
<dt>'GFDL'</dt> 
<dd>GNU Free Documentation License</dd> 
<dt>'GFDL-NIV'</dt> 
<dd>GNU Free Documentation License, with no invariant sections</dd> 
<dt>'GPL'</dt> 
<dd>GNU General Public License</dd> 
<dt>'ISC'</dt> 
<dd>Internet_Software_Consortium's license, sometimes also known as the OpenBSD License</dd> 
<dt>'LGPL'</dt> 
<dd>GNU Lesser General Public License, (GNU Library General Public License for versions lower than 2.1)</dd> 
<dt>'LPPL'</dt> 
<dd>LaTeX Project Public License</dd> 
<dt>'MPL'</dt> 
<dd>Mozilla Public License. For versions, consult Mozilla.org</dd> 
<dt>'Perl'</dt> 
<dd>Perl license (equates to &quot;GPL-1+ or Artistic-1&quot;)</dd> 
<dt>'Python-CNRI'</dt> 
<dd>Python Software Foundation license. For versions, consult the Python_Software Foundation</dd> 
<dt>'QPL'</dt> 
<dd>Q Public License</dd> 
<dt>'W3C'</dt> 
<dd>W3C Software License. For more information, consult the W3C IntellectualRights FAQ and the 20021231 W3C_Software_notice_and_license</dd> 
<dt>'ZLIB'</dt> 
<dd>zlib/libpng_license</dd> 
<dt>'Zope'</dt> 
<dd>Zope Public License. For versions, consult Zope.org</dd>
</dl> <h3>full_license</h3>
<p>if left blank here, the file must include a stand-alone License section matching each license short name listed on the first line (see the Standalone License Section section). Otherwise, this field should either include the full text of the license(s) or include a pointer to the license file under /usr/share/common-licenses. This field should include all text needed in order to fulfill both Debian Policy requirement for including a copy of the software distribution license, and any license requirements to include warranty disclaimers or other notices with the binary package. <i> Optional. Type string. </i></p> <h2>SEE ALSO</h2>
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
