---
title: "Config::Model::models::Dpkg::Copyright::Content(3)"
name: "config-model-models-dpkg-copyright-content"
section: "3"
letter: "c"
url: "/docs/linux/man/3-config-model-models-dpkg-copyright-content/"
description: "Config::Model::models::Dpkg::Copyright::Content – Configuration class Dpkg::Copyright::Content"
---

<p>Config::Model::models::Dpkg::Copyright::Content – Configuration class Dpkg::Copyright::Content</p> <h2>DESCRIPTION</h2>
<p>Configuration classes used by Config::Model</p> <h2>Elements</h2> <h3>Copyright</h3>
<p>One or more free-form copyright statement(s), one per line, that apply to the files matched by the above pattern. If a work has no copyright holder (i.e., it is in the public domain), that information should be recorded here.</p>
<p>The Copyright field collects all relevant copyright notices for the files of this paragraph. Not all copyright notices may apply to every individual file, and years of publication for one copyright holder may be gathered together. For example, if file A has:</p>

<pre>      Copyright 2008 John Smith Copyright 2009 Angela Watts
</pre>
<p>and file B has:</p>

<pre>      Copyright 2010 Angela Watts
</pre>
<p>the Copyright field for a stanza covering both file A and file B need contain only:</p>

<pre>      Copyright 2008 John Smith Copyright 2009, 2010 Angela Watts
</pre>
<p>The Copyright field may contain the original copyright statement copied exactly (including the word Copyright), or it can shorten the text, as long as it does not sacrifice information. Examples in this specification use both forms. <i> Mandatory. Type string. </i></p> <h3>License</h3>
<p><i> Optional. Type node of class Dpkg::Copyright::FileLicense . </i></p> <h3>License-Alias</h3>
<p><b>Deprecated</b> <i> Optional. Type uniline. </i></p> <h3>Comment</h3>
<p>This field can provide additional information. For example, it might quote an e-mail from upstream justifying why the license is acceptable to the main archive, or an explanation of how this version of the package has been forked from a version known to be DFSG-free, even though the current upstream version is not. <i> Optional. Type string. </i></p>
<p>Note: Comment is migrated with '$old' and with:</p>
<dl> 
<dt>•</dt> 
<dd>$old =&gt; &quot;- X-Comment&quot;</dd>
</dl> <h3>X-Comment</h3>
<p><b>Deprecated</b> <i> Optional. Type string. </i></p> <h2>SEE ALSO</h2>
<ul> <li>cme</li> <li>Config::Model::models::Dpkg::Copyright::FileLicense</li>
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
