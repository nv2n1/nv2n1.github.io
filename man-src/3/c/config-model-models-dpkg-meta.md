---
title: "Config::Model::models::Dpkg::Meta(3)"
name: "config-model-models-dpkg-meta"
section: "3"
letter: "c"
url: "/docs/linux/man/3-config-model-models-dpkg-meta/"
description: "Config::Model::models::Dpkg::Meta – Configuration class Dpkg::Meta"
---

<p>Config::Model::models::Dpkg::Meta – Configuration class Dpkg::Meta</p> <h2>DESCRIPTION</h2>
<p>Configuration classes used by Config::Model</p>
<p>This class contains parameters to tune the behavior of the Dpkg model. For instance, user can specify rules to update e-mail addresses.</p> <h2>Elements</h2> <h3>fullname</h3>
<p><i> Optional. Type uniline. </i></p>
<p>Note: fullname is computed with '$ENV{DEBFULLNAME}' and with:</p>
<dl> 
<dt>•</dt> 

</dl> <h3>email</h3>
<p><i> Optional. Type uniline. </i></p>
<p>Note: email is computed with '&quot;$ENV{DEBEMAIL} ;&quot;' and with:</p>
<dl> 
<dt>•</dt> 

</dl> <h3>email-updates - email update hash</h3>
<p>Specify old email as key. The value is the new e-mail address that will be substituted. <i> Optional. Type hash of uniline. </i></p> <h3>dependency-filter</h3>
<p><b>Deprecated</b> <i> Optional. Type uniline. </i></p> <h3>group-dependency-filter</h3>
<p><b>Deprecated</b> <i> Optional. Type hash of uniline. </i></p> <h3>package-dependency-filter</h3>
<p><b>Deprecated</b> <i> Optional. Type hash of uniline. </i></p> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd>cme</dd>
</dl> <h2>AUTHOR</h2>
<dl> 
<dt>Dominique Dumont</dt> 

</dl> <h2>COPYRIGHT</h2>
<dl> 
<dt>2010,2011 Dominique Dumont</dt> 

</dl> <h2>LICENSE</h2>
<dl> 
<dt>LGPL2</dt> 

</dl>
